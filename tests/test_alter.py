from __future__ import annotations

from alter import double_age


def test_double_age() -> None:
    assert double_age("21") == 42
