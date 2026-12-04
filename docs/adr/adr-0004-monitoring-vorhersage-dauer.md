# ADR-0004: Monitoring Vorhersage Dauer

- **Status:** Vorgeschlagen | Angenommen | Abgelöst durch ADR-000X
- **Datum:**
- **Beteiligte:** Amir & Alex

## Kontext

Die Vorhersage der Daten darf eine Stunde nicht überschreiten und muss spätestens um 6 Uhr abgeschlossen sein.
Die Vorhersage muss erfolgreich durchlaufen.

## Entscheidung

Wir entscheiden uns für einen Alarm für die Überschreitung der Vorhersagedauer auszulösen, damit schnell bemerkt wird, dass die Daten zu spät zur Verfügung stehen.

Wir entscheiden uns für einen Alarm wenn die Ausführung nicht erfolgreich ist, weil dann die Vorhersage möglicherweise unvollständig oder Fehlerhaft sein kann, dies muss Überprüft werden.

## Betrachtete Alternativen

keine Alternativen bekannt

## Konsequenzen

Die Qualitätskonrolle der Vorhersage ist gesichert.