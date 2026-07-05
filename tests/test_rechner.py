from __future__ import annotations

from rechner import add, scale_percent, subtract


def test_add() -> None:
    assert add(2, 3) == 5


def test_subtract() -> None:
    assert subtract(5, 3) == 2


def test_scale_percent_begrenzt_auf_100() -> None:
    assert scale_percent(150.0) == 100.0
