"""Instruction registry: the server-held list of the vendors' things, in the FIXED ORDER (position = ID; most used first).

CLOSED (, from the words; see commands.py): the command list is the classes named; an entry without its own handler gets the handler of its class, or is
passed on as apps () when no class fits. The list is updated when a vendor changes theirs by `update_vendor_list`: IDs never move, so answers stay number for number
the same (the 12:16 PM "";
 "";  "").
"""
from __future__ import annotations
from . import commands as _cmd

class InstructionRegistry:
    def __init__(self):
        self._names: list[str] = []
        self._ids: dict[str, int] = {}
        self._handlers: dict[int, object] = {}
        self._retired: set = set

    def add(self, vendor_name: str, handler=None) -> int:
        if vendor_name in self._ids:
            raise ValueError(f"{vendor_name!r} already listed")
        self._names.append(vendor_name)
        k = len(self._names)
        self._ids[vendor_name] = k
        if handler is not None:
            self._handlers[k] = handler
        return k

    def __len__(self):
        return len(self._names)
    def id_of(self, name: str) -> int:
        try:
            return self._ids[name]
        except KeyError:
            raise KeyError(f"{name!r} is not on the vendor list held by the registry")
    def name_of(self, k: int) -> str:
        return self._names[k - 1]
    def handler_for(self, k: int):
        """The entry's own handler, else the handler of the class for its name, else 'passed on as apps' (). Never a stub."""
        h = self._handlers.get(k)
        if h is not None:
            return h
        name = self.name_of(k)
        cls = _cmd.classify(name)
        return _cmd.class_handler(cls) if cls else _cmd.PassOnToApps(name)

    @classmethod
    def from_vendor_list(cls, names, usage: dict | None = None) -> "InstructionRegistry":
        """Build a registry from a vendor's instruction names, in the order given (the vendor list is held in the fixed order; use `ordered_by_use` to re-sort before the first build)."""
        r = cls
        for n in names:
            r.add(n)
        return r

    def update_vendor_list(self, new_names, renames: dict | None = None) -> dict:
        """A vendor changed its list. design rule (answers number for number the same): existing IDs NEVER move or change meaning; a new name takes the next ID; a name the vendor
        dropped stays on the list (marked retired, still resolvable, so old programs give the same answers); a renamed one (renames: old -> new) keeps its ID under both names.
        Returns what changed. Use `identical_answers` to prove it on probes."""
        renames = dict(renames or {})
        for old, new in renames.items:
            if old not in self._ids:
                raise KeyError(f"{old!r} is not on the list")
            if new in self._ids and self._ids[new] != self._ids[old]:
                raise ValueError(f"{new!r} already names a different entry")
        added, aliased = [], []
        for old, new in renames.items:
            self._ids[new] = self._ids[old]; aliased.append(new)
        have = set(self._ids)
        for n in new_names:
            if n not in have:
                self.add(n); added.append(n); have.add(n)
        listed = set(new_names) | set(renames.values) | set(renames)
        retired = [n for n in self._names if n not in listed and n not in self._retired]
        self._retired.update(retired)
        return dict(added=added, aliased=aliased, retired=retired, size=len(self), ids_moved=0)

    def is_retired(self, name: str) -> bool:
        return name in self._retired

    def snapshot(self) -> dict:
        return dict(self._ids)

def identical_answers(old: "InstructionRegistry", new: "InstructionRegistry", probes) -> bool:
    """probes: list of (name, args). True when every probe gives the same ID and the same answer on both registries (answers compared exactly)."""
    for name, args in probes:
        if old.id_of(name) != new.id_of(name):
            return False
        a = old.handler_for(old.id_of(name))(args); b = new.handler_for(new.id_of(name))(args)
        if repr(a) != repr(b):
            return False
    return True
