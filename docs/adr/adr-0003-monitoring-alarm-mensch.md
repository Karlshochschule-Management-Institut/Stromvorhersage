# ADR-0003: Monitoring Alarm bei Data Drift

- **Status:** Angenommen 
- **Datum:** 26.11.2026
- **Beteiligte:** Amir & Alex

## Kontext

Wenn die Prognose durch das Monitoring als Fehlerhaft eingestuft wird, soll ein Mensch die Daten und das Training überprüfen. Da es auf einen Fehler hindeutet. Das Model wird regelmäßig neu trainiert, deshalb können nicht die Daten veraltet sein.

## Entscheidung

Wir entscheiden uns für menschliche Überprüfung bei Monitoring Alarm , weil die Daten nicht veraltet sein können, da jeden Monat neu generiert wird, sondern von einem Fehler im System ausgegangen werden muss.

## Betrachtete Alternativen

| Option | Vorteile | Nachteile |
| --- | --- | --- |
| A: | | |
| B: | | |

## Konsequenzen

Was wird dadurch einfacher? Was wird schwieriger? Was müssen wir später erneut prüfen?

---

Ideen für Ihren ersten ADR:

- Batch-Vorhersage oder Echtzeit-API?
- Welcher Use Case: einer der drei Vorschläge oder ein eigener?
- Open-Source-Stack oder Managed Cloud-Service?
- Zufälliger oder zeitlicher Split für die Validierung?
