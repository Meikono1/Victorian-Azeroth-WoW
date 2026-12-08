# VA-076: Gilneas – Fluch-JE und Paranoia

- **Status:** wartet (Spieltest)
- **Typ:** content
- **Priorität:** hoch
- **Erstellt:** 2026-11-14

## Beschreibung

Teil des Sammeltickets VA-007 (Gilneas). Ablauf und Entscheidungen: [../ablauf/gilneas.md](../ablauf/gilneas.md). Abschnitte „Fluch“ und „Paranoia“.

- `je_gilneas_curse`: Balken je State (12–18 Monate, Fortschritt an der State-Region), Teil der `gilnean`-Pops wird `alpha_pack`, bis Jahr ~10 alle sieben States.
- Paranoia als Länder-Variable 0–100 mit Stufen (Gerüchte, Angst, Hexenjagd); Grundwert Worgen-Anteil, `alpha_pack` zählt stärker als `tal_dorens`.
- Events: Bisse, Vermisste, Starlight-Slasher-Kette, Vollmondjagden, „Quarantäne oder Evakuierung“.
- Krennans Heilmittel läuft passiv mit (Ausgang über VA-080).

## Stand (2026-11-15, gescriptet)

- Umfang verkleinert: Events nach VA-083, Krennans Heilmittel nach VA-080.
- JE `je_gilneas_curse` (`common/journal_entries/va_gilneas_curse.txt`), gestartet in `va_global_gilneas.txt` (Front `STATE_GILNEAS_CITY`, Paranoia-Startsumme 20, Variable `va_gilneas_curse_active`). Status-Text je Paranoia-Stufe, zwei Balken, Karten-Modus (rot überrannt, orange Front, grau frei).
- **Balken je State** (Ablauf) geht nicht sinnvoll: Vic3-Balken sind immer alle sichtbar. Stattdessen ein Balken für den gerade befallenen State plus Kartenfärbung je State.
- Ausbreitung nacheinander: Front an der State-Region (`va_gilneas_curse_front`, `va_gilneas_curse_months`), nach 15 Monaten `va_gilneas_curse_overrun`, nächste Front bevorzugt neben einem befallenen State. Zähler `va_gilneas_curse_states`.
- Umwandlung: monatlich 3 % der `gilnean`-Pops eines befallenen States zu `alpha_pack`, bis der Ziel-Anteil erreicht ist (Front anteilig, überrannt 40 %).
- Paranoia `va_gilneas_paranoia` (0–100) = 150 × Anteil `alpha_pack` + 40 × Anteil `tal_dorens` + `va_gilneas_paranoia_events` (+5 je überranntem State) − Zensur 5 / Verbot von Dissens 10 − Geheimpolizei 10 − militarisierte Polizei 5. Stufen-Modifier `va_gilneas_paranoia_rumors/fear/witch_hunt` (33/66): Landbesitzer +5/15/30 %, Landbevölkerung 0/−10/−20 %, Radikalität.
- Dateien: `va_gilneas_curse_values.txt`, `va_gilneas_curse_triggers.txt`, `va_gilneas_curse_effects.txt`, `va_gilneas_curse_bars.txt`, `common/named_colors/va_gilneas_colors.txt`, Modifier in `va_gilneas_modifiers.txt`, Loc `va_gilneas_l_english.yml`. Lint: `common/named_colors` aus der Doppelt-Prüfung genommen. Tests T-138 bis T-140.

## Offen

- Spieltest Runde 24. Unsicher: Vergleich zweier Script-Werte im `limit` (`va_state_alpha_pack_share < va_gilneas_state_worgen_target`).
- Werte mit Kono abstimmen (15 Monate, 40 %, 3 %/Monat, Paranoia-Gewichte, Stufen).
- Ausgänge des JE kommen mit VA-077 bis VA-082.

## Notizen

- 2026-11-14: Aus dem Gilneas-Ablauf (Version 4, mit Kono abgestimmt) geschnitten (VA-074).
- 2026-11-15: Gescriptet, Lint 0 neue Fehler; Events nach VA-083 abgespalten.
