"""x64dbg Symbol python script wrapper"""

from __future__ import annotations

from enum import IntEnum

from ._types import duint


class SymbolType(IntEnum):
    Function = ...
    Import = ...
    Export = ...


class SymbolInfo:
    mod: str
    rva: duint
    name: str
    manual: bool
    type: SymbolType

    def __init__(self) -> None: ...


def GetList() -> list[SymbolInfo] | None: ...
