---
name: va-karte
description: Karten- und State-Arbeit im Victorian-Azeroth-Mod – State Regions, Provinzen (xRRGGBB), Hubs (city/port/farm/mine/wood), impassable, Besitz und State-History, Pops, Start-Gebäude, Ressourcen/arable_land, Häfen, Handelszentralen, Strategic Regions, provinces.png, Ingame-Map-Editor. Nutzen bei Tickets zu Regionen (Präfix 21–35), Hungersnot/Startwerten, Provinzen löschen oder verschieben und nach Kartenarbeit von Kono.
---

# Karte, States, Startwerte (Victorian Azeroth)

## 1. Orientieren ohne große Dateien zu lesen

State-Dateien sind 40–130 KB, `province_terrains.txt` 560 KB, `provinces.png` 8192 × 3616. Nie ganz lesen.

1. Präfix und Dateien der Region aus der Regionentabelle in `.claude/KARTE.md`.
2. Überblick über die Werkzeuge statt Dateien:
   - `python -I .claude/tools/va_region_overview.py NN` – je State Besitzer, Pops, Kulturen, Ackerland, Ressourcen, Start-Gebäude. Mit `--md .claude/regionen/NN_<name>.md` die Übersicht ablegen; liegt sie schon in `.claude/regionen/`, die lesen.
   - `python -I .claude/tools/va_check_states.py NN` – Prüfung gegen Karte, History, Pops, Gebäude, Länder (`--no-png` schneller, `--assign-test` für STATE_TEST).
3. Einen einzelnen State gezielt holen: `grep -n "^STATE_X = {" map_data/state_regions/NN_*.txt`, dann mit Offset ~25 Zeilen lesen. In der History: `grep -n "s:STATE_X = {" common/history/<states|pops|buildings>/…`.
4. Wer besitzt was: `grep -n "country = c:TAG" common/history/states/VA_*.txt`.

## 2. Formate (Mod-Stand 1.13)

- **State Region** (`map_data/state_regions/NN_va_*.txt`): `id = NNxx` (Präfix × 100 + laufende Nr.; vor neuer ID die höchste vergebene per `grep -oE "^    id = [0-9]+"` prüfen), `subsistence_building`, `provinces = { "x…" }`, `impassable`, `prime_land`, `traits`, Hubs `city`/`farm`/`mine`/`wood`/`port` (müssen Provinzen **dieses** States sein), `arable_land`, `arable_resources = { "building_…" }`, `capped_resources = { building_… = N }` (1.13-Format), `naval_exit_id` (nur Küstenstates, Meer-State aus `80_va_seas.txt`).
- **State-History** (`common/history/states/VA_*.txt`): `STATES = { s:STATE_X = { create_state = { country = c:TAG owned_provinces = { x… } } add_homeland = cu:<kultur> } }`. Geteilte States: mehrere `create_state`, Provinzen ohne Anführungszeichen.
- **Pops** (`common/history/pops/va_*.txt`): `POPS = { s:STATE_X = { region_state:TAG = { create_pop = { culture = … size = … } } } }`.
- **Gebäude** (`common/history/buildings/NN_*.txt`): `BUILDINGS={ s:STATE_X={ region_state:TAG={ create_building={ building="…" add_ownership={ country={ country="c:TAG" levels=N } } reserves=1 activate_production_methods={ "pm_…" } } } } }`. Maßstab Vanilla-Frankreich 1836 (Kono: nicht zu viele Ressourcen am Start).
- **Adjazenz** (`map_data/adjacencies.csv`, `;`-getrennt): `From;To;Type;-1;x1;y1;x2;y2;;Kommentar`. `sea` = Land↔Land über Wasser, `special` = beliebige Entfernung (DarkPortal). Koordinaten = Pixel in `provinces.png`, **y gespiegelt** (Höhe 3616 − y). Statisch, keine Geschwindigkeit je Kante; `nodes.dat` ist binär und nicht editierbar. Meerengen (`strait_definitions`) verbinden nur Seezonen (VA-053).
- **Hub-IDs im Map-Editor**: ID = State-ID plus zwei Ziffern (Port von State 1234 = `123403`). Belegt: `00` city, `03` port; `01` farm, `02` mine, `04` wood aus Konos Beispiel abgeleitet. Häfen haben zwei Hubs: Land-Hub Typ 0, See-Hub Typ 1 mit ID `<State-ID>00`. Typ 1 nie mit Typ 0 verbinden (Fehler, Absturz). Jeder Hub eines States muss mit den anderen verbunden sein, mit jedem Nachbar-State mindestens eine Verbindung, nie zu nicht benachbarten States. Splines im Editor: `0`, „auto-refresh“ und „draw city spheres“ an, `9` = Spline Network Strip (dort auch neue Anker). Start mit `-map_editor -filewatcher`. Loc je Hub `HUB_NAME_STATE_<X>_<city|farm|mine|port|wood>`. Quelle: Steam-Guide „Modding State Regions, Splines, Provinces, Cities, and Roads“ (Dotti Locari, 2024, `steamcommunity.com/sharedfiles/filedetails/?id=3165669021`).
- **Loc**: State-Namen in `localization/replace/english/map/va_states_l_english.yml`, Hubs in `va_hub_names_l_english.yml` (nur greppen).

## 3. Werkzeuge für Startwerte (Probelauf ohne `--apply`)

| Aufgabe | Aufruf |
|---|---|
| Nahrung, Rohstoffe, Plantagen auffüllen | `va_fill_buildings.py NN [--trim GEBÄUDE] [--apply]`, Länder-/Kulturprofile in `va_profiles.py` |
| Verwaltung und Bausektor | `va_add_gov_buildings.py NN … [--apply]` |
| Häfen für Küstenländer | `va_add_ports.py NN … [--apply]` |
| Handelszentralen | `va_add_trade_centers.py NN … [--apply]` |
| Provinz-Terrain aus der gemalten Karte | `va_terrain.py NN … [--png DATEI] [--apply]` (Lore-Korrekturen in `STATE_OVERRIDES`) |
| Farmland-/Forst-/Bergbau-Maske malen | `va_dynamic_masks.py NN … [--masks …] [--png ORDNER] [--apply]` (nach `va_terrain.py`; `--clear` leert die ganze Karte, nur einmal nötig gewesen) |

Immer erst den Probelauf zeigen bzw. prüfen, dann `--apply`, danach `va_check_states.py NN` und `va_lint.py --regions NN`.

## 4. Regeln

- **Große Binärdateien** (`provinces.png`, `heightmap`, `.bin`, `.dds`, `nodes.dat`) nur auf ausdrücklichen Wunsch anfassen. Lesen mit numpy/Pillow ist erlaubt (Prüfskripte tun das).
- **Provinzen löschen nur vollständig** (VA-031): Farbe aus `provinces.png` weg **und** jede Referenz weg (`state_regions` inkl. `impassable`/`prime_land`/Hubs, `common/history/states`, `province_terrains.txt`, `default.map`, `adjacencies.csv`, `strategic_regions`). Referenz ohne Farbe → Absturz beim Start; Farbe ohne Referenz → weißer Fleck und Fehler je Frame. Danach gegenprüfen: ID-Suche über alle Textdateien = 0 und Farbsuche in `provinces.png` = 0.
- **Map-Editor**: Der Ingame-Editor schreibt in `Documents\…\mod\warcraft`, nicht ins Repo. Nach Konos Kartenarbeit daran erinnern, die Dateien zurückzuholen (Kono kopiert selbst; Claude öffnet `mod\` nur auf ausdrücklichen Wunsch).
- `replace_paths` umfasst `map_data` und `common/history/*`: Vanilla-Dateien dort zählen nicht, alles muss im Mod stehen.
- Neue States: ID im Präfix-Bereich, Loc-Name, `create_state` in der History, sonst fehlt der State im Spiel.

## Stolperfallen

- Dezentrale Länder (`country_type = decentralized`) sind sofort für alle kolonisierbar. Ohne Sperre setzt die KI zu Spielbeginn überall Kolonien, und abgespaltene Einzelprovinzen bleiben zurück (Regel in `CLAUDE.md`, Kono 2026-11-30). Sperre per State-Trait (`common/state_traits/`, Vorbild Vanilla `00_generic_traits.txt` `state_trait_severe_malaria`): `required_techs_for_colonization = { <tech> }` sperrt bis zur Tech, `disabling_technologies` hebt den Trait auf, `state_non_homeland_colony_growth_speed_mult = -0.95` bremst alle, deren Hauptkultur dort keine Heimat hat. Das ist ein Bremsen, kein hartes Verbot. Wer schnell kolonisieren soll, bekommt `add_homeland` im State. Dezentral: `PLAGUELAND_UNDEAD` (Stratholme, VA-041, noch ohne Sperre), `MAKRURA_PROMONTORY`, `MAKRURA_BIELARAN`, `FACELESS_ONES` (Vashj'ir, gesperrt, VA-084).
- Hubs zeigen nach Verschiebungen oft auf fremde oder gelöschte Provinzen (VA-015, VA-033) → `va_check_states.py` meldet das.
- Nicht jede Bergprovinz ist `impassable`, dadurch springen Stadt-/Hafenmarker (VA-037).
- Feste Masken `gfx/map/terrain/mask_*.png` nie per Skript ändern: sie ergeben je Pixel zusammen eine Gewichtung, Löschen ohne Ersatz macht im Map-Editor Fehler; die Darstellung kommt aus `detail_index.tga`/`detail_intensity.tga`, die erst der Map-Editor beim Speichern neu schreibt. Feste Bodentextur → Kono im Map-Editor (VA-062). Dynamische Masken `gfx/map/masks/` sind einzeln und per Skript ok (VA-061). Der Map-Editor schreibt `masks/manifest.json` neu, eigene Masken-Schlüssel fliegen raus.
- Bodentextur per Script ändern: gemalte Masken (`gfx/map/terrain/mask_*.png`) sind fest; `set_devastation` wirkt auf den ganzen State. Pro Provinz nur über Gebäude mit `terrain_manipulator` und eigener Maske in `gfx/map/masks/` (Muster: Todesschneise VA-062, `va_scar_mask.py`).
- Terrain-Manipulatoren: Die Karte zeigt Änderungen (Wachsen wie Schrumpfen, auch Vanilla-Farmen) erst einige Sekunden nach dem Laden eines Spielstands, nie live (Kono-Test 2026-11-04, VA-062). Eigene Masken-Schlüssel kennt das Spiel nicht, nur `mask_dynamic_farmland/forestry/mining`. Eine Provinz bekommt nur ein umgewandeltes Gelände; wer zuerst baut (Start-Farmen, Städte), gewinnt. Für exklusive Flächen die anderen dynamischen Masken dort leeren (`va_scar_mask.py --free-others`). Ein Gebäude mit Manipulator wandelt **jede** Fläche seiner Maske im State um, nicht nur die gemeinte (Ausweichflächen für Minen wurden zur Schneise, T-101). Wo die Schneise steht, darf die Bergbau-Maske daher nur die Schneise enthalten (`va_scar_mask.py --scar-only`); Minen dort überschreiben sie dann. Der Map-Editor malt nicht auf `gfx/map/masks`, sondern auf seiner Kopie `tools/mapeditor/mask_painter/` (`paths.settings`); fehlt sie im Mod, zeigt er die Vanilla-Erdmasken. Die Mod-Kopie halten `va_dynamic_masks.py`/`va_scar_mask.py` gleich, Handarbeit im Editor danach zurück ins Repo holen.
- Vanilla führt die `bg_…`-Ressourcengruppen nur noch als Legacy („not actually used“, `00_building_groups.txt`); neue Ressourcen immer als `building_…` eintragen, Umstellung der übrigen Regionen VA-086. `capped_resources` gibt es mit `bg_…`- und mit `building_…`-Schlüsseln (EK, Kalimdor 23/24). Werkzeuge müssen beide lesen (VA-062 fand das in `va_terrain.load_states`).
- Hafen baubar = `is_coastal` aus der Karte; kein Schalter in der State-Region. Nur `impassable`-Provinzen am Meer geben keinen Hafen (Shadowglen, Oracle Glade, Kono-Test 2026-11-06). Ob ein Ufer an einem `lakes`-See einen Hafen gibt, ist ungeklärt (Dolanaar, VA-031).
- Rogue-Haufen (VA-031) liegt direkt neben den Wandering Isles (Pandaria). Haufen-Provinzen nur über Nord-Kalimdor-States bestimmen, nie per großem Pixelfenster; Hubs nicht eigenmächtig verschieben.
- Insel-States ohne eigenen Hafen hängen nicht am Markt, auch wenn `port`-Hub und `naval_exit_id` gesetzt sind (Quel'Danas, Kono-Test 2026-11-12). `va_add_ports.py` gibt je Land nur einen Hafen; Inseln eines Landes mit Festland-Hafen von Hand prüfen.
- `26_north_eastern_kingdoms.txt` (Gebäude) hat CRLF-Zeilenenden: Skripte, die Text einfügen, müssen `\r\n` beachten.
- `navigation` Stufe 6/7 bekommt keinen Hafen, sonst Ladefehler „must have invented Navigation“.
- 1.13 handelt nur über `building_trade_center`; ohne Zentrale kein Import/Export (VA-040).
- Ohne Verwaltung und Bausektor in der Start-History stapelt die KI genau diese Gebäude (VA-044).
- Verwaltung braucht `tech_bureaucracy`, die 50er-Methode `pm_horizontal_drawer_cabinets` zusätzlich `centralization`; sonst gilt nur `pm_simple_organization` (10 je Stufe). Vanilla-Startstufen: 1–2 über `era_1` alles, 3–4 beides, 5 ohne `centralization`, 6–7 ohne beides. Fehlende Tech per `add_technology_researched` in die Länder-History (Kono-Test 2026-11-12, Deathholme/Grimscale). `va_add_gov_buildings.py` prüft nur eine Tech.
- Tippfehler in Zahlen findet weder Lint noch error.log (`arable_land = 6a0`, `size = zombie` in VA-029) → bei Regionsarbeit `va_region_overview.py` auf Ausreißer ansehen.
- `STATE_TEST` und leere States (0 Provinzen, z. B. `STATE_BARADIN_HOLD`) sind bekannte Altlasten (VA-018, VA-031).
- Gebäude-History mit PMs eines anderen Gebäudes (Reisfarm mit `pm_saw_mills`) oder `add_ownership = { country = { type … } }` meldet error.log nur als „Invalid production method“/„Unexpected token“ → bei Kopien aus anderen Blöcken PMs prüfen (VA-043).
- Vanilla-`aliases` (`building_barracks`, `building_subsistence_farms`) gelten nur für Spielstände, nicht in History/`map_data` → immer den echten 1.13-Namen schreiben (VA-043).
- Startgesetze, die ein Land nicht halten darf (fehlende Technik), tauscht das Spiel beim Start aus und meldet `country_law_manager` → das gemeldete Ersatzgesetz direkt in die History schreiben (VA-014).
- Farmland ist kein Eintrag in `province_terrains.txt`: Farmen wandeln Provinzen dynamisch um, aber nur, wo `gfx/map/masks/mask_dynamic_farmland.png` bemalt ist (`va_dynamic_masks.py`). `mask_farmlands_0*.png` sind nur die Feldtexturen. Die Masken unter `gfx/map/masks/` waren Erde-Kopien, seit 2026-11-04 geleert und nur EK gemalt (VA-051, VA-061).
