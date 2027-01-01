"""The command list and what each listed item becomes (OS-A part 1), from the words only. Original code, stdlib only.

The words (verbatim):
   (2:41 PM 18 Nov 2026): ""
   (3:19 PM): ""
   (4:05 PM): "";  (4:06 PM): ""
   (4:33 PM): ""
   (12:48 PM): "?"
Reading (flagged; the words, nothing added): the chip's list is the classes named (load, store, add, subtract, multiply, divide, convert, compare, jump, wait); IDs follow the order of use, most used
first (the TwinPath rule: the most used get the shortest path); a vendor instruction becomes the answer by its class; an instruction that fits no named class is 'passed on as apps' ().
Only the rule 'most used first' is the; the default use order below is a modeled stand-in (A).
"""
from __future__ import annotations
from dataclasses import dataclass
import re

COMMAND_CLASSES = ("load", "store", "add", "subtract", "multiply", "divide", "convert", "compare", "jump", "wait")     # every class named
DEFAULT_USE_ORDER = ("load", "store", "add", "multiply", "subtract", "compare", "jump", "convert", "divide", "wait")    # (A) modeled use order; design rule is 'most used first'

# vendor spellings -> the class (public mnemonic styles: PTX-like and plain English). A name that matches nothing is passed on as apps.
_PATTERNS = (
    ("load", r"^(ld|ldg|lds|ldu|load)(\b|[._])"), ("store", r"^(st|stg|sts|store)(\b|[._])"),
    ("add", r"^(f?add|iadd|fma|mad|add)(\b|[._])"), ("subtract", r"^(f?sub|isub|sub|subtract)(\b|[._])"),
    ("multiply", r"^(f?mul|imul|mul|multiply)(\b|[._])"), ("divide", r"^(f?div|idiv|rcp|div|divide)(\b|[._])"),
    ("convert", r"^(cvt|cvta|convert|cast)(\b|[._])"), ("compare", r"^(setp|set|cmp|fcmp|icmp|slct|compare|min|max)(\b|[._])"),
    ("jump", r"^(bra|brx|jmp|jump|call|ret|branch)(\b|[._])"), ("wait", r"^(bar|barrier|membar|fence|sync|wait|nanosleep)(\b|[._])"),
)
_COMPILED = tuple((c, re.compile(p, re.I)) for c, p in _PATTERNS)

def classify(vendor_name: str) -> str | None:
    """The class for a vendor instruction name (case-insensitive; a vendor prefix such as 'fixture.' or 'cuda.' is ignored), or None."""
    base = str(vendor_name).rsplit(".", 1)[-1] if str(vendor_name).split(".")[0].isalpha and "." in str(vendor_name) and str(vendor_name).split(".")[0].lower in ("fixture", "far", "cuda", "vendor", "nv", "app") else str(vendor_name)
    for cls, rx in _COMPILED:
        if rx.match(base):
            return cls
    return None

def instruction_list(usage: dict | None = None) -> tuple:
    """The command list in ID order, most used first. usage: optional {class: count}; missing classes count 0; ties keep the default use order."""
    if usage is None:
        return DEFAULT_USE_ORDER
    bad = set(usage) - set(COMMAND_CLASSES)
    if bad:
        raise ValueError(f"not a class named: {sorted(bad)}")
    pos = {c: i for i, c in enumerate(DEFAULT_USE_ORDER)}
    return tuple(sorted(COMMAND_CLASSES, key=lambda c: (-usage.get(c, 0), pos[c])))

@dataclass(frozen=True)
class PassedOn:
    """An instruction no named class covers: passed on as apps (), unchanged and unshielded by this layer. Nothing is guessed."""
    name: str
    args: tuple

class PassOnToApps:
    def __init__(self, name):
        self.name = name
    def __call__(self, args):
        return PassedOn(self.name, tuple(sorted((k, repr(v)) for k, v in (args or {}).items)))

def class_handler(cls: str):
    """Handler for a named class: runs the memory-layer class (exact totaled arithmetic, three-way compare, and so on). args: a/b or operands=[...]; extras mem, code, spots, brains."""
    if cls not in COMMAND_CLASSES:
        raise ValueError(f"not a class named: {cls!r}")
    def h(args):
        from .memory import run_class
        ops = tuple(args["operands"]) if "operands" in args else tuple(args[k] for k in ("a", "b") if k in args)
        extra = {k: args[k] for k in ("mem", "code", "spots", "brains") if k in args}
        return run_class(cls, *ops, **extra)
    h.command_class = cls
    return h
