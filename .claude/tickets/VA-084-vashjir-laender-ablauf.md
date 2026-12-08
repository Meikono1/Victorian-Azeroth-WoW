# VA-084: Vashj'ir – Länder, Kolonisierungssperre und Ablauf

- **Status:** wartet (Spieltest)
- **Typ:** content
- **Priorität:** mittel
- **Erstellt:** 2026-11-30

## Beschreibung

Vashj'ir soll statt eines einzigen Naga-Reichs mehrere Länder bekommen, je ganzem bestehendem State, dazu einen Ablauf, was der Spieler dort erlebt. Grobplan und offene Fragen stehen in [`ablauf/vashjir.md`](../ablauf/vashjir.md), die Vorschaukarte in [`regionen/va_vashjir_vorschlag.png`](../regionen/va_vashjir_vorschlag.png). Die Provinzen hat Kono neu gezeichnet (VA-030).

## Stand

- 2026-11-30: Kreaturen und Völker gesammelt, Grobplan angelegt. Kono: die 11 bestehenden States bleiben, Länder bekommen ganze States. Kataklysmus-Ankunft von Allianz/Horde/Irdenem Ring kommt erst später. Regel „keine offene Kolonisierung“ in `CLAUDE.md` und Skill `va-karte` festgehalten.
- 2026-12-01: Länder angelegt (Claude), Lint 0 neue Fehler, Testfälle T-146 bis T-149 (Runde 26):
  - Tags: `VASHJ_IR` (6 States, Gesetz jetzt `law_slave_trade` und `law_frontier_colonization`, Tech `va_deep_sea_diving`), `TIDAL_COURT` (Abyssal Breach, unrecognized), `MAKRURA_PROMONTORY`, `MAKRURA_BIELARAN`, `FACELESS_ONES` (dezentral), `GILGOBLINS` (nur Definition, Release-Land). Definitionen in `VA_eastern_kingdom.txt`, History in `va_eastern_kingdom_countries.txt`.
  - Kulturen `gilgoblin` (Goblin-Herkunft und -Sprache), `makrura`, `faceless` in `common/cultures/va_vashjir_cultures.txt`; Herkunft `makrura_heritage`, `faceless_heritage`, Sprachen `language_makrura`, `language_shath_yar` samt Gruppen; Pflicht-Modifier in `va_culture_modifiers.txt` und Typen. Religion: Gilgoblin und Makrura `great_tide`, Gesichtslose `nzoth` (Vorschlag).
  - Pops (Vorschlag, zusammen rund 5,1 Mio. statt 11 Mio.): Vashj'ir 1,2 Mio., Grotte 0,9, Nespirah 0,7, Immortal Coil 0,65 Naga und 0,15 Gilgoblin-Sklaven, Smuggler's Scar 0,25 Gilgoblin und 0,05 Naga, Gnaw's Boneyard 0,3 und 0,08, Abyssal Breach 0,3 Elementare, Makrura 0,15 und 0,25, Gesichtslose 0,08 und 0,1.
  - Gebäude von Hand nach Pops (Maßstab Frankreich); dezentrale Länder ohne Gebäude wie Vanilla. Hauptstadt: Verwaltung 8, Bau 2, Hafen 3, Handelszentrale 6.
  - Heimat: Makrura-States auch `nazjatar` (Naga kolonisieren schnell), Gilgoblin-States auch `nazjatar`.
  - Sperre: State-Traits `va_state_trait_makrura_reefs` (braucht `va_deep_sea_diving`) und `va_state_trait_faceless_corruption` (braucht `submarine`) in `common/state_traits/va_vashjir_traits.txt`; Tech in `common/technology/technologies/va_vashjir_technologies.txt`; Loc `va_vashjir_l_english.yml`.

## Offen

1. Spieltest Runde 26 (T-146 bis T-149).
2. Kono entscheidet die offenen Punkte im Ablauf (Ozumat, Azshara, Werte).
3. Herrscher (z. B. Lady Naz'jar) fehlen noch, das Spiel würfelt sie aus.
4. JEs und Events nach Ablauf, eigene Teiltickets.

## Notizen

- Das Bild erzeugt `.claude/tools/va_vashjir_vorschlag.py`: Land je State in `STATE_COUNTRY`, Lore-Orte als Markierungen in `LOCS`. Zuordnung ändern, dann neu laufen lassen. Nach Kartenarbeit (VA-030) `OLD_STATES` und den Ausschnitt `X0…Y1` prüfen.
- Charakter-Namen der neuen Kulturen tragen den Marker „(AI WRITTEN)“, bis Kono die Namensliste abnimmt (Kono 2026-12-01, keine Ausnahme).
- 2026-12-01 error.log nach Spielstart (Claude): Vashj'ir-Länder, Kulturen, Traits, Tech ohne Fehler. Neu nur die Hafen-Anker: Port-Hub lag nicht auf der Anker-Provinz der Karte. Behoben für Bielaran, Immortal Coil, Nespirah, Promontory, Smuggler's Scar (Port-Hub = Anker-Provinz). **Offen für Kono (Map-Editor):** Anker liegen im Meer bzw. im Nachbarn bei Abyssal Breach (in Immortal Coil, xB79E15), Vashj'ir und Korthun's End (beide in Meer x9F5EB0), Gnaw's Boneyard (Meer x74FBFB), L'Ghorek (Meer x316868). Folge: Court of Tides und Faceless Ones finden keinen Seeweg fürs Hauptquartier (`hq.cpp: Failed to find a travel position`). Übrige Log-Zeilen sind Altlasten (Grim Batol, Booty Bay, Gol Bolar, 100 weitere Hafen-Anker auf der ganzen Karte).
- 2026-12-01 (Spielstart 11:14): Kono hat die Hafen-Anker im Map-Editor neu gesetzt; alle liegen jetzt im eigenen State. Claude hat die Port-Hubs darauf gesetzt (Immortal xF7A29D, Smuggler's x818C1D, Nespirah x390DD8, Bielaran x1BAFD3, Vashj'ir x3A6D02, Abyssal xAB9883, Korthun x397BDC, L'Ghorek x8E6020, Promontory x7DB982). Ausnahme Gnaw's Boneyard: Anker liegt in x50B782 (Binnenland, keine Küste); Port-Hub auf Küstenprovinz x33C8BB (x 5552, y 2470) gesetzt, Kono verschiebt den Anker dorthin. Das Spiel hatte beim Test noch die alte State-Datei geladen; Spline-Netz liegt nach der Editorarbeit in `mod\warcraft` und muss ins Repo.
