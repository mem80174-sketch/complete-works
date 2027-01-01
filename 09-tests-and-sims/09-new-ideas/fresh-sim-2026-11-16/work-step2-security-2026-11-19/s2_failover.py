#!/usr/bin/env python3
""" REAL process failover measurements (local, benign): a primary safety-compute node renews a lease every 10 ms; standby nodes watch the lease, one promotes itself when it goes stale (epoch fencing stops the old primary if it wakes up);
a held 'threat' stand-in runs ONLY while the lease is valid (fail-closed dead-man switch). Scenarios: kill the primary with 0 / 1 / 2 backups, kill primary + first backup together (common cause), hang the primary (SIGSTOP) and wake it (split-brain check) with and without fencing.
Reports failover time, how long the held threat ran with no valid lease (should be ~0), and service gap. worst / middle / best = max / median / min over repetitions."""
import os, sys, time, json, signal, multiprocessing as mp, statistics as st
W0 = os.path.dirname(os.path.abspath(__file__))
LEASE = 0.08; BEAT = 0.01; POLL = 0.005; COLD_RESTART_DELAY = 0.0
def now(): return time.time()
class Shared:
    def __init__(self):
        self.lease = mp.Value("d", 0.0); self.epoch = mp.Value("i", 0); self.leader = mp.Value("i", -1); self.lock = mp.Lock(); self.t_promote = mp.Value("d", 0.0); self.split = mp.Value("i", 0); self.state = mp.Array("i", 8)
        self.t_kill = mp.Value("d", 0.0); self.threat_over = mp.Value("d", 0.0); self.stop = mp.Value("i", 0); self.dual = mp.Value("i", 0)
def node(i, S, fence=True, start_leader=False):
    my_epoch = -1
    if start_leader:
        with S.lock: S.epoch.value += 1; my_epoch = S.epoch.value; S.leader.value = i; S.lease.value = now() + LEASE
    while not S.stop.value:
        if S.leader.value == i and (my_epoch == S.epoch.value or not fence):
            if fence is False and S.epoch.value != my_epoch and my_epoch != -1: S.split.value += 1       # an old primary renewing after someone else took over: split brain
            S.lease.value = now() + LEASE; S.state[0] += 1; time.sleep(BEAT)
            if S.leader.value == i and my_epoch != -1 and my_epoch != S.epoch.value and fence: S.dual.value += 1
        else:
            if S.leader.value == i and fence and my_epoch != S.epoch.value: pass                       # fenced: a woken old primary sees a newer epoch and steps down
            if now() > S.lease.value:
                with S.lock:
                    if now() > S.lease.value:
                        S.epoch.value += 1; my_epoch = S.epoch.value; S.leader.value = i; S.lease.value = now() + LEASE; S.t_promote.value = now()
            time.sleep(POLL)
def threat(S):
    """held threat: does work only while the lease is valid (dead-man switch, fail-closed). It records the longest time it kept working after a lease expired (the unconfined overrun, bounded by its 2 ms check loop)."""
    over = 0.0; stale = False
    while not S.stop.value:
        t = now(); lv = S.lease.value
        if t <= lv: stale = False; [None for _ in range(200)]
        elif not stale: stale = True; over = max(over, t - lv)          # time between expiry and the moment it noticed
        time.sleep(0.002)
    S.threat_over.value = over * 1e3
def scenario(k, mode, fence=True):
    S = Shared(); procs = []
    for i in range(1 + k): p = mp.Process(target=node, args=(i, S, fence, i == 0)); p.start(); procs.append(p)
    th = mp.Process(target=threat, args=(S,)); th.start(); time.sleep(0.3)
    gap_start = None
    if mode == "kill":
        S.t_kill.value = now(); os.kill(procs[0].pid, signal.SIGKILL)
    elif mode == "kill-two":
        S.t_kill.value = now(); os.kill(procs[0].pid, signal.SIGKILL)
        if len(procs) > 1: os.kill(procs[1].pid, signal.SIGKILL)
    elif mode == "hang":
        S.t_kill.value = now(); os.kill(procs[0].pid, signal.SIGSTOP)
    t0 = now(); promoted = None
    while now() - t0 < 0.3:
        if S.t_promote.value > S.t_kill.value > 0: promoted = S.t_promote.value - S.t_kill.value; break
        time.sleep(0.002)
    cold = None
    if promoted is None and mode in ("kill", "kill-two"):       # no standby promoted within 300 ms (the supervisor polls at 300 ms): a supervisor starts a cold replacement (measured: spawn + first lease)
        tc = now(); q = mp.Process(target=node, args=(9, S, fence, False)); q.start(); procs.append(q)
        while now() - tc < 3.0:
            if S.t_promote.value > S.t_kill.value > 0: cold = S.t_promote.value - S.t_kill.value; break
            time.sleep(0.002)
    split = None
    if mode == "hang":
        os.kill(procs[0].pid, signal.SIGCONT); time.sleep(0.25); split = S.split.value + S.dual.value
    S.stop.value = 1; time.sleep(0.05)
    for p in procs + [th]:
        try: os.kill(p.pid, signal.SIGCONT)
        except Exception: pass
        p.join(timeout=1.0)
        if p.is_alive(): p.terminate()
    return dict(k=k, mode=mode, fence=fence, failover_s=promoted, cold_s=cold, split=split, over_ms=S.threat_over.value)
if __name__ == "__main__":
    mp.set_start_method("fork"); out = []; REP = int(sys.argv[1]) if len(sys.argv) > 1 else 15
    for (k, mode, fence) in [(0, "kill", True), (1, "kill", True), (2, "kill", True), (1, "kill-two", True), (2, "kill-two", True), (3, "kill-two", True), (1, "hang", True), (1, "hang", False), (2, "hang", True)]:
        rs = [scenario(k, mode, fence) for _ in range(REP)]
        fo = [r["failover_s"] for r in rs if r["failover_s"] is not None]; co = [r["cold_s"] for r in rs if r["cold_s"] is not None]; sp = [r["split"] for r in rs if r["split"] is not None]
        row = dict(k=k, mode=mode, fence=fence, n=REP, promoted=len(fo), no_backup_left=REP - len(fo), failover_ms=dict(best=min(fo) * 1e3, mid=st.median(fo) * 1e3, worst=max(fo) * 1e3) if fo else None,
                   cold_ms=dict(best=min(co) * 1e3, mid=st.median(co) * 1e3, worst=max(co) * 1e3) if co else None, split_brain_events=(sum(sp) if sp else None), threat_overrun_ms=dict(mid=st.median([r['over_ms'] for r in rs]), worst=max(r['over_ms'] for r in rs)))
        out.append(row); print(json.dumps(row), flush=True)
    json.dump(out, open(W0 + "/ck/failover_results.json", "w")); os.chmod(W0 + "/ck/failover_results.json", 0o600)
