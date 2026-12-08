# VA-077: Gilneas – Fraktionen Greymane, Godfrey, Crowley

- **Status:** wartet (Spieltest)
- **Typ:** content
- **Priorität:** hoch
- **Erstellt:** 2026-11-14

## Beschreibung

Teil des Sammeltickets VA-007 (Gilneas). Ablauf und Entscheidungen: [../ablauf/gilneas.md](../ablauf/gilneas.md). Vorbild Vanilla `je_divided_monarchists` (Frankreich).

`je_gilneas_factions`: drei Balken (Greymane = Krone, Godfrey = `ig_landowners`, Crowley = `ig_rural_folk`), Status-Text, je Fraktion ein Schalter, wiederkehrende Events (Bauernklagen, Adelsforderungen, Hofintrigen).

## Stand (2026-11-30, gescriptet)

Dateien: `common/journal_entries/va_gilneas_factions.txt`, `scripted_progress_bars/va_gilneas_faction_bars.txt`, `scripted_buttons/va_gilneas_faction_buttons.txt`, `scripted_effects/va_gilneas_faction_effects.txt`, `scripted_triggers/va_gilneas_faction_triggers.txt`, `events/va_gilneas_faction_events.txt` (Namespace `gilneas_faction_events`), Modifier in `va_gilneas_modifiers.txt`, Start in `va_global_gilneas.txt` (Variable `va_gilneas_factions_active`), Loc in `va_gilneas_l_english.yml`. Tests: Runde 25, T-142 bis T-145.

**Balken** (0–100, Start 50/40/20, monatliche Faktoren als `progress_condition`, alle Werte Vorschlag):

| Balken | + | − |
|---|---|---|
| Greymane | Legitimität (um 50, ±0,5); Paranoia „Rumours“ +0,5; Mauer +0,25; Liam lebt +0,25 | „Witch Hunt“ −1; Godfrey führt −0,5; gebissen −1 |
| Godfrey | „Fear“ +0,5, „Witch Hunt“ +1; `alpha_pack`-Anteil ×2; Clout Landbesitzer ×2; in Regierung +0,5; Geheim-/Militärpolizei +0,25; Mauer +0,25 | „Rumours“ −0,25; `tal_dorens`-Anteil ×3; Einigung Crowley–Greymane −1 |
| Crowley | Verfluchten-Anteil ×2; Clout Landvolk ×2; in Regierung +0,5; Bauernland/Homesteading +0,5; Nachtelfen +0,5; frei +0,5 | Grundherrschaft/Latifundien −0,5; im Kerker −0,25; „Fear“ −0,25, „Witch Hunt“ −0,75; Jagd läuft −0,5 |

Alle drei: führende Fraktion −0,5 („Neid der Rivalen“), damit keine Seite ungebremst bis 100 läuft.

**Schalter** (je 365 Tage Abklingzeit): „Royal Decree“ (nur menschlicher Genn: Greymane +10, Paranoia −5, Landbesitzer −2 Zustimmung 12 Monate), „Call a Hunt“ (nur mit laufender Front: Godfrey +10, Crowley −5, Paranoia +5, Front −3 Monate, 180 Tage `va_gilneas_hunt_active`), „Hear the Northgate Petition“ (nicht bei Hexenjagd: Crowley +10, Godfrey −5, Landbesitzer −1).

**Events** (Monatspuls 10/10/10 gegen 200 leer ≈ 1,6 pro Jahr, je 24 Monate Abklingzeit): `.1` Bauernklagen, `.2` Adelsforderungen, `.3` Hofintrigen (nur unter Genn).

**Platzhalter-Variablen** für spätere Tickets, noch nirgends gesetzt: `va_gilneas_greymane_bitten` (VA-079), `va_gilneas_crowley_greymane_pact` (VA-080), `va_gilneas_night_elves_arrived` (VA-078). Gelungene Rituale (Godfrey −) kommen mit VA-078 über den `tal_dorens`-Anteil.

## Offen

- Spieltest Runde 25, danach Tempo der Balken ausbalancieren (Kono).
- Balkentexte in Gilneas (Fraktionen, Fluch, Paranoia) überarbeitet Kono später (2026-12-08: „erstmal“ OK); übrige Balkentexte abgenommen, Marker entfernt.
- Wendepunkte an Balken-Schwellen (Machtgriff, Verrat) und Ausgänge: VA-079 bis VA-082 (TODO im JE).
- Greymane bei der Jagd (Biss-Risiko): VA-079 (TODO im Schalter).
- KI-Gewichte der Schalter feinjustieren (Ablauf „Später ausarbeiten“).

## Notizen

- 2026-11-14: Aus dem Gilneas-Ablauf (Version 4, mit Kono abgestimmt) geschnitten (VA-074).
- 2026-11-30: Gescriptet. Faktorentabelle aus dem Ablauf hierher verschoben (Ablauf über 25.000 Zeichen). Lint 0 neue Fehler.
