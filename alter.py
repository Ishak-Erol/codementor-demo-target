"""Alterseingaben aus Formularfeldern verarbeiten."""

from __future__ import annotations


def parse_age(raw: str) -> int | None:
    """Gibt das Alter zurueck, oder None bei ungueltiger Eingabe."""
    if raw.strip().isdigit():
        return int(raw.strip())
    return None


def double_age(raw: str) -> int:
    """Verdoppelt das eingegebene Alter (z.B. fuer eine Hochrechnung)."""
    return parse_age(raw) * 2
