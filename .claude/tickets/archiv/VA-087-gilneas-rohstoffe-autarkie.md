# VA-087: Gilneas – Rohstoffe für isolationistisches Spiel (Blei, Schwefel, Kohle, Eisen)

- **Status:** erledigt
- **Typ:** balance
- **Priorität:** mittel
- **Erstellt:** 2026-12-08

## Beschreibung

Spieler-Feedback (über Kono, 2026-12-08): Er will Gilneas voll isolationistisch spielen und ein reiches, autarkes Land aufbauen. Kono plant als Weg die Ausdehnung nach Pyrewood Village, Forsaken Front, Sludgewerks und Ruins of Southshore. Der Spieler meint, dafür gebe es zu wenig Blei, Schwefel, Kohle und Eisen. Kono: Gilneas soll nicht übermächtig werden. **Maßstab ist Japan**, das ebenfalls lange abgeschottet war.

Mit Sammelticket VA-007 (Gilneas) verwandt, betrifft aber Karte und Startwerte (Skill `va-karte`).

## Stand (2026-12-08, Zählung `capped_resources`)

Vergleich mit Vanilla Japan (8 States: Hokkaido, Tohoku, Kanto, Tokai, Kansai, Chugoku, Shikoku, Kyushu):

| Rohstoff | Japan | Gilneas (7 Kern-States) | mit 4 Erweiterungs-States |
|---|---|---|---|
| Kohle | 125 | 97 (Emberstone 60) | 112 (+Pyrewood 15) |
| Eisen | 86 | 118 (Emberstone 70, Headlands 34) | 178 (+Forsaken Front 52, Southshore 8) |
| Blei | 95 | **0** | **0** |
| Schwefel | 137 | **7** (Koroth Den) | **14** (+Pyrewood 7) |

Kern-States: Northgate Woods, Northern Headlands, The Headlands, Emberstone, Gilneas City, Koroth Den, Stormglen Village (Region 26, Datei `map_data/state_regions/26_va_north_eastern_kingdoms.txt`).

Befund:
- Blei und Schwefel fehlen fast ganz, da hat der Spieler recht.
- Kohle liegt etwas unter Japan, Eisen schon jetzt darüber.
- Japan hat zusätzlich wenig Ackerland (25–117 je State) und einige entdeckbare Ressourcen (Gold, Öl). Gilneas liegt beim Ackerland bei 62–85.
- Sludgewerks und Tainted Forest nutzen noch das alte `bg_…`-Format (VA-086), Sludgewerks hat dort 50 Öl.

## Entscheidung Kono (2026-12-08), umgesetzt

- Blei kommt über **Shadowfang Keep** (Stadtstaat `SHADOWFANG_KEEP`, Ausdehnungsziel wie Pyrewood): Blei 12 → 40, Eisen 27 → 17, Kohle bleibt 34.
- Schwefel: Koroth Den 7 → 25, Pyrewood Village 7 → 20.
- **Emberstone bekommt keine weiteren Erze** (hat schon Kupfer, Kohle, Eisen).
- Damit mit Ausdehnung: Blei 40, Schwefel 45, Kohle 146, Eisen 168, weiterhin unter Japan bei Blei und Schwefel.
- Weitere Bleiquellen nördlich (Kono 2026-12-08): **Dun Garok** (`MUDSNOUT_GNOLLS`) hat schon Blei 25, Kohle 40, Eisen 45, Schwefel 20, bleibt so. **Strahnbrad** (`SYNDICATE`): Blei 20 → 35, Kupfer 8 → 20. **Ruins of Alterac** (`CRUSHRIDGE_OGRE`) geschwächt: Kohle 60 → 40, Eisen 80 → 55.
- **Schwefel bleibt bewusst knapp** (Kono 2026-12-08): kein Schlüsselgut (Papier, Sprengstoff), und jedes Land soll eine eigene Schwäche haben. Für Gilneas ist es der Schwefel.
- Ablauf-Notiz: Der Zugriff auf Shadowfang Keep ist der Weg zu Blei; beim Gilneas-Content (Ausdehnung, VA-082) mitdenken.

## Offen

- Rückmeldung des Spielers abwarten, ob Kohle/Eisen tatsächlich knapp sind oder der Engpass woanders liegt.

## Notizen

- 2026-12-08: Ticket aus Spieler-Feedback angelegt, Zählung per Skript aus den State-Regions (Vanilla und Mod).
- 2026-12-08: Kono-Entscheidung umgesetzt in `26_va_north_eastern_kingdoms.txt`; Lint Region 26: 0 neue Fehler.
- 2026-12-08: Strahnbrad und Alterac nach Kono-Vorschlag angepasst (Werte von Claude, Kono kann nachjustieren); Lint Region 26: 0 neue Fehler.
- 2026-12-08: T-157 OK (Kono). Erledigt; Spieler-Rückmeldung zu Kohle/Eisen bei Bedarf als neues Ticket.
