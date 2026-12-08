# Länder-Tags im ganzen Repo umbenennen (VA-088). Nur Großschreibung, ganze Tags; Endungen wie _ADJ oder _POINT werden mitgenommen.
# Aufruf: python -I .claude/tools/va_rename_tags.py ALT=NEU [ALT=NEU ...] [--apply]
# Ohne --apply nur Probelauf (Trefferzahl je Datei). Lässt .git, Archive und Binärdateien aus; Kodierung (BOM) und Zeilenenden bleiben erhalten.
import os
import re
import sys

SKIP_DIRS = {'.git', 'archiv', 'verlauf'}
# VA-088 enthält die Liste ALT → NEU selbst und bleibt unverändert
SKIP_FILES = {'TESTPROTOKOLL_ARCHIV.md', 'ERLEDIGT.md', 'VA-088-laender-adjektive.md'}
EXTS = {'.txt', '.yml', '.md', '.py', '.json', '.csv', '.gui'}


def main():
    args = [a for a in sys.argv[1:] if a != '--apply']
    apply = '--apply' in sys.argv
    pairs = [a.split('=', 1) for a in args]
    if not pairs or any(len(p) != 2 for p in pairs):
        print('Aufruf: ALT=NEU [ALT=NEU ...] [--apply]')
        sys.exit(1)
    pairs.sort(key=lambda p: -len(p[0]))
    rx = re.compile(r'(?<![A-Za-z0-9_])(' + '|'.join(re.escape(a) for a, _ in pairs) + r')(?![A-Za-z0-9])')
    mapping = dict(pairs)
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    total = 0
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            if f in SKIP_FILES or os.path.splitext(f)[1].lower() not in EXTS:
                continue
            p = os.path.join(d, f)
            raw = open(p, 'rb').read()
            bom = raw.startswith(b'\xef\xbb\xbf')
            try:
                text = raw[3:].decode('utf-8') if bom else raw.decode('utf-8')
            except UnicodeDecodeError:
                print('WARNUNG nicht UTF-8, übersprungen:', os.path.relpath(p, root))
                continue
            new, n = rx.subn(lambda m: mapping[m.group(1)], text)
            if n:
                total += n
                print('%4d  %s' % (n, os.path.relpath(p, root)))
                if apply:
                    with open(p, 'wb') as fh:
                        fh.write((b'\xef\xbb\xbf' if bom else b'') + new.encode('utf-8'))
    print('%d Treffer%s' % (total, '' if apply else ' (Probelauf, nichts geschrieben)'))


if __name__ == '__main__':
    main()
