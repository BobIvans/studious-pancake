from __future__ import annotations

import json

import pytest

from src import json_compat


def test_dumps_returns_compact_utf8_bytes() -> None:
    encoded = json_compat.dumps({"ключ": "значение", "count": 2})
    assert isinstance(encoded, bytes)
    assert encoded == '{"ключ":"значение","count":2}'.encode("utf-8")


@pytest.mark.parametrize(
    "value",
    [
        '{"value": 7}',
        b'{"value": 7}',
        bytearray(b'{"value": 7}'),
        memoryview(b'{"value": 7}'),
    ],
)
def test_loads_accepts_supported_input_types(value: object) -> None:
    assert json_compat.loads(value) == {"value": 7}  # type: ignore[arg-type]


def test_dumps_supports_default_string_conversion() -> None:
    from decimal import Decimal

    assert json_compat.loads(
        json_compat.dumps({"amount": Decimal("1.25")}, default=str)
    ) == {"amount": "1.25"}


def test_dumps_supports_two_space_indentation() -> None:
    encoded = json_compat.dumps(
        {"value": 1}, option=json_compat.OPT_INDENT_2
    )
    assert encoded == b'{\n  "value": 1\n}'


def test_json_decode_error_alias_matches_standard_library() -> None:
    with pytest.raises(json_compat.JSONDecodeError):
        json_compat.loads(b"{invalid}")


def test_dumps_rejects_non_finite_numbers() -> None:
    with pytest.raises(ValueError):
        json_compat.dumps({"value": float("nan")})
