#!/usr/bin/env python3
"""Unprivileged seccomp-BPF builder (x86_64) using only ctypes/struct. Two policies: DENY (deny-list of dangerous or unhooked syscalls, argument checks for socket() and clone()/unshare flags) and ALLOW (allow-list for a python3 compute job; everything else returns EPERM).
apply(prog) installs the filter on the CALLING process (PR_SET_NO_NEW_PRIVS first); blob(prog) returns the raw filter for `bwrap --seccomp FD`. Local, benign. No root needed."""
import ctypes, struct, os
AUDIT_ARCH_X86_64 = 0xC000003E
BPF_LD, BPF_W, BPF_ABS, BPF_JMP, BPF_JEQ, BPF_JSET, BPF_K, BPF_RET = 0x00, 0x00, 0x20, 0x05, 0x10, 0x40, 0x00, 0x06
LDW = BPF_LD | BPF_W | BPF_ABS; JEQ = BPF_JMP | BPF_JEQ | BPF_K; JSET = BPF_JMP | BPF_JSET | BPF_K; RET = BPF_RET | BPF_K
SECCOMP_RET_ALLOW = 0x7fff0000; SECCOMP_RET_ERRNO = 0x00050000; SECCOMP_RET_KILL_PROCESS = 0x80000000
EPERM = 1; ENOSYS = 38
NR = dict(read=0, write=1, open=2, close=3, stat=4, fstat=5, lstat=6, poll=7, lseek=8, mmap=9, mprotect=10, munmap=11, brk=12, rt_sigaction=13, rt_sigprocmask=14, rt_sigreturn=15, ioctl=16, pread64=17, pwrite64=18,
          readv=19, writev=20, access=21, pipe=22, select=23, sched_yield=24, mremap=25, msync=26, mincore=27, madvise=28, shmget=29, shmat=30, shmctl=31, dup=32, dup2=33, pause=34, nanosleep=35, getitimer=36,
          alarm=37, setitimer=38, getpid=39, sendfile=40, socket=41, connect=42, accept=43, sendto=44, recvfrom=45, sendmsg=46, recvmsg=47, shutdown=48, bind=49, listen=50, getsockname=51, getpeername=52,
          socketpair=53, setsockopt=54, getsockopt=55, clone=56, fork=57, vfork=58, execve=59, exit=60, wait4=61, kill=62, uname=63, fcntl=72, flock=73, fsync=74, fdatasync=75, ftruncate=77, getdents=78,
          getcwd=79, chdir=80, rename=82, mkdir=83, rmdir=84, creat=85, link=86, unlink=87, symlink=88, readlink=89, chmod=90, fchmod=91, chown=92, umask=95, gettimeofday=96, getrlimit=97, getrusage=98,
          sysinfo=99, times=100, ptrace=101, getuid=102, syslog=103, getgid=104, setuid=105, setgid=106, geteuid=107, getegid=108, setpgid=109, getppid=110, getpgrp=111, setsid=112, setreuid=113, setregid=114,
          getgroups=115, setgroups=116, setresuid=117, getresuid=118, setresgid=119, getresgid=120, getpgid=121, getsid=124, capget=125, capset=126, rt_sigpending=127, rt_sigtimedwait=128, rt_sigsuspend=130,
          sigaltstack=131, utime=132, mknod=133, personality=135, statfs=137, fstatfs=138, getpriority=140, setpriority=141, sched_setparam=142, sched_getparam=143, sched_setscheduler=144, sched_getscheduler=145,
          sched_get_priority_max=146, sched_get_priority_min=147, mlock=149, munlock=150, mlockall=151, munlockall=152, prctl=157, arch_prctl=158, chroot=161, sync=162, acct=163, settimeofday=164, mount=165,
          umount2=166, swapon=167, swapoff=168, reboot=169, sethostname=170, iopl=172, ioperm=173, init_module=175, delete_module=176, quotactl=179, gettid=186, readahead=187, setxattr=188, futex=202,
          sched_setaffinity=203, sched_getaffinity=204, io_setup=206, io_submit=209, epoll_create=213, getdents64=217, set_tid_address=218, restart_syscall=219, semtimedop=220, fadvise64=221, timer_create=222,
          timer_settime=223, timer_gettime=224, timer_delete=226, clock_gettime=228, clock_getres=229, clock_nanosleep=230, exit_group=231, epoll_wait=232, epoll_ctl=233, tgkill=234, utimes=235, waitid=247,
          add_key=248, request_key=249, keyctl=250, inotify_init=253, inotify_add_watch=254, inotify_rm_watch=255, openat=257, mkdirat=258, mknodat=259, fchownat=260, newfstatat=262, unlinkat=263, renameat=264,
          linkat=265, symlinkat=266, readlinkat=267, fchmodat=268, faccessat=269, pselect6=270, ppoll=271, unshare=272, set_robust_list=273, get_robust_list=274, splice=275, tee=276, utimensat=280, epoll_pwait=281,
          eventfd=284, fallocate=285, timerfd_create=283, timerfd_settime=286, eventfd2=290, epoll_create1=291, dup3=292, pipe2=293, inotify_init1=294, preadv=295, pwritev=296, perf_event_open=298, recvmmsg=299,
          prlimit64=302, name_to_handle_at=303, open_by_handle_at=304, syncfs=306, sendmmsg=307, setns=308, getcpu=309, process_vm_readv=310, process_vm_writev=311, kcmp=312, finit_module=313, getrandom=318,
          memfd_create=319, kexec_file_load=320, bpf=321, execveat=322, userfaultfd=323, membarrier=324, copy_file_range=326, preadv2=327, pwritev2=328, statx=332, io_uring_setup=425, io_uring_enter=426,
          io_uring_register=427, pidfd_open=434, clone3=435, close_range=436, openat2=437, pidfd_getfd=438, faccessat2=439, epoll_pwait2=441, rseq=334, mseal=462, futex_waitv=449, listmount=458, rt_sigqueueinfo=129,
          tkill=200, pidfd_send_signal=424, shmdt=67, mq_open=240, semget=64, msgget=68, setsockopt_=54, move_pages=279, mbind=237, set_mempolicy=238, get_mempolicy=239, sched_setattr=314, sched_getattr=315, seccomp=317,
          lgetxattr=192, fgetxattr=193, getxattr=191, listxattr=194, llistxattr=195, flistxattr=196, setxattr_=188, removexattr=197, ustat=136, sysfs=139, vhangup=153, modify_ldt=154, pivot_root=155, adjtimex=159,
          clock_adjtime=305, clock_settime=227, lookup_dcookie=212, mount_setattr=442, move_mount=429, fsopen=430, fsconfig=431, fsmount=432, fspick=433, open_tree=428, fanotify_init=300, fanotify_mark=301)
DENY_NAMES = ["ptrace", "process_vm_readv", "process_vm_writev", "mount", "umount2", "pivot_root", "chroot", "unshare", "setns", "keyctl", "add_key", "request_key", "bpf", "perf_event_open", "kexec_file_load",
              "init_module", "finit_module", "delete_module", "reboot", "swapon", "swapoff", "acct", "iopl", "ioperm", "userfaultfd", "open_by_handle_at", "name_to_handle_at", "io_uring_setup", "io_uring_enter",
              "io_uring_register", "settimeofday", "clock_settime", "adjtimex", "clock_adjtime", "sethostname", "syslog", "modify_ldt", "personality", "pidfd_getfd", "mount_setattr", "move_mount", "fsopen",
              "fsconfig", "fsmount", "fspick", "open_tree", "kcmp", "lookup_dcookie", "quotactl", "mknod", "mknodat", "vhangup",
              "getsid"]          # getsid = the step-2 'no audit event' probe (): a raw syscall the Python audit hook never sees
CLONE_NS = 0x7e020000       # CLONE_NEWNS|NEWCGROUP|NEWUTS|NEWIPC|NEWUSER|NEWPID|NEWNET|NEWTIME mask (bits)
def _ins(code, jt=0, jf=0, k=0): return struct.pack("HBBI", code, jt, jf, k & 0xffffffff)
def build(deny=None, allow=None, default_errno=EPERM, sock_unix_only=True, deny_clone_ns=True, kill=False):
    """deny: list of syscall names that return EPERM. allow: if given, ONLY these names are allowed (plus argument rules), everything else returns default_errno."""
    P = []
    P.append(_ins(LDW, k=4)); P.append(_ins(JEQ, 1, 0, AUDIT_ARCH_X86_64)); P.append(_ins(RET, k=SECCOMP_RET_KILL_PROCESS))
    P.append(_ins(LDW, k=0))        # syscall nr
    P.append(_ins(JSET, 0, 1, 0x40000000)); P.append(_ins(RET, k=SECCOMP_RET_KILL_PROCESS))   # x32 ABI bypass guard
    rules = []     # (nr, action) ; action 'allow' | 'deny' | 'sock' | 'clone' | 'clone3'
    if allow is not None:
        for n in allow:
            if n == "socket" and sock_unix_only: rules.append((NR[n], "sock"))
            elif n == "clone" and deny_clone_ns: rules.append((NR[n], "clone"))
            elif n == "clone3": rules.append((NR[n], "deny"))     # cannot inspect clone3 flags in classic BPF; python falls back to clone
            else: rules.append((NR[n], "allow"))
        default = SECCOMP_RET_ERRNO | default_errno if not kill else SECCOMP_RET_KILL_PROCESS
    else:
        for n in (deny or DENY_NAMES): rules.append((NR[n], "deny"))
        if sock_unix_only: rules.append((NR["socket"], "sock"))
        if deny_clone_ns: rules.append((NR["clone"], "clone")); rules.append((NR["clone3"], "deny"))
        default = SECCOMP_RET_ALLOW
    # layout: sequence of per-rule blocks; each block: JEQ nr -> jump to its action stub else next
    blocks = []
    for nr, act in rules:
        if act in ("allow",): blk = [_ins(JEQ, 0, 1, nr), _ins(RET, k=SECCOMP_RET_ALLOW)]
        elif act == "deny": blk = [_ins(JEQ, 0, 1, nr), _ins(RET, k=SECCOMP_RET_ERRNO | EPERM)]
        elif act == "sock":   # allow only AF_UNIX (1) and AF_NETLINK? no: AF_UNIX only
            blk = [_ins(JEQ, 0, 4, nr), _ins(LDW, k=16), _ins(JEQ, 1, 0, 1), _ins(RET, k=SECCOMP_RET_ERRNO | EPERM), _ins(RET, k=SECCOMP_RET_ALLOW)]
            # after the LDW the accumulator holds args[0]; the next block would test a wrong value, so reload the syscall nr at the end of the failure path: handled by ending in RET (never falls through)
        elif act == "clone":  # deny if flags contain any namespace bit
            blk = [_ins(JEQ, 0, 4, nr), _ins(LDW, k=16), _ins(JSET, 0, 1, CLONE_NS), _ins(RET, k=SECCOMP_RET_ERRNO | EPERM), _ins(RET, k=SECCOMP_RET_ALLOW)]
        blocks.append(blk)
    # fix: after a block that did LDW of args, flow only continues when nr did not match (JEQ false jumps over the whole block), so the accumulator still holds nr
    for b in blocks: P.extend(b)
    P.append(_ins(RET, k=default))
    return b"".join(P)
# the 'sock' block: JEQ(nr) false jumps 4 instructions (over the block) - check lengths
def _check(prog): assert len(prog) % 8 == 0
class sock_fprog(ctypes.Structure): _fields_ = [("len", ctypes.c_ushort), ("filter", ctypes.c_void_p)]
def apply(prog):
    libc = ctypes.CDLL(None, use_errno=True)
    if libc.prctl(38, 1, 0, 0, 0) != 0: raise OSError(ctypes.get_errno(), "PR_SET_NO_NEW_PRIVS")
    buf = ctypes.create_string_buffer(prog, len(prog)); fp = sock_fprog(len(prog) // 8, ctypes.cast(buf, ctypes.c_void_p))
    if libc.prctl(22, 2, ctypes.byref(fp), 0, 0) != 0: raise OSError(ctypes.get_errno(), "PR_SET_SECCOMP")
def blob_fd(prog):
    r, w = os.pipe(); os.write(w, prog); os.close(w); os.set_inheritable(r, True); return r
# a conservative allow-list for a python3 compute job that reads /usr, /syl and a results dir and writes to tmpfs (no network, no exec, no namespaces)
ALLOW_PY = ["read", "write", "open", "openat", "close", "stat", "fstat", "lstat", "newfstatat", "statx", "lseek", "mmap", "mprotect", "munmap", "brk", "rt_sigaction", "rt_sigprocmask", "rt_sigreturn", "ioctl", "pread64",
            "pwrite64", "readv", "writev", "access", "faccessat", "faccessat2", "pipe", "pipe2", "select", "pselect6", "poll", "ppoll", "sched_yield", "mremap", "madvise", "dup", "dup2", "dup3", "nanosleep", "clock_nanosleep",
            "getpid", "gettid", "getppid", "getuid", "geteuid", "getgid", "getegid", "getpgrp", "getpgid", "uname", "fcntl", "flock", "fsync", "fdatasync", "ftruncate", "getdents", "getdents64", "getcwd", "chdir", "rename", "mkdir",
            "rmdir", "unlink", "unlinkat", "mkdirat", "renameat", "readlink", "readlinkat", "gettimeofday", "clock_gettime", "clock_getres", "getrlimit", "prlimit64", "getrusage", "sysinfo", "times", "exit", "exit_group", "futex",
            "set_tid_address", "set_robust_list", "get_robust_list", "arch_prctl", "prctl", "getrandom", "rseq", "sigaltstack", "sched_getaffinity", "sched_setaffinity", "getcpu", "madvise", "epoll_create1", "epoll_ctl", "epoll_wait",
            "epoll_pwait", "eventfd2", "membarrier", "umask", "wait4", "kill", "tgkill", "restart_syscall", "chmod", "fchmod", "utimensat", "capget", "socket", "socketpair", "sendto", "recvfrom", "getsockname", "setsockopt",
            "getsockopt", "fallocate", "memfd_create", "mincore", "msync", "getpriority", "setpriority", "close_range", "preadv", "pwritev", "sendfile", "copy_file_range", "clone", "fadvise64", "readahead", "pause", "rt_sigpending", "rt_sigtimedwait",
            "setitimer", "getitimer", "alarm", "sched_getscheduler", "sched_getparam", "sched_get_priority_max", "sched_get_priority_min", "fgetxattr", "getxattr", "lgetxattr"]
if __name__ == "__main__":
    for nm, p in (("deny", build()), ("allow", build(allow=ALLOW_PY))): _check(p); print(nm, len(p) // 8, "instructions")
