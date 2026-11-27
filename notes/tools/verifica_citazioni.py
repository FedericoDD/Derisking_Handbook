#!/usr/bin/env python3
"""Verifica automatica delle citazioni verbatim inglesi di un file .tex.
Uso, dalla radice:  python3 -I notes/tools/verifica_citazioni.py <file.tex> [...]
Per ogni \\enquote{\\foreignlanguage{english}{...}} cerca il \\cite che segue (entro 400
caratteri), normalizza il testo (LaTeX -> testo semplice, trattini e virgolette
unificati, spazi compressi) e lo cerca nel testo della fonte, pagina per pagina, con la
stessa conversione pagina PDF -> pagina stampata di trova.py. Stampa una riga TSV:
file, riga, chiave, localizzatore, esito (TROVATA p. N | TROVATA riga N | NON TROVATA |
A VISTA), numero di parole, inizio della citazione (max 12 parole: regola sulle
citazioni brevi nei log). Proprietario: orchestratore."""
import os, re, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'sources')
sys.path.insert(0, HERE)
OFFSET = {}
exec(re.search(r'OFFSET = \{.*?\n\s*\'boehm-1986-spiral\': None\}',
               open(os.path.join(HERE, 'trova.py'), encoding='utf-8').read(), re.S).group(0))

def norm(s):
    s = unicodedata.normalize('NFKC', s)
    s = s.replace('\u00ad', '')                       # trattino morbido
    for a in '\u2010\u2011\u2012\u2013\u2014\u2015\u2212': s = s.replace(a, '-')
    for a in '\u2018\u2019\u201a\u201b\u2032': s = s.replace(a, "'")
    for a in '\u201c\u201d\u201e\u201f\u00ab\u00bb"': s = s.replace(a, '')
    s = re.sub(r'\s+', ' ', s).strip().lower()
    s = re.sub(r'\s*-\s*', '-', s)
    s = re.sub(r'-+', '-', s)
    return s

def tex2txt(t):
    t = t.replace('---', '-').replace('--', '-').replace('~', ' ').replace(r'\$', '$')
    t = t.replace(r'\%', '%').replace(r'\&', '&').replace(r'\_', '_').replace(r'\ ', ' ')
    t = re.sub(r'\\(?:enquote|emph|textit|textbf|foreignlanguage\{\w+\})\{', '', t)
    t = re.sub(r'\\[a-zA-Z]+\*?(\[[^\]]*\])?', '', t)
    t = t.replace('{', '').replace('}', '')
    return t

def extract(tex):
    """Restituisce (posizione, testo) delle citazioni \\enquote{\\foreignlanguage{english}{...}}."""
    out = []
    for m in re.finditer(r'\\enquote\{\\foreignlanguage\{english\}\{', tex):
        i = m.end(); depth = 1
        while i < len(tex) and depth:
            if tex[i] == '{': depth += 1
            elif tex[i] == '}': depth -= 1
            i += 1
        out.append((m.start(), tex[m.end():i - 1], i))
    return out

def pages(key):
    p = os.path.join(SRC, key + '.flow.txt')
    if not os.path.exists(p): p = os.path.join(SRC, key + '.txt')
    txt = open(p, encoding='utf-8', errors='replace').read()
    return txt

def find(key, q):
    txt = pages(key)
    nq = norm(q)
    if key in OFFSET:
        if OFFSET[key] is None and key == 'boehm-1986-spiral':
            return 'A VISTA'
        pg = txt.split('\f')
        hits = []
        for i, p in enumerate(pg, 1):
            if nq in norm(p):
                hits.append(i)
        # citazioni a cavallo di due pagine
        if not hits:
            for i in range(1, len(pg)):
                if nq in norm(pg[i - 1] + ' ' + pg[i]):
                    hits.append(i)
        if not hits:
            # testo su due colonne (.txt layout): ricerca sull'intero file
            alt = os.path.join(SRC, key + '.txt')
            if os.path.exists(alt):
                pl = open(alt, encoding='utf-8', errors='replace').read().split('\f')
                for i, p in enumerate(pl, 1):
                    if nq in norm(p): hits.append(i)
        if not hits: return 'NON TROVATA'
        off = OFFSET[key]
        return 'TROVATA ' + ', '.join(('pdf %d' % h) if off is None else ('p. %d' % (h - off)) for h in hits[:3])
    else:
        n = norm(txt)
        if nq in n: return 'TROVATA (fonte HTML)'
        return 'NON TROVATA'

def main(files):
    print('file\triga\tchiave\tlocalizzatore\tesito\tparole\tinizio')
    for f in files:
        tex = open(f, encoding='utf-8').read()
        for pos, q, end in extract(tex):
            line = tex.count('\n', 0, pos) + 1
            m = re.search(r'\\cite(?:\[([^\]]*)\])?\{([^},]+)', tex[end:end + 400])
            if not m:
                print('%s\t%d\t-\t-\tSENZA CITE\t-\t-' % (f, line)); continue
            loc, key = (m.group(1) or ''), m.group(2)
            plain = tex2txt(q)
            res = find(key, plain)
            words = plain.split()
            print('%s\t%d\t%s\t%s\t%s\t%d\t%s' % (f, line, key, ' '.join(loc.split()), res,
                  len(words), ' '.join(words[:12])))

if __name__ == '__main__':
    main(sys.argv[1:])
