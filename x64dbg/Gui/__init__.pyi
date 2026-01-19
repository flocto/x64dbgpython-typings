"""x64dbg Gui python script wrapper"""

from __future__ import annotations

from enum import IntEnum

from .._types import duint

from . import (
    Disassembly as Disassembly,
    Dump as Dump,
    Graph as Graph,
    MemMap as MemMap,
    Stack as Stack,
    SymMod as SymMod,
)


class Window(IntEnum):
    DisassemblyWindow = ...
    DumpWindow = ...
    StackWindow = ...
    GraphWindow = ...
    MemMapWindow = ...
    SymModWindow = ...


def SelectionGet(window: Window) -> tuple[duint, duint] | None: ...

def SelectionSet(window: Window, start: duint, end: duint) -> bool: ...

def SelectionGetStart(window: Window) -> duint: ...

def SelectionGetEnd(window: Window) -> duint: ...

def Message(message: str) -> None: ...

def MessageYesNo(message: str) -> bool: ...

def InputLine(title: str) -> str: ...

def InputValue(title: str) -> duint: ...

def Refresh() -> None: ...

__all__ = [
    "Disassembly",
    "Dump",
    "Graph",
    "MemMap",
    "Stack",
    "SymMod",
    "Window",
    "SelectionGet",
    "SelectionSet",
    "SelectionGetStart",
    "SelectionGetEnd",
    "Message",
    "MessageYesNo",
    "InputLine",
    "InputValue",
    "Refresh",
]
