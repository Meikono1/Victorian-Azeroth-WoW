# Vorschaukarte Vashj'ir (VA-084): bestehende States, Länder je ganzem State (STATE_COUNTRY), Lore-Orte.
# LOCS sind nur Markierungen; das Land-Feld dort ist Doku aus dem früheren Saatpunkt-Entwurf.
# Liest nur aus dem Repo, schreibt das PNG argv[2].
# Aufruf: python -I .claude/tools/va_vashjir_vorschlag.py <repo> .claude/regionen/va_vashjir_vorschlag.png
import re
import sys
from collections import Counter

import numpy as np
from PIL import Image, ImageDraw, ImageFont

Image.MAX_IMAGE_PIXELS = None
X0, Y0, X1, Y1 = 4900, 2270, 5640, 2820
SC = 2
STATE_FILE = '/map_data/state_regions/27_va_center_eastern_kingdoms.txt'
OLD_STATES = ["ABYSSAL_BREACH", "SHIMMERING_GROTTO", "L_GHOREK", "NESPIRAH", "KORTHUNS_END", "VASHJ_IR",
              "PROMONTORY_POINT", "GNAWS_BONEYARD", "BIELARAN_RIDGE", "IMMORTAL_COIL", "SMUGGLERS_SCAR"]
# Land: Farbe, Name, Legendentext
COUNTRIES = {
    'NAGA': ((70, 150, 150), "VASHJ'IR (Naz'jar-Naga)", "Naz'jar-Naga: anerkannt, Kernreich"),
    'NEPT': ((90, 140, 220), "Gezeitenhof (Neptulon)", "Neptulon/Elementare: anerkannt, wenige Pops"),
    'MAK': ((215, 140, 80), "Makrura Süd", "Makrura Süd: dezentral, nur Naga kolonisieren"),
    'MAK2': ((230, 180, 110), "Makrura West", "Makrura West: dezentral, nur Naga kolonisieren"),
    'GIL': ((150, 190, 90), "Gilgoblins", "Gilgoblins: gehört zu Naga, Release-Land"),
    'FACE': ((130, 95, 150), "Gesichtslose", "Gesichtslose: dezentral, Tech-Sperre"),
}
# Lore-Orte = State-Vorschläge: Name, x, y, Land, Hauptstadt (Lage ungefähr, aus dem Gedächtnis)
LOCS = [
    ("Ruins of Vashj'ir", 5290, 2665, 'NAGA', True), ("Holding Pens", 5420, 2395, 'NAGA', False),
    ("Immortal Coil", 5440, 2330, 'NAGA', False), ("Shimmering Grotto", 5400, 2500, 'NAGA', False),
    ("Quel'Dormir Gardens", 5340, 2450, 'NAGA', False), ("Nespirah", 5470, 2630, 'NAGA', False),
    ("Glimmerdeep Gorge", 5505, 2555, 'NAGA', False), ("Seabrush", 5230, 2520, 'NAGA', False),
    ("Throne of the Tides", 5215, 2400, 'NEPT', True),
    ("Promontory Point", 5095, 2490, 'MAK2', False),
    ("Biel'aran Ridge", 5420, 2750, 'MAK', False), ("Beth'mora Ridge", 5500, 2715, 'MAK', False),
    ("Gurboggle's Ledge", 5530, 2370, 'GIL', False), ("Gnaw's Boneyard", 5550, 2470, 'GIL', False),
    ("L'Ghorek", 5030, 2660, 'FACE', False), ("Korthun's End", 5165, 2690, 'FACE', False),
    ("Deepfin Ridge", 5000, 2575, 'FACE', False),
]
# Kono 2026-11-30: bestehende States bleiben, Länder bekommen ganze States.
STATE_COUNTRY = {'VASHJ_IR': 'NAGA', 'SHIMMERING_GROTTO': 'NAGA', 'NESPIRAH': 'NAGA', 'IMMORTAL_COIL': 'NAGA',
                 'ABYSSAL_BREACH': 'NEPT', 'PROMONTORY_POINT': 'MAK2', 'BIELARAN_RIDGE': 'MAK',
                 'SMUGGLERS_SCAR': 'GIL', 'GNAWS_BONEYARD': 'GIL', 'L_GHOREK': 'FACE', 'KORTHUNS_END': 'FACE'}
LABEL_POS = {'NAGA': (5385, 2600), 'NEPT': (5215, 2360), 'MAK': (5470, 2790), 'MAK2': (5085, 2445),
             'GIL': (5575, 2420), 'FACE': (5075, 2765)}


def font(size, bold=False):
    return ImageFont.truetype('C:/Windows/Fonts/' + ('arialbd.ttf' if bold else 'arial.ttf'), size)


def up(a):
    return a.repeat(SC, axis=0).repeat(SC, axis=1)


def edges(a):
    e = np.zeros(a.shape, bool)
    e[:, 1:] |= a[:, 1:] != a[:, :-1]
    e[1:, :] |= a[1:, :] != a[:-1, :]
    return e


def load(repo):
    txt = open(repo + STATE_FILE, encoding='utf-8-sig').read()
    dm = open(repo + '/map_data/default.map', encoding='utf-8-sig').read()
    sea = set()
    for sec in ('sea_starts', 'lakes'):
        m = re.search(sec + r'\s*=\s*\{(.*?)\}', dm, re.S)
        sea |= {int(p[1:], 16) for p in re.findall(r'x[0-9A-Fa-f]{6}', m.group(1))}
    prov_state = {}
    for n in OLD_STATES:
        m = re.search(r'STATE_' + n + r'\s*=\s*\{(.*?)\n\}', txt, re.S)
        if not m:
            print('FEHLER: STATE_%s nicht in %s gefunden' % (n, STATE_FILE))
            continue
        for p in re.findall(r'"(x[0-9A-Fa-f]{6})"', re.search(r'provinces\s*=\s*\{(.*?)\}', m.group(1), re.S).group(1)):
            prov_state[int(p[1:], 16)] = n
    im = np.array(Image.open(repo + '/map_data/provinces.png').convert('RGB'))[Y0:Y1, X0:X1].astype(np.int64)
    return (im[..., 0] << 16) | (im[..., 1] << 8) | im[..., 2], prov_state, sea


def main(repo, out):
    key, prov_state, sea = load(repo)
    H, W = key.shape
    cl = list(COUNTRIES)
    img = np.zeros((H, W, 3), np.uint8)
    img[:] = (205, 200, 185)
    img[np.isin(key, list(sea))] = (170, 195, 215)
    old_idx = np.zeros(key.shape, np.int32)
    new_idx = np.zeros(key.shape, np.int32)
    co_idx = np.zeros(key.shape, np.int32)
    for p, st in prov_state.items():
        m = key == p
        if not m.any():
            print('WARNUNG: Provinz x%06X liegt außerhalb des Ausschnitts' % p)
            continue
        c = STATE_COUNTRY[st]
        img[m] = COUNTRIES[c][0]
        old_idx[m] = OLD_STATES.index(st) + 1
        new_idx[m] = OLD_STATES.index(st) + 1
        co_idx[m] = cl.index(c) + 1

    arr = up(img)
    vj = up(old_idx) > 0
    pe = edges(up(key)) & vj
    arr[pe] = (arr[pe] * 0.85).astype(np.uint8)
    co = up(co_idx)
    hatch = (np.add.outer(np.arange(H * SC), np.arange(W * SC)) % 14 < 3) & (co == cl.index('FACE') + 1)
    arr[hatch] = (70, 40, 80)
    ne =edges(up(new_idx))
    ne = ne | np.roll(ne, 1, 1)
    arr[ne & (vj | np.roll(vj, 1, 0) | np.roll(vj, 1, 1))] = (30, 30, 30)
    ce = edges(co)
    ce = ce | np.roll(ce, 1, 0) | np.roll(ce, 1, 1) | np.roll(ce, -1, 1) | np.roll(ce, -1, 0)
    arr[ce & (vj | np.roll(vj, 1, 0) | np.roll(vj, 1, 1))] = (255, 255, 255)

    big = Image.fromarray(arr)
    d = ImageDraw.Draw(big)

    def P(x, y):
        return (x - X0) * SC, (y - Y0) * SC

    def label(x, y, t, f, fill=(0, 0, 0), anchor='mm'):
        d.text((x, y), t, font=f, fill=fill, anchor=anchor, stroke_width=3, stroke_fill=(255, 255, 255))

    for n in OLD_STATES:
        ys, xs = np.nonzero(old_idx == OLD_STATES.index(n) + 1)
        if len(xs):
            x, y = P(xs.mean() + X0, ys.mean() + Y0)
            label(x, y + 22, n, font(13, True), fill=(120, 120, 120))
    for name, x, y, c, cap in LOCS:
        x, y = P(x, y)
        if cap:
            d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(220, 30, 30), outline=(255, 255, 255), width=2)
        else:
            d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=(20, 20, 20), outline=(255, 255, 255), width=2)
        label(x + 12, y, name, font(15, True), anchor='lm')
    for c, (x, y) in LABEL_POS.items():
        xx, yy = P(x, y)
        label(xx, yy, COUNTRIES[c][1], font(20, True), fill=tuple(int(v * 0.5) for v in COUNTRIES[c][0]))

    lx, ly = 12, 46
    d.rectangle([lx, ly, lx + 470, ly + 250], fill=(255, 255, 255), outline=(0, 0, 0))
    for i, c in enumerate(cl):
        y = ly + 10 + i * 24
        d.rectangle([lx + 10, y, lx + 30, y + 16], fill=COUNTRIES[c][0], outline=(0, 0, 0))
        d.text((lx + 38, y), COUNTRIES[c][2], font=font(14), fill=(0, 0, 0))
    y = ly + 10 + len(cl) * 24
    d.ellipse([lx + 14, y + 2, lx + 26, y + 14], fill=(220, 30, 30))
    d.text((lx + 38, y), 'Hauptstadt', font=font(14), fill=(0, 0, 0))
    d.ellipse([lx + 184, y + 2, lx + 196, y + 14], fill=(20, 20, 20))
    d.text((lx + 208, y), 'Lore-Ort (Lage ca.)', font=font(14), fill=(0, 0, 0))
    y += 26
    for t in ('Weiß = Ländergrenze, schwarz = State-Grenze (unverändert),',
              'graue Namen = bestehende States'):
        d.text((lx + 12, y), t, font=font(13), fill=(0, 0, 0))
        y += 17
    label(W * SC // 2, 20, "Vashj'ir – Länder auf den bestehenden States", font(24, True))
    big.save(out)
    print('geschrieben:', out)
    cnt = Counter(prov_state.values())
    for st in OLD_STATES:
        print('%-18s %-5s %3d Provinzen' % (st, STATE_COUNTRY[st], cnt[st]))


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print('Aufruf: va_vashjir_vorschlag.py <repo> <png>')
        sys.exit(2)
    main(sys.argv[1], sys.argv[2])
