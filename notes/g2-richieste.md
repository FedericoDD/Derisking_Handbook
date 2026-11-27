# Gruppo g2 — richieste all'orchestratore (cap. 4 e 5)

Proprietario: g2. Data: 24/11/2026. Formato: `registro.md` §4.
Nessuna chiave bibliografica mancante: i capitoli usano solo chiavi già presenti in
`bib/references.bib` (`nasa-seh-2016`, `ecss-m-st-10c`, `gao-nsiad-99-162`, `gao-26-108457`,
`gao-23-105868`, `gao-23-105868-hl`, `sobek-1999-sbce`, `esa-pointing-hb`).
Nessuna macro nuova richiesta.

I capitoli scrivono in chiaro i termini sotto (es. «Technology Maturity Assessment (TMA)»).
Se l'orchestratore aggiunge le sigle, i capitoli potranno passare a `\gls{...}` in revisione.

---

## 1. Acronimi (`glossary/acronyms.tex`)

```
RICHIESTA g2 -> glossary/acronyms.tex
% motivo: sigle usate in cap. 4 (valutazione tecnologica NASA)
% fonte: nasa-seh-2016, App. G §G.1, p. 207; glossario p. 194; Tab. G.1-1 p. 207
\newabbreviation[description={Technology Maturity Assessment (NASA SEH, App.~G)}]{tma}{TMA}{Technology Maturity Assessment}
\newabbreviation[description={Advancement Degree of Difficulty Assessment (NASA SEH, App.~G)}]{ad2}{AD2}{Advancement Degree of Difficulty Assessment}
\newabbreviation[description={Technology Readiness Assessment (NASA SEH, Tab.~G.1-1)}]{tra}{TRA}{Technology Readiness Assessment}
\newabbreviation[description={Technology Readiness Assessment Report (NASA SEH, glossario, p.~194)}]{trar}{TRAR}{Technology Readiness Assessment Report}
% fonte: nasa-seh-2016, glossario p. 194 (voce Technology Assessment); App. G §G.3, p. 208
\newabbreviation{pbs}{PBS}{Product Breakdown Structure}
```

```
RICHIESTA g2 -> glossary/acronyms.tex
% motivo: sigle usate in cap. 4 (rapporti GAO)
% fonte: gao-nsiad-99-162, p. 1 («Department of Defense (DOD)»), p. 2 («Air Force Research Laboratory»);
%        gao-26-108457, p. 23, Fig. 8 («Middle Tier of Acquisition (MTA)»)
\newabbreviation{dod}{DOD}{Department of Defense}
\newabbreviation{afrl}{AFRL}{Air Force Research Laboratory}
\newabbreviation[description={Middle Tier of Acquisition: percorso di acquisizione rapida del DOD (GAO-26-108457)}]{mta}{MTA}{middle tier of acquisition}
% gao-nsiad-99-162, Tab. 3.1, p. 36 («S&T Organizations»); p. 3 («science and technology organization»)
\newabbreviation{st}{S\&T}{science and technology}
```

```
RICHIESTA g2 -> glossary/acronyms.tex
% motivo: il manuale NASA è citato come «SEH» in tutto il cap. 4 e 5
% fonte: nasa-seh-2016, copertina («NASA Systems Engineering Handbook»)
\newabbreviation{seh}{SEH}{Systems Engineering Handbook}
```

## 2. Definizioni (`glossary/definitions.tex`)

Ogni voce corrisponde a un riquadro `definizione` già pubblicato nei capitoli, con testo
originale verificato (vedi `notes/g2-verifica.md`).

```
RICHIESTA g2 -> glossary/definitions.tex
% fonte: nasa-seh-2016, App. B, p. 195 (cap. 4, def:maturita-trl)
\newglossaryentry{gl-trl}{name={Livello di maturità tecnologica},user1={Technology Readiness Level},
  description={Scala con cui misurare la maturità di una tecnologia, da 1 (ricerca tecnologica di
  base) a 9 (prova del sistema, lancio e operazioni). Di norma è richiesto un TRL~6 (tecnologia
  dimostrata in un ambiente rilevante) perché una tecnologia sia integrata in un processo di
  ingegneria dei sistemi},
  user2={NASA SEH, App.~B, p.~195}}

% fonte: nasa-seh-2016, App. B, p. 194 (cap. 4, def:maturita-ta)
\newglossaryentry{gl-technology-assessment}{name={Valutazione tecnologica},user1={Technology Assessment},
  description={Processo sistematico che accerta la necessità di sviluppare o inserire avanzamenti
  tecnologici in un sistema, nel quadro della scomposizione di prodotto (PBS); si articola nella
  determinazione della maturità attuale in TRL e nella valutazione della difficoltà di passare da un
  TRL al successivo (AD2)},
  user2={NASA SEH, App.~B, p.~194}}

% fonte: nasa-seh-2016, App. B, p. 194 (cap. 4)
\newglossaryentry{gl-technology-development-plan}{name={Piano di sviluppo tecnologico},user1={Technology Development Plan},
  description={Documento richiesto per la transizione dalla Fase~A alla Fase~B che identifica
  tecnologie da sviluppare, sistemi heritage da modificare, percorsi alternativi, posizioni di
  ripiego con le corrispondenti riduzioni di prestazioni, milestone, metriche e punti di decisione
  chiave; è incluso nel piano di progetto preliminare},
  user2={NASA SEH, App.~B, p.~194}}

% fonte: gao-26-108457, p. 22, nota 47, che cita il DOD Technology Readiness Assessment Guidebook
%        (feb. 2025) - fonte secondaria (cap. 4, def:maturita-tecnologia-critica)
\newglossaryentry{gl-tecnologia-critica}{name={Tecnologia critica},user1={critical technology},
  description={Tecnologia nuova o innovativa da cui un programma o una piattaforma dipende per
  sviluppare con successo un sistema o per raggiungere una soglia operativa (definizione del DOD
  riportata dal GAO)},
  user2={GAO-26-108457, p.~22, nota~47 (fonte secondaria)}}

% fonte: nasa-seh-2016, App. B, p. 195 (cap. 5, def:trade-study)
\newglossaryentry{gl-trade-study}{name={Studio di trade-off},user1={Trade Study},
  description={Mezzo per valutare progetti di sistema ideando modi alternativi di soddisfare i
  requisiti funzionali, valutandoli in termini di misure di efficacia e di costo del sistema,
  ordinandoli secondo criteri di selezione appropriati, scartando i meno promettenti e passando, se
  serve, al livello di dettaglio successivo},
  user2={NASA SEH, App.~B, p.~195}}

% fonte: nasa-seh-2016, §6.8, p. 160 (cap. 5, def:trade-decision-analysis)
\newglossaryentry{gl-decision-analysis}{name={Analisi delle decisioni},user1={Decision Analysis},
  description={Quadro entro cui analisi di diverso tipo si applicano alla formulazione e alla
  caratterizzazione delle alternative di decisione che meglio attuano le priorità di chi decide,
  dato lo stato delle sue conoscenze},
  user2={NASA SEH, §6.8, p.~160}}

% fonte: sobek-1999-sbce, introduzione (cap. 5, def:trade-sbce)
\newglossaryentry{gl-sbce}{name={Progettazione concorrente basata su insiemi},user1={set-based concurrent engineering},
  description={Approccio che comincia considerando in modo ampio insiemi di soluzioni possibili e
  restringe gradualmente l'insieme delle possibilità fino a convergere su una soluzione finale},
  user2={Sobek, Ward e Liker (1999), introduzione}}
```

## 3. Registro (`notes/registro.md`): label aggiuntive esposte

```
RICHIESTA g2 -> notes/registro.md
% motivo: label aggiuntive esposte dai capitoli 4 e 5 (oltre a quelle impegnate)
Cap. 4: sec:maturita-perche, sec:maturita-trl-assegnare, sec:maturita-trl-domande,
  sec:maturita-trl-integrazione, sec:maturita-ta-nasa, sec:maturita-ta-kdp, sec:maturita-ta-pre-a,
  sec:maturita-ta-architettura, sec:maturita-gao-osservazioni, sec:maturita-gao-soglie,
  sec:maturita-gao-knowledge-point, sec:maturita-gao-st, sec:maturita-gao-raccomandazioni,
  sec:maturita-scale, sec:maturita-gao-2026, sec:maturita-gao-2026-mta, sec:maturita-gao-2026-aziende,
  sec:maturita-prototipo, sec:maturita-valle, sec:maturita-ecss, sec:maturita-progetto-critico (era sec:maturita-progetto-piccolo, rinominata il 24/11/2026),
  tab:maturita-kdp-nasa, tab:maturita-punti (corrispondenza indicativa),
  def:maturita-ta, def:maturita-tecnologia-critica.
Cap. 5: sec:trade-nasa-precedere, sec:trade-nasa-costo-efficacia, sec:trade-nasa-rapporto,
  sec:trade-decision-analysis, sec:trade-da-passi, sec:trade-da-quanta, sec:trade-da-criteri,
  sec:trade-da-rapporto, sec:trade-ecss, sec:trade-sbce-paradosso, sec:trade-sbce-principi,
  sec:trade-sbce-limiti, sec:trade-confronto, sec:trade-esempio-budget,
  tab:trade-nasa-ecss (corrispondenza indicativa), tab:trade-sbce-principi,
  tab:trade-confronto (corrispondenza indicativa), def:trade-study, def:trade-decision-analysis.
Label impegnate ed esposte: sec:maturita-trl-nasa, sec:maturita-gao, sec:maturita-transizione,
  tab:maturita-trl, def:maturita-trl, sec:trade-nasa, sec:trade-sbce, def:trade-sbce, fig:trade-sbce.
```

```
RICHIESTA g2 -> notes/registro.md
% motivo: correzioni di posizione verificate sul testo estratto
- Cap. 5, «Trade study e trade study report (definizione)»: la voce «Trade Study» è
  interamente a p. 195 (fine colonna sinistra e inizio colonna destra), non pp. 194–195.
- Cap. 4, «TRA nel glossario p. 194»: a p. 194 c'è «Technology Readiness Assessment Report»
  (TRAR); la TRA compare nella Tab. G.1-1, p. 207. A p. 176 c'è la voce «Advancement Degree of
  Difficulty Assessment (AD2)».
- Cap. 5, «SBCE: definizione»: la frase (riga 179) sta nell'introduzione dell'articolo, prima di
  «Background», non nella sezione «What Is Set-Based Concurrent Engineering?». Il capitolo cita
  «introduzione».
- Cap. 4, Valutazione tecnologica: le frasi «It is extremely important that a TA process be
  defined…» e l'elenco «at the beginning of Pre-Phase A, the following should be provided» sono
  nel §G.2 (Inputs/Entry Criteria), pp. 207–208, non nel §G.1.
```

Richiami usati verso label di altri capitoli (risultano indefiniti nella compilazione privata):
`cap:ciclo-di-vita-fasi`, `sec:ciclo-kdp`, `sec:ciclo-fasi-nasa`, `sec:ciclo-fasi-ecss`,
`sec:modelli-nasa`, `sec:modelli-filosofia`, `sec:rischio-iterativo`, `sec:rischio-icsm`,
`sec:avanz-ultralytics`, `sec:casi-gao`, `sec:pianif-long-lead`. Tutte sono label impegnate nel
registro.

## 4. Lacune

```
RICHIESTA g2 -> notes/gaps.md
% motivo: fonti richiamate dai capitoli 4 e 5 ma assenti dalla cartella
| G-21 | NASA TRA Handbook e metodo AD2 | NASA SEH App. G (p. 206) dice che l'appendice sarà sostituita da un «NASA TRA Handbook (in work)»; il SEH definisce la AD2 (glossario p. 176; App. G p. 207) ma non ne descrive il metodo. Le definizioni dei TRL software sono nella NPR 7123.1 (App. G p. 211), assente | cap. 4 | `\TBW[metodo AD2 e TRL software: fonti non presenti nella cartella]` |
| G-22 | Guide DOD e GAO sulla maturità e sulla prototipazione | Citate solo di seconda mano: GAO-20-48G *Technology Readiness Assessment Guide* (GAO-26-108457 p. 22, nota 45); DOD *Technology Readiness Assessment Guidebook* (feb. 2025; nota 47, definizione di tecnologia critica); DOD *Prototyping Guidebook* v2.0 (nov. 2019; GAO-23-105868 p. 7, nota 9) | cap. 4 | citare come «riportata dal GAO»; nessun contenuto oltre a quello riportato |
| G-23 | Soglia di TRL per piccoli progetti industriali | Le fonti danno soglie solo per NASA (TRL 6 per integrare una tecnologia in un processo SE), AFRL/DOD (TRL 6–7), aziende commerciali esaminate dal GAO (TRL 8), GAO 2026 (TRL 7; satelliti TRL 6). Nessuna fonte indica una soglia per una piccola azienda | cap. 4, 12 | `\TBC[soglia di TRL per l'avvio dello sviluppo in un piccolo progetto: nessuna fonte nella cartella]` |
| G-24 | SBCE con tecnologie immature e costo delle alternative parallele in hardware | Sobek, Ward e Liker dichiarano di studiare «a mature product using proven technology» (sez. «Related Research»); nessuna fonte quantifica il costo di mantenere alternative hardware in parallelo | cap. 5 | riquadro `attenzione` come analisi degli autori; `\TBC[...]` |
| G-05 (estensione) | NASA Expanded Guidance §6.8.2 | metodi di dettaglio di decision analysis (trade studies, cost-benefit, influence diagrams, decision trees, AHP, Borda, utility) rimandati dal SEH (p. 170) | cap. 5 | `\TBW[metodi di dettaglio di decision analysis: NASA Expanded Guidance non disponibile]` |
```

Altre osservazioni (nessuna azione richiesta):
- GAO/NSIAD-99-162 p. 22 rimanda per i TRL all'«appendix II», ma la tabella dei TRL è
  nell'**Appendice I** (p. 68; l'App. II sono i commenti del DOD, p. 69). Il capitolo cita App. I.
- Il rapporto GAO/NSIAD-98-56 sui *knowledge point* resta non disponibile (G-14, già registrata).
- La Tab. G.1-1 del SEH dichiara come fonte la NPR 7120.5 (già in G-06): il capitolo lo dice.
- ESA Pointing Error Engineering Handbook: usati solo §5.2 (p. 19), §6.4 (p. 31), §7.1 (p. 32)
  in un riquadro `esempio`; i §10–11 (pp. 46–58) indicati nel registro non sono stati usati.
- Nella Fig. 1.1 di GAO/NSIAD-99-162 (p. 13) la posizione esatta del «Product launch» rispetto
  ai knowledge point non è leggibile con certezza dal testo estratto: non è stata scritta.
