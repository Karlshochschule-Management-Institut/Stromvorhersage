# ADR-0002: Monitoring der Vorhersage

- **Status:** Angenommen
- **Datum:** 26.11.2026
- **Beteiligte:** Alex & Amir

## Kontext

- die Vorhersage ist von 6:00-5:59 Uhr am folge Tag
- Monitoring am nächsten Tag mit echten Stromdaten
- Überprüfung der Ergebnisse des letzten Tages um 8 Uhr 
- das Monitoring darf nicht länger als ein Tag dauern
- Budget: sollte günstig sein
- Datenschutz/Sicherheit: nicht relevant (Öffentliche Daten ohne API Key)
- Rechtzeitige Erkennung der Abweichung


## Entscheidung

Wir entscheiden uns für das Monitoring der Vorhersagedaten einen Batch-Job anzulegen der jeden Tag um 8 Uhr startet, weil wir nur einmal am Tag mit den echten Daten vergleichen müssen und wir etwas Pufferzeit für die Bereitstellung der Daten durch die Bundesnetzargentur haben wollen.

- Bei Abweichung der Ergebnisse, ein Alarm Auslösen

## Betrachtete Alternativen

aktuell keine Bekannt

## Konsequenzen

- Vorteile:
    - einfacher in Entwicklung und Wartung
    - geringer Betriebskosten (der Job muss nur einmal pro Tag laufen)
    - automatische regelmäßiges monitoring der Vorhersage
    - Ausfälle verhindern
    - regelmäßig Überprüfung und schnelle Erkennung von Abweichungen
