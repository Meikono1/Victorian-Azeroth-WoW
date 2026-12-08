# Ablauf: Vashj'ir (Grobplan) – VA-084, Karte VA-030

Entwurf Claude 2026-11-30 nach Gespräch mit Kono. **Nur Grobplan:** Er soll klären, was der Spieler in Vashj'ir erlebt und welches Gebiet deshalb zu wem gehört. Werte, Namen und JE-Zuschnitt sind Vorschläge. Lore aus dem Gedächtnis, noch nicht recherchiert (später nach `lore/vashjir.md`). Vorschaukarte: [`regionen/va_vashjir_vorschlag.png`](../regionen/va_vashjir_vorschlag.png).

Zeitrahmen: Start vor dem Kataklysmus, der etwa 10 Jahre nach Spielbeginn kommt (VA-034). Ziel 25–40 Jahre Inhalt.

## Entschieden (Kono 2026-11-30)

- **Die 11 bestehenden States bleiben** (Kono 2026-11-30): Jeder State braucht seine Hubs, neue States hießen Orte erfinden. Länder bekommen ganze States. Will Claude doch etwas ändern, nennt Claude genau, welche Provinzen bzw. Hubs zwischen welchen States getauscht werden.
- Länder: Naz'jar-Naga (`VASHJ_IR`, Kern), Gezeitenhof Neptulons (Elementare), zwei Makrura-Gebiete (dezentral), Gilgoblins (zum Start Teil der Naga, Release-Land), Gesichtslose (Form offen, siehe unten).
- **Keine offene Kolonisierung** (Regel in `CLAUDE.md`): Jedes dezentrale Gebiet bekommt einen State-Trait mit Tech-Sperre und Fremden-Malus. Die Makrura-Gebiete sollen praktisch nur die Naga (`nazjatar`) kolonisieren: Heimat `nazjatar` in den Makrura-States, Unterwasser-Tech, die nur die Naga zum Start haben.

## Was der Spieler erlebt

Hauptspieler ist das Naga-Reich. Das Thema: **Diener zweier Herren.** Die Naga gehorchen Azshara, die mit N'Zoth paktiert. In der Tiefe wachsen die Gesichtslosen, und die Naga müssen entscheiden, wie weit sie sich ihnen ausliefern.

**Phase 1, vor dem Kataklysmus (etwa 10 Jahre): Reich in der Tiefe**
1. *Tiefseeherrschaft:* Die Makrura-Gebiete kolonisieren, nur Naga können das. Die Gilgoblins in den Holding Pens arbeiten als Sklaven. Das treibt die Wirtschaft an, steigert aber den Aufruhr (Release-Land Gilgoblins als Drohung).
2. *Flüstern aus der Tiefe:* Die Verderbnis der Gesichtslosen breitet sich von L'Ghorek und Korthun's End aus, sichtbar als Balken je Nachbar-State. Der Spieler wählt: **Pakt** (Macht und Truppen, aber Wahnsinn und Unruhe; die Gesichtslosen werden Verbündete) oder **Abwehr** (Garnisonen, Rituale, Kosten; die Gesichtslosen bleiben Feind).
3. *Der Thron der Gezeiten:* Neptulons Hof liegt mitten im Reich. Die Naga bereiten den Angriff vor (Spionage, Truppen sammeln). Er bleibt bis zum Kataklysmus gesperrt.

**Phase 2, Kataklysmus (VA-034): Die Tiefe öffnet sich**
4. Ozumat fällt über den Thron der Gezeiten her. Mit Pakt nehmen die Naga Neptulon gefangen und bekommen den Gezeitenhof (Event, ganze States, keine Kolonie). Ohne Pakt holen ihn sich die Gesichtslosen bzw. Ozumat, und die Naga haben einen neuen Feind an der Grenze.
5. **Später, nicht im ersten Aufbau (Kono 2026-11-30):** Allianz, Horde und Irdener Ring kamen in der Lore eher aus Versehen nach Vashj'ir. Das kommt erst später als Erweiterung. Dann gilt: Vorposten (Smuggler's Scar, Silver Tide Hollow, Darkbreak Cove, Tenebrous Cavern, Legion's Rest, Tranquil Wash) nur als ganze State-Teile per Event, nie als Einzelprovinz-Kolonie.

**Phase 3, nach dem Kataklysmus (etwa 15–25 Jahre): Wem gehört die Tiefe?**
6. *Nespirah:* Das lebende Urwesen will frei sein. Das ist ein Aufstand im Naga-Reich oder ein Ziel des Irdenen Rings, als State-Modifier mit Folge-Event.
7. *Gilgoblin-Aufstand:* Bei hohem Aufruhr entsteht das Release-Land, das Oberflächenmächte unterstützen können.
8. Ausgänge: ein **Reich N'Zoths** (Naga und Gesichtslose vereint, Formable o. ä.), ein **freies Vashj'ir** (Naga ohne Pakt, Gesichtslose zurückgedrängt), ein **befreiter Gezeitenhof** (Neptulon zurück, Elementare als Schutzmacht), oder Oberflächen-Protektorate, wenn die Naga verlieren.

```mermaid
flowchart TD
    START([Spielstart]) --> TS[Tiefseeherrschaft<br/>Makrura kolonisieren, Gilgoblin-Sklaven]
    START --> FL[Flüstern aus der Tiefe<br/>Verderbnis-Balken]
    START --> TG[Thron der Gezeiten<br/>Angriff vorbereiten]
    FL -->|Pakt| PAKT[Gesichtslose verbündet]
    FL -->|Abwehr| ABW[Gesichtslose Feind]
    KAT([Kataklysmus VA-034]) --> OZ{{Ozumat stürmt den Thron}}
    TG --> OZ
    PAKT --> OZ
    ABW --> OZ
    OZ -->|mit Pakt| NAGAHOF[Naga erhalten Gezeitenhof]
    OZ -->|ohne Pakt| FACEHOF[Gesichtslose/Ozumat erhalten ihn]
    KAT --> OBER[Oberfläche und Irdener Ring kommen<br/>Unterwasser-Tech für alle]
    OBER --> NES[Nespirah befreien]
    TS -->|Aufruhr hoch| GIL[Gilgoblin-Aufstand → Release]
    NAGAHOF --> END1([Reich N'Zoths])
    ABW --> END2([Freies Vashj'ir])
    OBER --> END3([Gezeitenhof befreit / Protektorate])
```

## Folgen für die Gebietsaufteilung

- **Gezeitenhof als eigenes, anerkanntes Land** (ein State, aber wenige Pops) ist nötig, weil er das Ziel von Phase 2 ist (Abyssal Maw, Thron der Gezeiten). Klein genug, dass der Kataklysmus ihn per Event übergeben kann.
- **Holding Pens bleiben bei den Naga**, getrennt vom Gilgoblin-Release-Gebiet: die Sklaverei soll im Kern spielen.
- **Nespirah bleibt bei den Naga**, aber als eigener State, weil er später per Event abfallen kann.
- **Gesichtslose an der Westseite** (L'Ghorek, Korthun's End, Deepfin Ridge), angrenzend an Makrura West und das Naga-Kernland (Seabrush, Ruins of Vashj'ir), damit die Verderbnis echte Nachbarn hat.
- **Zuordnung (Bild):** Naga = `VASHJ_IR` (Hauptstadt), `SHIMMERING_GROTTO`, `NESPIRAH`, `IMMORTAL_COIL` (mit Holding Pens). Gezeitenhof = `ABYSSAL_BREACH`. Makrura West = `PROMONTORY_POINT`, Makrura Süd = `BIELARAN_RIDGE`. Gilgoblins (Release) = `SMUGGLERS_SCAR`, `GNAWS_BONEYARD`. Gesichtslose = `L_GHOREK`, `KORTHUNS_END`; Nachbarn: Makrura West, Gezeitenhof, Naga (`VASHJ_IR`).
- **Vorposten-Orte** (später, Punkt 5) sollten in eigenen, kleinen States oder State-Teilen liegen, damit Events sie ganz übergeben können.

## Kolonisierung und Krieg (Kono 2026-11-30)

- Dezentrale Länder lassen sich nicht per Krieg erobern, nur kolonisieren. Laut Kono braucht das einen Claim, und Claims lassen sich per Krieg entfernen. Kono prüft das noch im Spiel genauer.
- Gesichtslose deshalb vorläufig als **dezentrales Land mit Tech-Sperre** (Variante a). Wer sie haben will, braucht die Sperr-Tech, und mit dem Pakt könnten die Naga sie per Event bekommen.

## Offen (für Kono)

- **Gesichtslose ingame:** vorläufig (a) dezentral mit Tech-Sperre (siehe oben). Alternativen: (b) Teil der Naga, nur Bedrohung per JE, oder (c) anerkanntes, feindliches Land.
- **Ozumat (Kono 2026-11-30):** Er stand in der Lore an der Seite von Lady Naz'jar, ist aber ein Geschöpf der Alten Götter. Vorschlag: ein Charakter bzw. eine Event-Figur, die mit dem Pakt zu den Naga kommt (Admiral oder Modifier), statt eines eigenen Landes. Kono erinnert sich an eine Begegnung im U-Boot; das ist noch zu prüfen.
- Kommt Azshara bzw. Nazjatar als Land oder nur als Event-Absender vor (Tribut, Befehle)?
- Eigene Kulturen anlegen: Gilgoblin, Makrura, Gesichtslose. Vorher prüfen, dass Vanilla die Namen nicht nutzt.
- Unterwasser-Tech: neue Tech oder vorhandene umdeuten? Die Naga haben sie zum Start.
- Lore-Recherche zu den Orten (Lage, Völker der Ridges, wer an Promontory Point sitzt).
