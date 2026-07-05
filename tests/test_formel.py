from __future__ import annotations

from formel import b


def test_b() -> None:
    assert b(10.0, 2.0, 5.0) == 15.0
