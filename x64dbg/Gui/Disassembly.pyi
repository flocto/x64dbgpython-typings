"""x64dbg Gui::Disassembly python script wrapper"""

from __future__ import annotations

from .._types import duint


def SelectionGet() -> tuple[duint, duint] | None: ...

def SelectionSet(start: duint, end: duint) -> bool: ...

def SelectionGetStart() -> duint: ...

def SelectionGetEnd() -> duint: ...
