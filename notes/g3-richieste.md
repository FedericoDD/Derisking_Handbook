# Richieste del gruppo g3 (capitoli 6 e 7) all'orchestratore

Proprietario: g3. Data: 24/11/2026. Formato: `registro.md` §4.
Nessuna richiesta è stata inserita nei file condivisi: tutte sono da incollare a cura
dell'orchestratore. I capitoli compilano anche senza queste voci (le sigle sono scritte in
chiaro nel testo).

---

## 1. Acronimi (`glossary/acronyms.tex`)

```
RICHIESTA g3 -> glossary/acronyms.tex
% motivo: traguardi di ancoraggio della spirale (cap. 6, sec:rischio-spirale)
% fonte: boehm-2000-spiral, §2, p. 5; §2.5, p. 14
% Nota: IOC ha due accezioni (Boehm vs GAO), da tenere separate (regola 3)
\newabbreviation[description={Life Cycle Objectives: traguardo di ancoraggio del modello a
  spirale (Boehm, CMU/SEI-2000-SR-008, p.~14)}]{lco}{LCO}{Life Cycle Objectives}
\newabbreviation[description={Life Cycle Architecture: traguardo di ancoraggio del modello a
  spirale (Boehm, CMU/SEI-2000-SR-008, p.~14)}]{lca}{LCA}{Life Cycle Architecture}
\newabbreviation[description={Initial Operational Capability: terzo traguardo di ancoraggio
  del modello a spirale, impegno a sostenere l'esercizio (Boehm, CMU/SEI-2000-SR-008,
  p.~14). Da non confondere con l'IOC nel senso GAO}]{ioc-boehm}{IOC}{Initial Operational Capability}
% fonte: gao-26-108457, p. 17, nota 40 ("IOC usually means that a capability is available
% in its minimum, usefully deployable form")
\newabbreviation[description={initial operational capability (GAO): capacità disponibile
  nella sua forma minima utilmente schierabile (GAO-26-108457, p.~17, nota~40). Da non
  confondere con il traguardo IOC di Boehm}]{ioc-gao}{IOC}{initial operational capability}
```

```
RICHIESTA g3 -> glossary/acronyms.tex
% motivo: processi di gestione del rischio NASA (cap. 6, sec:rischio-nasa)
% fonte: nasa-seh-2016, §6.4.1.2.3, p. 142
\newabbreviation[description={Risk-Informed Decision Making (NASA SEH, p.~142)}]{ridm}{RIDM}{Risk-Informed Decision Making}
\newabbreviation[description={Continuous Risk Management (NASA SEH, p.~142)}]{crm}{CRM}{Continuous Risk Management}
```

```
RICHIESTA g3 -> glossary/acronyms.tex
% motivo: modelli ECSS (cap. 7, tab:modelli-ecss); forme estese dall'elenco sigle
% fonte: ecss-e-hb-10-02a, §3.3, pp. 10-11 (BB "Breadboard"; EQM "engineering qualification
% model"; FM "flight model"; FS "flight spare"; LTM "Life Test Model"; MU "mock-up";
% QM "qualification model"; SM "structural model"; STM "structural-thermal model";
% ThM "thermal model"); EFM: §5.2.5.2.8, p. 29 (non nell'elenco sigle)
\newabbreviation[description={Breadboard (ECSS-E-HB-10-02A, p.~10); sinonimo di DM
  secondo §5.2.5.2.3, p.~28}]{bb}{BB}{Breadboard}
\newabbreviation[description={engineering qualification model (ECSS)}]{eqm}{EQM}{engineering qualification model}
\newabbreviation[description={qualification model (ECSS)}]{qm}{QM}{qualification model}
\newabbreviation[description={flight model (ECSS)}]{fm}{FM}{flight model}
\newabbreviation[description={flight spare (ECSS)}]{fs}{FS}{flight spare}
\newabbreviation[description={Life Test Model (ECSS)}]{ltm}{LTM}{Life Test Model}
\newabbreviation[description={mock-up (ECSS)}]{mu}{MU}{mock-up}
\newabbreviation[description={structural model (ECSS)}]{sm}{SM}{structural model}
\newabbreviation[description={thermal model (ECSS)}]{thm}{ThM}{thermal model}
\newabbreviation[description={structural-thermal model (ECSS)}]{stm}{STM}{structural-thermal model}
\newabbreviation[description={Electrical and Functional Model (ECSS-E-HB-10-02A,
  §5.2.5.2.8, p.~29)}]{efm}{EFM}{Electrical and Functional Model}
```

```
RICHIESTA g3 -> glossary/acronyms.tex
% motivo: GAO-26-108457 (cap. 6, sec:rischio-iterativo)
% fonte: gao-26-108457, Highlights (PDF p. 3): "The Department of Defense (DOD)";
% "major defense acquisition programs (MDAP)"
\newabbreviation{dod}{DOD}{Department of Defense}
\newabbreviation{mdap}{MDAP}{major defense acquisition program}
```

```
RICHIESTA g3 -> glossary/acronyms.tex
% motivo: piano di gestione del progetto (cap. 6, sec:rischio-ecss)
% fonte: ecss-m-st-10c, Annex A, p. 35 ("Project management plan (PMP) – DRD")
\newabbreviation[description={project management plan (ECSS-M-ST-10C, Annex~A)}]{pmp}{PMP}{project management plan}
```

Se le voci vengono inserite, nei capitoli 6 e 7 si possono sostituire le sigle in chiaro con
`\gls{...}`: lo faccio io su richiesta (sono i miei file).

## 2. Termini e definizioni (`glossary/definitions.tex`)

Ogni voce corrisponde a un riquadro `definizione` già pubblicato nei capitoli 6 e 7, con
testo originale verificato (notes/g3-verifica.md).

```
RICHIESTA g3 -> glossary/definitions.tex
% fonte: nasa-seh-2016, §6.4, p. 138 (cap. 6, def:rischio-nasa)
\newglossaryentry{gl-rischio-nasa}{name={Rischio (NASA)},user1={Risk},
  description={Possibilità di carenze di prestazione, che possono concretizzarsi in futuro,
  rispetto al raggiungimento di requisiti di prestazione stabiliti ed enunciati in modo
  esplicito},
  user2={NASA SEH, §6.4, p.~138}}

% fonte: nasa-seh-2016, App. B, p. 176 (cap. 6)
\newglossaryentry{gl-rischio-accettabile}{name={Rischio accettabile},user1={Acceptable Risk},
  description={Rischio compreso e accettato dal programma o progetto, dall'autorità di
  governo, dalla direzione di missione e dagli altri clienti, tale che non sia richiesta
  alcuna ulteriore azione specifica di mitigazione},
  user2={NASA SEH, App.~B, p.~176}}

% fonte: boehm-2000-spiral, §1.2, p. 3 (cap. 6, def:rischio-spirale)
\newglossaryentry{gl-spirale}{name={Modello di sviluppo a spirale},user1={Spiral development model},
  description={Generatore di modelli di processo guidato dal rischio, usato per guidare
  l'ingegneria concorrente, con più parti interessate, di sistemi a forte contenuto
  software; cresce per cicli il grado di definizione riducendo il rischio e usa traguardi
  di ancoraggio per l'impegno delle parti interessate},
  user2={Boehm, CMU/SEI-2000-SR-008, §1.2, p.~3}}

% fonte: ecss-e-hb-10-02a, §3.2.6, p. 9 (cap. 7, def:modelli-filosofia)
\newglossaryentry{gl-filosofia-modelli}{name={Filosofia dei modelli},user1={Model philosophy},
  description={Definizione del numero ottimale e delle caratteristiche dei modelli fisici
  necessari per raggiungere la fiducia nella verifica del prodotto, con la pianificazione
  più breve e un adeguato bilanciamento di costi e rischi},
  user2={ECSS-E-HB-10-02A, §3.2.6, p.~9}}

% fonte: nasa-seh-2016, riquadro "Types of Hardware", p. 124; glossario p. 177 (cap. 7)
\newglossaryentry{gl-breadboard}{name={Breadboard},user1={Breadboard},
  description={Unità a bassa fedeltà che dimostra solo la funzione, senza considerare forma
  o ingombro (hardware) o piattaforma (software); usa spesso componenti commerciali o ad hoc
  e non fornisce informazioni definitive sulle prestazioni operative},
  user2={NASA SEH, p.~124; App.~B, p.~177}}

% fonte: nasa-seh-2016, p. 124; App. B, p. 181 (cap. 7)
\newglossaryentry{gl-unita-ingegneristica}{name={Unità ingegneristica},user1={Engineering Unit},
  description={Unità ad alta fedeltà che dimostra aspetti critici dei processi di ingegneria
  dello sviluppo dell'unità operativa; somiglia il più possibile al prodotto finale ed è
  provata per stabilire la fiducia che il progetto funzionerà negli ambienti previsti},
  user2={NASA SEH, p.~124; App.~B, p.~181}}
```

## 3. Bibliografia (`bib/references.bib`)

Nessuna chiave mancante: i capitoli usano solo `nasa-seh-2016`, `ecss-m-st-10c`,
`ecss-e-hb-10-02a`, `boehm-2000-spiral`, `infoq-2014-icsm`, `gao-26-108457`.

```
RICHIESTA g3 -> bib/references.bib
% motivo: overfull \hbox di 68,75 pt in bibliografia (compilazione privata g3), causato dal
% nome di file lungo e senza punti di a capo nel campo note di boehm-2000-spiral
% ("File: Boehm_2000_Spiral_Development_CMU-SEI-2000-SR-008.pdf"). Proposta: usare \path
% (pacchetto url, già caricato da biblatex/hyperref) nei campi note con nomi di file, es.:
  note         = {File: \path{Boehm_2000_Spiral_Development_CMU-SEI-2000-SR-008.pdf}}
% Il problema si ripresenterà con gli altri nomi di file lunghi.
```

## 4. Registro (`notes/registro.md`)

```
RICHIESTA g3 -> notes/registro.md
% motivo: correzione di pagina, cap. 7
% fonte: ecss-e-hb-10-02a.flow.txt, pagina PDF 9 (scarto 0): la definizione 3.2.6
% "model philosophy" è a p. 9, non a p. 8 (p. 8 termina con 3.2.5 "inspection").
Cap. 7, riga "Model philosophy (definizione)": ecss-e-hb-10-02a, §3.2.6, p. 9 (non p. 8).
```

```
RICHIESTA g3 -> notes/registro.md
% motivo: nuova insidia di sigla (regola 3), da aggiungere a §0.4 punto 1
% fonte: boehm-2000-spiral, §2.5, p. 14; gao-26-108457, p. 17, nota 40
- IOC: Boehm *Initial Operational Capability*, traguardo di ancoraggio (impegno a sostenere
  l'esercizio) ≠ GAO *initial operational capability* nel senso dell'acquisizione della
  difesa ("minimum, usefully deployable form"). Il cap. 6 ha un riquadro attenzione.
```

```
RICHIESTA g3 -> notes/registro.md
% motivo: nuova insidia di vocabolario (regola 3), da aggiungere a §0.4
% fonte: ecss-e-hb-10-02a, §5.2.5.3.2, p. 35; nasa-seh-2016, p. 124
- «Prototype»: per ECSS-E-HB-10-02A è una *filosofia* dei modelli; per il NASA SEH è un tipo
  di unità («Prototype Unit»). Inoltre l'EM ECSS è «flight representative in form, fit and
  function», mentre l'engineering unit NASA è «fully functional but may not be same
  form/fit» (p. 124). Il cap. 7 lo segnala nella tab:modelli-ecss-nasa.
```

```
RICHIESTA g3 -> notes/registro.md
% motivo: label aggiuntive esposte dal gruppo g3 (prefissi corretti), utili per cap. 12
sec:rischio-ecss, sec:rischio-trasferibilita, tab:rischio-tipi-nasa, tab:rischio-ecss-fasi,
tab:rischio-invarianti, tab:rischio-icsm-principi, tab:rischio-lineare-iterativo,
sec:modelli-corrispondenza, tab:modelli-ciclo-ecss, tab:modelli-parametri,
tab:modelli-categorie, tab:modelli-ecss, tab:modelli-filosofie.
```

Spunti per la checklist del cap. 12 (voci tracciate, da valutare dall'orchestratore):
- filosofia dei modelli proposta in Fase A e congelata in Fase A o B
  (`sec:modelli-filosofia`; ecss-e-hb-10-02a §5.2.1.3.2 p. 18; ecss-m-st-10c §4.4.3.3.2 p. 22);
- condizioni protoflight verificate (nessuna tecnologia critica, prodotti qualificati,
  rischio moderato accettato) (`sec:modelli-protoflight`; ecss-e-hb-10-02a §5.2.5.3.3 p. 37);
- categoria di eredità A–D assegnata a ogni prodotto (`tab:modelli-categorie`;
  ecss-e-hb-10-02a Tab. 5-1 p. 25);
- breadboard/unità ingegneristiche pianificate per i concetti ad alto rischio
  (`sec:modelli-nasa`; nasa-seh-2016 §3.4 p. 24);
- valutazione del rischio preliminare (Fase 0) ed elaborata (Fase A) (`sec:rischio-ecss`;
  ecss-m-st-10c pp. 22);
- livello di sforzo e di dettaglio decisi dal rischio (`sec:rischio-spirale`;
  boehm-2000-spiral §2.3–2.4 pp. 11–13; fonte software-intensive);
- soglie di attivazione della mitigazione definite (`sec:rischio-nasa`; nasa-seh-2016
  §6.4.1.2.4 p. 143).

## 5. Macro

Nessuna macro nuova richiesta. Uso solo macro esistenti di `style/pmdoc.sty`
(`definizione`, `\testooriginale`, `\traduzione`, `perchinizia`, `esempio`, `attenzione`,
`concettochiave`, `insintesi`, `\richiamo`, `\eng`, `\valnoeq`, `\chapterintro`).

---

## Lacune

Da aggiungere a `notes/gaps.md` (o da accorpare alle voci esistenti indicate).

| Proposta | Argomento | Che cosa manca | Dove serve | Trattamento nel testo |
|---|---|---|---|---|
| estende G-06 | Manuali NASA sul rischio | NASA/SP-2011-3422 (*NASA Risk Management Handbook*) e NASA/SP-2010-576 (*NASA RIDM Handbook*), richiamati dal SEH (§6.4, pp. 138, 142–143): non presenti | cap. 6 | nominati solo come «richiamati dal SEH», senza contenuto |
| estende G-06 | Norme ECSS citate nel cap. 7 | ECSS-E-ST-10-03 (livelli di prova, richiamata nella definizione di PFM, p. 30), ECSS-E-TM-10-21A (modellazione e simulazione, p. 31, 39), ECSS-E-ST-10-02 Tab. 5-1 (riprodotta dall'HB, p. 25) | cap. 7 | citate «come riportato dall'handbook» |
| nuova | Studi GAO di origine | GAO-23-106222 (*Iterative Cycles Enable Rapid Delivery…*) e GAO-25-107130, richiamati da GAO-26-108457 (p. 8, nota 21; p. 9, nota 22): non presenti | cap. 6 | si cita solo il riassunto in GAO-26-108457 |
| nuova | Figure 46 e 47 di GAO-26-108457 | Cicli di progetto–validazione–produzione e principi chiave (App. III, pp. 216–217) sono immagini: nessun testo estraibile, non verificabili con grep | cap. 6 | dichiarate non riportate |
| estende G-16 | Corrispondenza fra traguardi di Boehm e revisioni NASA/ECSS | Nessuna fonte mette in relazione LCO, LCA, IOC con SRR, PDR, KDP, PRR | cap. 6, 12, app. B | dichiarato nel riquadro di trasferibilità; nessuna tabella |
| nuova | Corrispondenza modelli ECSS ↔ tipi di hardware NASA | Nessuna fonte confronta i due vocabolari | cap. 7, app. B | `tab:modelli-ecss-nasa` marcata «corrispondenza indicativa» e «analisi degli autori» |
| nuova | Filosofia dei modelli fuori dal volo spaziale | L'HB dichiara le linee guida «relevant mainly to flight elements» (p. 28); nessuna fonte tratta la filosofia dei modelli per sistemi terrestri o navali | cap. 7, 11 | nessuna estensione nel testo |
| estende G-07 | Contenuto del libro ICSM | Tabelle 11.3 e 12-1, capitoli 6–9 e 15 citati da Boehm nell'intervista; caso della pompa per infusione | cap. 6 | solo affermazioni dell'intervista, dichiarate secondarie |

---

## 6. Revisione 2 (24/11/2026, sera): richieste nuove

Nessun file condiviso è stato modificato. Il capitolo 6 compila senza queste voci.

### 6.1 Registro (`notes/registro.md`), Cap. 6 — nuove label esposte

```
RICHIESTA g3 -> notes/registro.md, §1 "Cap. 6", riga Label
% motivo: nuovi paragrafi della revisione 2 (A2.4: PMBOK §2.8.5/§3.10; Boehm 1986; ICSM dall'estratto)
Label aggiuntive: `sec:rischio-pmbok`, `def:rischio-pmbok`, `tab:rischio-pmbok-risposte`,
`tab:rischio-definizioni` (corrispondenza indicativa NASA / PMBOK 7 / Boehm 2000),
`sec:rischio-spirale-1986`, `sec:rischio-spirale-rmp` (Risk Management Plan, Boehm 1986),
`sec:rischio-spirale-2000`. Restano valide `sec:rischio-spirale`, `sec:rischio-icsm`,
`sec:rischio-nasa`, `sec:rischio-iterativo`, `def:rischio-spirale`, `def:rischio-nasa`.
```

### 6.2 Registro, A2.4 — correzione della riga ICSM

```
RICHIESTA g3 -> notes/registro.md, A2.4, riga "Principi ICSM ..."
% motivo: l'estratto boehm-2014-icsm NON contiene il cap. 4 (solo il titolo nell'indice
% generale, p. x). Contiene: risguardi (principi, Risk Meta-Principle of Balance, contenuto
% della Feasibility Evidence Description), indice generale (pp. ix-xii), Foreword, Preface
% (pp. xv-xx), About the Authors (pp. xxi-xxii), Prologo (pp. 3-5), cap. 3 (pp. 81-96),
% indice analitico (pp. 299-310).
| Principi ICSM, «Evidence and risk-based decisions»; feasibility evidence | `boehm-2014-icsm`, risguardo «Principles Trump Diagrams»; risguardo FED; cap. 3 (§3.1-3.4, pp. 81-96) | cap. 06 (InfoQ solo per motivazioni dei principi, cinque modi di trattare il rischio, caso della pompa) |
```

### 6.3 Appendice C (fonti mancanti)

```
RICHIESTA g3 -> appendices/ (app. C, fonti mancanti)
% motivo: citate nel cap. 6 come assenti
- Boehm, "A Spiral Model of Software Development and Enhancement", IEEE Computer 21(5), 1988:
  assente; nella cartella c'è la versione ACM SEN 1986 (boehm-1986-spiral). Il libro ICSM
  (p. xxi) indica il 1988 come pubblicazione formale del modello.
- Boehm et al., The ICSM (2014): capitoli 1, 2, 4 e 15 non presenti nell'estratto.
- USAF Scientific Advisory Board (AFSAB), Report on the High Cost and Risk of Mission-Critical
  Software, dic. 1983: citato da Boehm 1986 (p. 23), assente.
```

### 6.4 Lacune (`notes/gaps.md`)

| Proposta | Argomento | Che cosa manca | Dove serve | Trattamento nel testo |
|---|---|---|---|---|
| aggiorna G-16 | Trasferibilità della spirale all'hardware | Ora due fonti ne parlano (Boehm 1986, §4.1, p. 22; ICSM §3.4, p. 92), ma nessuna documenta con dati un caso hardware condotto a spirale | cap. 6 | riquadro «analisi degli autori», con filo DEW (CRS R46925, pp. 9-10) |
| aggiorna G-07 | Libro ICSM | Capitoli 1, 2, 4, 15 assenti dall'estratto; scenario RPV del cap. 3 dichiarato ipotetico dagli autori (p. 84) | cap. 6 | InfoQ solo per ciò che l'estratto non copre, dichiarato secondario |
| nuova | Boehm 1986 senza testo | Scansione senza OCR: nessuna ricerca automatica possibile | cap. 6 | 54 citazioni verificate a vista (log g3, righe 279-332) |

### 6.5 Bibliografia (`bib/references.bib`)

```
RICHIESTA g3 -> bib/references.bib, voce boehm-2000-spiral
% motivo: la nota con il nome del file produce un Overfull \hbox di 74 pt nella build
% privata g3 (nome file lungo senza punti di a capo). Proposta: togliere il nome del file
% dalla nota, oppure racchiuderlo in \path{...} o \url{...}.
```
