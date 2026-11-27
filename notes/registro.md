# Registro dei concetti, delle fonti e delle label

Proprietario: orchestratore. Stato: Aggiornamento 3 (integrazione), 25/11/2026.
Gli scrittori **leggono** questo file e non lo modificano: le richieste di modifica
(nuovi concetti, nuove label, voci di glossario o di bibliografia) vanno restituite
all'orchestratore nel formato pronto da incollare.


## Aggiornamento B – marcatori e blocchi di ID (26/11/2026, lancio B, fase 0)

### B.1 Formato dei marcatori (obbligatorio per ogni marcatore nuovo)

```latex
\TBD[ID | descrizione | materiale necessario | dove cercarlo]
\TBC[ID | descrizione | materiale necessario | dove cercarlo]
\TBW[ID | descrizione | materiale necessario | dove cercarlo]
```

- **TBD** (*to be defined*): una scelta o un contenuto da definire; **TBC** (*to be confirmed*):
  un dato presente ma da confermare su una fonte; **TBW** (*to be written*): un contenuto da
  scrivere quando la fonte sarà disponibile.
- I quattro campi sono separati da `|` (obbligatori tutti e quattro, nell'ordine). Nel PDF
  si stampa `[TBC Q-05-101: descrizione]`; materiale e «dove cercarlo» compaiono solo
  nell'appendice D (`app:D`, registro dei punti aperti).
- **ID** = `Q-<capitolo a 2 cifre>-<3 cifre>` (es. `Q-05-101`); per i file non numerati
  `Q-AA-nnn`, `Q-AB-nnn`, `Q-AC-nnn`, `Q-AD-nnn` (appendici A–D), `Q-GL-nnn` (glossario),
  `Q-BIB-nnn` (bibliografia), `Q-FR-nnn` (frontmatter). Solo lettere maiuscole, cifre e
  trattini: l'ID entra in una label.
- **descrizione**: che cosa manca, in una frase; può contenere comandi LaTeX semplici
  (`\emph`, `\eng`), mai `|`, `]` non protetti (racchiuderli fra graffe) o un `\cite`.
- **materiale necessario**: il documento, il dato o la decisione che chiuderebbe il punto.
- **dove cercarlo**: SOLO una fonte nominata dalle fonti della cartella, con il punto in cui
  è nominata (es. «ECSS-S-ST-00-01, riferimento normativo di ECSS-M-ST-10C, §2, p. 9»),
  oppure la dicitura esatta `da individuare`. Mai fonti inventate o «probabili».
- Ogni marcatore nel formato nuovo crea `\label{aperto:ID}` (ancora nel punto del
  marcatore). Lo stesso ID può comparire più volte (es. nel capitolo proprietario e nella
  checklist): vale la **prima** occorrenza, le altre non creano label (protezione nel file
  `.aux`, nessun avviso di label duplicata). Per un punto aperto nuovo serve un ID nuovo.
- Il **formato semplice** `\TBC[motivo]` resta compilabile (stampa `[TBC: motivo]`, nessuna
  label) ma è **da migrare**: lo script dei punti aperti lo elenca con stato «da migrare» e un
  ID provvisorio `da migrare: <file>:<riga>`. Le menzioni senza argomento (`\TBC{}`, `\TBC`)
  servono solo a nominare il marcatore nel testo (guida alla lettura, cap. 1) e non sono
  punti aperti.
- Collegamento con le lacune: se il punto aperto dipende da una lacuna di `notes/gaps.md`,
  scrivere `lacuna G-nn` nel campo descrizione o materiale: lo script crea il collegamento.

### B.2 Marcatori nelle didascalie e nei titoli

Un marcatore in una didascalia richiede **sempre** il titolo breve senza marcatore:

```latex
\caption[Ciclo di vita NASA]{Ciclo di vita NASA \TBC[Q-03-101 | ... | ... | ...]}
```

altrimenti il marcatore e la sua label finiscono nell'elenco delle figure o delle tabelle.
Mai marcatori nei titoli di capitolo e di paragrafo (finiscono nell'indice e nei
segnalibri): metterli nella prima frase del paragrafo.

### B.3 Blocchi di numerazione degli ID

| Capitolo o file | 001–099 | 101–199 |
|---|---|---|
| Q-02 … Q-11 (cap. 02–11) | lancio A: migrazione dei marcatori esistenti e nuovi marcatori del testo (proprietario del capitolo nel lancio A) | lancio B: marcatori delle figure (gruppo proprietario del capitolo: g1 02–03, g2 04–05, g3 06–07, g4 08–10, g5 11) |
| Q-01, Q-12 (cap. 01, 12) | orchestratore (unità «orc») | orchestratore (unità «orc», figure dei cap. 01 e 12) |
| Q-AA, Q-AB, Q-AC, Q-AD, Q-GL, Q-BIB, Q-FR | orchestratore | — |

Copertura dei file: `chapters/NN-*.tex` e `figures/NN-*.tex` → `Q-NN` (le figure usano il
blocco 101–199 del capitolo); `appendices/A…D` → `Q-AA…Q-AD`; `glossary/` → `Q-GL`;
`bib/references.bib` → `Q-BIB`; `frontmatter/`, `figures/FR-*.tex` e `config/metadata.tex`
(identificativi del documento) → `Q-FR`. Nessun altro file contiene marcatori.

Assegnati il 26/11/2026 (migrazione, fase 0): `Q-12-001`…`Q-12-004` (cap. 12),
`Q-FR-001` (codice del documento). Il prossimo libero per l'orchestratore è `Q-12-005`,
`Q-01-001`, `Q-FR-002`. Ogni unità usa i numeri in ordine crescente nel proprio blocco e
non riusa mai un ID chiuso.

### B.4 Chiudere un punto aperto

1. Trovata la fonte (che deve entrare nella cartella delle fonti) o presa la decisione,
   si scrive il contenuto con `\cite[§ e pagina]{chiave}` e si **toglie** il marcatore dal
   `.tex`; se la fonte è nuova, si chiude anche la lacuna G-nn in `notes/gaps.md`.
2. Si esegue `python3 -I notes/tools/registro_aperti.py`: l'ID non più presente nei `.tex`
   resta in `notes/aperti.csv` con stato `chiuso` (lo script lo imposta da solo se l'utente
   non aveva già scritto uno stato) e scompare dall'appendice D.
3. Le colonne `stato` (`aperto` / `in corso` / `chiuso`) e `note utente` di
   `notes/aperti.csv` appartengono all'utente: lo script le legge e le conserva per ID,
   non le sovrascrive mai.

### B.5 Figure di processo: ID e file

- Ogni diagramma di processo ha un ID `FIG-<cap a 2 cifre>-<nn>` (es. `FIG-06-02`),
  progressivo nel capitolo (la legenda del frontmatter è `FIG-FR-01`), scritto nel commento di testa del file della figura e nel log
  `notes/<g>-diagrammi.md`.
- Un file per figura: `figures/<cap a 2 cifre>-<nome-breve>.tex` (es.
  `figures/06-spirale-1986.tex` per FIG-06-02, `fig:rischio-spirale-1986`; `<nome-breve>` =
  label senza `fig:` e senza prefisso del capitolo), contenente solo l'ambiente `figure` (o il solo
  `tikzpicture` se la figura è dentro un altro ambiente), incluso nel capitolo con
  `\input{figures/06-spirale-1986}`. Label `fig:<prefisso del capitolo>-<nome>` (§0.3).
  La legenda comune è `figures/FR-legenda.tex` (`fig:legenda-diagrammi`, guida alla
  lettura).
- Ogni figura ha `\cite[§ e pagina]{chiave}` nella didascalia per ogni istituzione
  rappresentata; i marcatori delle figure usano il blocco 101–199 del capitolo.

### B.6 Stili TikZ comuni (`style/pmdoc.sty`, accanto agli stili `dym/...`)

| Stile | Forma e colore | Uso |
|---|---|---|
| `pm base` | stile di base dei nodi (`\small`, centrato, testo `dymblue`), ereditato da tutti gli stili dei nodi | solo per nodi senza forma propria; di norma non si usa direttamente |
| `pm inizio`, `pm fine` | terminatore arrotondato, `tablehead`/`dymblue`, grassetto | inizio e fine del processo |
| `pm attivita` | rettangolo, `defbg`/`dymblue`, `text width=30mm` | attività o passo |
| `pm decisione` | rombo, `keybg`/`keyframe` | decisione; ogni uscita con un nodo `pm etichetta` |
| `pm etichetta` | testo `\footnotesize` su fondo bianco | etichette delle uscite e delle frecce |
| `pm prodotto` | documento (bordo inferiore ondulato, `tape`), `juniorbg`/`juniorframe` | documento o prodotto in uscita |
| `pm gate` | rettangolo ad angoli smussati, `mbsebg`/`mbseframe`, tratto spesso | revisione, KDP, punto di decisione formale |
| `pm ipotesi` | rettangolo tratteggiato, `warnbg`/`warnframe`, corsivo | **solo** analisi o ipotesi degli autori, mai contenuto delle fonti |
| `pm corsia=<titolo>` | riquadro `guidebg` con intestazione verticale `dymblue` a sinistra (`pm corsia titolo`) | una istituzione o un ruolo per corsia; con `fit` sullo strato di sfondo |
| `pm freccia` | freccia piena `dymblue` | flusso |
| `pm freccia ritorno` | freccia tratteggiata `dymaccent`, angoli arrotondati | ritorno, iterazione |
| `pm connettore` | cerchio numerato | rimando fra sotto-diagrammi (stesso numero ai due capi) |

Regole: font mai sotto `\footnotesize` (gli stili usano `\small` per i nodi e
`\footnotesize` per le etichette); i colori sono solo quelli della palette di `pmdoc.sty`;
le larghezze (`text width`) si possono ridurre nel singolo nodo. Legenda: `figures/FR-legenda.tex`
(`fig:legenda-diagrammi`, nella guida alla lettura). Mai fondere istituzioni nello stesso
diagramma, salvo una «corrispondenza indicativa» con una `pm corsia` e una fonte per
istituzione.

Esempio minimo:

```latex
\begin{figure}[htbp]
  \centering
  \begin{tikzpicture}[node distance=6mm and 8mm]
    \node[pm inizio] (i) {Inizio};
    \node[pm attivita, right=of i] (a) {Passo descritto dalla fonte};
    \node[pm decisione, right=of a] (d) {Esito?};
    \node[pm gate, below=of d] (g) {Revisione};
    \node[pm prodotto, right=of d] (p) {Documento};
    \node[pm ipotesi, below=of i, xshift=-6mm] (h) {Analisi degli autori};
    \draw[pm freccia] (i) -- (a);
    \draw[pm freccia] (a) -- (d);
    \draw[pm freccia] (d) -- node[pm etichetta, above] {sì} (p);
    \draw[pm freccia] (d) -- node[pm etichetta, right] {no} (g);
    \draw[pm freccia ritorno] (g.west) -| (a.south);
    \node[pm connettore, right=of p] {1};
    \begin{scope}[on background layer]
      \node[pm corsia=NASA, fit=(i)(a)(d)(p)(g)(h)] {};
    \end{scope}
  \end{tikzpicture}
  \caption[Titolo breve]{Titolo lungo con la fonte~\cite[§3.0, p.~17]{nasa-seh-2016}.}
  \label{fig:ciclo-esempio}
\end{figure}
```


### B.7 Assegnazione dei diagrammi (inventario `notes/processi.md`)

`notes/processi.md` (§1) è l'unica fonte delle assegnazioni: per ogni processo un ID FIG,
un capitolo proprietario, una sezione di inserimento, una label e un'unità. Le unità
disegnano **solo** i FIG assegnati; un processo nuovo si chiede all'orchestratore
(`notes/<g>-richieste.md`), non si aggiunge da sé.

| Unità | Capitoli | FIG assegnati |
|---|---|---|
| orc | 01, 12 | FIG-01-01, FIG-12-01 |
| g1 | 02, 03 | FIG-03-01…FIG-03-05 (cap. 02: nessun processo) |
| g2 | 04, 05 | FIG-04-01…FIG-04-05, FIG-05-01…FIG-05-03 |
| g3 | 06, 07 | FIG-06-01…FIG-06-06, FIG-07-01, FIG-07-02 |
| g4 | 08, 09, 10 | FIG-08-01…FIG-08-03, FIG-09-01, FIG-10-01…FIG-10-04 |
| g5 | 11 | FIG-11-01, FIG-11-02 (cronologia, non processo) |

Caso particolare: `fig:trade-sbce` (FIG-05-03) esiste già nel cap. 05 come schema
illustrativo; g2 lo sostituisce (stessa label, file `figures/05-sbce.tex`), senza creare una
seconda figura (`notes/processi.md`, nota 3 alla tabella). Driver di compilazione delle
unità: `build-tmp/<unità>/driver.tex`, già preparati dall'orchestratore.

## Aggiornamento 2 — destinatari e nuove fonti (24/11/2026, sera)

### A2.1 Destinatari (decisione dell'utente)
System engineer e Project Engineering Manager che affrontano la curva di apprendimento del
derisking del ciclo di vita e della gestione di progetti critici (aerospazio e difesa) in
contesto VUCA. **Non** è materiale aziendale: nessun riferimento a SunCubes, LUCY, Raptor o ad
altri progetti interni (regola 10). Il filo applicativo è lo sviluppo di armi laser a energia
diretta (DEW), trattato **solo** con le fonti pubbliche della cartella (CRS R41526, CRS R46925,
GAO-23-105868, Rheinmetall, Naval News, gov.uk). Dove il testo parla di «piccola azienda»,
riformulare per i nuovi destinatari, senza aggiungere affermazioni senza fonte.

### A2.2 Citazioni brevi (regola operativa nuova, obbligatoria)
Il PMBOK 7, il libro di Goldratt e il libro ICSM sono opere protette. Nel testo e nei log:
- citazioni verbatim **brevi**: al massimo una frase (indicativamente 25 parole);
- mai trascrivere paragrafi, tabelle intere o pagine; riassumere con parole proprie e citare la pagina;
- per leggere le fonti usare `trova.py` o `grep` mirati, non stampare pagine intere.
Un agente che riproduce passaggi lunghi viene bloccato dal filtro dei contenuti.

### A2.3 Nuove fonti (chiavi bib, scarti di pagina, note)

| Chiave | Fonte | Scarto (pag. stampata = PDF − scarto) | Note |
|---|---|---|---|
| `bennett-lemoine-2014` | Bennett & Lemoine, Business Horizons 2014, VUCA | 1 | **bozza non corretta**: dichiararlo; numeri di pagina della bozza |
| `pmbok-7` | PMI, PMBOK Guide 7ª ed. (2021) | 0 | non usa mai la sigla «VUCA» (grep, 0 occorrenze) |
| `goldratt-1997-cc` | Goldratt, *Critical Chain* (1997) | 5 | romanzo: i passaggi sono dialoghi di personaggi; dirlo |
| `boehm-2014-icsm` | Boehm et al., *The Incremental Commitment Spiral Model* (2014) | – | estratto di 62 pagine non contigue: leggere la pagina stampata nell'intestazione |
| `boehm-1986-spiral` | Boehm, *A Spiral Model of Software Development and Enhancement*, ACM SIGSOFT SEN 11(4), ago. 1986, pp. 14–24 | – | **scansione senza testo**: verifica a vista su `notes/sources/boehm-1986-spiral-pagine/p-NN.png`, esito «VERIFICATO A VISTA». Non è l'articolo IEEE Computer 1988 (assente) |

### A2.4 Concetti delle nuove fonti e capitolo proprietario
Un solo proprietario per concetto; gli altri capitoli richiamano con `\richiamo`.

| Concetto | Fonte e posizione (pagina stampata) | Proprietario |
|---|---|---|
| VUCA: definizione delle quattro componenti, esempi, distinzioni | `bennett-lemoine-2014`, pp. 1–5; Tabella 1 «Distinctions within the VUCA framework», p. 3 | cap. 02 |
| Rimedi per componente (agilità e *slack*; informazione; ristrutturazione; sperimentazione) | `bennett-lemoine-2014`, Tabella 1 p. 3 e testo pp. 3–6 | cap. 02 |
| Origine del termine (Army War College) | `bennett-lemoine-2014`, p. 2 — solo ciò che l'articolo dice | cap. 02 |
| Uncertainty performance domain: ambiguità, complessità, volatilità | `pmbok-7` §2.8, pp. 185–190 (§2.8.2–2.8.4, pp. 188–190) | cap. 02 (corrispondenza con VUCA solo come «corrispondenza indicativa», analisi degli autori) |
| Principi «Navigate complexity» e «Embrace adaptability and resiliency» | `pmbok-7` §3.9 p. 73; §3.11 p. 77 | cap. 02 |
| Development approach and life cycle performance domain | `pmbok-7` §2.3, pp. 110–126 (§2.4 inizia a p. 127) | cap. 03 |
| Tailoring (principio e sezione) | `pmbok-7` §3.7 p. 67; Guida, sez. 3 «Tailoring», pp. 197–216 (definizione p. 197; quattro passi p. 215). **Corretto il 25/11/2026**: la p. 217 apre la sez. 4 «Models, Methods, and Artifacts» | cap. 03 (accanto al tailoring NASA §3.11) |
| Modello a spirale (versione 1986) | `boehm-1986-spiral` (verifica a vista) | cap. 06 |
| Principi ICSM, «Evidence and risk-based decisions»; *feasibility evidence* | `boehm-2014-icsm`, risguardo «Principles Trump Diagrams»; risguardo sul contenuto della Feasibility Evidence Description; cap. 3 (§3.1–3.5, pp. 81–96). **Corretto il 25/11/2026**: l'estratto **non** contiene il cap. 4 (solo il titolo nell'indice, p. x); contiene risguardi, indice (pp. ix–xii), Foreword, Preface (pp. xv–xx), About the Authors (pp. xxi–xxii), Prologo (pp. 3–5), cap. 3 (pp. 81–96), indice analitico (pp. 299–310) | cap. 06 (InfoQ solo per motivazioni dei principi, cinque modi di trattare il rischio, caso della pompa) |
| Risk nel PMBOK; principio «Optimize risk responses» | `pmbok-7` §2.8.5 p. 190; §3.10 p. 75 | cap. 06 |
| Rolling wave planning; progressive elaboration | `pmbok-7` §2.3.7 «Interactions with other performance domains», p. 126 (Development approach and life cycle domain, **non** Planning domain: corretto il 25/11/2026); glossario p. 323 (rolling wave) e p. 318 (progressive elaboration); p. 188 (progressive elaboration contro l'ambiguità) | cap. 08 (cap. 02 richiama p. 188) |
| Planning performance domain | `pmbok-7` §2.4, da p. 127 | cap. 08 |
| CCPM: project buffer, feeding buffer, student syndrome | `goldratt-1997-cc` pp. 65 (project buffer), 67 (feeding buffer), 54, 64, 68 (student syndrome) | cap. 08 (Leach resta come articolo secondario) |
| Team performance domain | `pmbok-7` §2.2, da p. 95 | cap. 09 |
| Measurement performance domain | `pmbok-7` §2.7, da p. 164 | cap. 10 |

Capitoli 04, 05, 07, 11: nessuna nuova fonte assegnata. Capitoli 01 e 12 (orchestratore):
richiamano le voci sopra; il 12 contiene l'applicazione a un dimostratore DEW laser costruita
solo con i fatti dei capitoli 04 e 11.

---

## 0. Regole operative per gli scrittori

### 0.1 Testi delle fonti

| File | Uso |
|---|---|
| `notes/sources/<chiave>.txt` | estrazione canonica (PDF: `pdftotext -layout`; HTML: testo ripulito, riga 1 = `TITLE:`) |
| `notes/sources/<chiave>.flow.txt` | solo PDF: estrazione in ordine di lettura (`pdftotext` senza `-layout`). **Usarla per cercare frasi**: nel `.txt` layout le pagine a due colonne (NASA SEH, GAO, CRS, glossari) mescolano le colonne riga per riga |
| `notes/sources/lm-kelly-14.numerata.txt` | le 14 regole numerate; numerazione e titolo letti sull'immagine del PDF (nel testo estratto mancano) |
| `notes/sources/README-fonti.md` | copia del README della cartella fonti (URL, passaggi già verificati, fonti mancanti) |
| `notes/tools/trova.py` | ricerca con pagina: `python3 -I notes/tools/trova.py <chiave> "<regex>" [contesto]` |

Insidie (richiesta g1, 25/11/2026): non usare `\cite[ivi]{...}` (biblatex stampa «p. ivi»):
ripetere il localizzatore. Le voci del glossario NASA impaginate su due colonne (es. «System»,
p. 192; «Tailoring», p. 193; «Formulation Phase», p. 182) risultano spezzate nel `.flow.txt` e
intercalate nel `.txt`: cercarle con frammenti brevi.

`trova.py` appiattisce gli spazi di ogni pagina, quindi trova anche frasi spezzate su più
righe, e stampa **pagina PDF** e **pagina stampata**. Per le fonti HTML stampa la riga del
`.txt`. Se non trova nulla stampa `NON TROVATO`.

### 0.2 Numeri di pagina (pagina stampata = pagina PDF − scarto)

| Chiave | Scarto | Note |
|---|---|---|
| nasa-seh-2016 | 10 | piè di pagina "NASA SYSTEMS ENGINEERING HANDBOOK n" |
| ecss-m-st-10c, ecss-e-hb-10-02a, esa-pointing-hb, siemens-wp-se | 0 | |
| leach-1999-ccpm | 1 | numero in testa alla pagina (PDF 2 → «1», PDF 13 → «12», PDF 17 → «16»); frontespizio (PDF 1) non numerato. **Corretto il 25/11/2026** (era 0); `trova.py` aggiornato |
| boehm-2000-spiral | 12 | piè di pagina "n CMU/SEI-2000-SR-008"; pagine iniziali in numeri romani |
| gao-nsiad-99-162 | 2 | "Page n GAO/NSIAD-99-162" |
| gao-26-108457 | 12 | "Page n GAO-26-108457"; la pagina **Highlights** è la pagina PDF 4, senza numero |
| gao-23-105868 | 4 | "Page n GAO-23-105868"; Highlights = pagina PDF 2 |
| crs-r46925 | 4 | "Congressional Research Service n"; il Summary (PDF 2) non è numerato |
| gao-23-105868-hl, lm-kelly-14 | – | una sola pagina |

Nel `\cite[...]` si usa la **pagina stampata** (`p.~25`) e, quando c'è, il paragrafo
(`§3.4, p.~25`). Per pagine non numerate: `Highlights` o `Summary`. Per le fonti HTML si
usa il titolo della sezione della pagina web (es. `sez.\ «Principle 2»`), mai il numero di
riga.

### 0.3 Convenzioni delle label

- Capitoli: `cap:<nome-file-senza-numero>` (già creati, vedi tabella in §1).
- Paragrafi, tabelle, figure, definizioni: `sec:`, `tab:`, `fig:`, `def:` seguiti dal
  **prefisso del capitolo** e da un nome breve: `sec:ciclo-fasi-nasa`, `tab:maturita-trl-nasa`,
  `def:modelli-pfm`.
- Appendici: `app:A`, `app:B`, `app:C`; tabelle `tab:app-...`.
- Un concetto ha **un solo capitolo proprietario**. Gli altri lo richiamano con
  `\richiamo{label}{testo}` o con `\cref{label}`, senza ridefinirlo.
- Le label elencate qui sotto sono **impegni**: il capitolo proprietario le deve esporre.
  Label aggiuntive sono libere, purché con il prefisso giusto.

| Capitolo | File | Prefisso | Gruppo |
|---|---|---|---|
| 1 | 01-introduzione.tex | `intro` | orchestratore (alla fine) |
| 2 | 02-complessita-incertezza.tex | `compl` | [02+03] |
| 3 | 03-ciclo-di-vita-fasi.tex | `ciclo` | [02+03] |
| 4 | 04-maturita-tecnologica.tex | `maturita` | [04+05] |
| 5 | 05-trade-off-set-based.tex | `trade` | [04+05] |
| 6 | 06-sviluppo-guidato-rischio.tex | `rischio` | [06+07] |
| 7 | 07-filosofia-modelli.tex | `modelli` | [06+07] |
| 8 | 08-pianificazione-buffer.tex | `pianif` | [08+09+10] |
| 9 | 09-organizzazione-squadre.tex | `squadre` | [08+09+10] |
| 10 | 10-misurare-avanzamento.tex | `avanz` | [08+09+10] |
| 11 | 11-casi-di-studio.tex | `casi` | [11] |
| 12 | 12-checklist-pre-fase-a.tex | `check` | orchestratore |
| A, B, C | appendices/*.tex | `app` | orchestratore |

### 0.4 Insidie note (verificate sull'inventario)

1. **Sigle con significato diverso fra istituzioni** (regola 3). Nel glossario ci sono voci
   separate; usare la chiave giusta:
   - MCR: NASA *Mission Concept Review* (`\gls{mcr}`, NASA SEH p. 18, 174) ≠ ECSS
     *mission close-out review*, fine Fase F (`\gls{mcr-ecss}`, ECSS-M-ST-10C §4.4.3.8.2, p. 27).
   - PRR: ECSS *preliminary requirements review*, fine Fase A (`\gls{prr}`, ECSS-M-ST-10C
     §4.4.3.3.3, p. 23) ≠ NASA *Production Readiness Review* (`\gls{prr-nasa}`, NASA SEH p. 18).
   - MDR: NASA *Mission Definition Review* (Fase A, insieme a SDR; `\gls{mdr}`) ≠ ECSS
     *mission definition review* (fine Fase 0; `\gls{mdr-ecss}`, p. 22).
   - DM: ECSS *development model* (`\gls{dm}`) ≠ NASA *Data Management* (NASA SEH p. 151).
   - IOC: Boehm 2000 *Initial Operational Capability*, traguardo di ancoraggio (p. 5; §2.5,
     p. 14) ≠ GAO *initial operational capability*, «minimum, usefully deployable form»
     (GAO-26-108457, p. 17, nota 40) ≠ CRS R41526 (stessa forma estesa, senza definizione). Voci
     `\gls{ioc-boehm}`, `\gls{ioc-gao}`, `\gls{ioc-crs}`.
   - «Prototype»: per ECSS-E-HB-10-02A è una *filosofia* dei modelli (§5.2.5.3.2, p. 35); per il
     NASA SEH è un tipo di unità (p. 124). L'EM ECSS è «flight representative in form, fit and
     function», l'engineering unit NASA può non avere la stessa forma (p. 124).
   - ETC: ECSS-M-ST-10C *estimate to completion* (p. 11) ≠ PMBOK 7 *estimate to complete*
     (p. 174): voci `etc-ecss`, `etc-pmbok`. UAS: CRS *unmanned aircraft systems* ≠ GAO
     *uncrewed aerial systems* (GAO-23-105868, p. 15).
   - SRR, PDR, CDR: stessa espansione, ma la collocazione nelle fasi è diversa (NASA:
     SRR e MDR/SDR in Fase A; ECSS: SRR durante la Fase B). Ogni confronto va in tabella
     «corrispondenza indicativa» con fonte per colonna.
2. **Citazioni di seconda mano**:
   - CRS R46925 p. 10: «results from the lab environment and test ranges are very different
     from the tactical environment» è una frase di *officials* riportata da CRS (nota 54):
     scrivere «secondo funzionari citati dal CRS».
   - NASA SEH Fig. 2.5-1 (p. 13, costi «locked in»): il testo (p. 12) la attribuisce alla
     Defense Acquisition University, la didascalia (p. 13) dice «Adapted from
     INCOSE-TP-2003-002-04, 2015». Dichiarare entrambe le provenienze; nessuna delle due fonti è
     nella cartella (corretto il 25/11/2026, richiesta g1).
   - Leach riporta Goldratt (p. 3, 10, 12); InfoQ riporta il libro ICSM (regola 5).
   - ECSS-E-HB-10-02A cita a volte la norma ECSS-E-ST-10-02C («ECSS‐E‐ST‐10‐02C clause 5.2.5
     specifies that: a. The model philosophy shall…», p. 27): lo «shall» è della norma, non
     dell'handbook, e la norma non è nella cartella.
3. **Varianti di testo della stessa fonte**:
   - GAO-23-105868: Highlights (PDF p. 2) «…than the **development** community is able to
     produce»; corpo, p. 10, «…than the **science and technology** community is able to».
   - NASA SEH «Breadboard»: riquadro p. 124 «without considering form or fit» vs glossario
     p. 177 «without respect to form or fit».
4. **Tipo di enunciato in ECSS-M-ST-10C**: la clausola 4 (*Principles*, fasi e revisioni
   §4.4.3, pp. 19–28) è descrittiva, non contiene «shall». I requisiti normativi sono nella
   clausola 5 (es. §5.4 a–d, p. 34) e negli allegati normativi (DRD, Annex A–E).
5. **NASA SEH rimanda spesso** alla *NASA Expanded Guidance for Systems Engineering*
   (es. §6.7.2.6.2 per i TPM, p. 62; §6.4.2.x per il rischio): **non è nella cartella**.
   Non scrivere nulla che stia solo lì (vedi `gaps.md`, G-05).
6. **Boehm 2000 e ICSM** riguardano sistemi *software-intensive* (Boehm p. 3: «multi-stakeholder
   concurrent engineering of software-intensive systems»). Il trasferimento all'hardware va
   dichiarato come analisi degli autori.
7. **GAO-26-108457**: la frase «Leading practices call for programs to have mature
   technologies prior to beginning development» è nella pagina **Highlights** (PDF p. 4, non
   numerata), impaginata su due colonne: nel `.txt` layout si legge alle righe 72–74.

---

## 1. Capitoli: concetti, fonti, label

Formato: **concetto** — fonte (chiave, §, pagina stampata) — note.

### Cap. 1 — Introduzione (`cap:introduzione`, orchestratore)

Concetti propri: scopo, lettori, come leggere, natura delle fonti (tipi di enunciato,
fonti primarie e secondarie, limiti della cartella).
Fonti: `README-fonti.md`; foreword ECSS-M-ST-10C p. 2 («Requirements … what shall be
accomplished») e ECSS-E-HB-10-02A p. 2 («description and recommendation»).
Label: `sec:intro-scopo`, `sec:intro-fonti`, `tab:intro-tipi-enunciato`; aggiunte il 25/11/2026:
`sec:intro-lettori`, `sec:intro-lettura`, `sec:intro-dew`. Derisking: termine del documento,
definito dagli autori (G-19).

### Cap. 2 — Complessità e incertezza (`cap:complessita-incertezza`)

| Concetto | Fonte e posizione | Note |
|---|---|---|
| Complessità come numerosità di sistemi, sottosistemi e parti e come interazioni funzionali | siemens-cole-2024, riga 238 (testo d'apertura dell'articolo) | «This complexity manifests not only in the numbers of systems, subsystems and parts, but also in the millions – or even billions – of functional interactions between these areas.» |
| Legame complessità–rischio | siemens-wp-se, p. 4 | «the more complex a product, the higher the risk associated with planning, developing, manufacturing, marketing, selling and sustaining that product…» (frase preceduta da «It is safe to say that»). Anche cole-2024 righe 240, 246 («increasingly perilous») |
| Complessità multi-dominio non lineare | siemens-mbse-ep4, riga 308, **Matt Bromley** (non Siemens come autore istituzionale: è un intervistato) | «the complexity increase is no longer linear; it becomes exponential». Affermazione di un intervistato in un podcast aziendale |
| Interazione fra domini e information explosion; system of systems e comportamento emergente | siemens-mbse-ep1, righe 270 e 294 (Tim Kinman) | podcast; usare solo se serve |
| Laboratorio vs ambiente tattico | crs-r46925, §«Guardian DE M-SHORAD», p. 10 (nota 54) | citazione di *officials* riportata da CRS (vedi 0.4 punto 2) |
| VUCA | bennett-lemoine-2014, pp. 1–7 (bozza non corretta) | G-01 risolta (Aggiornamento 2); Whiteman 1998 assente |

**Divieto (regola 7)**: nessuna definizione Siemens di complessità in funzione della
criticità. Siemens parla di numerosità, interazioni, multi-dominio, legame con il rischio.

Label: `sec:compl-siemens`, `sec:compl-lab-tattico`, `sec:compl-vuca`.
Label aggiuntive (g1): `sec:compl-sistema`, `def:compl-sistema`, `sec:compl-numerosita`,
`sec:compl-rischio`, `sec:compl-multidominio`, `sec:compl-nasa-ecss`, `def:compl-margine`,
`sec:compl-mshorad`, `sec:compl-ambiente`, `sec:compl-validazione`, `def:compl-validazione`,
`sec:compl-vuca-origine`, `sec:compl-vuca-componenti`, `sec:compl-vuca-rimedi`,
`sec:compl-pmbok-incertezza`, `sec:compl-pmbok-principi`, `sec:compl-vuca-pmbok`,
`sec:compl-vuca-dew`, `tab:compl-vuca-rimedi`, `tab:compl-vuca-pmbok` (corrispondenza
indicativa), `def:compl-volatilita`, `def:compl-incertezza`, `def:compl-complessita-vuca`,
`def:compl-ambiguita`, `def:compl-pmbok-uncertainty`, `def:compl-pmbok-ambiguity`,
`def:compl-pmbok-complexity`, `def:compl-pmbok-volatility`.
Concetti propri aggiunti (g1): Margine (NASA SEH App. B, p. 185; cap. 8 e 10 richiamano
`def:compl-margine`); Validazione vs verifica (§2.4, p. 11); Sistema (App. B, p. 192).
Il cap. 2 richiama `sec:pianif-rolling-wave`, `sec:trade-sbce`, `cap:sviluppo-guidato-rischio`:
label da non rinominare.

### Cap. 3 — Ciclo di vita e fasi (`cap:ciclo-di-vita-fasi`)

| Concetto | Fonte e posizione | Note |
|---|---|---|
| Ciclo di vita NASA: Formulation/Implementation, sette fasi Pre-A…F | nasa-seh-2016, §3.0, pp. 17–18; Fig. 3.0-1, p. 18 | nomi: Pre-Phase A Concept Studies; Phase A Concept and Technology Development; B Preliminary Design and Technology Completion; C Final Design and Fabrication (§3.6, p. 27); D System Assembly, Integration and Test, Launch (§3.7, p. 29; nella Fig. 3.0-1, p. 18, «System Assembly, Integration & Test, Launch & Checkout»: varianti dello stesso nome); E Operations and Sustainment (§3.8, p. 31); F Closeout (§3.9, p. 31) |
| KDP e decisione go/no-go | nasa-seh-2016, §3.0, p. 17 («KDPs are the events at which the decision authority determines the readiness…»; «natural points for "go" or "no-go" decisions»); glossario, p. 184 | definizione: glossario p. 184 |
| Pre-Phase A: scopo e attività | nasa-seh-2016, §3.3, pp. 21–22 (riquadro *Purpose* p. 22: «To produce a broad spectrum of ideas and alternatives…») | MCR |
| Phase A: scopo e attività | nasa-seh-2016, §3.4, pp. 23–25 (riquadro p. 24: «To determine the feasibility and desirability…»; revisioni SRR, MDR/SDR, p. 24) | la frase sui trade study (p. 25) è di cap. 5 |
| Phase B: scopo | nasa-seh-2016, §3.5, pp. 25–27 (riquadro p. 26: «To define the project in enough detail to establish an initial baseline…») | PDR |
| Revisioni NASA: scopo e tempi | nasa-seh-2016, §6.7, Tab. 6.7-1, pp. 161–163 | qui solo nome e collocazione; l'uso come misura è di cap. 10 |
| Costi «locked in» nelle prime fasi | nasa-seh-2016, §2.5, p. 12; Fig. 2.5-1, p. 13 | figura DAU riportata da NASA (secondaria) |
| Tailoring per progetti piccoli | nasa-seh-2016, §3.11, pp. 34–40 (§3.11.1 p. 34 «While the technical aspects of small projects…»; §3.11.2 criteri p. 34; §3.11.4 modi p. 36; §3.11.5 esempi; combinare SRR e SDR/MDR, p. 37) | |
| Fasi ECSS 0, A–F e revisioni MDR, PRR, SRR, PDR, CDR, QR, AR, ORR… | ecss-m-st-10c, §4.4.1 pp. 19–21; §4.4.3.2–4.4.3.8, pp. 21–27; Fig. 4-3 p. 19; Fig. 4-4 p. 21 (sequenza *top down*/*bottom up*) | **descrittivo** (clausola 4). Fase A: «Identify critical technologies…», «including model philosophy and verification approach» (p. 22): richiamare cap. 4 e 7 |
| Contratti per fase o gruppi di fasi (B1/B2…) | ecss-m-st-10c, §4.4.2, p. 21 | |
| Requisiti normativi sulle fasi | ecss-m-st-10c, §5.4 a–d, p. 34 («The customer shall organize the project into sequential phases…»; «shall take the decision to move from one phase to the next on the basis of the outcome of the associated "end of phase" review») | **shall** |
| Tailoring ECSS | ecss-m-st-10c, §5.1.2 d, p. 29 («shall specify by tailoring the minimum requirements…») | |
| Revisioni specifiche di progetto | ecss-m-st-10c, §4.4.4, p. 28 | |
| Tabella NASA ↔ ECSS | colonne con fonte separata | «corrispondenza indicativa»; vedi 0.4 punto 1 |

Label: `sec:ciclo-fasi-nasa`, `sec:ciclo-kdp`, `sec:ciclo-fasi-ecss`, `sec:ciclo-tailoring`,
`tab:ciclo-nasa-ecss` (corrispondenza indicativa), `def:ciclo-kdp`.
Label aggiuntive (g1): `sec:ciclo-perche`, `sec:ciclo-nasa-formulazione`, `def:ciclo-formulation`,
`def:ciclo-implementation`, `sec:ciclo-nasa-sette`, `tab:ciclo-fasi-nasa`, `sec:ciclo-nasa-prea`,
`sec:ciclo-nasa-a`, `sec:ciclo-nasa-b`, `sec:ciclo-nasa-cf`, `sec:ciclo-revisioni-nasa`,
`tab:ciclo-revisioni-nasa`, `sec:ciclo-costi`, `sec:ciclo-ecss-fasi`, `tab:ciclo-fasi-ecss`,
`sec:ciclo-ecss-ab`, `sec:ciclo-ecss-sequenza`, `sec:ciclo-ecss-contratti`,
`sec:ciclo-ecss-requisiti`, `sec:ciclo-confronto`, `sec:ciclo-tailoring-nasa`,
`def:ciclo-tailoring`, `def:ciclo-customization`, `sec:ciclo-tailoring-piccoli`,
`sec:ciclo-tailoring-criteri`, `sec:ciclo-tailoring-tipi`, `sec:ciclo-tailoring-ecss`,
`sec:ciclo-lettura`, `sec:ciclo-pmbok`, `sec:ciclo-pmbok-approcci`, `sec:ciclo-pmbok-scelta`,
`sec:ciclo-pmbok-fasi`, `sec:ciclo-tailoring-pmbok`, `tab:ciclo-gate`,
`tab:ciclo-tailoring-confronto`, `def:ciclo-pmbok-approccio`, `def:ciclo-pmbok-ciclo`,
`def:ciclo-tailoring-pmbok`. Titolo di `sec:ciclo-tailoring`: «Adattare il ciclo di vita al
progetto».

### Cap. 4 — Maturità tecnologica (`cap:maturita-tecnologica`)

| Concetto | Fonte e posizione | Note |
|---|---|---|
| TRL (definizione e scala) | nasa-seh-2016, App. G §G.4, p. 210; Fig. G.4-1, p. 211; glossario p. 195 («Provides a scale against which to measure the maturity of a technology…»; «Typically, a TRL of 6 … is required for a technology to be integrated into an SE process») | definizione principale dal glossario p. 195 |
| Valutazione tecnologica, TMA, AD2 | nasa-seh-2016, App. G §G.1–G.3, pp. 206–209 (AD2 p. 207; voce AD2 nel glossario p. 176); TRA nella Tab. G.1-1, p. 207; TRAR nel glossario p. 194; «It is extremely important that a TA process be defined…» e l'elenco per l'inizio della Pre-Phase A sono nel §G.2, pp. 207–208 | corretto il 25/11/2026 (g2) |
| Riserve di costo e tempo per la tecnologia | nasa-seh-2016, App. G, p. 206 («…lack of understanding of the cost and schedule reserves required to advance the technology…») | |
| TRL come strumento GAO; TRL 6/7 come rischio accettabile (AFRL) | gao-nsiad-99-162, p. 2 | pratica osservata e riportata (AFRL) |
| Raccomandazione GAO: TRL «analogous to TRL 7» prima dell'impegno | gao-nsiad-99-162, p. 7 | raccomandazione di un ente di controllo |
| Tre knowledge point (technology / design / production) | gao-nsiad-99-162, cap. 1, p. 13 (Fig. 1.1) | origine: rapporto GAO 1998 citato da GAO (secondario) |
| Ruolo dell'organizzazione S&T nella maturazione | gao-nsiad-99-162, p. 3; Tab. 3.1, p. 36 | |
| Esempio della radio (TRL 6→8) | gao-nsiad-99-162, p. 23 | |
| Scala TRL secondo GAO/DOD | gao-nsiad-99-162, App. I, p. 68; gao-26-108457, App. IV, Tab. 4, p. 218 | non fondere con la scala NASA: tabella con fonte per colonna |
| Pratiche guida: tecnologie mature prima dello sviluppo; *off-ramp* delle tecnologie immature; MVP (accezione GAO) | gao-26-108457, Highlights (PDF p. 4); p. 24 («include only those technologies that will be mature—such as those that demonstrate a TRL 7—by the time product development begins»); esempio F-15EX p. 22 | MVP GAO ≠ MVP Ultralytics (cap. 10) |
| Valley of death, transizione prototipo → programma | gao-23-105868, p. 10; Highlights p. 2 (varianti di testo: 0.4 punto 3); nota TRL p. 9 | |
| Tecnologie critiche e pre-sviluppo (ECSS) | ecss-m-st-10c, §4.1.3 p. 13 (nuove tecnologie come *cost and schedule driver*); Fase A p. 22; Fase B p. 23 («Initiate pre‐development work on critical technologies…») | descrittivo |

Label: `sec:maturita-trl-nasa`, `sec:maturita-gao`, `sec:maturita-transizione`,
`tab:maturita-trl` (scale con fonte per colonna), `def:maturita-trl`.
Label aggiuntive (g2): `sec:maturita-perche`, `sec:maturita-trl-assegnare`,
`sec:maturita-trl-domande`, `sec:maturita-trl-integrazione`, `sec:maturita-ta-nasa`,
`sec:maturita-ta-kdp`, `sec:maturita-ta-pre-a`, `sec:maturita-ta-architettura`,
`sec:maturita-gao-osservazioni`, `sec:maturita-gao-soglie`, `sec:maturita-gao-knowledge-point`,
`sec:maturita-gao-st`, `sec:maturita-gao-raccomandazioni`, `sec:maturita-scale`,
`sec:maturita-gao-2026`, `sec:maturita-gao-2026-mta`, `sec:maturita-gao-2026-aziende`,
`sec:maturita-prototipo`, `sec:maturita-valle`, `sec:maturita-ecss`,
`sec:maturita-progetto-critico` (era `sec:maturita-progetto-piccolo`), `tab:maturita-kdp-nasa`,
`tab:maturita-punti` (corrispondenza indicativa), `def:maturita-ta`,
`def:maturita-tecnologia-critica`.

### Cap. 5 — Trade-off e progettazione set-based (`cap:trade-off-set-based`)

| Concetto | Fonte e posizione | Note |
|---|---|---|
| «Trade studies should precede—rather than follow—system design decisions» | nasa-seh-2016, §3.4, p. 25 | tra parentesi nell'originale |
| Trade study e trade study report (definizione) | nasa-seh-2016, glossario p. 195 | **corretto il 25/11/2026**: la voce «Trade Study» è interamente a p. 195 |
| Decision Analysis (processo) | nasa-seh-2016, §6.8, pp. 160–170 | |
| Relazioni costo–prestazioni–rischio; il tempo come costo | nasa-seh-2016, §2.5, p. 12 | |
| Trade-off in Fase B (ECSS) | ecss-m-st-10c, §4.4.3.4.1, p. 23 («Conduct "trade‐off" studies and select the preferred system concept…») | descrittivo |
| SBCE: definizione | sobek-1999-sbce, introduzione (riga 179, prima di «Background») | corretto il 25/11/2026 (g2) |
| Tre principi: map the design space; integrate by intersection; establish feasibility before commitment, con sotto-principi | sobek-1999-sbce, sez. «Principle 1/2/3», righe 283–421 | |
| Più tempo all'inizio, convergenza più rapida | sobek-1999-sbce, riga 179 | affermazione degli autori su Toyota (pratica osservata da ricercatori) |
| Esempio di budget per confronto di alternative | esa-pointing-hb, §6.4 p. 31 (break-down e allocazione); §10–11, pp. 46–58 | **solo** per esempi di budget di puntamento |

Label: `sec:trade-nasa`, `sec:trade-sbce`, `def:trade-sbce`, `fig:trade-sbce` (esistente; nel lancio B diventa FIG-05-03, §B.7).
Label aggiuntive (g2): `sec:trade-nasa-precedere`, `sec:trade-nasa-costo-efficacia`,
`sec:trade-nasa-rapporto`, `sec:trade-decision-analysis`, `sec:trade-da-passi`,
`sec:trade-da-quanta`, `sec:trade-da-criteri`, `sec:trade-da-rapporto`, `sec:trade-ecss`,
`sec:trade-sbce-paradosso`, `sec:trade-sbce-principi`, `sec:trade-sbce-limiti`,
`sec:trade-confronto`, `sec:trade-esempio-budget`, `tab:trade-nasa-ecss`,
`tab:trade-sbce-principi`, `tab:trade-confronto` (corrispondenze indicative),
`def:trade-study`, `def:trade-decision-analysis`.

### Cap. 6 — Sviluppo guidato dal rischio (`cap:sviluppo-guidato-rischio`)

| Concetto | Fonte e posizione | Note |
|---|---|---|
| Modello a spirale: «risk-driven process model generator» | boehm-2000-spiral, §1.2, p. 3 | software-intensive |
| Sei invarianti | boehm-2000-spiral, §2.1–2.6, pp. 6–18 (elenco p. 5) | |
| Livello di sforzo guidato dal rischio (Inv. 3) | boehm-2000-spiral, §2.3, p. 11 | |
| Dettaglio guidato dal rischio: «If it's risky to specify precisely, DO NOT specify» | boehm-2000-spiral, §2.4, p. 13 | |
| Anchor point LCO, LCA, IOC | boehm-2000-spiral, §2.5, pp. 14–15; §3 | |
| Hazardous spiral look-alikes | boehm-2000-spiral, p. 5, p. 8 | |
| ICSM: quattro principi | infoq-2014-icsm, righe 363–373 | **secondaria** (regola 5): «secondo Boehm e Turner, intervistati da InfoQ» |
| Cinque modi di trattare il rischio; *buying information*; fasi Exploration, Valuation, Foundations | infoq-2014-icsm, riga 401 | secondaria |
| Feasibility evidence alle milestone | infoq-2014-icsm, riga 405 | secondaria |
| Rischio (definizione NASA) e tipi di rischio | nasa-seh-2016, §6.4, p. 138; riquadro p. 140 (cost, schedule, technical, programmatic risk) | |
| RIDM e CRM | nasa-seh-2016, §6.4, p. 142 | |
| Acceptable risk | nasa-seh-2016, glossario p. 176 | |
| Riserve di progetto e threats list | nasa-seh-2016, p. 133 | |
| Valutazione del rischio ECSS, ripetuta a ogni revisione | ecss-m-st-10c, §4.1.6, p. 13 | descrittivo |
| Sviluppo iterativo vs lineare (GAO) | gao-26-108457, Tab. 1, p. 9; App. III, pp. 215–217 (Fig. 46–47) | pratica osservata/pratiche guida GAO |

Label: `sec:rischio-spirale`, `sec:rischio-icsm`, `sec:rischio-nasa`, `sec:rischio-iterativo`,
`def:rischio-spirale`, `def:rischio-nasa`.
Label aggiuntive (g3): `sec:rischio-ecss`, `sec:rischio-trasferibilita`, `tab:rischio-tipi-nasa`,
`tab:rischio-ecss-fasi`, `tab:rischio-invarianti`, `tab:rischio-icsm-principi`,
`tab:rischio-lineare-iterativo`, `sec:rischio-pmbok`, `def:rischio-pmbok`,
`def:rischio-complessivo-pmbok`, `def:rischio-propensione-pmbok`, `tab:rischio-pmbok-risposte`,
`tab:rischio-definizioni` (corrispondenza indicativa NASA / PMBOK 7 / Boehm 2000),
`sec:rischio-spirale-1986`, `sec:rischio-spirale-rmp`, `sec:rischio-spirale-2000`,
`def:rischio-boehm`. Boehm 1986: 54 citazioni verificate a vista (log g3).

### Cap. 7 — Filosofia dei modelli (`cap:filosofia-modelli`)

| Concetto | Fonte e posizione | Note |
|---|---|---|
| Model philosophy (definizione) | ecss-e-hb-10-02a, §3.2.6, p. 9; anche §5.2.5.3.1, p. 34 | corretto il 25/11/2026 (g3): la p. 8 termina con §3.2.5 |
| Definita e congelata in Fase A o B | ecss-e-hb-10-02a, §5.2.1.3.2, p. 18 («Model philosophy should be defined and frozen in project Phase A or B.») | **should** (handbook) |
| Fattori che la determinano (Fig. 5-2) | ecss-e-hb-10-02a, §5.2.5.3.1, pp. 34–35 | |
| DM (anche «Bread Board model») | ecss-e-hb-10-02a, §5.2.5.2.3, p. 28 | |
| EM | ecss-e-hb-10-02a, §5.2.5.2.9, p. 29 | |
| EQM, QM | ecss-e-hb-10-02a, §5.2.5.2.10–11, pp. 29–30 | |
| PFM | ecss-e-hb-10-02a, §5.2.5.2.13, p. 30 | |
| Filosofia prototype | ecss-e-hb-10-02a, §5.2.5.3.2, p. 35 | |
| Filosofia protoflight e sue **condizioni** (a. nessuna tecnologia critica; b. prodotti qualificati; c. rischio moderato accettato) | ecss-e-hb-10-02a, §5.2.5.3.3, p. 37 | vantaggi/svantaggi p. 37 |
| Filosofia ibrida | ecss-e-hb-10-02a, §5.2.5.3.4, p. 38 | |
| Verifica nelle fasi A e B | ecss-e-hb-10-02a, §5.2.7.2–5.2.7.3, p. 46 | |
| Tipi di hardware NASA: breadboard, brassboard, prototype, engineering unit, protoflight unit | nasa-seh-2016, riquadro «Types of Hardware», p. 124; glossario pp. 177, 181 | varianti di testo: 0.4 punto 3 |
| Breadboard ed engineering unit in Fase A per ridurre i concetti ad alto rischio | nasa-seh-2016, riquadro Phase A, p. 24 | |
| Model philosophy nei compiti di Fase A/B e nella PRR/PDR (ECSS-M) | ecss-m-st-10c, pp. 22–24 | richiamo a cap. 3 |

Label: `sec:modelli-filosofia`, `sec:modelli-tipi-ecss`, `sec:modelli-protoflight`,
`sec:modelli-nasa`, `tab:modelli-ecss-nasa` (corrispondenza indicativa), `def:modelli-filosofia`,
`def:modelli-dm`, `def:modelli-em`, `def:modelli-pfm`.
Label aggiuntive (g3): `sec:modelli-corrispondenza`, `tab:modelli-ciclo-ecss`,
`tab:modelli-parametri`, `tab:modelli-categorie`, `tab:modelli-ecss`, `tab:modelli-filosofie`,
`def:modelli-qualifica`, `def:modelli-accettazione`.

### Cap. 8 — Pianificazione e buffer (`cap:pianificazione-buffer`)

| Concetto | Fonte e posizione | Note |
|---|---|---|
| Elementi della pianificazione (§4.1.2–4.1.9) | ecss-m-st-10c, pp. 12–14 | descrittivo |
| Strutture di scomposizione: function tree, product tree, WBS, WP, OBS | ecss-m-st-10c, §4.3, pp. 16–18 (WBS p. 17, WP p. 18); requisiti §5.3; DRD Annex B–D, pp. 38–43; Annex H, p. 48 | |
| Requisiti di pianificazione (PMP) | ecss-m-st-10c, §5.1.2–5.1.3, pp. 29–30; Annex A, pp. 35–37 | **shall** |
| Ordini a lungo termine (*long-lead*) | ecss-m-st-10c, Fase B, p. 23 («Initiate any long‐lead item procurement required to meet project schedule needs.»); nasa-seh-2016, §6.1, p. 114 (long-lead items fra i vincoli) | ECSS descrittivo |
| Cammino critico, float | nasa-seh-2016, §6.1, p. 121 | |
| Schedule slack | nasa-seh-2016, p. 74 | |
| CCPM: catena critica, project buffer, feeding buffer, buffer management | leach-1999-ccpm, Abstract p. 2; pp. 6–13 (feeding buffer p. 9; buffer management p. 12–13, soglia «2/3 of the buffer» p. 13) | **secondaria su Goldratt** per la teoria (p. 3) |
| Stime al 50%, contingency, student syndrome, Parkinson, multitasking | leach-1999-ccpm, pp. 7, 10, 11 | definizione operativa di contingency, nota a p. 7 |
| Margini di schedula ECSS | **assenti** in ECSS-M-ST-10C (nessun «margin»/«contingency» di schedula) | gaps G-04 |

Label: `sec:pianif-ecss`, `sec:pianif-long-lead`, `sec:pianif-ccpm`, `def:pianif-wbs`,
`def:pianif-buffer`.
Label aggiuntive (g4): `sec:pianif-strutture`, `sec:pianif-cammino-critico`, `sec:pianif-pmbok`,
`sec:pianif-rolling-wave`, `tab:pianif-elementi-ecss`, `tab:pianif-strutture`,
`tab:pianif-cammino-catena`, `tab:pianif-dipendenze-pmbok`, `def:pianif-wbs-nasa`,
`def:pianif-wp`, `def:pianif-cammino-critico`, `def:pianif-float`, `def:pianif-catena-critica`,
`def:pianif-contingenza`, `def:pianif-buffer-goldratt`, `def:pianif-student-syndrome`,
`def:pianif-planning-domain`, `def:pianif-contingency-reserve`, `def:pianif-management-reserve`,
`def:pianif-rolling-wave`, `def:pianif-progressive-elaboration`.
Nota (g4): il PMBOK 7 non usa mai «buffer» né «long lead»; nessuna equivalenza con la CCPM.

### Cap. 9 — Organizzazione delle squadre (`cap:organizzazione-squadre`)

| Concetto | Fonte e posizione | Note |
|---|---|---|
| Kelly's 14 Rules (squadre piccole, persone limitate, pochi report, test del costruttore…) | lm-kelly-14 (usare `lm-kelly-14.numerata.txt` per i numeri delle regole) | **affermazione aziendale** (Lockheed Martin Skunk Works); contesto militare/contrattuale |
| Ruolo del system engineer; nei progetti piccoli lo svolge il project manager | nasa-seh-2016, §1/§2, p. 4 | |
| Competenze del system engineer | nasa-seh-2016, §2.7, Tab. 2.7-1, p. 13 | se serve |
| Organizzazione di progetto, comunicazione e reporting (ECSS) | ecss-m-st-10c, §4.2, p. 15; §5.2, pp. 30–33 | §5.2 **shall** |
| OKR come strumento di allineamento: definizione, struttura company/team/individual, trasparenza | ultralytics-okrs, sez. «What Are OKRs?», «OKR Structure», «Transparency & Visibility» | il ciclo e il grading sono di cap. 10 |
| Responsabilità e ownership | ultralytics-values (riga 179, «Clear accountability and ownership»); ultralytics-okrs («Lack of Ownership», riga 237) | aziendale |
| Inserimento (onboarding): prima settimana, primo mese, 90 giorni, ownership di un progetto nella settimana 3 | ultralytics-onboarding, sez. «First Week», «First Month», «First 90 Days» | aziendale, software |
| Valori e cultura | ultralytics-values | solo se serve |

Regola 9: ogni principio Ultralytics ha un riquadro `attenzione` sulla trasferibilità
all'hardware, come analisi degli autori.
Label: `sec:squadre-kelly`, `sec:squadre-nasa`, `sec:squadre-okr`, `sec:squadre-onboarding`,
`def:squadre-okr`.
Label aggiuntive (g4): `sec:squadre-ecss`, `sec:squadre-pmbok`, `sec:squadre-confronto`,
`def:squadre-gruppo-tecnico`, `def:squadre-team-domain`, `def:squadre-project-team`,
`tab:squadre-azione-ecss`, `tab:squadre-kelly`, `tab:squadre-onboarding`, `tab:squadre-confronto`.

### Cap. 10 — Misurare l'avanzamento (`cap:misurare-avanzamento`)

| Concetto | Fonte e posizione | Note |
|---|---|---|
| MOE, MOP, TPM | nasa-seh-2016, §4.2, p. 61 («Technical Performance Measures (TPMs) are physical or functional characteristics…»); p. 62; glossario p. 194 | definizione TPM dal glossario p. 194 |
| Technical Assessment e revisioni come valutazione dell'avanzamento | nasa-seh-2016, §6.7, pp. 155–160; Tab. 6.7-1 pp. 161–163 (criteri di successo) | la sequenza delle revisioni è di cap. 3 |
| Avanzamento verso i requisiti con verifiche e simulazioni | siemens-mbse-ep1, riga 272 (Tim Kinman) | podcast; facoltativo |
| Progress report (ECSS) | ecss-m-st-10c, Annex E, p. 44; §5.2.2, p. 31 | **shall** |
| Revisione mensile dei costi, compresi i costi a finire | lm-kelly-14, regola 6 | aziendale |
| Ciclo OKR, check-in settimanali, scala di valutazione, errori comuni | ultralytics-okrs, sez. «OKR Cycle», «Grading Scale», «Common Pitfalls to Avoid» | aziendale; riquadro di trasferibilità |
| Flusso di sviluppo prodotto: cicli di 2 settimane, MVP-first («Release 80% solution fast»), criteri di successo, piano di rollback | ultralytics-product-dev, sez. «Core Principles», «Development Values», «Feature Success Criteria», «Release Checklist» | aziendale, software: tempi di ciclo e rollback non trasferibili come sono (regola 9) |
| Esempio di TPM di puntamento | esa-pointing-hb, §6 pp. 28–31 | solo come esempio di budget |

Label: `sec:avanz-tpm`, `sec:avanz-revisioni`, `sec:avanz-okr`, `sec:avanz-ultralytics`,
`def:avanz-tpm`.
Label aggiuntive (g4): `sec:avanz-ecss`, `sec:avanz-pmbok`, `sec:avanz-buffer`, `def:avanz-moe`,
`def:avanz-mop`, `def:avanz-evm`, `def:avanz-technical-assessment`,
`def:avanz-measurement-domain`, `tab:avanz-misure-semp`, `tab:avanz-annex-e`,
`tab:avanz-pmbok-nasa`, `tab:avanz-ciclo-okr`, `tab:avanz-scala-okr`.

### Cap. 11 — Casi di studio (`cap:casi-di-studio`)

Solo fatti datati, ciascuno con fonte. Tabella cronologica terra → mare.

| Caso | Fonte e posizione | Fatti principali da verificare |
|---|---|---|
| LaWS | crs-r41526: riga 854 (sei laser a fibra COTS da 5,5 kW, 33 kW totali); righe 280–288 (test giugno 2009, maggio 2010, luglio–settembre 2012; TRL «approaching 6» a giugno 2010); riga 460 (annuncio 8 aprile 2013); righe 138/154 (installazione sulla USS Ponce, agosto 2014); riga 486 (dichiarato operativo) | fonte CRS che a sua volta cita Navy e stampa: dirlo. crs-r46925 Summary: «first operational U.S. DE weapon in 2014 aboard the USS Ponce» |
| Rheinmetall–MBDA | navalnews-2021 (28/01/2021: contratto; dimostratore entro fine 2021; prove sulla F-124 Sachsen nel 2022, riga 81); rheinmetall-2022 (integrazione da novembre 2021; FAT a Unterlüß; campagna luglio 2022; prima accensione 30/08/2022; prove fino a metà 2023); rheinmetall-2023 (integrazione a bordo giugno 2022; sei campagne in quasi un anno; più di 100 tiri) | **affermazioni aziendali** e di stampa; segnalare differenze fra comunicati |
| DragonFire | govuk-2022-dragonfire (08/11/2022, Dstl, prima prova UK ad alta potenza a lungo raggio); govuk-2024-dragonfire (19/01/2024, Hebrides, prima volta contro bersagli aerei); govuk-2025-dragonfire (20/11/2025, contratto £316 milioni a MBDA, consegne alla Royal Navy dal 2027, Type 45 entro il 2027 «five years faster than originally planned», Minimum Deployable Capability, droni fino a 650 km/h) | **comunicati governativi** |
| Armi a energia diretta: prototipi e transizione | gao-23-105868: p. 15 (laser 10–60 kW in dimostrazioni a fuoco); p. 29 (Fig. 5, feedback degli utenti); p. 10 (valley of death: richiamare cap. 4) | pratica osservata |

| DE M-SHORAD: fatti datati (shoot-off lug. 2021, prove 2022–2023, schieramento feb. 2024) | crs-r46925, pp. 9–10 | pratica osservata riferita (stampa); la frase «lab vs tactical» resta al cap. 2 (`sec:compl-lab-tattico`) |

Label: `sec:casi-laws`, `sec:casi-rheinmetall`, `sec:casi-dragonfire`, `sec:casi-gao`,
`tab:casi-cronologia`.
Label aggiuntive (g5): `sec:casi-lettura`, `sec:casi-mshorad`, `sec:casi-cronologia`,
`sec:casi-osservazioni`, `tab:casi-fonti`, `tab:casi-rheinmetall-confronto`,
`tab:casi-gao-barriere`, `tab:casi-osservazioni`.

### Cap. 12 — Checklist prima della Fase A (`cap:checklist-pre-fase-a`, orchestratore)

Nessun concetto proprio: ogni voce rimanda con `\richiamo` al paragrafo proprietario e
cita la fonte con la pagina. Label: `tab:check-lista`, `sec:check-uso`, `sec:check-voci`,
`sec:check-incertezza`, `sec:check-ciclo`, `sec:check-maturita`, `sec:check-trade`,
`sec:check-rischio`, `sec:check-modelli`, `sec:check-pianif`, `sec:check-squadre-misure`,
`sec:check-casi`, `sec:check-dew`, `tab:check-dew`. Voci C-01…C-38 (scritto il 25/11/2026;
verifica in `notes/int-verifica.md`).

### Appendici (orchestratore)

- `app:A` Matrice delle fonti: chiave × capitolo, tipo di enunciato (`tab:app-matrice`).
- `app:B` Corrispondenza terminologica NASA/ECSS/GAO, «corrispondenza indicativa» con fonte
  per colonna (`tab:app-corrispondenza`).
- `app:C` Fonti mancanti, da `notes/gaps.md` (`tab:app-fonti-mancanti`).
- Stato 25/11/2026: A e C sono **generate** da `notes/tools/appendici.py` (non modificarle a mano;
  rigenerarle dopo ogni modifica di capitoli, `gaps.md` o bibliografia). Label: `tab:app-matrice`;
  `sec:app-temi`, `tab:app-corrispondenza`, `sec:app-sigle`, `tab:app-sigle` (B);
  `sec:app-lacune`, `tab:app-fonti-mancanti`, `sec:app-marcatori`, `tab:app-marcatori` (C).
- Verifica automatica delle citazioni verbatim di un file: `python3 -I
  notes/tools/verifica_citazioni.py <file.tex>` (esito per citazione, pagina stampata).

---

## 2. Bibliografia: chiavi disponibili

`nasa-seh-2016`, `ecss-m-st-10c`, `ecss-e-hb-10-02a`, `esa-pointing-hb`, `boehm-2000-spiral`,
`infoq-2014-icsm`, `gao-nsiad-99-162`, `gao-26-108457`, `gao-23-105868`, `gao-23-105868-hl`,
`crs-r46925`, `crs-r41526`, `leach-1999-ccpm`, `lm-kelly-14`, `sobek-1999-sbce`,
`siemens-wp-se`, `siemens-mbse-ep1`, `siemens-mbse-ep4`, `siemens-cole-2024`,
`navalnews-2021`, `rheinmetall-2022`, `rheinmetall-2023`, `govuk-2022-dragonfire`,
`govuk-2024-dragonfire`, `govuk-2025-dragonfire`, `ultralytics-home`, `ultralytics-okrs`,
`ultralytics-product-dev`, `ultralytics-values`, `ultralytics-onboarding`, `ultralytics-docs`,
`bennett-lemoine-2014`, `pmbok-7`, `goldratt-1997-cc`, `boehm-2014-icsm`, `boehm-1986-spiral`.

## 3. Glossario: sigle disponibili (`\gls{...}`)

`nasa`, `esa`, `ecss`, `gao`, `crs`, `kdp`, `mcr` (NASA), `mcr-ecss`, `mdr` (NASA),
`mdr-ecss`, `sdr`, `prr` (ECSS), `prr-nasa`, `qr`, `ar`, `srr`, `pdr`, `cdr`, `trl`, `tpm`,
`dm`, `em`, `pfm`, `ccpm`, `sbce`, `icsm`, `okr`, `mvp`, `cots`, `pmbok`, `vuca`, `laws`.
Aggiunte il 25/11/2026 (richieste g1–g5, forme estese verificate in `notes/int-verifica.md`):
`sir`, `trr`, `sar`, `plar`, `cerr`, `dr-nasa`, `drr`, `orr`, `frr`, `semp`, `abc`, `lcc`, `fa`,
`npr`, `seh`, `lrr`, `crr`, `elr`, `tma`, `ad2`, `tra`, `trar`, `pbs`, `dod`, `afrl`, `st`, `mta`,
`mdap`, `rccto`, `de-m-shorad`, `onr`, `por`, `uas`, `ioc-boehm`, `ioc-gao`, `ioc-crs`, `lco`,
`lca`, `ridm`, `crm`, `bb`, `eqm`, `qm`, `fm`, `fs`, `ltm`, `mu`, `sm`, `thm`, `stm`, `efm`, `wbs`,
`wp`, `obs`, `pmp`, `moe`, `mop`, `kpp`, `hwil`, `hitl`, `evm`, `kpi`, `sv`, `spi`, `cv`, `cpi`,
`eac-ecss`, `eac-pmbok`, `etc-ecss`, `etc-pmbok`, `toc`, `de`, `dew`, `hel`, `ldew`, `dstl`, `mod`,
`baainbw`, `ssl`, `ciws`, `lwd`, `swap`. Termini (`glossary/definitions.tex`): 32 voci `gl-*`.
I capitoli 02–11 scrivono ancora queste sigle in chiaro: il passaggio a `\gls{}` spetta ai
proprietari dei capitoli.

## 4. Formato delle richieste all'orchestratore

```
RICHIESTA <gruppo> -> <file condiviso>
% motivo: ...
% fonte: <chiave>, §, p.
<testo LaTeX o BibTeX pronto da incollare>
```
