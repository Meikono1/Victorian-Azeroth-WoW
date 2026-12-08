# VA-086: Ressourcen der State Regions ins 1.13-Format umstellen

- **Status:** offen
- **Typ:** bug
- **Priorität:** hoch
- **Erstellt:** 2026-12-01

## Beschreibung

Seit 1.13 nennen `arable_resources`, `capped_resources` und `resource.type` Gebäude (`building_iron_mine`), nicht Gebäudegruppen (`bg_iron_mining`). Vanilla führt die `bg_…`-Gruppen nur noch als „LEGACY BUILDING GROUPS … not actually used“ (`common/building_groups/00_building_groups.txt`). Nord-EK (26) ist umgestellt (VA-015), Vashj'ir (27) seit VA-085. Gefunden bei VA-085.

## Stand

- 2026-12-01: Zählung alter Einträge je Datei: 21: 336, 22: 250, 23: 307, 24: 220, 25: 193, 27: 223 (ohne Vashj'ir), 28: 183, 29: 319, 30: 294, 31: 267, 32–35: je 4.

## Offen

1. Im Spiel prüfen, ob `bg_…`-Ressourcen noch wirken (State-Fenster einer alten Region: werden Farmen/Minen als Ressource angezeigt?).
2. Umstellen wie VA-015 (Zuordnung über `building_group` des geladenen Gebäudebestands, Sonderfälle Weinberg/Goldfeld), Region für Region mit Probelauf; `va_check_states.py` meldet die alten Einträge.

## Notizen

- Werkzeuge lesen beide Formate (`va_terrain.load_states`, `va_fill_buildings.py`).
