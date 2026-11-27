#!/usr/bin/env python3
"""Registro dei punti aperti del Derisking Handbook. Proprietario: orchestratore.
Uso, dalla radice del progetto (solo libreria standard):
    python3 -I notes/tools/registro_aperti.py

Raccoglie:
  1. i marcatori \\TBD, \\TBC, \\TBW dei .tex (chapters, appendices, frontmatter, glossary,
     figures) nei due formati:
       - nuovo  \\TBC[ID | descrizione | materiale necessario | dove cercarlo]
       - semplice \\TBC[motivo]: ID provvisorio «da migrare: <file>:<n>» (n = numero
         d'ordine del marcatore semplice nel file), stato «da migrare»;
     ignora le menzioni senza argomento (\\TBC, \\TBC{}), i commenti e le definizioni di
     macro;
  2. le lacune G-nn di notes/gaps.md, con il collegamento lacuna <-> marcatore quando il
     testo del marcatore cita «G-nn» o quando la lacuna cita l'ID o il testo del marcatore;
  3. i dati bibliografici dichiarati mancanti nei campi note/addendum di
     bib/references.bib (ID «BIB:<chiave>»), collegati alle lacune bibliografiche;
  4. le figure delle fonti non leggibili come testo (immagini, grafica, scansioni) da
     notes/gaps.md, notes/registro.md e notes/sources/README-fonti.md (ID «IMG:G-nn» o
     «IMG:<chiave>»).

Genera appendices/D-registro-aperti.tex (label app:D), notes/aperti.md e notes/aperti.csv.

Colonne dell'utente: «stato» (aperto / in corso / chiuso; per i marcatori semplici anche
«da migrare») e «note utente». Il CSV esistente e' la sorgente di queste colonne: lo
script lo legge per primo e unisce per ID. «note utente» non viene mai toccata. «stato»
viene aggiornato solo se l'utente non l'ha cambiato, cioe' se coincide ancora con
«stato rilevato» dell'esecuzione precedente; altrimenti resta quello scritto dall'utente.
Gli ID spariti dai sorgenti restano nel CSV con «stato rilevato» = chiuso (gli ID
provvisori «da migrare» spariti senza note dell'utente vengono eliminati: il marcatore e'
stato migrato e ha ora un ID vero)."""
import csv, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
P = lambda *a: os.path.join(ROOT, *a)

DIRS = ('frontmatter', 'chapters', 'figures', 'appendices', 'glossary')
GENERATED = {'appendices/D-registro-aperti.tex'}
CSV_COLS = ['id', 'tipo', 'capitolo', 'posizione', 'descrizione', 'materiale',
            'dove_cercarlo', 'lacuna', 'stato_rilevato', 'stato', 'note_utente']
STATI = ('aperto', 'in corso', 'chiuso', 'da migrare')


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def strip_comments(tex):
    """Toglie i commenti LaTeX (% non preceduto da backslash) conservando le righe."""
    return '\n'.join(re.sub(r'(?<!\\)%.*$', '', l) for l in tex.split('\n'))


def one_line(s):
    return ' '.join(s.split())


# --- conversioni di testo ---------------------------------------------------------
def esc(s):
    rep = {'\\': r'\textbackslash{}', '&': r'\&', '%': r'\%', '#': r'\#', '_': r'\_',
           '{': r'\{', '}': r'\}', '~': r'\textasciitilde{}', '^': r'\^{}', '$': r'\$',
           '\u2212': r'$-$', '\u2194': r'$\leftrightarrow$', '\u2192': r'$\rightarrow$',
           '\u2260': r'$\neq$', '\u00a9': r'\textcopyright{}', '\u2248': r'$\approx$'}
    return ''.join(rep.get(c, c) for c in s)


def tt(s):
    t = esc(s)
    t = re.sub(r'(/|-|\\_|\.|:)', r'\1\\allowbreak{}', t)
    return r'\texttt{' + t + '}'


def md2tex(s):
    """Cella markdown di gaps.md -> LaTeX (codice, grassetto, corsivo, escape)."""
    out = []
    for p in re.split(r'(`[^`]*`)', s):
        if p.startswith('`') and p.endswith('`') and len(p) > 1:
            out.append(tt(p[1:-1]))
        else:
            t = esc(p)
            t = re.sub(r'\*\*(.+?)\*\*', r'\\textbf{\1}', t)
            t = re.sub(r'\*(.+?)\*', r'\\emph{\1}', t)
            out.append(t)
    return ''.join(out)


def tex2txt(s):
    """Testo LaTeX di un marcatore -> testo semplice (CSV e markdown)."""
    t = s.replace('~', ' ').replace(r'\,', ' ').replace('--', '–')
    t = re.sub(r'\\(?:emph|textit|textbf|eng|texttt|path|enquote|foreignlanguage\{[^}]*\})\{([^{}]*)\}',
               r'\1', t)
    t = re.sub(r'\\textcopyright(\{\})?\s*', '© ', t)
    t = re.sub(r'\\ldots(\{\})?', '…', t)
    t = re.sub(r'\$-\$', '−', t)
    t = re.sub(r'\\([&%#_$])', r'\1', t)
    t = re.sub(r'\\[a-zA-Z]+\*?(\{\})?\s*', '', t)
    t = t.replace('{', '').replace('}', '')
    return one_line(t)


def md_cell(s):
    return s.replace('|', '\\|').replace('\n', ' ')


# --- 1. marcatori -----------------------------------------------------------------
def split_top(s, sep='|'):
    """Divide s ai separatori fuori dalle graffe."""
    parts, depth, cur = [], 0, ''
    for c in s:
        if c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
        if c == sep and depth == 0:
            parts.append(cur)
            cur = ''
        else:
            cur += c
    parts.append(cur)
    return [p.strip() for p in parts]


def opt_arg(tex, i):
    """Argomento opzionale [...] che inizia in tex[i] (graffe e quadre bilanciate)."""
    if i >= len(tex) or tex[i] != '[':
        return None, i
    depth_sq, depth_br, j = 0, 0, i
    while j < len(tex):
        c = tex[j]
        if c == '{':
            depth_br += 1
        elif c == '}':
            depth_br -= 1
        elif c == '[' and depth_br == 0:
            depth_sq += 1
        elif c == ']' and depth_br == 0:
            depth_sq -= 1
            if depth_sq == 0:
                return tex[i + 1:j], j + 1
        j += 1
    return None, i


def chapter_of(rel):
    base = os.path.basename(rel)
    m = re.match(r'(\d\d)-', base)
    if m and rel.split('/')[0] in ('chapters', 'figures'):
        return m.group(1)
    if rel.startswith('appendices/'):
        return 'App. ' + base[0]
    if rel.startswith('frontmatter/') or base.startswith('FR-') or base.startswith('00-'):
        return 'FR'
    if rel.startswith('glossary/'):
        return 'GL'
    return '?'


def tex_files():
    out = []
    for d in DIRS:
        if not os.path.isdir(P(d)):
            continue
        for f in sorted(os.listdir(P(d))):
            rel = d + '/' + f
            if f.endswith('.tex') and rel not in GENERATED:
                out.append(rel)
    return out


MACRODEF = re.compile(r'\\(?:new|renew|provide)command|\\(?:New|Renew|Provide|Declare)DocumentCommand|\\def\b|\\let\b')


def markers():
    rows, warnings = [], []
    for rel in tex_files():
        tex = strip_comments(read(P(rel)))
        n_simple = 0
        for m in re.finditer(r'\\(TBD|TBC|TBW)(?![a-zA-Z])', tex):
            line_start = tex.rfind('\n', 0, m.start()) + 1
            if MACRODEF.search(tex[line_start:m.start()]):
                continue          # definizione di macro, non un marcatore
            i = m.end()
            while i < len(tex) and tex[i] in ' \t':
                i += 1
            arg, _ = opt_arg(tex, i)
            if arg is None or not arg.strip():
                continue          # menzione \TBC o \TBC{}: non e' un punto aperto
            line = tex.count('\n', 0, m.start()) + 1
            kind = m.group(1)
            if '|' in arg:
                f = split_top(arg)
                if len(f) != 4:
                    warnings.append('%s:%d: il marcatore ha %d campi invece di 4' % (rel, line, len(f)))
                f = (f + [''] * 4)[:4]
                if not re.fullmatch(r'Q-(\d\d|AA|AB|AC|AD|GL|BIB|FR)-\d{3}', f[0]):
                    warnings.append('%s:%d: ID non conforme: %r' % (rel, line, f[0]))
                rows.append(dict(id=f[0], tipo=kind, formato='nuovo', file=rel, riga=line,
                                 capitolo=chapter_of(rel), descr_tex=one_line(f[1]),
                                 mat_tex=one_line(f[2]), dove_tex=one_line(f[3])))
            else:
                n_simple += 1
                rows.append(dict(id='da migrare: %s:%d' % (rel, n_simple), tipo=kind,
                                 formato='semplice', file=rel, riga=line,
                                 capitolo=chapter_of(rel), descr_tex=one_line(arg),
                                 mat_tex='', dove_tex=''))
    # stesso ID in piu' punti: vale la prima occorrenza (come per la label nel PDF)
    seen, out = {}, []
    for r in rows:
        if r['id'] in seen:
            seen[r['id']]['altre'].append('%s:%d' % (r['file'], r['riga']))
            if r['tipo'] != seen[r['id']]['tipo']:
                warnings.append('%s: tipo diverso (%s, %s) per lo stesso ID' % (r['id'], seen[r['id']]['tipo'], r['tipo']))
            continue
        r['altre'] = []
        seen[r['id']] = r
        out.append(r)
    return out, warnings


# --- 2. lacune ----------------------------------------------------------------------
def gaps():
    out = []
    for line in read(P('notes', 'gaps.md')).split('\n'):
        if re.match(r'^\| G-\d+', line):
            c = [x.strip() for x in line.strip().strip('|').split('|')]
            c = (c + [''] * 5)[:5]
            out.append(dict(id=c[0], argomento=c[1], manca=c[2], dove_serve=c[3],
                            trattamento=c[4], testo=' '.join(c)))
    return out


def gap_state(g):
    if re.search(r'\*\*Risolta', g['manca']):
        return 'chiuso'
    if re.search(r'\*\*In parte risolta', g['manca']):
        return 'in corso'
    return 'aperto'


def norm(s):
    return re.sub(r'[^a-z0-9àèéìòù]+', ' ', s.lower()).split()


def chapters_of_gap(dove):
    """«Dove serve» di gaps.md -> elenco compatto (2, 3; B; Bibl.; GL)."""
    t = re.sub(r'`[^`]*`', '', dove)
    out = re.findall(r'\b\d{1,2}\b', t)
    out += re.findall(r'app\.\s*([A-D])\b', t)
    if 'bibliografia' in t:
        out.append('Bibl.')
    if 'glossario' in t:
        out.append('GL')
    return ', '.join(out) or '—'


def link_marker_gaps(mk, gp):
    """Collegamento marcatore <-> lacuna: G-nn nel marcatore, ID o testo del marcatore
    nella lacuna (testo dei `\\TBx[...]` citati in gaps.md)."""
    for r in mk:
        txt = ' '.join([r['descr_tex'], r['mat_tex'], r['dove_tex']])
        links = set(re.findall(r'G-\d\d', txt))
        mw = norm(tex2txt(r['descr_tex']))
        for g in gp:
            if r['id'] in g['testo']:
                links.add(g['id'])
            for cited in re.findall(r'\\TB[DCW]\[([^\]`]*)', g['testo']):
                cw = norm(re.split(r'[:…]', cited)[0])
                if len(cw) >= 3 and mw[:len(cw)] == cw:
                    links.add(g['id'])
        r['lacuna'] = ', '.join(sorted(links))
    # lacune che citano solo il tipo del marcatore (es. «`\TBW` nel cap. 5»): collegamento
    # se nei capitoli della lacuna c'e' un solo marcatore di quel tipo non ancora collegato
    for g in gp:
        for kind in re.findall(r'`\\(TB[DCW])`', g['testo']):
            caps = set(re.findall(r'\b\d{1,2}\b', re.sub(r'`[^`]*`', '', g['dove_serve'])))
            cand = [r for r in mk if r['tipo'] == kind and not r['lacuna']
                    and r['capitolo'].lstrip('0') in caps]
            if len(cand) == 1:
                cand[0]['lacuna'] = g['id']


# --- 3. bibliografia ----------------------------------------------------------------
MISSING = re.compile(r'non riportat|senza indicarne|non indicat', re.I)


def bib_missing(gp):
    src = read(P('bib', 'references.bib'))
    out = []
    for m in re.finditer(r'@\w+\{([^,\s]+),(.*?)\n\}', src, re.S):
        key, body = m.group(1), m.group(2)
        sent = []
        for fld in ('note', 'addendum'):
            fm = re.search(r'\b' + fld + r'\s*=\s*\{', body)
            if not fm:
                continue
            i, depth = fm.end(), 1
            j = i
            while j < len(body) and depth:
                depth += {'{': 1, '}': -1}.get(body[j], 0)
                j += 1
            val = one_line(body[i:j - 1])
            for s in re.split(r'(?<=[.;])\s+(?=[A-Z])', val):
                if MISSING.search(s):
                    sent.append(s.rstrip('.;') + '.')
        if not sent:
            continue
        segs = set(key.split('-'))
        links = set()
        for g in gp:
            if 'bibliografia' not in g['dove_serve'] and not re.search(
                    r'\b(data|url|autore|rivista|anno)\b[^;|]*(non riportat|senza indicarne)',
                    g['manca'], re.I):
                continue
            for w in norm(g['argomento']):
                if w in segs and (len(w) >= 4 and not re.fullmatch(r'\d{4}', w)
                                  or re.fullmatch(r'[a-z]+\d+', w)):
                    links.add(g['id'])
        out.append(dict(id='BIB:' + key, tipo='bib', capitolo='Bibl.', file='bib/references.bib',
                        descr_tex=r'Voce %s: ' % tt(key) + ' '.join(sent),
                        mat_tex='il dato bibliografico mancante, da una copia della fonte o '
                                'da un catalogo', dove_tex='da individuare',
                        lacuna=', '.join(sorted(links))))
    return out


# --- 4. figure delle fonti non leggibili come testo ----------------------------------
IMGRE = re.compile(r'immagin|grafica|scansione|non è leggibile|non leggibil|senza testo|scanned|no usable text', re.I)


def keys_in(text, keys):
    t = re.sub(r'[/\s]+', '-', text.lower())
    return {k for k in keys if k in t}


def bib_files():
    """chiave -> nome del file della fonte (campo note «File: ...»)."""
    out = {}
    src = read(P('bib', 'references.bib'))
    for m in re.finditer(r'@\w+\{([^,\s]+),(.*?)\n\}', src, re.S):
        fm = re.search(r'File:\s*(?:\\path\{)?([^}\n]+?)(?:\}|,?\s*nella|\s*$)', m.group(2), re.M)
        if fm:
            out[m.group(1)] = os.path.basename(fm.group(1).strip())
    return out


def unreadable_figures(gp):
    keys = list(bib_files().keys())
    files = bib_files()
    out, covered = [], set()
    for g in gp:
        if IMGRE.search(g['manca']) or IMGRE.search(g['argomento']):
            ks = keys_in(g['testo'], keys)
            ks |= {k for k, f in files.items() if f and f in g['testo']}
            covered |= ks
            out.append(dict(id='IMG:' + g['id'], tipo='figura fonte',
                            capitolo=chapters_of_gap(g['dove_serve']),
                            file='notes/gaps.md',
                            descr_tex=md2tex(g['argomento']) + ': ' + md2tex(g['manca']),
                            descr_txt=(g['argomento'] + ': ' + g['manca']).replace('*', '').replace('`', ''),
                            mat_tex='lettura a vista sul PDF originale (pdftoppm) e '
                                    'trascrizione verificata, oppure una versione testuale',
                            dove_tex='file della fonte nella cartella: ' +
                                     (', '.join(tt(k) for k in sorted(ks)) or 'vedi lacuna'),
                            lacuna=g['id']))
    extra = {}
    for rel in (('notes', 'registro.md'), ('notes', 'sources', 'README-fonti.md')):
        for line in read(P(*rel)).split('\n'):
            if not IMGRE.search(line):
                continue
            ks = keys_in(' '.join(re.findall(r'`([^`]+)`', line)), keys)
            ks |= {k for k, f in files.items() if f and '`%s`' % f in line}
            for k in ks - covered:
                extra.setdefault(k, '/'.join(rel))
    for k, where in sorted(extra.items()):
        out.append(dict(id='IMG:' + k, tipo='figura fonte', capitolo='—', file=where,
                        descr_tex=r'Fonte %s: contenuto grafico o scansione non '
                                  r'leggibile come testo (%s)' % (tt(k), tt(where)),
                        mat_tex='lettura a vista sul PDF originale (pdftoppm)',
                        dove_tex=r'file della fonte nella cartella: %s' % tt(k),
                        lacuna=''))
    return out


# --- unione con il CSV esistente ------------------------------------------------------
def load_csv():
    path = P('notes', 'aperti.csv')
    if not os.path.exists(path):
        return {}, []
    with open(path, encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    return {r['id']: r for r in rows}, [r['id'] for r in rows]


def merge(current, old, old_order):
    """current: righe rilevate (con stato_rilevato). old: CSV precedente per ID."""
    out = []
    ids = set()
    for r in current:
        o = old.get(r['id'])
        if o is None:
            r['stato'] = r['stato_rilevato']
            r['note_utente'] = ''
        else:
            r['note_utente'] = o.get('note_utente', '')
            us = (o.get('stato') or '').strip()
            if not us or us == (o.get('stato_rilevato') or '').strip():
                r['stato'] = r['stato_rilevato']      # l'utente non l'ha toccato
            else:
                r['stato'] = us                       # scritto dall'utente: si conserva
        r['presente'] = True
        out.append(r)
        ids.add(r['id'])
    # ID spariti dai sorgenti
    for oid in old_order:
        if oid in ids:
            continue
        o = dict(old[oid])
        user_touched = (o.get('note_utente') or '').strip() or \
            ((o.get('stato') or '').strip() not in ('', (o.get('stato_rilevato') or '').strip()))
        if oid.startswith('da migrare:') and not user_touched:
            continue
        if (o.get('stato') or '').strip() in ('', (o.get('stato_rilevato') or '').strip()):
            o['stato'] = 'chiuso'                     # stato non toccato dall'utente
        o['stato_rilevato'] = 'chiuso'
        o['presente'] = False
        out.append(o)
    return out


def row_for_csv(r):
    if 'descr_tex' in r:
        pos = '%s:%s' % (r['file'], r['riga']) if r.get('riga') else r['file']
        if r.get('altre'):
            pos += '; ' + '; '.join(r['altre'])
        return dict(id=r['id'], tipo=r['tipo'], capitolo=r['capitolo'], posizione=pos,
                    descrizione=r.get('descr_txt') or tex2txt(r['descr_tex']), materiale=tex2txt(r['mat_tex']),
                    dove_cercarlo=tex2txt(r['dove_tex']), lacuna=r.get('lacuna', ''),
                    stato_rilevato=r['stato_rilevato'], stato=r['stato'],
                    note_utente=r['note_utente'])
    return {c: r.get(c, '') for c in CSV_COLS}


# --- uscite ---------------------------------------------------------------------------
HEADER = """%% =============================================================================
%%  Appendice D -- Registro dei punti aperti
%%  Proprietario: orchestratore. FILE GENERATO da notes/tools/registro_aperti.py:
%%  non modificare a mano; rigenerare e ricompilare. Stato e note dell'utente:
%%  notes/aperti.csv.
%% =============================================================================
"""


def fmt_lacuna(s):
    """Cella «Lacuna» dell'appendice D: G-nn e marcatori collegati in forma compatta."""
    if not s:
        return '—'
    s = s.replace(r'$\leftrightarrow$', '↔')
    out = []
    for part in s.split(' ↔ '):
        items = []
        for x in part.split(', '):
            m = re.match(r'da migrare: \w+/(\d\d)?', x)
            items.append(r'\textit{da migrare} (cap.~%s)' % m.group(1) if m and m.group(1)
                         else r'\textit{da migrare}' if m else tt(x))
        out.append(', '.join(items))
    return r' $\leftrightarrow$ '.join(out)


def appendix_d(rows, counts):
    L = [HEADER]
    L.append(r'\chapter{Registro dei punti aperti}')
    L.append(r'\label{app:D}')
    L.append('')
    L.append(r"""Questa appendice elenca i punti aperti del manuale: i marcatori \TBD{}, \TBC{} e
\TBW{} presenti nel testo, le figure delle fonti che non si possono leggere come testo, i
dati bibliografici mancanti e le lacune delle fonti (\cref{app:C}). Ogni marcatore nel
formato completo ha un identificativo \texttt{Q-<capitolo>-<numero>}, la pagina in cui
compare, il materiale che lo chiuderebbe e il punto in cui cercarlo: \enquote{da
individuare} significa che nessuna fonte della cartella indica dove trovarlo. I marcatori
ancora nel formato semplice hanno un identificativo provvisorio (\enquote{da migrare}).
La tabella è generata dallo script \texttt{notes/tools/registro\_aperti.py}; lo stato e le
note sono quelli del file \texttt{notes/aperti.csv}.""")
    L.append('')
    L.append(r"""\paragraph{Come si chiude un punto aperto.} Si procura la fonte mancante (che entra
nella cartella delle fonti) o si prende la decisione richiesta; si scrive il contenuto con
la citazione puntuale (paragrafo e pagina) e si toglie il marcatore dal testo; se la fonte
chiude anche una lacuna, la si segna come risolta in \texttt{notes/gaps.md}; infine si
rigenera il registro. Il punto resta in \texttt{notes/aperti.csv} con stato
\enquote{chiuso} e scompare da questa tabella.""")
    L.append('')
    L.append(r'Riepilogo: ' + '; '.join('%s %d' % (k, v) for k, v in counts) + '.')
    L.append('')
    L.append(r'\begingroup\scriptsize\renewcommand{\arraystretch}{1.15}\setlength{\tabcolsep}{3pt}')
    L.append(r'\begin{xltabular}{\textwidth}{@{}L{0.135\textwidth}L{0.06\textwidth}'
             r'L{0.045\textwidth}L{0.045\textwidth}YL{0.135\textwidth}L{0.13\textwidth}'
             r'L{0.07\textwidth}L{0.06\textwidth}@{}}')
    L.append(r'  \caption{Registro dei punti aperti (generato dai sorgenti e da'
             r' \texttt{notes/aperti.csv}).}')
    L.append(r'  \label{tab:app-registro-aperti}\\')
    head = (r'  \toprule' + '\n' + r'  \theadrow \thd{\footnotesize ID} & \thd{\footnotesize Tipo} & \thd{\footnotesize Cap.} & \thd{\footnotesize Pag.} & '
            r'\thd{\footnotesize Descrizione} & \thd{\footnotesize Materiale necessario} & \thd{\footnotesize Dove cercarlo} & '
            r'\thd{\footnotesize Lacuna} & \thd{\footnotesize Stato} \\' + '\n' + r'  \midrule')
    L.append(head + '\n' + r'  \endfirsthead')
    L.append(head + '\n' + r'  \endhead')
    L.append(r'  \midrule' + '\n' + r'  \multicolumn{9}{r}{\footnotesize\itshape continua nella pagina seguente}\\')
    L.append(r'  \endfoot' + '\n' + r'  \bottomrule' + '\n' + r'  \endlastfoot')
    for r in rows:
        if not r.get('presente'):
            continue
        if r['tipo'] in ('TBD', 'TBC', 'TBW') and r.get('formato') == 'nuovo':
            pag = r'\pageref{aperto:%s}' % r['id']
            rid = tt(r['id'])
        elif r['tipo'] in ('TBD', 'TBC', 'TBW'):
            pag = '—'
            rid = r'\textit{da migrare:} ' + tt(r['id'][len('da migrare: '):])
        else:
            pag = '—'
            rid = tt(r['id'])
        if 'descr_tex' in r:
            descr, mat, dove = r['descr_tex'], r['mat_tex'] or '—', r['dove_tex'] or '—'
        else:
            descr, mat, dove = esc(r['descrizione']), esc(r['materiale']), esc(r['dove_cercarlo'])
        L.append('  ' + ' & '.join([rid, r['tipo'], r['capitolo'], pag, descr, mat, dove,
                                     fmt_lacuna(r.get('lacuna', '')), esc(r['stato'])]) + r' \\')
    L.append(r'\end{xltabular}')
    L.append(r'\endgroup')
    L.append('')
    return '\n'.join(L) + '\n'


def markdown(rows, counts, warnings):
    L = ['# Registro dei punti aperti', '',
         'File generato da `notes/tools/registro_aperti.py`: non modificare a mano.',
         'Stato e note dell\'utente si scrivono in `notes/aperti.csv` (colonne `stato` e',
         '`note_utente`) e si conservano a ogni esecuzione. Regole: `notes/registro.md`,',
         '«Aggiornamento B».', '',
         'Riepilogo: ' + '; '.join('%s %d' % (k, v) for k, v in counts) + '.', '']
    if warnings:
        L += ['## Avvisi dello script', ''] + ['- ' + w for w in warnings] + ['']
    cols = ['id', 'tipo', 'capitolo', 'posizione', 'descrizione', 'materiale',
            'dove_cercarlo', 'lacuna', 'stato', 'note_utente']
    for title, pres in (('Punti presenti nei sorgenti', True), ('Punti chiusi o non più presenti', False)):
        sel = [r for r in rows if bool(r.get('presente')) == pres]
        L += ['## ' + title, '']
        if not sel:
            L += ['Nessuno.', '']
            continue
        L.append('| ' + ' | '.join(cols) + ' |')
        L.append('|' + '---|' * len(cols))
        for r in sel:
            c = row_for_csv(r) if 'descr_tex' in r else r
            L.append('| ' + ' | '.join(md_cell(str(c.get(k, ''))) for k in cols) + ' |')
        L.append('')
    return '\n'.join(L) + '\n'


def main():
    mk, warnings = markers()
    gp = gaps()
    link_marker_gaps(mk, gp)
    for r in mk:
        r['stato_rilevato'] = 'aperto' if r['formato'] == 'nuovo' else 'da migrare'
    img = unreadable_figures(gp)
    bib = bib_missing(gp)
    for r in img + bib:
        r['stato_rilevato'] = 'aperto'
    # le lacune: righe compatte, il testo completo e' nell'appendice C
    lac = []
    for g in gp:
        lm = sorted(r['id'] for r in mk if g['id'] in r['lacuna'].split(', '))
        lac.append(dict(id=g['id'], tipo='lacuna', capitolo=chapters_of_gap(g['dove_serve']),
                        file='notes/gaps.md', descr_tex=md2tex(g['argomento']),
                        descr_txt=g['argomento'].replace('*', '').replace('`', ''),
                        mat_tex=r'fonte o dato mancante: \cref{tab:app-fonti-mancanti}',
                        dove_tex='vedi la lacuna in \\cref{app:C}',
                        lacuna=g['id'] + ((' ↔ ' + ', '.join(lm)) if lm else ''),
                        stato_rilevato=gap_state(g)))
    current = mk + img + bib + lac
    old, order = load_csv()
    rows = merge(current, old, order)
    for r in rows:
        if r.get('stato') and r['stato'] not in STATI:
            warnings.append('%s: stato %r non previsto (%s)' % (r['id'], r['stato'], '/'.join(STATI)))
    pres = [r for r in rows if r.get('presente')]
    counts = []
    for t in ('TBD', 'TBC', 'TBW'):
        counts.append(('%s (formato nuovo)' % t, sum(1 for r in pres if r['tipo'] == t and r.get('formato') == 'nuovo')))
        counts.append(('%s (da migrare)' % t, sum(1 for r in pres if r['tipo'] == t and r.get('formato') == 'semplice')))
    counts.append(('figure delle fonti', sum(1 for r in pres if r['tipo'] == 'figura fonte')))
    counts.append(('dati bibliografici', sum(1 for r in pres if r['tipo'] == 'bib')))
    counts.append(('lacune', sum(1 for r in pres if r['tipo'] == 'lacuna')))
    # la lacuna in appendice D usa caratteri gia' LaTeX: la freccia va convertita
    for r in rows:
        if r.get('presente') and 'descr_tex' in r:
            r['lacuna'] = r.get('lacuna', '').replace('↔', r'$\leftrightarrow$')
    with open(P('appendices', 'D-registro-aperti.tex'), 'w', encoding='utf-8') as f:
        f.write(appendix_d(rows, counts))
    for r in rows:
        if 'lacuna' in r:
            r['lacuna'] = r['lacuna'].replace(r'$\leftrightarrow$', '↔')
    with open(P('notes', 'aperti.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=CSV_COLS)
        w.writeheader()
        for r in rows:
            w.writerow(row_for_csv(r))
    with open(P('notes', 'aperti.md'), 'w', encoding='utf-8') as f:
        f.write(markdown(rows, counts, warnings))
    print('Punti aperti: ' + '; '.join('%s %d' % (k, v) for k, v in counts))
    print('Righe nel CSV: %d (%d presenti nei sorgenti)' % (len(rows), len(pres)))
    for w in warnings:
        print('AVVISO: ' + w, file=sys.stderr)


if __name__ == '__main__':
    main()
