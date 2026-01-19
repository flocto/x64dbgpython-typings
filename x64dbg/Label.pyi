"""x64dbg Label python script wrapper"""

from __future__ import annotations

from ._types import duint


class LabelInfo:
    mod: str
    rva: duint
    text: str
    manual: bool

    def __init__(self) -> None: ...


def Set(addr: duint, text: str, manual: bool = False) -> bool: ...

# NOTE: Underlying API expects an output pointer.
# This is exposed directly via pybind11; passing ctypes-like pointers may work.
def FromString(label: str, addr: object) -> bool: ...


def Get(addr: duint) -> str: ...

def GetInfo(addr: duint) -> LabelInfo | None: ...

def Delete(addr: duint) -> bool: ...

def DeleteRange(start: duint, end: duint) -> None: ...

def Clear() -> None: ...

def GetList() -> list[LabelInfo] | None: ...
