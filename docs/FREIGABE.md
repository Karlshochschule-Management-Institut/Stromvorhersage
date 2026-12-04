# Freigabekriterien Team Strombedarf

Diese Datei liegt neben `pipeline.py`. Wir legen die Kriterien fest, bevor wir die Zahlen sehen.

## Model in der Registry

- Name: `team-strombedarf`
- Kennzahl, nach der wir entscheiden: `model_mape` (besser ist: kleiner)
- Version 2 bekommt diese Einstellung, die wir noch nie gerechnet haben: `max_iter = 300`
- Festgelegt um (Uhrzeit, bevor Version 2 läuft):  to enter when we start

## Ein challenger wird nur champion, wenn

| Nr. | Kriterium                                                                | Grenze                                             | Wie geprüft                                      |
| --- | ------------------------------------------------------------------------ | -------------------------------------------------- | ------------------------------------------------- |
| 1   | Besser als der champion, auf denselben Testdaten `model_mape`         | unterschied mindestens unter 0.1 %              | Kennzahlen beider Versionen in MLflow vergleichen |
| 2   | Besser als die einfache Prognose                                         | `model_mape challenger < naiv_mape challenger`  | Kennzahl der einfachen Prognose im selben Lauf    |
| 3   | Herkunft dokumentiert: Tags `code` und `daten_sha256` an der Version | vorhanden                                          | Blick in die Registry                             |
| 4   | model size                                                               | < 2MB                                              | in MLflow pruefen                                 |

Ideen für weitere Kriterien: Modelgröße, Dauer einer Vorhersage, keine Klasse deutlich schlechter als beim champion, Daten nicht älter als ...

## Wer entscheidet

- Den Vergleich macht: JA
- Den Alias setzt eine zweite Person, nicht die, die trainiert hat: AP
- Die Entscheidung steht in einem Satz in der Beschreibung der Version. AP

## Rollback

- Wann: `monitoring_mape` > 0.05
- Wie: Alias `champion` zurück auf die vorige Version. Die vorige Version ist: Version 1

## Protokoll

| Datum | challenger | champion  | Ergebnis der Prüfung                    | Entscheidung, wer                                                                               |
| ----- | ---------- | --------- | ---------------------------------------- | ----------------------------------------------------------------------------------------------- |
|     12-02-2026  | Version 2  | Version 1 | Werte: 0.024818/0.0255658; 1.07mb/0.36mb | AP trifft die entscheindung da der untershied ist unter 0.1 % und das model ist kleiner als 2MB |
