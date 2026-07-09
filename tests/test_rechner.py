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


def test_divide() -> None:
    from rechner import divide

    assert divide(6, 3) == 2


def test_divide_durch_null_gibt_none() -> None:
    from rechner import divide

    assert divide(5, 0) is None
