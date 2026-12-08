# VA-085: Vashj'ir – Unterwasser-Ressourcen, Perlen, eigene Gebäude

- **Status:** wartet (Spieltest)
- **Typ:** content
- **Priorität:** mittel
- **Erstellt:** 2026-12-01

## Beschreibung

Vashj'ir bekommt statt der Platzhalter (Roggen, Ranch, Holz) eigene Unterwasser-Ressourcen. Auswahl Kono 2026-12-01: Seetang als Subsistenz, Perlen als neues Luxusgut, Tangwälder statt Holzfäller, Muschel- und Krebszucht, Schwefel, Korallen (Farbstoff), Seeseide, Krakenjagd statt Walfang. Nicht dabei: Leviathanjagd, Schiffswracks, Ruinen, Gezeiten-Essenz, Leere-Relikte. Ideenliste und Vorbild Realms of Exether in VA-030.

## Stand

- 2026-12-01 (Claude), Lint 0 neue Fehler, Testfälle T-150 bis T-153 (Runde 27):
  - Gut `pearls` (Luxus, Kosten 60, wie Porzellan) in `common/goods/va_goods.txt`, Nachfrage per `INJECT:popneed_luxury_items` in `common/pop_needs/va_pop_needs.txt` (Gewicht 0,5, höchstens 25 % wie Seide).
  - Gebäude in `common/buildings/va_vashjir_buildings.txt`: `building_subsistence_kelp_gardens` (Subsistenz, 5.000 Bauern je Stufe, Seetang = Getreide plus Fisch), `building_kelp_farm` (Acker, PMs der Roggenfarm), `building_shellfish_farm` (Acker statt Ranch, Fisch; Zusatzgruppe Seeseide → Seide), `building_kelp_forest` (statt Holzfäller, PMs des Holzfällerlagers), `building_pearl_beds` (Perlen), `building_coral_reef` (Farbstoff), `building_kraken_hunt` (statt Walfang, PMs der Walfangstation). PMGs/PMs in `va_vashjir_production_method_groups.txt`/`va_vashjir_production_methods.txt`, Modifier-Typen in `va_vashjir_modifier_types.txt`, Loc in `va_vashjir_l_english.yml`.
  - State Regions (27): alle 11 Vashj'ir-States mit Subsistenz Seetanggärten, Ackerland nach Bauern (Vashj'ir 90, Grotte 70, Immortal 55, Nespirah 50, Gnaw's 30, Smuggler's 25, Abyssal 25, Bielaran 20, Promontory 15, Gesichtslose je 10), Acker `building_kelp_farm` und `building_shellfish_farm`, Ressourcen im 1.13-Format (`building_…`). Fisch 20–30 an der Küste, Perlen und Korallen bei Naga-Kern und Makrura, Krakenjagd Gnaw's/Bielaran/Korthun, Schwefel Abyssal/Gesichtslose, Eisen/Blei in der Tiefe, kein Holz mehr.
  - Start-Gebäude: Roggen → Seetangfelder, Ranch → Muschelzucht, Holzfäller → Tangwald.

## Offen

1. Spieltest Runde 27 (T-150 bis T-153).
2. Werte (Ausstoß, Ackerland, Deckel) nach dem Test mit Kono abstimmen.
3. Eigene Icons (VA-027).

## Notizen

- Die Ressourcen-Liste der State Region steuert, wo die Gebäude baubar sind; darum haben die neuen Gebäude kein `potential` (Fischerei ohne Küste wäre über eine eigene Fischerei mit Gruppe `bg_fishing` möglich, Muster Realms of Exether).
- Perlenbänke, Korallen und Krakenjagd brauchen keine Küste; Fischkai und Walfang (Vanilla) weiter nur an der Küste.
