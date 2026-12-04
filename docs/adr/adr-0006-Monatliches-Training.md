# ADR-0006: Monatliches Training

- **Status:** Angenommen
- **Datum:** 26.11.2026
- **Beteiligte:** Amir & Alex

## Kontext

Wir wollen das das Model mit aktuellen Daten trainiert ist.
Wir wollen nicht zu viele Serverresourcen dafür verwenden und es günstig halten.

## Entscheidung

Wir entscheiden uns für monatliches Training , weil es ein guter Kompromiss zwischen aktuellen Daten und wenig Resourcenverbrauch ist.

## Betrachtete Alternativen

| Option | Vorteile | Nachteile |
| --- | --- | --- |
| A: häufiger Trainieren | aktueller Daten | höhere Kosten |
| B: seltener Trainieren | geringer Kosten | veraltetere Daten |

## Konsequenzen

Wir müssen nur einmal pro Monat Trainieren, dass verbessert die Datenqulliät bei moderatem Reourcenverbrauch.

