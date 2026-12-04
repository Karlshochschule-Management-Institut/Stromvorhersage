# Team-Steckbrief

**Teamname:** Gruppe 2

## Mitglieder

| Name | Stärken | Python (1-5) | Git (1-5) | Docker (1-5) | Cloud (1-5) |
| --- | --- | --- | --- | --- | --- |
| Alex | | 2 | 4 | 2 | 2 |
| Amir | | 2 | 1 | 0 | 3 |
| Jean-Philippe | | 1 | 1 | 1 | 1 | 

## Rollen (wechseln jede Woche)

| Rolle | Aufgabe | Wer |
| --- | --- | --- |
| Tech Lead | Behält die Architektur im Blick, verteilt Aufgaben | |
| Dokumentation | Hält README, Architekturbild und ADRs aktuell | |
| Reviewer | Prüft jeden Pull Request vor dem Merge | |

## Zusammenarbeit

- Kommunikationskanal: Teams direkt / Gruppe 2 Teamraum
- Feste Abstimmung (wann, wie lange):
- Repository (Link):

## Use Case

- Use Case:
  - Strombedarf-Prognose:
    - Wie viel Strom braucht Deutschland morgen, Stunde für Stunde?
    - Quelle: Bundesnetzagentur (SMARD), Deutscher Wetterdienst
- Wer nutzt die Vorhersage, wann und wofür?
  - Wer: Stromanbieter
  - Wann: jeden Tag um 12:00 Uhr
  - Wofür: 
    - Verkaufsvorhersage für den Sport-Markt
    - Weitere Verwendungsmöglichkeiten:
      - Kraftwerksproduktionsplannung (Kraftwerke an/aus)
      - Wann muss Strom eingekauft werden?
      - Wann kann Strom billig gespeichert und teuer Verkauft werden?
      - Industriebedarfsplannung für Großabnehmer (z.B. Stahlwerk, Krankenhaus)
- Wie schnell muss die Vorhersage da sein (Sekunden, Minuten, einmal am Tag)?
  - Wann: einmal Täglich - Batch Job
  - Dauer: max 1 Stunde für die Vorhersage
- Technische Zielmetrik:
  - RMSE GW/h: 0.5GW (präzisieren nach Recheche)
- Fachliche Zielmetrik:
  - Abweichung der Stunden pro Tag die unter 0.5GW (präzisieren nach Recheche)
  - Alarm für Monitoring

## Hintergrundwissen
- Grundlast: Die kontinuierliche Grundlast in Deutschland liegt typischerweise bei etwa 40 - 60 GW
- Normale Last: 30 - 80 GW
- 1 Gaskraftwerk: 500 MW/0.5GW
- 1 Stromkfraftwerk: 1MW/0.001GW

## Definition of Done für jeden Meilenstein

- [ ] Es läuft (vorführbar)
- [ ] Es liegt im Repository (über Pull Request mit Review)
- [ ] Es ist dokumentiert (README, Architekturbild, ggf. ADR)
