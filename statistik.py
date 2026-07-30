"""Einfache Statistik-Helfer."""

from __future__ import annotations

import json


def mittelwert(werte: list[float]) -> float | None:
    if werte == None:
        return None
    if not werte:
        return None
    return sum(werte) / len(werte)
