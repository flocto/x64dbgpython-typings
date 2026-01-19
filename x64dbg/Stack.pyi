"""x64dbg Stack python script wrapper"""

from __future__ import annotations

from ._types import duint


def Pop() -> duint: ...

def Push(value: duint) -> duint: ...

def Peek(offset: int = 0) -> duint: ...
