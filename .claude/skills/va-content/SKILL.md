---
name: va-content
description: Content für Victorian Azeroth schreiben – Events, Journal Entries (JE), Decisions, Scripted Buttons, Progress Bars, Static Modifiers, Scripted Effects/Trigger, On-Actions, Diplomatic Plays, Formables und die zugehörige Lokalisierung. Nutzen, sobald Kono eine Content-Idee liefert, ein Ablaufdiagramm in .claude/ablauf/ geplant wird oder ein Content-Ticket umgesetzt wird.
---

# Content schreiben (Victorian Azeroth)

Ziel: neues Script plus englische Loc in einem Durchgang, ohne Vanilla oder das Repo breit zu durchsuchen.

## 1. Orientieren (billig zuerst)

1. `.claude/KARTE.md` (Index) und die passende Teilkarte lesen, meist `karte/content_systeme.md`: wo das betroffene System liegt, welche Objekte es schon gibt.
2. Ticket lesen (`.claude/tickets/VA-NNN-*.md`), bei Länder-Content `.claude/ablauf/<land>.md`.
3. Vanilla-Vorbild aus [vanilla-vorbilder.md](vanilla-vorbilder.md) nehmen, **nicht** suchen. Erst wenn die Tabelle nichts hat: `grep -rl` in genau einem Vanilla-Ordner, und das Ergebnis danach in die Tabelle eintragen.
4. Effekte, Trigger und Modifier in der Script-Doku prüfen, nur gezielt greppen (Befehle in `.claude/KARTE.md`, Abschnitt „Vanilla und Script-Doku“; die Dateien sind bis 920 KB groß). Verwendung in der Vorbild-Datei zeigt die Syntax im Zusammenhang.
5. JE-Anzeige (Panel-Aufbau, Ausgänge, Buttons, Balken, Widgets, Karten-Modus): [je-darstellung.md](je-darstellung.md).
6. Eigene, schon getestete Dateien sind die beste Vorlage für den Hausstil (Kommentare, Reihenfolge der Felder): Muster in [vorlagen.md](vorlagen.md).

## 2. Erst planen (Event-Ablaufplan)

Neue JEs und Events zuerst in `.claude/ablauf/<land>.md` eintragen (Mermaid plus Tabelle). Je Knoten: Bedingung/Auslöser, Folge (Folge-JE, Event, Diplomatic Play, Modifier), Dauer im Spiel (`timeout`), gedachter Aufwand für den Spieler. Pro Land 25–40 Jahre JE-Inhalt, danach Übergang zu globalen Eventgruppen (VA-034). Vorlage: `.claude/ablauf/silvermoon.md`. Jeder Plan führt eine Tabelle „Alle Events auf einen Blick“ (ID, Titel, Auslöser, Optionen/Folge) und wird nach jedem Release mit dem Script abgeglichen (Kono 2026-11-14). Werte als Vorschlag kennzeichnen, offene Punkte unter „Offen“ für Kono. Im Ablauf stehen nur Entscheidungen, Mechanik, Diagramm und Offenes; Lore-Recherche (Wiki, Videos, mit Quelle und Datum) gehört nach `.claude/ablauf/lore/<land>.md` (VA-074). Ablauf unter 25.000 Zeichen halten: Sobald Tickets je JE existieren, Details dorthin verschieben und im Ablauf nur verweisen.

## 3. Scripten

**Dateien und Namen**
- Neue Datei: `va_<thema>_<art>.txt` im passenden `common/`-Ordner bzw. `events/va_<thema>_events.txt`, JEs in `common/journal_entries/VA_<thema>.txt` oder `va_<thema>.txt`. UTF-8 **mit BOM**, Tabs.
- Erste Zeile: Kommentar mit Zweck, Ticket und Vanilla-Vorbild (`# … (VA-NNN). Vorbild: Vanilla <objekt> (<datei>).`).
- Objekte: `va_`-Präfix für Modifier, Variablen, Effekte, Trigger, Buttons, Balken, Script-Werte, Flags. Vorgegebene Formen: `je_…`, `building_…`, `pm_…`, `pmg_…`, `bg_…`, Namespace `<thema>_events`, IDs `<namespace>.<n>`. Vor neuem Kultur-/Gut-/Gebäudenamen prüfen, dass Vanilla ihn nicht benutzt (`grep -rw <name>` im Vanilla-`common/`).
- Vanilla ändern: `REPLACE:`/`INJECT:`/`TRY_INJECT:` in eigener `va_`-Datei, nie Vollkopie. Unvermeidbare Vollkopie in `ABLAUFPLAN.md` → „Bewusste Vanilla-Overrides“.
- **Nicht** in die alten Vollkopien `common/buildings/0x_*`, `production_methods/0x_*` schreiben (VA-003), eigene `va_`-Dateien anlegen.
- Generierte Dateien (Todesschneise: `va_gen_dead_scar.py`) nur über das Skript ändern.

**Fehlende Bilder (Kono 2026-12-01)**
Kein Vanilla-Bild als Ersatz: `icon`/`texture`-Zeile weglassen und an ihre Stelle `# TODO: Bild fehlt bewusst, rotes Platzhalter-Symbol bis zum eigenen Bild (VA-027)` schreiben. Das Spiel zeigt dann das rote Symbol und meldet es im error.log; so sieht Kono, was neu ist, und kein Bild wird vergessen. In `.claude/tickets/VA-027-platzhalter-grafiken.md` eintragen (Größe, Zielpfad, Bildidee). Ausnahmen, die Vanilla-Bilder behalten: State-Bilder im Terrain (`va_terrain.txt`, großes rotes Symbol stört, Kono 2026-12-01), Produktionsmethoden (Kono 2026-12-01: erkennbar am „(AI WRITTEN)“-Namen, Bilder werden ohnehin mehrfach genutzt; kein TODO, kein VA-027-Eintrag), Gruppen-Icons `mixed_icon_*`, Panel-Hintergründe. Ältere Platzhalter mit `# TODO: eigenes Icon` stammen aus der Zeit davor. Auswahl gängiger Werte in [vorlagen.md](vorlagen.md).

**JE starten**
Start-JEs zum Spielstart in `common/history/global/va_global_<region>.txt` (`GLOBAL = { c:TAG ?= { add_journal_entry = { type = je_… } } }`). Später hinzukommende per On-Action oder Event. Vic3 aktiviert JEs auch selbst, sobald `possible` erfüllt ist: Sperren (Tech, Kultur) deshalb **auch** ins `possible`, und beim Hinzufügen `NOT = { has_journal_entry = je_… }` prüfen.

## 4. Lokalisieren

- Datei `localization/replace/english/va_<thema>_l_english.yml`, UTF-8 mit BOM, erste Zeile `l_english:`, Einträge mit zwei Leerzeichen.
- Jeder Key, den das Script nennt, bekommt Text, kein Text ohne Key. Pflicht-Keys je Typ in [vorlagen.md](vorlagen.md) (z. B. JE: Name, `_reason`, Button `_desc`, Modifier `_desc`, Event `.t .d .f .a`).
- Jeder von Claude geschriebene Text endet mit ` (AI WRITTEN)`, auch Tooltips und Buttons. Ausnahme: von Kono vorgegebene oder abgenommene Texte (dann Marker entfernen, im Ticket notieren).
- **Ton (Kono 2026-11-13):** Schalter, Schalter-`_desc`, Tooltips (`_tt`) und Balken sachlich und gut lesbar (Kosten, Dauer, Wirkung). JE-`_reason`, Modifier-`_desc`, Event-Texte, Optionen und Zitate im Ton des Volkes; Trolle sprechen Slang („da“, „dem“, „dey“, „be“, „mon“, „gonna“). Vorbild: abgenommene Texte in `va_amani_l_english.yml` (ohne Marker). Wretched: elfisch-gehoben, aber stotternd, drängend, besitzergreifend („…“, „More!“, „It burns!“, Kichern statt Schmerz); Silvermoon hochelfisch-höfisch, flüssig und leicht altertümlich („shall“, „once more“), Stolz und Trauer. Lore: Eversongs Wälder sind rot-golden, nicht grün (Kono 2026-11-13).
- Keine eckigen Klammern im Freitext, `[…]` ist Script. Anführungszeichen im Text als `\"`.
- Deutsch optional, nur wenn Kono es will.

## 5. Abschließen

1. `python -I .claude/tools/va_lint.py` (mit `--regions NN`, wenn States betroffen) → 0 neue Fehler.
2. Testfälle anlegen und Ticket nachziehen: Skill `va-testrunde`.
3. Passende Teilkarte unter `.claude/karte/` um neue Dateien/Objekte ergänzen (neues System: eigener Abschnitt, neues großes Thema: neue Teilkarte plus Zeile im Index `KARTE.md`); neue Vorbilder in `vanilla-vorbilder.md`; neue Stolperfalle unten eintragen.
4. Ablaufdiagramm auf den gebauten Stand bringen (Knoten „geplant“ → „gescriptet“).

## Stolperfallen (aus error.log und Spieltests)

- Ein Schalter- oder JE-`outcome`-Tooltip rechnet den `effect` durch, ohne dass `set_variable` vorher greift (auch nicht aus einem vorher aufgerufenen Effekt). Ein `var:x`-Vergleich in aufgerufenen Effekten braucht deshalb `has_variable = x` davor, sonst entstehen tausende Log-Zeilen (VA-021).
- Agitatoren (`is_agitator`) können im Exil-Pool sitzen und fehlen dann in `any_scope_character`. Zusätzlich `any_character_in_exile_pool` bzw. `random_character_in_exile_pool` nutzen (VA-021).

- Gebäudegruppe mit `parent_group = bg_government` erbt 1 Infrastruktur und 20 Urbanisierung je Stufe. Reine Deko-/Script-Gebäude → eigene Gruppe wie Vanilla `bg_monuments_hidden` mit `infrastructure_usage_per_level = 0` (VA-062).
- Die `.md`-Doku in Vanilla-Ordnern (z. B. `common/buildings/buildings.md`) ist teils veraltet: `generates_residences` gibt es nicht (VA-062). Felder immer an echten Vanilla-Objekten prüfen.
- Ein Event-Namespace gehört in genau eine Datei (Vanilla teilt keinen). Neue Event-Datei → eigener Namespace (VA-021: `wretched_heal_events` usw.).
- Vanilla vergleicht keine `flag:`-Werte in Variablen; lieber je Zustand eine eigene Variable (`va_wretched_hunt_thaelis`).
- `scripted_progress_bar` → `monthly_progress`: Scope ist schon das Land. Kein `owner = { … }` drumherum (Balken blieben bei 0, VA-046).
- Seit 1.15 gibt es kein `complete`/`fail`/`invalid`/`on_timeout` mehr (`Unexpected token: invalid`), nur `outcome = { … }`; mit `timeout` braucht das JE genau ein `outcome` mit `flags = { timeout }`. Muster in [vorlagen.md](vorlagen.md).
- Balken haben kein Sichtbarkeitsfeld; mehrere Balken in einem JE sind erlaubt (`00_antarctica.txt`), aber immer alle sichtbar.
- Stillstand muss im Spiel erkennbar sein: im Balken ein `add = { desc = …_stalled_desc value = 0 }`-Zweig plus Status-Text im JE.
- Ungültig-/Bedingungs-Tooltips zeigen rohe Trigger („All SILVERMOON_ADJ States …“) → `custom_tooltip = { text = …_tt <trigger> }`.
- `add_journal_entry` doppelt (Global-History und `on_state_created` am selben Tag) → error.log `already has a journal entry`. Immer `NOT = { has_journal_entry = … }`.
- Zustand, der Eroberung und Teilung überleben soll, an die **State-Region** hängen (`s:STATE_X = { set_variable = … }` bzw. `state_region = { has_variable = … }`), nicht an den State.
- Länder-Modifier wirken auf alle Pops des Landes; Kultur-Modifier gibt es nicht.
- Je-Gut-Modifier wie `state_buy_orders_<gut>_add` stehen in `modifiers.log`, existieren aber nur mit eigener Definition in `common/modifier_type_definitions/` (error.log „Unknown modifier type … potential dynamic modifier“, VA-019). Für eigene Güter immer mitdefinieren.
- Gleicher Modifier zweimal per `add_modifier` stapelt nicht, er verlängert nur. Stapeln: nummerierte Sätze (`va_mana_fauna_drained_1…4`, VA-019) oder ein Modifier mit `multiplier`.
- Vanilla-Trigger mit Erde-Bezug spammen das Log in Sekunden voll (VA-025): neue Funde in `va_earth_triggers.txt` per `REPLACE:` auf `always = no` setzen.
- Mod-Gebäudekopien kennen 1.13-Gebäude nicht (z. B. `building_art_academy` unbekannt) → VA-003, nicht im Event „reparieren“.
- `navigation` Stufe 6/7 und Hafen in der History → Ladefehler „must have invented Navigation“.
- Vanilla-Scripts fragen abgeschaltete Erde-JEs und -Regionen weiter ab (über 1.400 Zeilen `Invalid database object je_*`) → nicht die Aufrufer kopieren, sondern Hüllen neu erzeugen (`va_gen_earth_je_stubs.py`, `va_gen_geo_regions.py`, `va_gen_earth_event_stubs.py`, `va_gen_earth_template_stubs.py`, VA-043). Hüllen nur für **aufgerufene** Objekte, sonst meldet das Spiel z. B. `Event … is orphaned`.
- `va_common_folders.py` empfiehlt bei Kernordnern (On-Actions, Bewegungen, Flaggen, Custom Loc) „kopie-erde → leeren“. Dort **löschen**, nicht leeren, sonst fehlen Mechaniken. Erde-Abschaltung einzelner On-Actions per `trigger` in `va_on_actions_earth.txt`.
- `effects.log` listet Felder, die der Parser nicht annimmt: `handle_annexation_as_civil_war` in `create_diplomatic_play` → „Unexpected token“ (VA-021). Feld immer auch in einer Vanilla-Verwendung suchen.
- `set_character_busy_and_immortal` schützt nur vor Events und Tod, die UI sperrt es nicht (Figur ließ sich zum General machen, VA-075). Figuren, die „nicht da“ sein sollen (Kerker), erst bei Bedarf erzeugen.
- JEs brauchen `activation_description`, sonst error.log „missing an activation_description trigger“ (VA-075).
- Massenänderungen an Bildern nur über `# TODO`-Kommentare suchen, nie über „VA-027“ allein: auch eingebaute eigene Bilder tragen VA-027 im Kommentar (Ley Line Tap, Eversong-Event wurden 2026-12-01 versehentlich entfernt).
- Loc-Keys nur ASCII: `’`, `Ö` usw. im Key → „Invalid character“, Eintrag fehlt (Namenslisten, `STATE_SKÖRN`). Im Text sind sie erlaubt.
- Balken-`desc` steht einzeilig **im** 504×30-Balken (`journal_entry.gui`). Kurz wie Vanilla: `"Name: #v [JournalEntry.GetCurrentBarValue(ScriptedProgressBar.Self)|1]#! / 100"`, Erklärung und Schwellen in `<je>_reason`. **Nie `default`/`default_bad`/`default_green`:** die werden 30 px hoch gezeichnet und kleben aneinander. Look über `progress_texture`/`glow_texture`/`glow_line_texture` (`progressbar_<default|bad|green>*.dds`) → 45er-Rahmen mit Abstand wie Vanilla-Legitimisten (Kono-Fund 2026-12-08).
