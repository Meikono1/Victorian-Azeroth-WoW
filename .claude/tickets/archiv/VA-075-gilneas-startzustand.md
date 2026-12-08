# VA-075: Gilneas – Startzustand (Mauer, Gesetze, Crowley im Kerker)

- **Status:** erledigt
- **Typ:** content
- **Priorität:** hoch
- **Erstellt:** 2026-11-14

## Beschreibung

Teil des Sammeltickets VA-007 (Gilneas). Ablauf und Entscheidungen: [../ablauf/gilneas.md](../../ablauf/gilneas.md). Abschnitte „Ausgangslage im Mod“ und „Startzustand“.

- Eigenes Gesetz `va_law_greymane_wall` (`parent = law_isolationism`, Vorbild Vanilla `law_sakoku`), bis zum Mauerfall gesperrt; Migration `law_closed_borders`; übrige Startgesetze nach Vorbild Japan (`jap - japan.txt`) prüfen.
- Passiver Zustand „Hinter dem Greymane-Wall“ (Abwehr +, kein Handel), Vorbild `je_sakoku` (`07_sakoku.txt`).
- Crowley im Kerker (Stoneward Prison), Groll von `ig_rural_folk`, Variable für die versteckten Northgate-Kanonen.
- Alter Platzhalter `je_infected_gilnean` und seine Loc raus (wird durch `je_gilneas_curse`, VA-076, ersetzt).
- Charakter-Vorlagen Genn, Liam, Crowley, Godfrey, Krennan (Belysra mit VA-078).

## Stand (2026-11-14, gescriptet)

- Gesetz `va_law_greymane_wall` (`common/laws/va_gilneas_laws.txt`): Gruppe Handelspolitik, `parent = law_isolationism`, nur sichtbar solange aktiv, nie vom Spieler einführbar. Modifier (Vorschlag): Autorität +50 %, Einfluss −50 %, Tech-Verbreitung −20 %, Handelskapazität −100 %, keine Handelszentren, Hebel-/Separatismus-Widerstand, keine aggressiven Spiele, Abwehr +25 %. `on_deactivate`: Closed Borders → Migration Controls (wie `law_sakoku`).
- Sperre der übrigen Handels- und Migrationsgesetze per `INJECT:` eines `can_enact` (`va_gilneas_law_locks.txt`), weil sie in 1.15 kein eigenes `can_enact` haben. Migration mitgesperrt wie bei Sakoku (Vorschlag).
- History `GILNEAS`: Mauer statt Protektionismus, `law_closed_borders`; Wirtschaftssystem bleibt `law_traditionalism` aus `effect_starting_politics_traditional`, übrige Gesetze unverändert (Pächter, Zensur, lokale Polizei passen schon zu Japan).
- JE `je_gilneas_greymane_wall` (`va_gilneas_wall.txt`, Vorbild `je_sakoku`), gestartet in `common/history/global/va_global_gilneas.txt`; Ausgang „Mauer gefallen“ mit `# TODO` für VA-082.
- Global-Start: Variablen `va_gilneas_crowley_imprisoned`, `va_gilneas_northgate_cannons`; Modifier `va_gilneas_northgate_grudge` auf `ig_rural_folk` (`va_gilneas_modifiers.txt`).
- Figuren `va_gil_vincent_godfrey` (IG-Führer Landbesitzer), `va_gil_krennan_aranas` (IG-Führer Intelligenzija) zum Start; Vorlage `va_gil_darius_crowley` (Agitator Landbevölkerung) wird erst bei der Freilassung erzeugt (VA-080, Kono 2026-11-15). Alle in `va_gilneas_characters.txt`; Genn und Liam bleiben `genn_greymane`/`liam_greymane`.
- Alter Platzhalter entfernt: `VA_gilneas_infection.txt`, `events/gilneas_events/infection_events.txt`, `va_gilneas_events_l_english.yml`, Gruppe `je_group_gilneas_infection`, Modifier `gilneas_infection_unrest`.
- Loc `localization/replace/english/va_gilneas_l_english.yml`. Tests T-135 bis T-137 (Runde 23).

## Offen

- Werte der Mauer und des Grolls mit Kono abstimmen; Sturmwind-Bündnis als Schalter im Mauer-JE (eigenes Ticket bei Bedarf).
- Mauerfall selbst (Gesetz per Script entfernen, Folgen) kommt mit VA-082; Crowleys Freilassung (Charakter `va_gil_darius_crowley` erzeugen, Groll und Variable entfernen) mit VA-080.

## Notizen

- 2026-11-14: Aus dem Gilneas-Ablauf (Version 4, mit Kono abgestimmt) geschnitten (VA-074).
- 2026-11-14: Gescriptet, Lint 0 neue Fehler; wartet auf Spieltest.
- 2026-11-15: Erster Spieltest. Gesetz und Modifier OK; INJECTs ohne Log-Zeilen. Fix: `activation_description` im Mauer-JE ergänzt; Hauptstadt-Provinz `region_gilneas` (`x75B459` in keinem State) auf `x033466`. Befund: `set_character_busy_and_immortal` sperrt die UI nicht, Crowley ließ sich zum General machen → Kono: Crowley erst bei Freilassung erzeugen, umgesetzt. Gesetzessperre bestätigt (T-135 OK).
- 2026-11-15: Alle Testfälle OK (T-135 bis T-137, Kono und Log), erledigt. Rest unter „Offen“ gehört zu VA-080/VA-082.
