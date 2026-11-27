# Stato dei lanci

## Lancio B – fase 0 infrastruttura

Proprietario: orchestratore. Avvio: 26/11/2026.

- [x] a) marcatori: macro nel formato nuovo (style/pmdoc.sty §8, provata in build-tmp/f0/test-marcatori.tex), blocchi di ID e regole in registro.md «Aggiornamento B», migrati Q-12-001…004 (cap. 12) e creato Q-FR-001 (frontmatter/document-control.tex); menzioni aggiornate in cap. 1 e 12. Nessun marcatore in appendici, glossario, bib (le note della bib non sono marcatori)
- [x] b) registro dei punti aperti: notes/tools/registro_aperti.py scritto e provato (due esecuzioni: «note_utente» e «stato» modificati a mano sopravvivono; ID spariti -> chiuso; CSV ripristinato); generati appendices/D-registro-aperti.tex, notes/aperti.md, notes/aperti.csv; \input in main.tex dopo l'appendice C; appendici.py adattato (formato nuovo: ID + descrizione; esclude D)
- [x] c) stili TikZ comuni (pm inizio, pm fine, pm attivita, pm decisione, pm etichetta, pm prodotto, pm gate, pm ipotesi, pm corsia, pm corsia titolo, pm freccia, pm freccia ritorno, pm connettore; libreria shapes.symbols aggiunta) in style/pmdoc.sty; legenda figures/FR-legenda.tex (fig:legenda-diagrammi) nella guida alla lettura, con paragrafo sulle convenzioni e descrizione dei marcatori aggiornata (ID, app. D); §B.6 in registro.md. Pagina venngage aperta: non descrive le convenzioni, usate quelle standard
- [x] e) make (latexmk) compila, 196 pagine; make check: nessun overfull, nessun riferimento o citazione indefiniti, biber senza avvisi. Legenda (p. 15) e appendice D (p. 181) rasterizzate a 110 dpi e controllate a vista (build-tmp/f0/leg-main-015.png, appD-181.png). Avviso pdfTeX residuo «destination with the same identifier (table.AlphN.1)»: comportamento già presente per tutte le xltabular con didascalia (A–C), ora anche per D; innocuo.

Fase 0 completata il 26/11/2026. Residui: 6 marcatori nel formato semplice nei cap. 02–05 (lancio A); README.md e gaps.md aggiornati con il formato nuovo.

## Lancio B – fase 0 completata

Proprietario: orchestratore. Chiusura della fase 0 (passo e dell'orchestratore): 26/11/2026.
Ripresa: riprendere dal primo passo non spuntato.

- [x] 1) coerenza. `notes/processi.md`: 33 righe, 33 ID FIG distinti, 33 label di figura
  distinte, un capitolo e un'unità per riga (coerenti con la mappa capitolo → unità), tutte le
  label `sec:` di inserimento esistono. Incoerenza corretta: `fig:trade-sbce` (FIG-05-03) esisteva
  già nel cap. 05 come schema illustrativo; ora g2 lo **sostituisce** in `figures/05-sbce.tex`
  con la stessa label (processi.md, nota 3; registro §B.7). Blocchi di ID: coprono Q-01…Q-12 e
  Q-AA…Q-AD, Q-GL, Q-BIB, Q-FR; aggiunta in §B.3 la copertura per file (figure NN → blocco
  101–199 del cap.; `figures/FR-*` e `config/metadata.tex` → Q-FR). Stili: i 14 stili `pm`
  esistono in `style/pmdoc.sty`; `pm base` mancava nella documentazione: aggiunto in §B.6 e nel
  commento di pmdoc.sty. Esempio di §B.5 allineato all'inventario (`FIG-06-02` ↔
  `figures/06-spirale-1986.tex`; legenda = FIG-FR-01). Nuova §B.7 (assegnazioni per unità,
  regola del nome file, driver).
- [x] 2) `make`: «up-to-date», quindi `latexmk -g main.tex` (rc 0, 196 pagine, copiato in
  `dist/`). `make check`: nessun warning LaTeX rilevante (overfull, riferimenti, citazioni),
  nessun avviso di biber, 0 errori nel log.
- [x] 3) driver delle unità: `build-tmp/{g1,g2,g3,g4,g5,orc}/driver.tex` riscritti dal
  template, con i capitoli dell'unità, `\setcounter{chapter}` per la numerazione del
  documento, `\listoffigures`, la guida alla lettura (legenda `fig:legenda-diagrammi`) e i due
  glossari. Non compilati per i gruppi; solo il driver orc provato in una cartella temporanea
  fuori dal progetto (0 errori, 32 pagine).
- [x] 4) questo stato.

Processi per unità (fonte: `notes/processi.md` §1; registro §B.7):

| Unità | Capitoli | Diagrammi |
|---|---|---|
| orc | 01, 12 | FIG-01-01 mappa dei processi (`sec:intro-lettura`); FIG-12-01 uso della checklist (`sec:check-uso`) |
| g1 | 02, 03 | FIG-03-01 NASA ciclo di vita e KDP; FIG-03-02 ECSS fasi e revisioni; FIG-03-03 PMBOK 7 cicli di vita e phase gate; FIG-03-04 NASA tailoring; FIG-03-05 PMBOK 7 tailoring (cap. 02: nessun processo) |
| g2 | 04, 05 | FIG-04-01 NASA TMA; FIG-04-02 NASA TA e studi di architettura; FIG-04-03 GAO 1999 knowledge point; FIG-04-04 GAO 1999 divario e opzioni; FIG-04-05 GAO 2023 transizione; FIG-05-01 NASA trade study; FIG-05-02 NASA Decision Analysis; FIG-05-03 SBCE (sostituisce la figura esistente) |
| g3 | 06, 07 | FIG-06-01 NASA RIDM e CRM; FIG-06-02 Boehm 1986 spirale; FIG-06-03 Boehm 1986 piano di gestione del rischio; FIG-06-04 Boehm 2000 LCO/LCA/IOC; FIG-06-05 ICSM; FIG-06-06 GAO 2026 cicli iterativi; FIG-07-01 ECSS definizione della filosofia dei modelli; FIG-07-02 ECSS flussi dei modelli |
| g4 | 08, 09, 10 | FIG-08-01 PMBOK 7 schedula e compressione; FIG-08-02 CCPM (Leach, Goldratt); FIG-08-03 PMBOK 7 rolling wave; FIG-09-01 ECSS riunioni e azioni; FIG-10-01 NASA TPM; FIG-10-02 NASA Technical Assessment; FIG-10-03 Ultralytics OKR; FIG-10-04 Ultralytics ciclo di sviluppo |
| g5 | 11 | FIG-11-01 GAO 2023 riscontro degli utenti; FIG-11-02 cronologia dei casi DEW (cronologia, non processo) |

Residui (invariati): 6 marcatori nel formato semplice nei cap. 02–05 (lancio A); avviso pdfTeX
«destination with the same identifier (table.AlphN.1)» delle xltabular delle appendici, innocuo.
