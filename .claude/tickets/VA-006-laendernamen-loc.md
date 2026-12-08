# VA-006: Lokalisierung der Ländernamen

- **Status:** offen
- **Typ:** content
- **Priorität:** hoch
- **Erstellt:** 2026-10-29

## Beschreibung

Für die 319 Tags in `common/country_definitions/VA_eastern_kingdom.txt`, `VA_kalimdor.txt`, `VA_outlands.txt` gibt es keine Namen (`TAG`, `TAG_ADJ`). Englisch Pflicht, Deutsch optional. Claude kann einen Entwurf aus den Tag-Namen erzeugen, Kono korrigiert Lore-Namen.

## Notizen

- 2026-10-30: Datei `localization/replace/english/va_countries_l_english.yml` angelegt. Bisher nur `AMANI_TRIBE` = „Zul'Jarra“ (Lore-Name bis zur Reichsgründung, Entscheidung Kono).
- 2026-10-30: Testfälle im [Testprotokoll](../TESTPROTOKOLL.md), Runde 1: T-009.
- 2026-10-30: T-009 OK (Zul'Jarra korrekt). Rest des Tickets weiter offen.
- 2026-10-30: Im Mana-JE sichtbar: `HIGHVALE_HIGH_ELVES` und `HIGHVALE_HIGH_ELVES_ADJ` ohne Loc (Fund Kono, Screenshot).
- 2026-11-01: Auch `SILVERMOON_ADJ` fehlt (Tooltip Heil-JE, Fund Kono).
- 2026-11-13: Namen und Adjektive für die Quel'Thalas-Länder ergänzt (SILVERMOON, WRETCHED_BLOOD_ELVES, TRANQUILLIEN, DEATHHOLME, SHADOWPINE_TRIBE, MOSSFLAYER_TROLLS, DARNASSUS_OUTPOST_EK, GRIMSCALE_MURLOCS) in `va_countries_l_english.yml`, von Kono abgenommen (2026-11-13), ohne Marker.
- 2026-12-08: Adjektive ausgelagert nach [VA-088](archiv/VA-088-laender-adjektive.md) (309 fehlende `_ADJ`, Vorschlagsliste zur Abnahme).
- 2026-12-08: Alle Adjektive geschrieben (VA-088), Tag-Tippfehler korrigiert. Offen bleiben die Ländernamen (`TAG`).
