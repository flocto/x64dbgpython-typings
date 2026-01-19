"""x64dbg Pattern python script wrapper"""

from __future__ import annotations

from ._types import duint


def Find(data: bytes | bytearray | memoryview, datasize: duint, pattern: str) -> duint: ...

def FindMem(start: duint, size: duint, pattern: str) -> duint: ...

def Write(data: bytearray | memoryview, datasize: duint, pattern: str) -> None: ...

def WriteMem(start: duint, size: duint, pattern: str) -> None: ...

def SearchAndReplace(
    data: bytearray | memoryview,
    datasize: duint,
    searchpattern: str,
    replacepattern: str,
) -> bool: ...

def SearchAndReplaceMem(start: duint, size: duint, searchpattern: str, replacepattern: str) -> bool: ...
