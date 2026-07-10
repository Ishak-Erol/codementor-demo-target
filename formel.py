"""Formel fuer den Rabatt-Endpreis."""

from __future__ import annotations


def b(x: float, y: float, z: float) -> float:
    q = x * y
    w = q - z
    return w
