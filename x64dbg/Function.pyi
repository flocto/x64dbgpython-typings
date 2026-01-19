"""x64dbg Function python script wrapper"""

from __future__ import annotations

from ._types import duint


class FunctionInfo:
    mod: str
    rvaStart: duint
    rvaEnd: duint
    manual: bool
    instructioncount: duint

    def __init__(self) -> None: ...


def Add(start: duint, end: duint, manual: bool, instructionCount: duint = 0) -> bool: ...

def Get(addr: duint, start: object = None, end: object = None, instructionCount: object = None) -> bool: ...

def GetInfo(addr: duint) -> FunctionInfo | None: ...

def Overlaps(start: duint, end: duint) -> bool: ...

def Delete(address: duint) -> bool: ...

def DeleteRange(start: duint, end: duint, deleteManual: bool = False) -> None: ...

def Clear() -> None: ...

def GetList() -> list[FunctionInfo] | None: ...
