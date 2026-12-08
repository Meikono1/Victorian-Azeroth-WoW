# VA-030: Vashj'ir – Provinzen neu zeichnen und Ressourcen setzen

- **Status:** offen
- **Typ:** grafik
- **Priorität:** mittel
- **Erstellt:** 2026-10-30

## Beschreibung

Vashj'ir (Region 27, Besitzer `VASHJ_IR`, Naga) hat laut Kono dasselbe Provinzproblem wie andere Kartenteile und muss neu gezeichnet werden. Danach Ressourcen und Start-Gebäude passend zur Lore setzen (Unterwasser-Reich).

Stand 2026-10-30 (Analyse Claude):

| State | Provinzen | Pixel | Lage (x / y) |
|---|---|---|---|
| ABYSSAL_BREACH | 173 | 32.369 | 5131–5344 / 2365–2602 |
| SHIMMERING_GROTTO | 148 | 25.349 | 5320–5509 / 2373–2601 |
| L_GHOREK | 137 | 19.783 | 4946–5132 / 2541–2726 |
| NESPIRAH | 114 | 20.111 | 5332–5534 / 2564–2701 |
| KORTHUNS_END | 104 | 16.232 | 5074–5247 / 2586–2725 |
| VASHJ_IR | 95 | 16.859 | 5227–5353 / 2555–2759 |
| PROMONTORY_POINT | 74 | 10.901 | 5058–5173 / 2448–2579 |
| GNAWS_BONEYARD | 71 | 12.760 | 5464–5586 / 2402–2569 |
| BIELARAN_RIDGE | 70 | 13.197 | 5350–5523 / 2683–2791 |
| IMMORTAL_COIL | 67 | 9.111 | 5362–5518 / 2310–2415 |
| SMUGGLERS_SCAR | 56 | 7.916 | 5441–5565 / 2332–2439 |

- Alle 11 States haben identische Platzhalter-Ressourcen (`arable_land = 30`, Roggen, Ranch, Eisen 36, Blei 18, Holz 23, Fisch 11) und je 1 Mio. Pops.
- Seit VA-029 (Mittel-EK) stehen dort Platzhalter-Gebäude (je Roggen 3, Ranch 1, Fischerei 1, Holz 1), damit die Pops nicht hungern.

## Vorgehen

1. Kono zeichnet die Provinzen neu (Ingame-Map-Editor schreibt nach `mod\warcraft`, danach ins Repo zurückholen).
2. Claude prüft mit `va_check_states.py 27` (Hubs, Provinzen, Nachbarschaft).
3. Ressourcen nach Lore: Vorschlag Fisch/Walfang als Hauptnahrung, wenig Ackerland, keine Holzfäller; Kono entscheidet.
4. Gebäude neu: `va_fill_buildings.py 27`, vorher die Platzhalter-Gebäude in `common/history/buildings/27_center_eastern_kingdoms.txt` für Vashj'ir entfernen.

## Notizen

### 2026-10-30 – Spieltest Kono (annex all)

- Nazjatar (Naga in Vashj'ir) hungert weiterhin.
- Kono: Die Region ist besonders fischreich und soll **einzigartige Gebäude** bekommen. Fischerei hier also eigens gestalten (z. B. eigenes Naga-Fischerei-/Seetang-Gebäude), nicht nur Vanilla-Fischkai. Bis dahin sind die Platzhalter-Gebäude der einzige Schutz vor dem Verhungern.

- 2026-11-30: Länderaufteilung nach Lore-Orten geplant (VA-084, `ablauf/vashjir.md`, Bild `regionen/va_vashjir_vorschlag.png`). Die 11 States bleiben wie sie sind (Kono); Länder bekommen ganze States. Die Ressourcen hier gelten weiter.
- 2026-12-01 (später): Kono hat Exklaven, Streupixel und State-Listen bereinigt. Claude hat 23 Hubs auf echte Provinzen gesetzt (Liste im Probelauf des Hub-Skripts, Stand im Diff von `27_va_center_eastern_kingdoms.txt`), Hafen, `naval_exit_id` und `bg_fishing` der Grotte entfernt und die Vashj'ir-History nur mit echten Provinzen neu geschrieben (VA-084). **Noch offen:** die 375 geparkten Provinzen stehen weiter als Farbe in `provinces.png` (x 4858–4942, y 3057–3113) und in `province_terrains.txt`; vollständig löschen, sobald Kono `provinces.png` freigibt. Ressourcen sind weiter Platzhalter.
- 2026-12-01 – Kono hat `provinces.png` neu gezeichnet (Prüfung Claude): Es gibt keine neuen oder verlorenen Farben, und die State-Dateien sind unverändert (nur Zeilenenden). Die States sind jetzt sauber und zusammenhängend; Shimmering Grotto ist umschlossen. Offen:
  1. **375 Vashj'ir-Provinzen sind „geparkt“**: 3–6 Pixel große Punkte im Meer bei x 4858–4942, y 3057–3113. Echte Provinzen je State: Abyssal 99, Shimmering 81, L'Ghorek 85, Nespirah 73, Korthun 55, Vashj'ir 79, Promontory 48, Gnaw 48, Bielaran 70 (62 + Exklave), Immortal Coil 67, Smuggler's 29. Sie müssen vollständig gelöscht werden (Farbe und alle Referenzen, Skill `va-karte`).
  2. **Hubs auf geparkten Provinzen** (neu setzen): Shimmering alle fünf, Abyssal city/mine/wood/port, Smuggler's mine/wood/port, Gnaw city/farm, Nespirah city/mine/wood, Korthun wood, L'Ghorek mine/port, Promontory city/wood/port.
  3. **Zwei Exklaven** neben Immortal Coil, vermutlich für Immortal Coil gedacht: `VASHJ_IR` x09E013 x1D70D6 x606670 x831B22 xA584D8 xB0EFE1 xDEE349 xF34906 xF75F57; `BIELARAN_RIDGE` x020E48 x06F5C3 x0FB42B xB79E15 xB872F2 xC731FB xD3A673 xEDA7AA.
  4. Einzelne Streupixel (je 1 px, nur über Eck mit der eigenen Provinz verbunden), Pixel x/y in `provinces.png`: x9A16B8 5371/2448, x5A1FD1 4980/2691, x3C89DD 5478/2569, x4B8CE6 5528/2610, x1F2D6C 5292/2722, x411551 5507/2479, x03B4B2 5466/2332.
- 2026-11-30: Shimmering Grotto ist nach dem Neuzeichnen evtl. ganz von anderen States umschlossen. Ohne Meeresnachbarn gibt es keinen Hafen und auch keinen Vanilla-Fischkai bzw. keine Walfangstation (`potential = { is_sea_adjacent = yes }`). Der Markt läuft dann über Land zur Hauptstadt. Dann `port`-Hub und `naval_exit_id` aus der State-Region und Hafen/Fischkai aus der Gebäude-History entfernen. Nahrung kommt über das eigene Naga-Fischerei-Gebäude, das ohne Küste baubar sein soll (z. B. `potential` über Terrain `va_underwater`). Kono entscheidet beim Zeichnen.
- 2026-10-30 (Kono): Vashj'ir zeichnet Kono selbst neu. Ohne Gebirge und Gelände geht das schnell, es läuft nebenbei zu Kalimdor (VA-038).

### 2026-12-01 – Ressourcen nach Lore (Ideen, Kono entscheidet)

- Werte-Vorschlag angenommen (Kono): Fisch 20–30 je Küsten-State (Makrura-Riffe oben), Ackerland 10–15 (Grotte mehr), Holz fast weg, Eisen/Blei in der Tiefe (Abyssal Breach, Gesichtslose), Walfang in 1–2 äußeren States (Gnaw's, Bielaran).
- Statt Reis eigene Gebäude (Kono unsicher bei Reis): Seetang-Farm in eigener Gruppe `bg_kelp_farms` als Acker-Ressource; Unterwasser-Subsistenz `building_subsistence_kelp_gardens` (Gruppe `bg_subsistence_agriculture`) als `subsistence_building` aller Vashj'ir-States.
- Neue Ressource **Perlen** (neues Gut, Luxus; Kono). Weitere Ideen: Tangwälder statt Holzfäller (Gruppe `bg_logging`, liefert Holz), Muschel-/Krebszucht der Makrura (statt Ranch), Schiffswracks bergen (Werkzeug/Eisen/Gold, Lore: versunkene Flotten bei Smuggler's Scar), Schwefelschlote an der Abyssal Maw, Seeseide aus Muschelfäden (Gut Seide), Korallen (Farbstoff), Highborne-Ruinen bergen (Gold, Kunst), Leviathan-/Krakenjagd statt Walfang (Öl). Gezeiten-Essenz der Elementare könnte Mana (VA-019) liefern; Leere-Relikte der Gesichtslosen später als Event-Gut.
- Vorbild neben Vanilla: Mod „Realms of Exether“ (Workshop 3279217222, nur lesen): `common/buildings/12_roe_subsistence.txt` (`building_subsistence_lichen_farms`), `09_roe_misc_resource.txt` (`building_underground_wharf`: Gruppe `bg_fishing` mit eigenem `potential`, also Fisch ohne Küste; `building_wishstone_reef`, `building_ship_graveyard` mit neuen Gütern), `common/goods/roe_goods.txt`. Eigenes Gut im Mod bisher nur `mana` (`common/goods/va_goods.txt`, VA-019) als Muster für Perlen.
