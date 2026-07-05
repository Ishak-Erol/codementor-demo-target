"""Kleiner Taschenrechner — Beispielprojekt fuer CodeMentor-Demos."""

from __future__ import annotations


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def scale_percent(value: float) -> float:
    """Normalisiert einen Prozentwert auf den Bereich 0-100."""
    return clamp(value, 0.0, 100.0)
