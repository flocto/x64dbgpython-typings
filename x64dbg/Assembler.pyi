"""x64dbg Assembler python script wrapper"""

from __future__ import annotations

from ._types import duint


def Assemble(addr: duint, instruction: str) -> bytes | None: ...

def AssembleEx(addr: duint, instruction: str) -> bytes | None: ...

def AssembleMem(addr: duint, instruction: str) -> bool: ...

def AssembleMemEx(addr: duint, instruction: str, fillnop: bool) -> bool: ...
