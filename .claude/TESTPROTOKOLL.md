# Testprotokoll

Jede Änderung, die Claude macht, bekommt hier einen Testfall. Kono testet im Spiel und hakt ab. Ein Ticket gilt erst als `erledigt`, wenn alle seine Testfälle **OK** sind.

**Ablauf je Testrunde**

0. Claude: `va_lint.py` meldet 0 neue Fehler (Voraussetzung für die Freigabe).

1. Repo-Stand in den Mod-Ordner `mod\warcraft` kopieren.

2. Victoria 3 starten, Kampagne mit dem Mod laden, Tests unten durchgehen.

3. Spiel beenden und Claude Bescheid geben. Claude wertet `error.log` aus (Testfall „Log“ der Runde) und trägt das Ergebnis ein.

4. Ergebnis je Test eintragen: `[x] OK` oder `[x] Fehler` plus kurze Notiz (was stattdessen passiert ist, Screenshot-Name).

Abgeschlossene Runden wandern nach `TESTPROTOKOLL_ARCHIV.md` (Historie); hier stehen nur Runden mit offenen Testfällen. Bei einem Fehler legt Claude ein Ticket an oder öffnet das zugehörige wieder.

---

> **Release Version 3 (Kono 2026-11-13):** Offene Blocker-Tests T-073–T-076, T-113 (drittes/viertes Loa), T-131, T-132 sowie die Log-Fälle T-077/T-118 werden nach dem Release nachgeholt; Spieler testen mit.

## Runde 1 – Nord-EK, Quel'Danas, Zul'Jarra, Mana (Stand 2026-10-30)

Tickets: VA-015, VA-006, VA-019. Lint vor Freigabe: 0 neue Fehler (2026-10-30). Zum Testen am besten als **Silvermoon** spielen.

### T-003 Stadt- und Hafenmarker sitzen sinnvoll

- **Schritte:** Auf der Karte heranzoomen bei Gilneas City, The Headlands, Scholomance, Northgate Woods (Hafen) und Seradane.

- **Erwartet:** Stadt, Farm, Mine, Holz und Hafen stehen jeweils im eigenen State, nicht im Wasser oder Gebirge. Northgate Woods hat einen Hafen an der Küste.

- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz: 2026-10-30, Kono: noch grafische Fehler, wird später genauer angesehen. Hängt mit fehlenden impassable-Bergprovinzen zusammen (VA-037). Offen.

## Runde 5 – Firmen und Charaktervorlagen aus replace_paths (Stand 2026-10-30)

Tickets: VA-002. Lint vor Freigabe: 0 neue Fehler (2026-10-30). Kann mit den offenen Tests aus Runde 1 laufen. `mod\warcraft` vorher **leeren** und neu befüllen: `common/character_templates/default_template.txt` ist gelöscht und darf dort nicht mehr liegen (sonst gibt es `default` doppelt).

### T-021 Charaktere: Lebensdauer und Religion

- **Schritte:** Kampagne als Silvermoon starten. Herrscher, Erben und zwei Interessengruppen-Anführer ansehen (Eigenschaften, Religion). Ein Jahr laufen lassen, einen neu erschienenen Charakter (Agitator, General oder neuer IG-Anführer) ansehen.

- **Erwartet:** Elfen tragen die Eigenschaft für 50.000 Jahre Lebensdauer, neue Charaktere ebenso. Charaktere der Hauptkultur haben die Staatsreligion. Keine Charaktere mit Erde-Namen oder Erde-Kulturen.

- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-022 Firmen: nur Basisfirmen

- **Schritte:** In derselben Kampagne den Reiter Firmen öffnen (mögliche Firmen).

- **Erwartet:** Nur allgemeine Basisfirmen (Fischerei, Holz, Textil …), keine historischen Firmen (Fiat, Suez, Škoda …).

- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

## Runde 6 – Nord- und Mittel-EK: Start-Gebäude aufgefüllt (Stand 2026-10-30)

Tickets: VA-029. Lint vor Freigabe: 0 neue Fehler (2026-10-30). Kann mit Runde 5 und den offenen Tests aus Runde 1 laufen. `mod\warcraft` neu befüllen.

### T-024 Nord-EK: Nahrung und Bevölkerung

- **Schritte:** Kampagne als Silvermoon starten. Undercity, Gilneas, Stratholme (Plaguelands) und Aerie Peak im Staatenfenster ansehen: Farmen, Ranches, Fischerei, Holz, Minen vorhanden? Markt von Silvermoon und Undercity ansehen (Getreide, Fleisch, Fisch). 5 Jahre laufen lassen, Bevölkerungsgrafik von Silvermoon, Undercity und Gilneas ansehen.

- **Erwartet:** Nord-EK-Staaten haben Nahrungs- und Rohstoffgebäude, Eisenminen nur wenige (14 Stufen in der Region). Nahrungsengpässe auf den Märkten deutlich kleiner als vorher (Getreide vorher −882 in Silvermoon). Bevölkerung in Nord-EK schrumpft nicht mehr dauerhaft (leichtes Auf und Ab ist normal). Andere Regionen hungern weiter, das ist erwartet (VA-029, nächste Regionen).

- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-026 Mittel-EK: Nahrung und Bevölkerung

- **Schritte:** In derselben Kampagne Ironforge, Gnomeregan, Grim Batol und Menethil (Sumpfland) im Staatenfenster ansehen. Nach 5 Jahren Bevölkerungsgrafik von Ironforge ansehen (vorher 10,7 → 4,59 Mio. in 7 Jahren).

- **Erwartet:** Mittel-EK-Staaten haben Farmen, Ranches, Holzfäller und Minen. Ironforge schrumpft nicht mehr dauerhaft. Vashj'ir hat bewusst noch Platzhalter-Gebäude (Roggen, Holz), siehe VA-029.

- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-027 Fischerei-Platzhalter im Binnenland entfernt (VA-029)

- **Schritte:** Kampagne starten. Ironforge (Binnenland) und Stormwind (Küste) im Staatenfenster öffnen, unter Ressourcen nachsehen.

- **Erwartet:** Ironforge hat keine Fischerei mehr als Ressource, Stormwind schon. Fenris Isle und Scholomance (Lordamere-See) haben weiter Fischerei. `error.log` ohne neue Zeilen aus `map_data/state_regions/` (Claude prüft mit T-025).

- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-028 Süd-EK: Nahrung und Länderprofile (VA-029)

- **Schritte:** In derselben Kampagne Stormwind, Booty Bay, Zul'Gurub und Redridge Canyons im Staatenfenster ansehen. Nach 5 Jahren Bevölkerungsgrafik von Stormwind und Booty Bay ansehen.

- **Erwartet:** Stormwind deutlich besser ausgebaut (Farmen, Holz, Ranches) als Gnoll- und Orkgebiete. Booty Bay mit Fischerei und Kaffee. Stormwind schrumpft nicht mehr dauerhaft. `error.log` ohne neue Fehler aus `common/history/buildings/28_south_eastern_kingdoms.txt` (Claude prüft mit T-025).

- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-029 Häfen und Ackerland (VA-029)

- **Schritte:** Kampagne starten. Stormwind, Ironforge (Coldridge Valley), Gnomeregan, Deadmines, Orgrimmar im Staatenfenster öffnen. Zul'Aman, Deathknell, The Bulwark, Aerie Peak ansehen. Nach 2 Jahren Food Security in Nord-EK erneut ansehen.

- **Erwartet:** Genannte States haben einen Hafen, die Länder haben Weltmarkt-Zugang. Mehr Ackerland in den fünf Nord-EK-States, Aerie Peak mit Ranch. Weniger Hunger in Zul'Aman, Deathknell, Bulwark, Aerie Peak. `error.log` ohne „must have invented Navigation“ und ohne neue Fehler aus `common/history/buildings/2*` (Claude).

- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-030 Pops gekürzt in Undercity, Scholomance, Shadowfang Keep (VA-024)

- **Schritte:** Kampagne starten, die drei States im Staatenfenster öffnen. Nach 2 Jahren Food Security und Lebensstandard ansehen.

- **Erwartet:** Undercity ~2,0 Mio., Scholomance ~0,6 Mio., Shadowfang Keep ~1,0 Mio. Pops. Weniger Hunger und Arbeitslose als vorher. Archerus unverändert 2,55 Mio.

- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-031 Farben der Strategic Regions (VA-042)

- **Schritte:** Kampagne starten, Kartenmodus „Strategische Regionen“ öffnen (bzw. die Ansicht, in der alles gelb war). Kalimdor, Eastern Kingdoms, Northrend und Pandaria ansehen.

- **Erwartet:** Jede Strategic Region hat eine eigene Farbe, nichts mehr einheitlich gelb. Nachbarregionen sind meist deutlich verschieden; sonst Kono meldet, welche, dann passt Claude einzeln an. `error.log` ohne neue Zeilen aus `common/strategic_regions/` (Claude).

- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-032 Kleidung statt Lumpen (VA-042)

- **Schritte:** Kampagne starten. Herrscher und Politiker von Stormwind, Ironforge, Silvermoon, Undercity, Orgrimmar und Thunder Bluff ansehen (Länderfenster, Interessengruppen). Außerdem ein Pop-Porträt in Stormwind und einen Murloc- oder Gnoll-Herrscher.

- **Erwartet:** Menschen, Zwerge, Gnome, Elfen, Worgen, Draenei, Untote, Goblins, Orks, Trolle und Tauren tragen europäische Kleidung (Mäntel, Uniformen, Herrscherkleidung), keine Lumpen mehr. Murlocs, Gnolle u. a. bleiben vorerst in Lumpen. Kono notiert, welche Völker anders aussehen sollen. `error.log` ohne Zeilen zu `va_clothes_triggers.txt` und ohne „unknown trigger“ (Claude).

- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-033 error.log: Kleidung, Kartenfarben, Gebäude Nord-EK (Claude)

- **Schritte:** Nach T-031 und T-032 Claude Bescheid geben.

- **Erwartet:** Keine Zeilen zu `va_clothes_triggers.txt`, `european_clothes_trigger` oder `common/strategic_regions/`. Kein „Both levels and ownerships are undefined“ mehr aus `common/history/buildings/26_north_eastern_kingdoms.txt`. Keine „should be in utf8-bom“-Meldungen mehr für Mod-Dateien.

- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz: Lauf 30.10. 17:50–17:52 (Repo = Mod-Ordner): nichts zu Kleidung oder Regionsfarben. Gefunden und behoben: 8 leere `add_ownership` in 26er Gebäuden (alt, schon im letzten Commit), fehlendes BOM in 70 Mod-Dateien (darunter die Strategic Regions). Nächster Lauf bestätigt die Fixes. Restbefunde → VA-043.

## Runde 15 – Wretched Schritt 2–4 (Stand 2026-11-03)

Ticket: VA-021. Lint vor Freigabe: 0 neue Fehler (2026-11-03). Neue Kampagne nötig (Charaktere und Sucht-Stufe kommen aus der Start-History).

### T-075 Führungslos und 20-Jahre-Ablauf (VA-021)
- **Schritte:** Alle drei Anführer per Kopfgeld töten (Konsole/Zeit). Getrennt: JE 20 Jahre ohne Lösung auslaufen lassen.
- **Erwartet:** Nach dem dritten: „The Wretched Fall Apart“, Wretched-Land gehört Silvermoon, Devastation 50 in den ehemaligen Wretched-States, Addicts nach Stufe, keine Legitimitätsstrafe, JE erledigt. Ablauf: 10 J. „Our Own Left Behind“ (Prestige −10 %).
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz: 2026-11-12, offen, braucht Felendren (T-074). 20-Jahre-Ablauf per Zeit ist mühsam, ggf. Konsole.

### T-076 Mana-Aufstand (VA-021)
- **Schritte:** Silvermoon (oder anderes Land mit Mana-Kultur und mindestens 2 States) lange in Mana-Entzug halten, Konsole `set_variable` geht nicht → Mana-Preis hoch lassen. Einmal mit, einmal ohne bestehende Wretched.
- **Erwartet:** Nach 12 Monaten „Hungry in the Streets“ (Notprogramm −50.000 und Zähler −6, oder „Crackdown on the Hungry“ 2 J.). Nach 24 Monaten ohne Wretched: „Rise of the Wretched“, ein Nicht-Hauptstadt-State wird Wretched-Land (Stufe 3), Kriegs-Play zur Annexion; bei Silvermoon startet „The Wretched“ neu. Mit Wretched: „Flight to the Ruins“, Radikale in der Hauptstadt, Bedrohung +30, Wretched-Sucht +1.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

## Runde 16 – error.log-Großputz (Stand 2026-11-03)

Ticket: VA-043 (mit VA-003, VA-026, VA-014, VA-007, VA-055). Lint vor Freigabe: 4 neue Fehler, alle Dubletten durch die Alt-Kopien, die Kono noch löschen muss (Liste in VA-043, 2026-11-03). Danach 0.

**Vorher (Kono):** die Dateien aus VA-043 „Von Kono zu löschen“ im Repo und in `mod\warcraft` löschen, `mod\warcraft` aus dem Repo neu befüllen (viele gelöschte Dateien, siehe ABLAUFPLAN „Erledigt“ 2026-11-03).

### T-081 error.log: Großputz (Claude)
- **Schritte:** Nach T-078 bis T-080 und T-082 Claude Bescheid geben.
- **Erwartet:** Keine Zeilen zu `geographic_region_*`, `Invalid database object 'je_*'`, `country_law_manager`, `building_type.cpp` (fehlende Loc alter Gebäude), `modifier_type_definition_database`, `VA_pandaria.txt`, `VA_northrend_state.txt`, `23_north_kalimdor.txt`, `va_outlands.txt` (Pops), `infection_events.txt`, `VA_gilneas_infection.txt`, `Invalid character` in Loc-Keys, `bg_*_WIP`, `00_code_on_actions.txt`/`political_movements`/`flag_definitions` aus dem Mod. Keine `fortification_graphics`-Zeilen (VA-060), kein `Invalid right side during comparison 's'` (`08_monuments`, `10_canals`, `00_power_bloc_names`, `03_pan_national_movements`; Spiel dafür mindestens ein halbes Jahr laufen lassen), kein `Invalid building`, kein `does not have a valid namespace`/`unknown random event`, kein `is orphaned` (außer `french_pretenders.6`), kein `has_template … Invalid database object` (Erde-Vorlagen), keine `Failed to find country` aus `government_types`, keine Zeilen zu `common/achievements/`, `owned_*_region_states`, `iberian_treaty_ports`, `is_afghan_nation`, `company_is_zaibatsu`, keine Zeilen zu `00_spanish_new_world_scripted_effects`, `00_the_grand_collapse_scripted_effects`, `00_victoria_great_game_scripted_effects`, keine Meldung zu doppelt definierten Effekten aus `va_earth_effects.txt`, kein `already has a journal entry of type je_mana_hunger`. Gesamtzahl der Einträge deutlich unter 9.598 (Stand 03.11.).
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

## Runde 17 – Provinz-Terrain Östliche Königreiche (Stand 2026-11-03)

Ticket: VA-051. `map_data/province_terrains.txt` (Regionen 26–28), neu `common/terrain/va_terrain.txt` und `localization/replace/english/va_terrain_l_english.yml`. Lint 26–28: 0 neue Fehler (2026-11-04). Vorher `mod\warcraft` mit dieser Datei aktualisieren. Vergleichsbild (links alt, rechts neu): `.claude/regionen/va_terrain_ek_vorschau.png`.

### T-083 Terrain in EK passt zur Karte (VA-051)
- **Schritte:** Kampagne starten, Kartenmodus „Gelände“ bzw. Provinz-Tooltip in Elwynn, Westfall, Dun Morogh, Sumpfland, Alterac, Gilneas ansehen; 1–2 States mit Farmen anklicken (State-Bild).
- **Erwartet:** Kein Absturz. Keine Tundra/Savanne mehr zufällig verstreut. Elwynn Wald, Dun Morogh Schnee, Sumpfland/Sümpfe des Elends Feuchtgebiet, Westfall Savanne, flache Täler Ebene, Gebirgsränder Gebirge, Ödland/Brennende Steppe Hügel. (2026-11-04 nachgebessert: deutlich mehr Hügel, Schlingendorntal Dschungel.) Farmland siehe T-085.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-084 Eigenes Terrain „Underwater“ in Vashj'ir (VA-051)
- **Schritte:** In Vashj'ir (z. B. Konsole `observe`, dann State Vashj'ir/Abyssal Breach) Provinz-Tooltip und State-Fenster ansehen; eine Armee dorthin schicken.
- **Erwartet:** Terrain heißt „Underwater (AI WRITTEN)“, State-Bild vorerst Feuchtgebiet (Platzhalter). Kein Absturz, Kampf funktioniert (schmale Front). error.log ohne Zeilen zu `va_underwater` oder `va_terrain.txt`.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-085 Farmland, Forst, Bergbau erscheinen in EK (VA-051)
- **Vorher:** `gfx/map/masks/mask_dynamic_farmland.png`, `mask_dynamic_forestry.png`, `mask_dynamic_mining.png` nach `mod\warcraft` kopieren.
- **Schritte:** Kampagne starten, in Elwynn, Westfall, Lordaeron (Tirisfal/Westliche Pestländer), Arathi heranzoomen; 5–10 Jahre laufen lassen bzw. per Konsole Farmen bauen.
- **Erwartet:** Felder (Bodentextur und Höfe/Windmühlen) erscheinen in Ebenen mit Farmen, schwächer in Hügeln, nicht in Gebirge, Schnee, Vashj'ir. Holzfäller zeigen Rodungen v. a. in Elwynn, Dämmerwald, Schlingendorntal; Minen Tagebau in Hügeln/Bergen nahe der Minen-Provinz. Keine Felder/Rodungen/Minen außerhalb von EK (andere Kontinente vorerst ohne). error.log: Warnung `terrain_manipulator.cpp … checksum no longer match` ist harmlos (Liste wird neu gebaut, verschwindet nach Speichern im Map-Editor).
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

## Runde 19 – Patch 1.15 (Stand 2026-11-06)

Ticket: VA-063. Lint alle Regionen: 0 neue Fehler (2026-11-06). Vorher nach `mod\warcraft` kopieren: `common/travel_network/naval_network.txt` (neu), `common/flag_definitions/00_flag_definitions.txt` (neu), neu erzeugt aus Vanilla 1.15: `common/achievements/*.txt`, `common/government_types/01_monarchies.txt`, `01_regencies.txt`, `01_social_monarchies.txt`, `05_council_republics.txt`, `common/political_movements/03_pan_national_movements.txt`, `common/power_bloc_names/00_power_bloc_names.txt`, `common/buildings/08_monuments.txt`, `10_canals.txt`.

### T-092 Flaggen ohne Erde-Abfragen (VA-063)
- **Schritte:** Kampagne starten, ein paar Monate laufen lassen; Flaggen von Stormwind, Silvermoon, Orgrimmar und einem kleinen Land ansehen. Wenn möglich eine Revolution auslösen oder ein Land kommunistisch machen (Konsole) und dessen Flagge ansehen.
- **Erwartet:** Flaggen wie vor dem Patch, Revolutionsflaggen funktionieren weiter. error.log ohne `00_flag_definitions.txt` (vorher 3.888 Zeilen `Invalid right side during comparison 's'`).
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz: 2026-11-06 error.log: 2 Zeilen übrig (Z. 294 `was_formed_from = HER`, Tag ohne `c:`, nur in Liste `AFG`, harmlos), sonst weg. Sichtprüfung der Flaggen steht aus.

### T-093 Marine-Grafik aus Vanilla (VA-063/VA-059)
- **Vorher:** in `mod\warcraft` den Ordner `gfx/map/spline_network/military_route_graphics/` löschen (im Repo gelöscht, alte Kopie von 2023; Vanilla heißt jetzt `route_graphics`).
- **Schritte:** Kampagne starten, Flotte bewegen und eine Armee per Straße/Bahn verlegen; Fahrzeuge auf den Routen ansehen.
- **Erwartet:** Schiffe, Wagen und Züge auf den Routen sichtbar. error.log ohne `03_naval_vehicles.txt` / `combat_unit_type_frigate`.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-095 JEs im neuen outcome-Format und neue Erde-Hüllen (VA-063)
- **Vorher:** nach `mod\warcraft` kopieren: `.metadata/metadata.json` (1.15.*), `common/journal_entries/` (ganzer Ordner: `VA_silvermoon.txt`, `va_dead_scar.txt`, `va_mana.txt`, `va_earth_je_stubs.txt`, neue leere `00_rlit_journal_entries.txt`, `08_*.txt`), `common/scripted_buttons/` (neu leer: `08_tsarpoints_buttons.txt`, `poland_buttons.txt`, `russia_civil_war_buttons.txt`), `common/company_types/00_companies_ip5.txt` (leer), `common/character_templates/` (neu leer: `country_abk/bko/mnl/pol/svn/tki.txt`, `easter egg templates.txt`; `va_earth_template_stubs.txt`), `events/` (neu leer: `rlit_cluster1_golden_age.txt`, `rlit_cluster2_crossroads.txt`, `russia_events/*.txt`; Ordner `va_earth_event_stubs/` komplett ersetzen), `common/geographic_regions/`. Lint alle Regionen: 0 neue Fehler.
- **Schritte:** Neue Kampagne als Silvermoon. Journal öffnen: Mana-Hunger, Deathholme, Zul'Aman, Korridor, Wretched, Todesschneise (nach `research quinine`). Konsole: `kill_country DEATHHOLME` o. ä. bzw. Ziel per Konsole erfüllen und sehen, ob das JE abschließt (Event `silvermoon_events.2`, Modifier). Ein paar Jahre laufen lassen.
- **Erwartet:** Alle JEs sichtbar mit Abschnitt „So erreichst du …“/„Bei Abschluss“ und Zeitlimit, wo vorher eins war. Abschluss löst Event und Modifier aus, abgeschlossene JEs stehen im Reiter „Abgeschlossen“. error.log ohne `Unexpected token: invalid`/`on_invalid`/`complete`, ohne Zeilen zu `va_earth_je_stubs.txt`; Gesamtzahl deutlich unter 4.300.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

## Runde 20 – Todesschneise ganz, Deathholme-Fluch (Stand 2026-11-06)

Ticket: VA-062. Lint 26: 0 neue Fehler. Nach `mod\warcraft` kopieren: `gfx/map/masks/mask_dynamic_mining.png`, `common/journal_entries/va_dead_scar.txt`, `common/scripted_buttons/va_dead_scar_buttons.txt`, `common/scripted_progress_bars/va_dead_scar_progress_bars.txt`, `common/scripted_effects/va_dead_scar_effects.txt`, `common/scripted_effects/va_quel_thalas_effects.txt`, `common/scripted_triggers/va_quel_thalas_triggers.txt`, `common/script_values/va_dead_scar_values.txt` (neu), `common/static_modifiers/va_quel_thalas_modifiers.txt`, `common/on_actions/va_on_actions_quel_thalas.txt`, `common/history/global/va_global_quel_thalas.txt`, `common/building_groups/va_building_groups.txt`, `localization/replace/english/va_dead_scar_regions_l_english.yml`. In `mod\warcraft` löschen: `gui/` (Test-Knopf). Neue Kampagne. Karte zeigt Änderungen erst nach Speichern/Laden.

### T-108 Ley Line Tap: Ausbaustufen (VA-019)
- **Vorher:** `common/buildings/va_mana_buildings.txt`, `common/production_methods/va_mana_production_methods.txt`, `common/production_method_groups/va_mana_production_method_groups.txt`, `localization/replace/english/va_mana_l_english.yml` nach `mod\warcraft`; neue Kampagne als Silvermoon.
- **Schritte:** Ley Line Tap in Sunwell öffnen: zwei Gruppen „Ley Line Focus“ und „Attunement“. Per Konsole `research atmospheric_engine`, `research empiricism`, `research electrical_generation`, dann umschalten und Tooltips lesen.
- **Erwartet:** Start mit Focus Crystals / No Attunement. Nach Forschung lassen sich Arcane Conduits, Runic Resonators und Arcane Sigils wählen; Mana-Ausstoß 12 → 24 → 36 (+6 mit Sigils; Nerf 2026-11-13, vorher 20/40/65/+15), Strom- und Papierbedarf erscheinen. Namen mit „(AI WRITTEN)“, keine Loc-Keys. error.log ohne Zeilen zu den drei Dateien.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-109 Rogue-Provinzen von Nord-Kalimdor-States gelöst (VA-031)
- **Vorher:** `map_data/state_regions/23_va_north_kalimdor.txt`, `common/history/states/VA_kalimdor_states.txt` nach `mod\warcraft`; neue Kampagne.
- **Schritte:** Spiel starten; Haufen im Südmeer ansehen und überfahren; Teldrassil- und Azuremyst-States öffnen (Marker, Bau-Menü Hafen bei Dolanaar); Wandering Isles unverändert?
- **Hubs (Test 2026-11-06):** Dolanaar city/mine/wood → xD950C5/xFA8A80/x2750DE, Gnarlpine Hold city/farm/mine → x3489FE/x7CC77F/x22103F (trockene, passierbare GNARLPINE_FURBOLG-Provinzen auf Teldrassil). Ergebnis Kono: weiterhin Hafen. Zusätzlich Strategieregion Teldrassil `capital_province` → xD950C5.
- **Erwartet:** Kein Absturz. Dolanaar und Gnarlpine Hold ohne Hafen (wie Shadowglen/Oracle Glade). error.log: Meldungen zu übrigen Hubs außerhalb ihres States, unzugeordneten Haufen-Provinzen und EXODAR/Nestlewood (Pops/Gebäude ohne State) sind erwartet; Rest notieren.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-110 Oracle Glade neu geteilt (VA-031)
- **Vorher:** Kono-Vorgabe 2026-11-06: 14 Provinzen im Süden (x3383E0 x8D801C x6703FD x8F553A x6849B4 xE35510 xAE038D x5CF8E8 x098E2F x577F5A, abgerundet mit x3FF213 xABDF84 xEC3DB7 x365308) an DARNASSUS, alle übrigen (auch die impassable) an BLOODFEATHER_HARPY. Pops/Gebäude wie zuvor: kal_dorei, Tee 2, Roggen 2 bei Darnassus; Harpyien, Holz, Roggen (Herrenhaus) bei Bloodfeather.
- **Schritte:** Neue Kampagne, Oracle Glade ansehen (Besitzgrenze, Pops, Gebäude beider Anteile); als Bloodfeather und als Darnassus Bau-Menü nach Hafen prüfen.
- **Erwartet:** Darnassus-Anteil im Süden wie gewünscht, keine fehlenden Provinzen, kein Hafen. error.log ohne neue Zeilen zu STATE_ORACLE_GLADE.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

## Runde 21 – Amani-Reihe V1 (Stand 2026-11-10)

Ticket: VA-022. Lint vor Freigabe: 0 neue Fehler (2026-11-10).

### T-113 Loa-Rituale (VA-022)
- **Vorher:** Spielstand aus T-111.
- **Schritte:** Ritual Akil'zon starten (−25.000, Modifier Ritual of Malacrass), andere Ritual-Schalter müssen gesperrt sein. 24 Monate laufen lassen → Event „The Shrine of the Eagle“, „Bind“ wählen. Zwei weitere Loa binden.
- **Erwartet:** Nach jedem Ritual Balken wieder 0, Bonus-Modifier dauerhaft, Priester-IG mit Loa Defiled bzw. Loa Honored. Nach der dritten Bindung Event „The Loa Turn Away“ (einmalig). Nach dem vierten Loa Event „The Four Have Answered“, JE erfüllt.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz: 2026-11-12, Kono: Schalter −100 Autorität und −25.000, Modifier da; Schrein-Event mit Binden/Ehren; KI startet Rituale bei genug Geld und ehrt. Nicht bis zum vierten Loa gespielt („The Loa Turn Away“, „The Four Have Answered“ offen). Vorher: −25 zu billig → −100.

### T-131 Nachtest Zul'Jarra-Balance und Korridor-Abbruch (VA-022, VA-047)
- **Schritte:** (1) Als Zul'Jarra „Summon the Shadowpine“ drücken, Datum notieren. (2) Schatzjäger: `event amani_treasure_events.1`, „Their heads go on the wall“. (3) Tranquillien mit Zul'Jarra erobern (Rache-JE) oder per Konsole an ein fremdes Land geben, einen Monat warten, als Silvermoon (`play SILVERMOON`) ins Journal sehen.
- **Erwartet:** (1) −50.000 sofort, Modifier „Summons to the Shadowpine“ mit Autorität −50, Balken bis 36, Eingliederung erst nach 36 Friedensmonaten (Datum prüfen; falls schneller, Claude Bescheid geben). (2) Modifier „Trespassers Executed“ mit Autorität +75 für 5 Jahre. (3) „The Road to Tranquillien“ ist verschwunden, Logistik-Modifier weg.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

## Runde 22 – Quel'Thalas: Bevölkerung und Figuren (Stand 2026-11-10)

Tickets: VA-049, VA-024, VA-016, VA-066, VA-021. Lint vor Freigabe: 0 neue Fehler (2026-11-10, `--regions 26`).

### T-120 Figuren-Boni in Silvermoon-JEs (VA-066)
- **Schritte:** Kampagne als Silvermoon. Korridor-Etappe starten und Balken-Tooltip lesen. Wretched-Kopfgeld-Schalter und Heilungs-Schalter lesen. Ritual Site an der Todesschneise starten, Länder-Modifier ansehen. Gegenprobe: Halduron bzw. Liadrin per Konsole töten oder entlassen, Monat abwarten. Deathholme-Abschluss per Konsole `event silvermoon_events.2`.
- **Erwartet:** Korridor-Balken +1,2 je Monat mit Zeile „Halduron Brightwing leads the Farstriders (AI WRITTEN)“, Etappe nach 15 Monaten. Schalter-Texte nennen Halduron (Kopfgeld +10 %) und Rommath (Rückfall erst nach 5 Monaten). Mit Ritual Site und Liadrin Modifier „Blood Knight Wardens (AI WRITTEN)“ mit Bürokratie +10; ohne Liadrin oder ohne Ritual verschwindet er im Folgemonat. Deathholme-Text nennt Dar'Khan, Auriferous und Mavren.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-129 Horde und Allianz bleiben zusammen (VA-065)
- **Schritte:** Neue Kampagne (z. B. als Silvermoon). Zum Start: Rang von Orgrimmar, Prestige-Tooltip (Modifier „Seat of the Warchief (AI WRITTEN)“ +30), Machtblock-Fenster Horde und Allianz (Leverage je Mitglied), Diplomatie: Verteidigungspakte „Pact of the Horde/Alliance (AI WRITTEN)“. Dann 1–2 Jahre laufen lassen.
- **Erwartet:** Orgrimmar Major Power (rund 70 Prestige), Horde wird nicht aufgelöst. Leverage-Vorteil bei allen Mitgliedern deutlich über 30, Pakte Orgrimmar ↔ Thunder Bluff/Silvermoon/Undercity/Darkspear und Stormwind ↔ Darnassus/Gnomeregan/Ironforge/Exodar mit 20 Jahren Bindung. Nach 1–2 Jahren alle Mitglieder noch drin. error.log ohne Zeilen zu `00_historical_treaties.txt`, `00_power_blocs.txt`, `va_power_bloc_modifiers.txt`, `va_warchief_of_the_horde`, `va_power_blocs_l_english.yml`.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

## Runde 24 – Gilneas: Worgen-Fluch und Paranoia (Stand 2026-11-15)

Ticket: VA-076. Lint vor Freigabe: 0 neue Fehler (2026-11-15).

### T-138 Fluch-JE beim Start (VA-076)
- **Schritte:** Als `GILNEAS` starten, Journal öffnen, Karten-Modus des JE „The Worgen Curse“ einschalten.
- **Erwartet:** JE „The Worgen Curse (AI WRITTEN)“ angepinnt mit Status „Rumours“ und zwei roten Balken (Ausbreitung, Paranoia). Karte: Gilneas City orange („The curse is spreading here“), übrige Gilneas-States grau. Modifier „Paranoia: Rumours (AI WRITTEN)“ am Land (Landbesitzer +5 %).
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-139 Ausbreitung und Worgen (VA-076)
- **Schritte:** 15–16 Monate laufen lassen (oder schnell vorspulen), dabei Gilneas City und die Pops (Kulturen) ansehen.
- **Erwartet:** Ausbreitungs-Balken steigt monatlich um 1 bis 15. In Gilneas City wächst `alpha_pack` auf etwa 40 %. Danach ist Gilneas City rot, ein Nachbar-State orange, Balken wieder bei 0.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-140 Paranoia-Stufen (VA-076)
- **Schritte:** Paranoia-Balken und Status über die Zeit beobachten; zum Beschleunigen Konsole `effect = { c:GILNEAS = { change_variable = { name = va_gilneas_paranoia_events add = 50 } } }`, einen Monat warten.
- **Erwartet:** Balken springt entsprechend; ab 33 Status „Fear“ und Modifier „Paranoia: Fear“, ab 66 „Witch Hunt“. Immer nur ein Paranoia-Modifier aktiv.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-141 error.log: Worgen-Fluch (Claude)
- **Schritte:** Nach T-138 bis T-140 Claude Bescheid geben.
- **Erwartet:** Keine Zeilen zu `va_gilneas_curse.txt`, `je_gilneas_curse`, `va_gilneas_curse_effects.txt`, `va_gilneas_curse_values.txt`, `va_gilneas_curse_triggers.txt`, `va_gilneas_curse_bars.txt`, `va_gilneas_colors.txt`, `va_gilneas_modifiers.txt`, `va_global_gilneas.txt`, `va_gilneas_l_english.yml`, `change_pop_culture`, `set_bar_progress`; „set but never used“ nur noch für `va_gilneas_crowley_imprisoned`, `va_gilneas_northgate_cannons`, `va_gilneas_curse_states`.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

## Runde 25 – Gilneas: Fraktionen Greymane, Godfrey, Crowley (Stand 2026-11-30)

Ticket: VA-077. Lint vor Freigabe: 0 neue Fehler (2026-11-30). Kann zusammen mit Runde 24 gespielt werden.

### T-142 Fraktions-JE beim Start (VA-077)
- **Schritte:** Als `GILNEAS` starten, Journal öffnen, JE „A Kingdom Divided“ ansehen, über die Balken fahren.
- **Erwartet:** JE „A Kingdom Divided (AI WRITTEN)“ angepinnt, drei Balken: Greymane 50, Godfrey 40, Crowley 20, jeweils mit Faktorenliste (Häkchen/leere Kästchen, Texte mit „(AI WRITTEN)“). Status „The Crown holds“. Drei Schalter sichtbar.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-143 Schalter (VA-077)
- **Schritte:** Nacheinander „Royal Decree“, „Call a Hunt“, „Hear the Northgate Petition“ drücken; Tooltips vorher lesen.
- **Erwartet:** Balken springen wie im Tooltip (+10/−5), Paranoia-Balken im Fluch-JE ändert sich nach einem Monat um ±5, Jagd drängt den Ausbreitungs-Balken um 3 zurück. Landbesitzer bekommen „Slighted Nobility“ bzw. „Muttering Lords“. Danach je Schalter ein Jahr Abklingzeit.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-144 Balkenverlauf und Events (VA-077)
- **Schritte:** 2–3 Jahre laufen lassen, Balken und Status beobachten; Events zum Beschleunigen per Konsole `event gilneas_faction_events.1` (ebenso `.2`, `.3`).
- **Erwartet:** Balken bewegen sich monatlich (Godfrey holt vermutlich auf), Status wechselt, wenn eine andere Fraktion führt. Gut ein Event pro Jahr (Bauernklagen, Adelsforderungen, Hofintrigen), Optionen wirken wie im Tooltip. Ob das Tempo passt, notieren.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-145 error.log: Fraktionen (Claude)
- **Schritte:** Nach T-142 bis T-144 Claude Bescheid geben.
- **Erwartet:** Keine Zeilen zu `va_gilneas_factions.txt`, `je_gilneas_factions`, `va_gilneas_faction_bars.txt`, `va_gilneas_faction_buttons.txt`, `va_gilneas_faction_effects.txt`, `va_gilneas_faction_triggers.txt`, `va_gilneas_faction_events.txt`, `gilneas_faction_events`, `progress_condition`, `scripted_bar_progress`, `add_progress`, `ig_clout`; „never set“ nur für die Platzhalter `va_gilneas_greymane_bitten`, `va_gilneas_crowley_greymane_pact`, `va_gilneas_night_elves_arrived`.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

## Runde 26 – Vashj'ir: neue Länder und Kolonisierungssperre (Stand 2026-12-01)

Tickets: VA-084, VA-030. Lint vor Freigabe: 0 neue Fehler (2026-12-01). Hintergründe im Ticket VA-084.

### T-146 Länder und Pops beim Start (VA-084)
- **Schritte:** Neues Spiel, Kartenmodus Länder über Vashj'ir, States anklicken.
- **Erwartet:** Vashj'ir (6 States, Naga), Court of Tides auf Abyssal Breach, Makrura auf Promontory Point und Bielaran Ridge, Faceless Ones auf L'Ghorek und Korthun's End (dezentral). Gilgoblins in Smuggler's Scar und Gnaw's Boneyard, Gilgoblin-Sklaven in Immortal Coil.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-147 Kolonisierungssperre (VA-084)
- **Schritte:** Als Stormwind (oder ein anderes Land mit Kolonialgesetz) die Makrura- und Gesichtslosen-States ansehen; danach als Vashj'ir.
- **Erwartet:** Für Stormwind nicht kolonisierbar (Tooltip nennt Deep-Sea Diving bzw. Submarines). Vashj'ir kann die Makrura-States kolonisieren, die Gesichtslosen nicht. Zu Spielbeginn setzt niemand dort Kolonien.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-148 Hubs und schimmernde Grotte (VA-030)
- **Schritte:** Stadt-, Hafen- und Ressourcenmarker in Vashj'ir ansehen, Grotte anklicken.
- **Erwartet:** Marker liegen in ihren States; die Grotte hat keinen Hafen und keine Fischerei. Bielaran Ridge: Farm-Marker heißt „Beth'mora Ridge“ (Kono). Bekannt bis zur Anker-Korrektur im Map-Editor (VA-084): Häfen von Abyssal Breach, Vashj'ir, Korthun's End, Gnaw's Boneyard und L'Ghorek können falsch sitzen. Südwestlich im Meer (x 4858–4942, y 3057–3113) können weiße Punkte stehen, solange die geparkten Provinzen nicht gelöscht sind.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-149 error.log: Vashj'ir (Claude)
- **Schritte:** Nach T-146 bis T-148 Claude Bescheid geben.
- **Erwartet:** Keine Zeilen zu `va_vashjir_cultures.txt`, `gilgoblin`, `makrura`, `faceless`, `TIDAL_COURT`, `MAKRURA_`, `FACELESS_ONES`, `va_state_trait_`, `va_deep_sea_diving`, `law_slave_trade` bei Vashj'ir, `STATE_SHIMMERING_GROTTO`.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

## Runde 27 – Vashj'ir: Unterwasser-Ressourcen und Perlen (Stand 2026-12-01)

Ticket: VA-085. Lint vor Freigabe: 0 neue Fehler (2026-12-01). Kann mit Runde 26 gespielt werden.

### T-150 Subsistenz und Bauern (VA-085)
- **Schritte:** Neues Spiel, State Vashj'ir und Grotte öffnen, Gebäudeliste und Arbeitslose ansehen.
- **Erwartet:** Subsistenzgebäude heißt „Kelp Gardens“, Bauern arbeiten dort; kaum Arbeitslose. Seetangfelder, Muschelzucht und Tangwald stehen als Start-Gebäude.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-151 Ressourcen und Bauliste (VA-085)
- **Schritte:** Im State-Fenster die Ressourcen der Vashj'ir-States ansehen, Bauliste öffnen.
- **Erwartet:** Ackerland mit Seetangfeldern und Muschelzucht; Perlenbänke, Korallenriffe, Tangwald, Krakenjagd, Schwefel je nach State baubar; kein Roggen, keine Ranch, kein Holzfäller, kein Walfang.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-152 Perlen am Markt (VA-085)
- **Schritte:** Perlenbank bauen, ein paar Monate laufen lassen, Markt von Vashj'ir ansehen.
- **Erwartet:** Gut „Pearls“ mit rotem Platzhalter-Symbol (gewollt, VA-027), wird verkauft und von wohlhabenden Pops als Luxusgut gekauft.
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-153 error.log: Vashj'ir-Ressourcen (Claude)
- **Schritte:** Nach T-150 bis T-152 Claude Bescheid geben.
- **Erwartet:** Keine Zeilen zu `va_vashjir_buildings.txt`, `va_vashjir_production_method`, `va_vashjir_modifier_types.txt`, `pearls`, `kelp`, `shellfish`, `coral_reef`, `pearl_beds`, `kraken_hunt`, `popneed_luxury_items`. Erlaubt: Meldungen zu fehlenden Bildern der neuen Gebäude, Perlen, Tech und Traits (gewollt, VA-027).
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

## Runde 28 – Fehlende Bilder sichtbar (Stand 2026-12-01)

Ticket: VA-027. Lint vor Freigabe: 0 neue Fehler (2026-12-01).

### T-155 State-Bild Unterwasser (VA-027)
- **Schritte:** State-Fenster eines Vashj'ir-States öffnen.
- **Erwartet:** Bild zeigt die Unterwasser-Ruinen mit Schiffswrack, nicht verzerrt, kein rotes Symbol. Keine Vögel (Effekt entfernt, Kono-Fund 2026-12-01).
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:

### T-154 Rote Platzhalter statt Ersatzbilder (VA-027)
- **Schritte:** Spiel starten; Silvermoon-/Amani-/Gilneas-JEs, ein Event (z. B. Konsole `event wretched_events.1`), Mana-Gebäude, Modifier und State-Fenster Vashj'ir bzw. Todesschneise ansehen.
- **Erwartet:** Spiel lädt; an allen Stellen rotes Symbol bzw. leeres Event-Bild statt Vanilla-Bild. Das error.log meldet fehlende Bilder, aber keinen Absturz und keine Script-Fehler (Claude wertet aus).
- **Ergebnis:** [ ] OK  [ ] Fehler – Notiz:
