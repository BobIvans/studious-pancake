"""Small, safe compatibility layer for the former orjson call sites.

Uses only Python's standard-library JSON implementation. The API intentionally
matches the subset used in this repository: loads(), dumps(), JSONDecodeError,
and OPT_INDENT_2. dumps() returns UTF-8 bytes like orjson.dumps().
"""
from __future__ import annotations

import json
from typing import Any

JSONDecodeError = json.JSONDecodeError
OPT_INDENT_2 = 1


def loads(value: str | bytes | bytearray | memoryview) -> Any:
    """Deserialize JSON text or UTF-8 bytes, including memoryview inputs."""
    if isinstance(value, memoryview):
        value = value.tobytes()
    return json.loads(value)


def dumps(
    value: Any,
    *,
    default: Any = None,
    option: int | None = None,
) -> bytes:
    """Serialize compact UTF-8 JSON bytes using the supported option subset."""
    kwargs: dict[str, Any] = {"ensure_ascii": False, "allow_nan": False}
    if default is not None:
        kwargs["default"] = default

    if option is None:
        kwargs["separators"] = (",", ":")
    elif option == OPT_INDENT_2:
        kwargs["indent"] = 2
    else:
        raise ValueError(f"unsupported JSON serialization option: {option}")

    return json.dumps(value, **kwargs).encode("utf-8")
