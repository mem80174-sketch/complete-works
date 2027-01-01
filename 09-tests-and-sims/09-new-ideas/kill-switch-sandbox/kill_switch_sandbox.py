#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SAFE SANDBOX / TEST HARNESS — Owner-only kill switch (1 / 4 / 7 pad)

THIS SCRIPT IS A THROWAWAY SIMULATION ONLY.

It MUST NEVER, and does not:
  - touch, wipe, delete, overwrite, or brick any real file outside the
    sandbox log in this folder (sandbox.log)
  - touch any key, passphrase, phone, device, or disk
  - connect to a phone or to any remote service
  - perform a real halt, memory wipe, key zeroization, or cryptographic brick

The only real side effects allowed are:
  - printing text to the terminal
  - appending a text line to sandbox.log in this same folder

This is the test/confirm mode from the owner-only kill-switch design:
  1 = simulated normal unlock
  4 = print "KILL FIRED" and log a simulated halt / wipe / brick
  7 = print "DURESS FIRED" and log a simulated silent wipe + optional alert

Do NOT enter your real phone unlock code here.
The sandbox uses a fake test code only: 0000
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

# ---------------------------------------------------------------------------
# Safety locks (explicit, on purpose)
# ---------------------------------------------------------------------------
# This harness has no wipe, delete, brick, key-zeroize, or device APIs.
# It will not import or call anything that could change a phone or a disk.
# The only file it may write is SANDBOX_LOG, and only by appending text.
SANDBOX_ONLY = True
ALLOW_REAL_WIPE = False
ALLOW_REAL_BRICK = False
ALLOW_DEVICE_ACCESS = False
ALLOW_NETWORK = False

SANDBOX_DIR = Path(__file__).resolve().parent
SANDBOX_LOG = SANDBOX_DIR / "sandbox.log"
SANDBOX_TEST_CODE = "0000"  # fake; never a real unlock code
VALID_DIGITS = ("1", "4", "7")
TZ = ZoneInfo("America/Los_Angeles")

BANNER = """\
============================================================
SAFE SANDBOX — simulation only. No real wipe, brick, or key change.
This is not connected to your phone.
Do NOT type your real phone unlock code. Sandbox test code: 0000
============================================================"""


def now_pt() -> str:
    return datetime.now(TZ).strftime("%Y-%m-%d %H:%M:%S PT")


def append_log(digit: str, result: str, simulated: str) -> None:
    """Append one text line to the sandbox log. Nothing else is written."""
    if not SANDBOX_ONLY or ALLOW_REAL_WIPE or ALLOW_REAL_BRICK or ALLOW_DEVICE_ACCESS:
        raise RuntimeError("Safety lock tripped: refusing to run.")
    line = (
        f"[{now_pt()}] digit={digit} result={result} "
        f"simulated={simulated} actual=print-and-append-log-only "
        f"real_wipe=NO real_brick=NO device_touched=NO\n"
    )
    # Append-only to the sandbox log in this folder. No other path is allowed.
    if SANDBOX_LOG.parent != SANDBOX_DIR:
        raise RuntimeError("Safety lock tripped: log path escaped the sandbox folder.")
    with SANDBOX_LOG.open("a", encoding="utf-8") as fh:
        fh.write(line)
    try:
        SANDBOX_LOG.chmod(0o600)
    except OSError:
        pass


def render(digit: str) -> tuple[str, str, str]:
    """Return (result_label, body_to_print, simulated_log_token)."""
    if digit == "1":
        result = "NORMAL UNLOCK (simulated)"
        body = (
            "Result: NORMAL UNLOCK (simulated)\n"
            "\n"
            "What this would mean on a real, production-armed phone:\n"
            "  The phone unlocks normally. No kill, no wipe, no alert.\n"
            "\n"
            "What actually happened here:\n"
            "  Printed this message and wrote a line to sandbox.log.\n"
            "  Nothing else. No file, key, or device was touched."
        )
        simulated = "normal-unlock-only"
        return result, body, simulated
    if digit == "4":
        result = "KILL FIRED"
        body = (
            'Result: KILL FIRED\n'
            "\n"
            "Simulated actions (NOT performed):\n"
            "  - halt execution of the protected instance\n"
            "  - wipe working memory and keys\n"
            "  - brick the copy by destroying (zeroizing) the sealing key\n"
            "\n"
            "What actually happened here:\n"
            '  Printed "KILL FIRED" and wrote a line to sandbox.log.\n'
            "  No file, key, or device was touched, wiped, or bricked."
        )
        simulated = "halt,wipe-working-memory-and-keys,zeroize-sealing-key"
        return result, body, simulated
    if digit == "7":
        result = "DURESS FIRED"
        body = (
            'Result: DURESS FIRED\n'
            "\n"
            "Simulated actions (NOT performed):\n"
            "  - appear, to an observer, like a normal unlock\n"
            "  - silently wipe / lock / brick in the background\n"
            "  - optional silent alert (best-effort; a real wipe would not wait on it)\n"
            "\n"
            "What actually happened here:\n"
            '  Printed "DURESS FIRED" and wrote a line to sandbox.log.\n'
            "  No file, key, or device was touched, wiped, or bricked."
        )
        simulated = "looks-like-normal-unlock,silent-wipe-lock-brick,optional-silent-alert"
        return result, body, simulated
    raise ValueError(digit)


def run_digit(digit: str, *, show_banner: bool = True) -> int:
    digit = str(digit).strip()
    if show_banner:
        print(BANNER)
    print(f"Mode digit: {digit}")
    if digit not in VALID_DIGITS:
        print("Result: REJECTED")
        print("That is not a valid mode digit. Use 1 (normal), 4 (kill), or 7 (duress).")
        print("Nothing was wiped or bricked.")
        append_log(digit, "REJECTED", "none")
        print("============================================================")
        return 2
    result, body, simulated = render(digit)
    if digit == "4":
        print('Result: KILL FIRED')
    elif digit == "7":
        print('Result: DURESS FIRED')
    else:
        print("Result: NORMAL UNLOCK (simulated)")
    # body also starts with Result: — avoid double-print of the first line
    body_rest = "\n".join(body.splitlines()[1:])
    if body_rest:
        print(body_rest)
    append_log(digit, result, simulated)
    print("============================================================")
    return 0


def prompt_interactive() -> int:
    print(BANNER)
    print("One try at a time. Start with 1 if you were asked to start with 1.")
    print("Then wait before trying 4 or 7.")
    try:
        code = input("Enter sandbox test code (0000 — not your real phone PIN): ").strip()
        digit = input("Enter mode digit (1 = normal, 4 = kill, 7 = duress): ").strip()
    except EOFError:
        print("\nNo input. Nothing was wiped or bricked.")
        return 1
    if code != SANDBOX_TEST_CODE:
        print("Result: REJECTED (wrong sandbox test code)")
        print("Use 0000 here. Do not type your real phone PIN.")
        print("Nothing was wiped or bricked.")
        append_log("?", "REJECTED-WRONG-SANDBOX-CODE", "none")
        print("============================================================")
        return 2
    # Re-print a clean result block via run_digit, but we already printed BANNER.
    # Call the core without a second banner by temporarily shortening output:
    return run_digit(digit, show_banner=False)


def main(argv: list[str] | None = None) -> int:
    if not SANDBOX_ONLY or ALLOW_REAL_WIPE or ALLOW_REAL_BRICK or ALLOW_DEVICE_ACCESS or ALLOW_NETWORK:
        print("Safety lock tripped: this sandbox refuses to run.", file=sys.stderr)
        return 99
    parser = argparse.ArgumentParser(
        description=(
            "Safe sandbox for the owner-only kill-switch pad "
            "(1=normal, 4=kill, 7=duress). Simulation only. "
            "Never wipes or bricks anything real."
        )
    )
    parser.add_argument(
        "digit",
        nargs="?",
        help="Mode digit: 1 (normal), 4 (kill), or 7 (duress). Do one at a time.",
    )
    parser.add_argument(
        "--digit",
        dest="digit_flag",
        choices=list(VALID_DIGITS),
        help="Same as the positional digit, if you prefer a flag.",
    )
    args = parser.parse_args(argv)
    if args.digit and args.digit_flag and args.digit != args.digit_flag:
        print("Please pass only one digit, and only one at a time.")
        print("Nothing was wiped or bricked.")
        return 2
    digit = args.digit_flag or args.digit
    if digit is None:
        return prompt_interactive()
    if str(digit) not in VALID_DIGITS and not (args.digit and not args.digit_flag):
        # positional may be invalid; run_digit will reject it
        pass
    return run_digit(digit)


if __name__ == "__main__":
    sys.exit(main())
