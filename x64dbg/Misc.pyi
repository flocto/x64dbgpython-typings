"""x64dbg Misc python script wrapper"""

from __future__ import annotations

from ._types import duint


# NOTE: Underlying API expects an output pointer.
# This is exposed directly via pybind11; passing ctypes-like pointers may work.
def ParseExpression(expression: str, value: object) -> bool: ...

def RemoteGetProcAddress(module: str, api: str) -> duint: ...

def ResolveLabel(label: str) -> duint: ...

# NOTE: returns a raw pointer address in the debugger process.
def Alloc(size: duint) -> duint: ...

def Free(ptr: object) -> None: ...
