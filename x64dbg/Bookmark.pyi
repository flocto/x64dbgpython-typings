"""x64dbg Bookmark python script wrapper"""

from __future__ import annotations

from ._types import duint


# NOTE: This is named "ArgumentInfo" in the actual bindings (see scriptapi.cpp).
class ArgumentInfo:
    mod: str
    rva: duint
    manual: bool

    def __init__(self) -> None: ...


def Set(addr: duint, manual: bool = False) -> bool: ...

def Get(addr: duint) -> bool: ...

def GetInfo(addr: duint) -> ArgumentInfo | None: ...

def Delete(addr: duint) -> bool: ...

def DeleteRange(start: duint, end: duint) -> None: ...

def Clear() -> None: ...

def GetList() -> list[ArgumentInfo] | None: ...
