#!/usr/bin/env python3
"""Cerca un'espressione regolare in notes/sources/<chiave>.flow.txt (o .txt) e
riporta pagina PDF e pagina stampata. Uso:
    python3 -I notes/tools/trova.py <chiave> "<regex>" [contesto]
Il testo di ogni pagina e' appiattito (spazi normalizzati), quindi la regex
trova anche frasi spezzate su piu' righe. Per le fonti HTML (nessuna pagina)
riporta il numero di riga del file .txt."""
import sys, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'sources')
# pagina stampata = pagina PDF - offset (verificato sui numeri di pagina stampati;
# leach-1999-ccpm: numero in testa alla pagina, frontespizio non numerato -> 1, 25/11/2026)
OFFSET = {'nasa-seh-2016': 10, 'ecss-m-st-10c': 0, 'ecss-e-hb-10-02a': 0,
          'boehm-2000-spiral': 12, 'gao-nsiad-99-162': 2, 'gao-26-108457': 12,
          'gao-23-105868': 4, 'gao-23-105868-hl': None, 'crs-r46925': 4,
          'leach-1999-ccpm': 1, 'lm-kelly-14': None, 'siemens-wp-se': 0,
          'esa-pointing-hb': 0,
          # Aggiornamento 2 (24/11/2026, sera)
          'pmbok-7': 0, 'goldratt-1997-cc': 5, 'bennett-lemoine-2014': 1,
          # estratto ICSM: pagine non contigue -> leggere la pagina stampata nell'intestazione
          'boehm-2014-icsm': None,
          # Boehm 1986 (SEN 11(4)): scansione senza OCR utilizzabile -> verifica visiva (boehm-1986-spiral-pagine/)
          'boehm-1986-spiral': None}
key, pat = sys.argv[1], sys.argv[2]
ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 120
path = os.path.join(SRC, key + '.flow.txt')
if not os.path.exists(path):
    path = os.path.join(SRC, key + '.txt')
txt = open(path, encoding='utf-8', errors='replace').read()
rx = re.compile(pat, re.I)
n = 0
if key in OFFSET:
    for i, p in enumerate(txt.split('\f'), 1):
        flat = ' '.join(p.split())
        for m in rx.finditer(flat):
            off = OFFSET[key]
            lab = '-' if off is None else str(i - off)
            s, e = max(0, m.start() - ctx), min(len(flat), m.end() + ctx)
            print(f'[{key} pdf {i} | p. {lab}] ...{flat[s:e]}...'); n += 1
else:
    lines = txt.split('\n')
    flat = ' '.join(txt.split())
    for m in rx.finditer(flat):
        # riga approssimata: conta le parole fino al match
        words_before = len(flat[:m.start()].split())
        cnt = 0; ln = 0
        for ln, l in enumerate(lines, 1):
            cnt += len(l.split())
            if cnt >= words_before: break
        s, e = max(0, m.start() - ctx), min(len(flat), m.end() + ctx)
        print(f'[{key} riga {ln}] ...{flat[s:e]}...'); n += 1
if n == 0:
    print(f'NON TROVATO in {key}: {pat}')
