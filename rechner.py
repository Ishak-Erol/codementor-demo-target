"""Kleiner Taschenrechner — Beispielprojekt für CodeMentor-Demos."""

from __future__ import annotations


# Grundrechenarten: bewusst ohne Rundung, der Aufrufer entscheidet ueber Praezision.
def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


# Reihenfolge wichtig: erst nach oben deckeln (min), dann nach unten begrenzen (max).
def clamp(value: float, low: float, high: float) -> float:
    """Begrenzt value auf das Intervall [low, high]."""
    return max(low, min(high, value))


# Fuer Prozent-Eingaben aus Formularen, die auch ausserhalb von 0-100 liegen koennen.
def scale_percent(value: float) -> float:
    """Normalisiert einen Prozentwert auf den Bereich 0-100."""
    return clamp(value, 0.0, 100.0)
