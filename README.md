# CodeMentor Demo-Repo

Beispielprojekt für [Team CodeMentor](https://github.com/Ishak-Erol) — ein kleiner
Taschenrechner, dessen Pull Requests absichtlich typische Anfänger-Probleme enthalten.
Jeder PR ist ein Demo-Szenario für den `--mode github`-Pfad von CodeMentor.

## Szenario-PRs

| PR | Branch | Szenario | Erwartetes CI-Signal |
| --- | --- | --- | --- |
| #1 | `feature/divide` | Fehlender Edge-Case (Division durch Null) | pytest-Failure |
| #2 | `feature/parse-age` | Optional-Rückgabe ohne None-Check | mypy-Error |
| #3 | `chore/statistik` | Unbenutzter Import, `== None`-Vergleich | Ruff-Findings |
| #4 | `refactor/formel` | Unverständliche Namen | menschlicher Review-Kommentar |
| #5 | `cleanup/remove-clamp` | Funktion entfernt, Aufrufer vergessen | pytest + Ruff + mypy; Showcase für CodeMentors Aufrufer-Suche |
| #6 | `docs/kommentare` | Reine Kommentar-Politur (sauberer PR) | keins — Praise-Pfad: Würdigung statt erfundener Probleme |
| #7 | `feature/power` | Saubere, getestete neue Funktion | keins — Ehrlichkeits-Modus: keine Evidenz, keine Erfindungen |

## CI

`.github/workflows/ci.yml` lässt bei jedem PR Ruff, mypy und pytest laufen und lädt
die Ergebnisse als Artefakt `codementor-analysis` hoch (`ruff.json`, `mypy.txt`,
`pytest.json`) — genau das Format, das CodeMentor abruft.

## Analyse starten (im CodeMentor-Projekt)

```bash
python main.py --mode github --owner Ishak-Erol --repo codementor-demo-target --pr 1
```
