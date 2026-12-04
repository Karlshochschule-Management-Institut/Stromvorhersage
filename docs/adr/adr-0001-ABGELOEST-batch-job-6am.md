# ADR-0001: Vorhersage der Stromdaten für den aktuellen Tag als Batch

- **Status:** Abgelöst durch [adr-0007-batch-job-12am](./adr-0007-batch-job-12am.md)
- **Datum:** 26.11.2026
- **Beteiligte:** Alex & Amir

## Kontext

Welches Problem lösen wir? Welche Rahmenbedingungen gelten (Nutzer, Datenmenge, Latenz, Budget, Datenschutz)?
- Stromdaten auf dem Mark vorhersagen
- die Daten sollen um 6:00 Uhr fertig sein
- die Berechnung soll maximal eine Stunde dauern
- die Vorhersage sollen um 5:00 Uhr gestartet werden.  
- die Vorhersage geht von 6:00 - 5:59 am folge Tag
- automatisch gestartet 
- mit dem neusten stabilen Model
- Budget: so günstig wie möglich, bei maximal einer Stunde laufzeit
- Datenschutz: nicht relevant, wir arbeiten mit öffentlichen Daten
- Sicherheit: wir brauchen keine API-Keys

## Entscheidung

Wir entscheiden uns für die Vorhersage der Stromdaten für den nächsten Tag als Batch-Job, der um 5 Uhr gestartet wird und die Vorhersage Daten spätestens um 6 Uhr bereitgestellt hat, weil wir nur einemal pro Tag die Daten vorhersagen müssen und die meisten Personen nach 6 Uhr anfangen zu arbeiten.

## Betrachtete Alternativen

| Option | Vorteile | Nachteile |
| --- | --- | --- |
| A: Echtzeit-API | Daten können immer neu generiert werden | mehr Serverlast und mehr Sicherheitsanforderungen = mehr Kosten|
| B: Daten sind fertig um 0 Uhr | Vorhersage über einen Kalendertag | zu dem Zeitpunkt schaut sich kaum eine Person die Daten an und sie sind veralteter |

## Konsequenzen


- Batch-Job
  - Vorteile:
    - einfacher in Entwicklung und Wartung
    - geringer Betriebskosten (der Job muss nur einmal pro Tag laufen)
    - automatische Regelmäßige Prognose
    - Monitoring ist notwendig und einfacher
    - Daten sind für einen Arbeitstag nicht für einen Kalendertag
  - Nachteile:
    - keine Echtzeit Prognose
    - Daten sind für einen Arbeitstag nicht für einen Kalendertag

---

Ideen für Ihren ersten ADR:

- Batch-Vorhersage oder Echtzeit-API?
- Welcher Use Case: einer der drei Vorschläge oder ein eigener?
- Open-Source-Stack oder Managed Cloud-Service?
- Zufälliger oder zeitlicher Split für die Validierung?
