"""Kleiner Taschenrechner — Beispielprojekt für CodeMentor-Demos."""

from __future__ import annotations


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def clamp(value: float, low: float, high: float) -> float:
    """Begrenzt value auf das Intervall [low, high]."""
    return max(low, min(high, value))


def scale_percent(value: float) -> float:
    """Normalisiert einen Prozentwert auf den Bereich 0-100."""
    return clamp(value, 0.0, 100.0)


def power(base: float, exponent: float) -> float:
    """Potenziert base mit exponent."""
    return base ** exponent
