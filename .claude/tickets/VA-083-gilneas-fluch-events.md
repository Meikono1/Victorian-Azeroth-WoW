# VA-083: Gilneas – Fluch-Events (Bisse, Slasher, Vollmondjagd, Quarantäne)

- **Status:** offen
- **Typ:** content
- **Priorität:** hoch
- **Erstellt:** 2026-11-15

## Beschreibung

Teil des Sammeltickets VA-007, abgespalten aus VA-076 (zu groß für eine Session). Ablauf: [../ablauf/gilneas.md](../ablauf/gilneas.md), Abschnitte „Fluch“ und „Vorschläge aus Teil 2“.

- Wiederkehrende Events im `je_gilneas_curse`: Bisse, Vermisste, Bestien in den Gassen (Paranoia über `va_gilneas_paranoia_events`).
- Eventkette „Starlight-Slasher-Morde“: Rebellen beschuldigen (Crowley −, Paranoia +), Kult jagen (Godfrey +) oder vertuschen (Greymane +, Paranoia später stärker).
- Vollmondjagden mit dem Adel (etwa monatlich, mit Abklingzeit); Biss-Risiko für Greymane erst mit VA-079.
- „Quarantäne oder Evakuierung“, wenn Gilneas City überrannt ist; nur mit `va_gilneas_northgate_cannons`.

## Offen

- Nächster Schritt: Namespace `gilneas_curse_events`, Vanilla-Vorbild für Pulse-Events im JE (`on_yearly_pulse` + `random_events` wie `je_sakoku`) wählen.
- Braucht VA-076 (JE, Paranoia-Variable).

## Notizen

- 2026-11-15: Angelegt beim Scripten von VA-076.
