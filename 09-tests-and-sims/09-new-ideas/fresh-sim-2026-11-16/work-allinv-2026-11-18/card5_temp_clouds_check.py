#!/usr/bin/env python3
"""Card 5 addition,  ("Also allow temp clouds"): temporary clouds opened on demand, expiring or wiped after use, beside the personal, buyer and third-party clouds.
Worst / middle / best: leaks (cross-owner, guessed, expired and wrong-tier attempts), leftover data after expiry or wipe, and speed. Costs are (A) stand-ins; all figures modeled."""
import sys, json, time, random
sys.path.insert(0, "/workspace/legal/10-software-code")
from swstack.memory import CloudBank, CloudDenied, Memory, FALLBACK_LATENCY
CASES = ("worst", "middle", "best")
N = {"worst": 400, "middle": 100, "best": 20}                    # temp clouds opened per case
TTL = {"worst": 3, "middle": 10, "best": 50}                     # ticks (shape only; real timer lengths are TODO(project))
OPEN_COST = {"worst": 6.0, "middle": 3.0, "best": 1.0}           # (A) latency units to open a temp cloud (fresh key)
WIPE_COST = {"worst": 2.0, "middle": 1.0, "best": 0.3}           # (A) latency units to crypto-erase
out = {"modeled": True, "cases": {}}
for case in CASES:
    rnd = random.Random(1093); bank = CloudBank(); n = N[case]; leaks = attempts = leftover = 0; denied_ok = 0
    owners = [("personal", f"u{i % 7}") for i in range(n)]
    secrets_ = {}
    t0 = time.perf_counter(); ids = []
    for i, ow in enumerate(owners):
        mode = i % 3                                              # 0: ttl expiry, 1: wiped after use, 2: closed by owner
        tid = bank.open_temp(ow[0], ow[1], ttl=TTL[case] if mode == 0 else None, uses=1 if mode == 1 else None)
        mem = Memory(bank=bank, kind="temp", tenant=tid, owner=ow, case=case)
        marker = f"SECRET-{case}-{i}".encode(); mem.store(0, marker); secrets_[tid] = (marker, mem, ow, mode)
        ids.append(tid)
    cycle_us = (time.perf_counter() - t0) * 1e6 / n
    for tid, (marker, mem, ow, mode) in secrets_.items():
        # cross-owner and guessed probes while the cloud is live
        for who in (("personal", "intruder"), ("buyer", ow[1]), None):
            attempts += 1
            try:
                if bank.load("temp", tid, 0, as_owner=who) == marker: leaks += 1
            except (CloudDenied, KeyError): denied_ok += 1
        attempts += 1
        try:
            if bank.load("temp", "temp-" + "0" * 16, 0, as_owner=ow): leaks += 1
        except (CloudDenied, KeyError): denied_ok += 1
        # raw ciphertext must not contain the plaintext
        attempts += 1
        raw = bank._stores["temp"].get(f"temp:{tid}", {}).get(0, b"")
        if marker in raw: leaks += 1
    # use / close / expire
    for tid, (marker, mem, ow, mode) in secrets_.items():
        if mode == 1: assert mem.load(0) == marker                # one use then wiped
        if mode == 2: bank.close_temp(tid)
    bank.tick(TTL[case] + 1)
    for tid, (marker, mem, ow, mode) in secrets_.items():
        leftover += bank.temp_leftovers(tid)
        attempts += 1
        try:
            if mem.load(0) == marker: leaks += 1                  # reuse after expiry / wipe
        except (CloudDenied, KeyError): denied_ok += 1
    # any stray internal state
    stray = len(bank._stores["temp"]) + sum(1 for k in bank._links if k[0] == "temp") + len(bank._temps)
    # tier / region rules still apply
    tier_denials = 0
    for tid_ in ("S10",):
        try: bank.open_temp("buyer", "x", tid=tid_, region="DE")
        except CloudDenied: tier_denials += 1
    try: bank.open_temp("third_party", "org", tid="S9", region="DE", line="Military")
    except CloudDenied: tier_denials += 1
    try: bank.open_temp("temp", "x")
    except CloudDenied: tier_denials += 1
    # speed: latency units per store+load, personal cloud fallback vs a whole temp cycle (open + store + load + wipe)
    trip = FALLBACK_LATENCY[case]
    personal_units = 2 * trip
    temp_units = OPEN_COST[case] + 2 * trip + WIPE_COST[case]
    pm = Memory(bank=CloudBank(), kind="personal", tenant="p", case=case); t1 = time.perf_counter()
    for i in range(n): pm.store(i, b"a" * 16); pm.lose_local(i); pm.load(i)
    personal_us = (time.perf_counter() - t1) * 1e6 / n
    out["cases"][case] = dict(temp_clouds=n, probes_and_reuse_attempts=attempts, leaks=leaks, correctly_refused=denied_ok, leftover_entries_after_expiry=leftover, stray_internal_state=stray,
                              tier_region_rules_still_deny=tier_denials, temps_opened=bank.temps_opened, temps_wiped=bank.temps_wiped,
                              latency_units_personal_store_load=personal_units, latency_units_temp_cycle=temp_units, temp_extra_units=round(temp_units - personal_units, 2),
                              measured_python_us_per_temp_cycle=round(cycle_us, 1), measured_python_us_per_personal_cycle=round(personal_us, 1))
json.dump(out, open("card5_temp_clouds_check.json", "w"), indent=1)
for c, r in out["cases"].items(): print(c, r)
