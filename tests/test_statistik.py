from __future__ import annotations

from statistik import mittelwert


def test_mittelwert() -> None:
    assert mittelwert([2.0, 4.0]) == 3.0
