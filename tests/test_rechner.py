from __future__ import annotations

from rechner import add, clamp, scale_percent, subtract


def test_add() -> None:
    assert add(2, 3) == 5


def test_subtract() -> None:
    assert subtract(5, 3) == 2


def test_clamp_haelt_wert_im_intervall() -> None:
    assert clamp(150.0, 0.0, 100.0) == 100.0


def test_scale_percent_begrenzt_auf_100() -> None:
    assert scale_percent(150.0) == 100.0


def test_power() -> None:
    from rechner import power

    assert power(2.0, 3.0) == 8.0


def test_power_mit_null_exponent() -> None:
    from rechner import power

    assert power(5.0, 0.0) == 1.0
