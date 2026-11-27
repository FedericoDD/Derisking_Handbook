#!/usr/bin/env python3
"""Genera le appendici A (matrice fonti x capitoli) e C (fonti mancanti e questioni
aperte) dai file del progetto. Proprietario: orchestratore. Uso, dalla radice:
    python3 -I notes/tools/appendici.py
- A: conta i comandi \\cite che citano ciascuna chiave in ogni capitolo (01-12) e nelle
  appendici B e C; l'ordine delle chiavi e' quello di bib/references.bib.
- C: tabella delle lacune da notes/gaps.md e elenco dei marcatori \\TBD, \\TBC, \\TBW
  presenti nei .tex (file, riga, motivo; per il formato nuovo ID e descrizione). Sono esclusi gli esempi con argomento vuoto
  della guida alla lettura e del cap. 1, che illustrano i marcatori.
I file generati non vanno modificati a mano: si rigenera e si ricompila."""
import os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
P = lambda *a: os.path.join(ROOT, *a)

def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()

def strip_comments(tex):
    # toglie i commenti LaTeX (% non preceduto da backslash)
    return '\n'.join(re.sub(r'(?<!\\)%.*$', '', l) for l in tex.split('\n'))

# --- tipi di enunciato per chiave (registro.md, regola 4) -----------------------
TIPO = {
    'nasa-seh-2016': 'L', 'ecss-m-st-10c': 'N, L', 'ecss-e-hb-10-02a': 'L',
    'esa-pointing-hb': 'L', 'boehm-2000-spiral': 'L', 'infoq-2014-icsm': 'L (sec.)',
    'gao-nsiad-99-162': 'P', 'gao-26-108457': 'P', 'gao-23-105868': 'P',
    'gao-23-105868-hl': 'P', 'crs-r46925': 'P', 'crs-r41526': 'P',
    'leach-1999-ccpm': 'L (sec.)', 'lm-kelly-14': 'A', 'sobek-1999-sbce': 'L, P',
    'siemens-wp-se': 'A', 'siemens-mbse-ep1': 'A', 'siemens-mbse-ep4': 'A',
    'siemens-cole-2024': 'A', 'navalnews-2021': 'A', 'rheinmetall-2022': 'A',
    'rheinmetall-2023': 'A', 'govuk-2022-dragonfire': 'A', 'govuk-2024-dragonfire': 'A',
    'govuk-2025-dragonfire': 'A', 'ultralytics-home': 'A', 'ultralytics-okrs': 'A',
    'ultralytics-product-dev': 'A', 'ultralytics-values': 'A',
    'ultralytics-onboarding': 'A', 'ultralytics-docs': 'A',
    'bennett-lemoine-2014': 'L (bozza)', 'pmbok-7': 'L', 'goldratt-1997-cc': 'romanzo',
    'boehm-2014-icsm': 'L', 'boehm-1986-spiral': 'L (scans.)',
}

def bib_keys():
    return re.findall(r'^@\w+\{([^,\s]+),', read(P('bib', 'references.bib')), re.M)

def cites(tex):
    """Elenco delle chiavi citate, una voce per ogni chiave di ogni comando \\cite."""
    out = []
    for m in re.finditer(r'\\cite(?:\s*\[[^\]]*\])*\s*\{([^}]*)\}', tex):
        out += [k.strip() for k in m.group(1).split(',') if k.strip()]
    return out

def esc(s):
    rep = {'\\': r'\textbackslash{}', '&': r'\&', '%': r'\%', '#': r'\#', '_': r'\_',
           '{': r'\{', '}': r'\}', '~': r'\textasciitilde{}', '^': r'\^{}', '$': r'\$',
           '\u2212': r'$-$', '\u2194': r'$\leftrightarrow$', '\u2192': r'$\rightarrow$',
           '\u2260': r'$\neq$', '\u00a9': r'\textcopyright{}', '\u2248': r'$\approx$'}
    return ''.join(rep.get(c, c) for c in s)

def tt(s):
    """\\texttt spezzabile: punti di a capo dopo / - _ . : e prima di [ ( """
    t = esc(s)
    t = re.sub(r'(/|-|\\_|\.|:)', r'\1\\allowbreak{}', t)
    t = re.sub(r'(\[|\()', r'\\allowbreak{}\1', t)
    return r'\texttt{' + t + '}'

def md2tex(s):
    """Converte una cella markdown di gaps.md in LaTeX (codice, grassetto, escape)."""
    parts = re.split(r'(`[^`]*`)', s)
    out = []
    for p in parts:
        if p.startswith('`') and p.endswith('`') and len(p) > 1:
            out.append(tt(p[1:-1]))
        else:
            t = esc(p)
            t = re.sub(r'\*\*(.+?)\*\*', r'\\textbf{\1}', t)
            t = re.sub(r'\*(.+?)\*', r'\\emph{\1}', t)
            out.append(t)
    return ''.join(out)

HEADER = """%% =============================================================================
%%  %s
%%  Proprietario: orchestratore. FILE GENERATO da notes/tools/appendici.py:
%%  non modificare a mano; rigenerare e ricompilare.
%% =============================================================================
"""

# --- Appendice A ------------------------------------------------------------------
def appendice_a():
    chap = sorted(f for f in os.listdir(P('chapters')) if f.endswith('.tex'))
    cols = [(f[:2].lstrip('0'), P('chapters', f)) for f in chap]
    cols.append(('B--C', None))
    counts = {}
    for lab, path in cols:
        if path:
            ks = cites(strip_comments(read(path)))
        else:
            ks = cites(strip_comments(read(P('appendices', 'B-corrispondenza-terminologica.tex'))))
            ks += cites(strip_comments(read(P('appendices', 'C-fonti-mancanti.tex'))))
        for k in ks:
            counts[(k, lab)] = counts.get((k, lab), 0) + 1
    keys = bib_keys()
    unknown = sorted({k for (k, _) in counts} - set(keys))
    if unknown:
        sys.exit('Chiavi citate ma assenti dalla bibliografia: ' + ', '.join(unknown))
    ncol = len(cols)
    L = [HEADER % 'Appendice A -- Matrice delle fonti']
    L.append(r'\chapter{Matrice delle fonti}')
    L.append(r'\label{app:A}')
    L.append('')
    L.append(r"""La \cref{tab:app-matrice} mostra quante volte ogni fonte è citata in ciascun
capitolo. La matrice è ricavata in modo automatico dai comandi di citazione presenti nei
file sorgente (script \texttt{notes/tools/appendici.py}): ogni chiave di ogni comando
\verb|\cite| conta una volta. La colonna \enquote{Tipo} riporta il tipo di enunciato
prevalente della fonte (\cref{tab:intro-tipi-enunciato}): \textsf{N} requisito normativo;
\textsf{L} raccomandazione o linea guida; \textsf{P} pratica osservata; \textsf{A}
affermazione aziendale o governativa. Le note fra parentesi indicano una fonte secondaria
(\emph{sec.}), una bozza non corretta, una scansione verificata a vista o un romanzo
(\cref{sec:intro-fonti}). Il trattino indica che la fonte non è citata nel capitolo.""")
    L.append('')
    spec = r'@{}L{0.25\textwidth}L{0.075\textwidth}' + 'C{0.033\\textwidth}' * ncol + r'C{0.045\textwidth}@{}'
    L.append(r'\begingroup\scriptsize\setlength{\tabcolsep}{2.2pt}')
    L.append(r'\begin{xltabular}{\textwidth}{' + spec + '}')
    L.append(r'  \caption{Matrice delle fonti: numero di citazioni per capitolo (colonne 1--12)'
             r' e nelle appendici B e C. Generata dai sorgenti.}')
    L.append(r'  \label{tab:app-matrice}\\')
    head = (r'  \toprule' + '\n' + r'  \theadrow \thd{Chiave} & \thd{Tipo} & ' +
            ' & '.join(r'\thd{' + lab + '}' for lab, _ in cols) + r' & \thd{Tot.} \\' +
            '\n' + r'  \midrule')
    L.append(head + '\n' + r'  \endfirsthead')
    L.append(head + '\n' + r'  \endhead')
    L.append(r'  \midrule' + '\n' + r'  \multicolumn{%d}{r}{\footnotesize\itshape continua nella pagina seguente}\\' % (ncol + 3))
    L.append(r'  \endfoot' + '\n' + r'  \bottomrule' + '\n' + r'  \endlastfoot')
    nocite = []
    for k in keys:
        row = [counts.get((k, lab), 0) for lab, _ in cols]
        tot = sum(row)
        if tot == 0:
            nocite.append(k)
        cells = ' & '.join(str(n) if n else '--' for n in row)
        ref = (r' \cite{%s}' % k) if tot else ''
        L.append(r'  \texttt{%s}%s & %s & %s & %d \\' % (esc(k), ref, TIPO.get(k, '?'), cells, tot))
    L.append(r'\end{xltabular}')
    L.append(r'\endgroup')
    L.append('')
    if nocite:
        L.append(r'Fonti presenti in bibliografia ma non citate nel testo: ' +
                 ', '.join(r'\texttt{%s}' % esc(k) for k in nocite) +
                 r'. Non compaiono nella bibliografia stampata, che elenca solo le fonti citate.')
    else:
        L.append(r'Tutte le voci della bibliografia sono citate almeno una volta.')
    L.append('')
    return '\n'.join(L) + '\n'

# --- Appendice C ------------------------------------------------------------------
def gaps_rows():
    rows = []
    for line in read(P('notes', 'gaps.md')).split('\n'):
        if re.match(r'^\| G-\d+', line):
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            rows.append(cells)
    return rows

def markers():
    files = []
    for d in ('chapters', 'frontmatter', 'glossary', 'config', 'appendices'):
        for f in sorted(os.listdir(P(d))):
            if f.endswith('.tex') and f not in ('C-fonti-mancanti.tex', 'D-registro-aperti.tex'):
                files.append(os.path.join(d, f))
    out = []
    for rel in files:
        raw = read(P(rel)).split('\n')
        tex = strip_comments(read(P(rel)))
        for m in re.finditer(r'\\(TBD|TBC|TBW)', tex):
            i = m.end(); arg = ''
            if i < len(tex) and tex[i] == '[':
                depth = 0; j = i
                while j < len(tex):
                    if tex[j] == '[': depth += 1
                    elif tex[j] == ']':
                        depth -= 1
                        if depth == 0: break
                    j += 1
                arg = tex[i + 1:j]
            line = tex.count('\n', 0, m.start()) + 1
            if not arg.strip():
                # senza motivo: si usa il commento della stessa riga, se c'e';
                # altrimenti e' un esempio illustrativo (guida alla lettura, cap. 1 e 12)
                cm = re.search(r'(?<!\\)%\s*(.*)$', raw[line - 1])
                if not cm or not cm.group(1).strip():
                    continue
                arg = esc(cm.group(1).strip()) + ' (dal commento del sorgente)'
            if '|' in arg:
                # formato nuovo [ID | descrizione | materiale | dove]: ID e descrizione;
                # il resto e' nel registro dei punti aperti (appendice D)
                f = [x.strip() for x in arg.split('|')]
                arg = r'\texttt{%s}: %s' % (esc(f[0]), f[1] if len(f) > 1 else '')
            out.append((rel, line, m.group(1), ' '.join(arg.split())))
    return out

def appendice_c():
    L = [HEADER % 'Appendice C -- Fonti mancanti e questioni aperte']
    L.append(r'\chapter{Fonti mancanti e questioni aperte}')
    L.append(r'\label{app:C}')
    L.append('')
    L.append(r"""Questa appendice raccoglie ciò che il manuale non può dire con le fonti della
cartella. La \cref{tab:app-fonti-mancanti} riporta le lacune note, ciascuna con un
identificativo stabile (G-nn) richiamato nel testo; la \cref{tab:app-marcatori} elenca i
marcatori \TBD{}, \TBC{} e \TBW{} presenti nei capitoli, con il file e la riga in cui si
trovano. Entrambe sono generate dai file di lavoro (\texttt{notes/gaps.md} e sorgenti
\LaTeX) con lo script \texttt{notes/tools/appendici.py}. Le assenze dichiarate sono state
controllate con ricerche sul testo delle fonti; una lacuna si chiude solo quando la fonte
mancante entra nella cartella.""")
    L.append('')
    L.append(r'\section{Lacune note}')
    L.append(r'\label{sec:app-lacune}')
    L.append('')
    L.append(r'\begingroup\scriptsize\renewcommand{\arraystretch}{1.15}')
    L.append(r'\begin{xltabular}{\textwidth}{@{}L{0.06\textwidth}L{0.15\textwidth}YL{0.11\textwidth}L{0.2\textwidth}@{}}')
    L.append(r'  \caption{Lacune note: fonti mancanti o incomplete (da \texttt{notes/gaps.md}).}')
    L.append(r'  \label{tab:app-fonti-mancanti}\\')
    head = (r'  \toprule' + '\n' + r'  \theadrow \thd{ID} & \thd{Argomento} & \thd{Che cosa manca} & '
            r'\thd{Dove serve} & \thd{Trattamento nel testo} \\' + '\n' + r'  \midrule')
    L.append(head + '\n' + r'  \endfirsthead')
    L.append(head + '\n' + r'  \endhead')
    L.append(r'  \midrule' + '\n' + r'  \multicolumn{5}{r}{\footnotesize\itshape continua nella pagina seguente}\\')
    L.append(r'  \endfoot' + '\n' + r'  \bottomrule' + '\n' + r'  \endlastfoot')
    for c in gaps_rows():
        c = (c + [''] * 5)[:5]
        L.append('  ' + ' & '.join(md2tex(x) for x in c) + r' \\')
    L.append(r'\end{xltabular}')
    L.append(r'\endgroup')
    L.append('')
    L.append(r'\section{Marcatori nel testo}')
    L.append(r'\label{sec:app-marcatori}')
    L.append('')
    mk = markers()
    L.append(r"""Ogni marcatore segnala un punto in cui il testo dipende da una fonte che manca o da
un dato da confermare. Il motivo è riportato come scritto nel sorgente; per i marcatori
con identificativo, materiale necessario e dove cercarlo sono nel registro dei punti aperti
(\cref{app:D}). Sono esclusi gli
esempi senza motivo della guida alla lettura e del \cref{cap:introduzione}, che illustrano
l'uso dei marcatori.""")
    L.append('')
    L.append(r'\begingroup\scriptsize\renewcommand{\arraystretch}{1.15}')
    L.append(r'\begin{xltabular}{\textwidth}{@{}L{0.3\textwidth}L{0.05\textwidth}L{0.06\textwidth}Y@{}}')
    L.append(r'  \caption{Marcatori \TBD{}, \TBC{} e \TBW{} presenti nei sorgenti, con file e riga.}')
    L.append(r'  \label{tab:app-marcatori}\\')
    head = (r'  \toprule' + '\n' + r'  \theadrow \thd{File} & \thd{Riga} & \thd{Tipo} & \thd{Motivo} \\' + '\n' + r'  \midrule')
    L.append(head + '\n' + r'  \endfirsthead')
    L.append(head + '\n' + r'  \endhead')
    L.append(r'  \midrule' + '\n' + r'  \multicolumn{4}{r}{\footnotesize\itshape continua nella pagina seguente}\\')
    L.append(r'  \endfoot' + '\n' + r'  \bottomrule' + '\n' + r'  \endlastfoot')
    for rel, line, kind, arg in mk:
        L.append(r'  %s & %d & %s & %s \\' % (tt(rel), line, kind, arg))
    L.append(r'\end{xltabular}')
    L.append(r'\endgroup')
    L.append('')
    return '\n'.join(L) + '\n', mk

if __name__ == '__main__':
    # C prima di A: la matrice conta anche le citazioni dell'appendice C
    c, mk = appendice_c()
    with open(P('appendices', 'C-fonti-mancanti.tex'), 'w', encoding='utf-8') as f:
        f.write(c)
    a = appendice_a()
    with open(P('appendices', 'A-matrice-fonti.tex'), 'w', encoding='utf-8') as f:
        f.write(a)
    print('Appendice C: %d lacune, %d marcatori' % (len(gaps_rows()), len(mk)))
    print('Appendice A: %d chiavi' % len(bib_keys()))
