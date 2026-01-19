"""x64dbg Comment python script wrapper"""

from __future__ import annotations

from ._types import duint


class CommentInfo:
    mod: str
    rva: duint
    text: str
    manual: bool

    def __init__(self) -> None: ...


def Set(addr: duint, text: str, manual: bool = False) -> bool: ...

def Get(addr: duint) -> str: ...

def GetInfo(addr: duint) -> CommentInfo | None: ...

def Delete(addr: duint) -> bool: ...

def DeleteRange(start: duint, end: duint) -> None: ...

def Clear() -> None: ...

def GetList() -> list[CommentInfo] | None: ...
