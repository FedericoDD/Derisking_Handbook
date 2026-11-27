# Richieste del gruppo g1 [02+03] all'orchestratore

Proprietario: scrittore g1. Data: 24/11/2026. Formato: `registro.md` §4.
Nessuna di queste voci è stata inserita nei file condivisi: sono proposte pronte da incollare.
Nei capitoli 2 e 3 i termini sotto sono scritti in chiaro (senza `\gls`) finché le voci non
esistono; dopo l'inserimento, l'orchestratore o lo scrittore possono sostituire il testo in
chiaro con `\gls{...}` (elenco delle occorrenze in fondo a ogni proposta).

---

## 1. Acronimi (`glossary/acronyms.tex`)

```
RICHIESTA g1 -> glossary/acronyms.tex
% motivo: revisioni NASA citate in cap. 3 (Tab. ciclo-revisioni-nasa, ciclo-nasa-ecss)
% fonte: nasa-seh-2016, App. A, p. 175 (SIR, TRR, SEMP); Fig. 3.0-1, p. 18 (elenco acronimi)
\newabbreviation[description={System Integration Review (NASA, fine della Fase~C)}]{sir}{SIR}{System Integration Review}
\newabbreviation[description={Test Readiness Review (NASA, Fase~D)}]{trr}{TRR}{Test Readiness Review}
\newabbreviation[description={System Acceptance Review (NASA, Fase~D)}]{sar}{SAR}{System Acceptance Review}
\newabbreviation[description={Post-Launch Assessment Review (NASA, Fase~E)}]{plar}{PLAR}{Post-Launch Assessment Review}
\newabbreviation[description={Critical Events Readiness Review (NASA, Fase~E; nella Tab.~6.7-1
  \enquote{Critical Event Readiness Review})}]{cerr}{CERR}{Critical Events Readiness Review}
\newabbreviation[description={Decommissioning Review (NASA)}]{dr-nasa}{DR}{Decommissioning Review}
\newabbreviation[description={Disposal Readiness Review (NASA, Fase~F)}]{drr}{DRR}{Disposal Readiness Review}
```

```
RICHIESTA g1 -> glossary/acronyms.tex
% motivo: ORR e FRR esistono in entrambe le istituzioni con collocazione diversa (regola 3)
% fonte: nasa-seh-2016, Fig. 3.0-1, p. 18 (ORR, FRR); riquadro Fase D, pp. 30-31
%        ecss-m-st-10c, §3.3, p. 11; §4.4.3.6.2, p. 25 (ORR fine Fase D); §4.4.3.7.2, p. 27 (FRR Fase E)
\newabbreviation[description={Operational Readiness Review (NASA, riquadro della Fase~D);
  operational readiness review (ECSS-M-ST-10C, fine della Fase~D)}]{orr}{ORR}{Operational Readiness Review}
\newabbreviation[description={Flight Readiness Review (NASA, Fase~D);
  flight readiness review (ECSS-M-ST-10C, Fase~E, prima del lancio)}]{frr}{FRR}{Flight Readiness Review}
```

```
RICHIESTA g1 -> glossary/acronyms.tex
% motivo: revisioni ECSS della Fase E citate in cap. 3 (Tab. ciclo-fasi-ecss)
% fonte: ecss-m-st-10c, §3.3, p. 11; §4.4.3.7.2, p. 27
\newabbreviation[description={launch readiness review (ECSS, Fase~E)}]{lrr}{LRR}{launch readiness review}
\newabbreviation[description={commissioning result review (ECSS, Fase~E)}]{crr}{CRR}{commissioning result review}
\newabbreviation[description={end-of-life review (ECSS, Fase~E)}]{elr}{ELR}{end-of-life review}
```

```
RICHIESTA g1 -> glossary/acronyms.tex
% motivo: piani e impegni NASA citati in cap. 3
% fonte: nasa-seh-2016, App. A, p. 175 (SEMP); §3.4, p. 25 (SEMP); §3.5, p. 25 (ABC, LCC, FA);
%        App. A, p. 174 (LCC, NPR)
\newabbreviation[description={Systems Engineering Management Plan (NASA)}]{semp}{SEMP}{Systems Engineering Management Plan}
\newabbreviation[description={Agency Baseline Commitment (NASA, al KDP~C)}]{abc}{ABC}{Agency Baseline Commitment}
\newabbreviation{lcc}{LCC}{Life Cycle Cost}
\newabbreviation[description={Formulation Agreement (NASA)}]{fa}{FA}{Formulation Agreement}
\newabbreviation{npr}{NPR}{NASA Procedural Requirements}
```

```
RICHIESTA g1 -> glossary/acronyms.tex
% motivo: caso DE M-SHORAD in cap. 2 (sec:compl-mshorad)
% fonte: crs-r46925, Summary e p. 1 (C-UAS: "counter-unmanned aircraft systems"); p. 9 (RCCTO, DE M-SHORAD);
%        Summary ("Department of Defense (DOD)")
\newabbreviation{dod}{DOD}{Department of Defense}
\newabbreviation{uas}{UAS}{unmanned aircraft systems}
\newabbreviation{rccto}{RCCTO}{Rapid Capabilities and Critical Technologies Office}
\newabbreviation{de-m-shorad}{DE M-SHORAD}{Directed Energy Maneuver-Short Range Air Defense}
```

Occorrenze in chiaro da sostituire dopo l'inserimento: SIR, TRR, SAR, PLAR, CERR, PFAR, DR,
DRR, ORR, FRR, LRR, CRR, ELR, SEMP, ABC, FA (cap. 3, §3.2–3.7); DOD, UAS, RCCTO, DE M-SHORAD
(cap. 2, §2.4). PFAR (Post-Flight Assessment Review, solo voli umani) compare solo in tabella:
voce facoltativa.

---

## 2. Termini e definizioni (`glossary/definitions.tex`)

Ogni voce ha il riquadro `definizione` corrispondente già pubblicato nei capitoli 2 e 3, con testo
originale verificato (`notes/g1-verifica.md`).

```
RICHIESTA g1 -> glossary/definitions.tex
% motivo: riquadri def:compl-sistema, def:compl-margine, def:compl-validazione (cap. 2)
% fonte: nasa-seh-2016, App. B, p. 192; App. B, p. 185; §2.4, p. 11
\newglossaryentry{gl-sistema}{name={Sistema},user1={System},
  description={(1) L'insieme di elementi che funzionano insieme per produrre la capacità di
  soddisfare un bisogno; gli elementi comprendono hardware, software, attrezzature,
  infrastrutture, personale, processi e procedure. (2) Il prodotto finale e i prodotti
  abilitanti che compongono un sistema},
  user2={NASA SEH, App.~B, p.~192}}
\newglossaryentry{gl-margine}{name={Margine},user1={Margin},
  description={Le riserve mantenute nel budget, nelle schedule previste e nei parametri di
  prestazione tecnica per tener conto di incertezze e rischi; assegnate durante la
  formulazione e consumate man mano che il progetto avanza},
  user2={NASA SEH, App.~B, p.~185}}
\newglossaryentry{gl-validazione}{name={Validazione di un prodotto},user1={Validation of a product},
  description={Dimostrazione che il prodotto raggiunge lo scopo previsto nell'ambiente
  previsto, cioè che soddisfa le aspettative del cliente e degli altri stakeholder, tramite
  prova, analisi, ispezione o dimostrazione},
  user2={NASA SEH, §2.4, p.~11}}
```

```
RICHIESTA g1 -> glossary/definitions.tex
% motivo: riquadri def:ciclo-kdp, def:ciclo-formulation, def:ciclo-implementation,
%         def:ciclo-tailoring, def:ciclo-customization (cap. 3)
% fonte: nasa-seh-2016, App. B, pp. 182, 183, 184, 193; §3.11.1, p. 34
\newglossaryentry{gl-kdp}{name={Key Decision Point},user1={Key Decision Point},
  description={L'evento in cui l'autorità decisionale stabilisce se un programma o progetto è
  pronto a passare alla fase successiva del ciclo di vita (o al KDP successivo)},
  user2={NASA SEH, App.~B, p.~184}}
\newglossaryentry{gl-formulation}{name={Fase di formulazione},user1={Formulation Phase},
  description={La prima parte del ciclo di vita gestionale NASA (NPR 7120.5) in cui si fissano
  i requisiti di sistema, si determinano i concetti fattibili, si fissa una definizione del
  sistema per il concetto scelto e ci si prepara alla realizzazione},
  user2={NASA SEH, App.~B, p.~182}}
\newglossaryentry{gl-implementation}{name={Fase di realizzazione},user1={Implementation Phase},
  description={La parte del ciclo di vita gestionale NASA (NPR 7120.5) in cui si completa il
  progetto di dettaglio e i prodotti vengono fabbricati, assemblati, integrati, provati e
  consegnati agli utenti},
  user2={NASA SEH, App.~B, p.~183}}
\newglossaryentry{gl-tailoring}{name={Tailoring},user1={Tailoring},
  description={Processo usato per adattare un requisito prescritto, o ottenerne l'esenzione,
  secondo le esigenze di un'attività specifica; produce deviazioni e deroghe secondo il
  momento della richiesta. Definizione NASA: la definizione ECSS non è nella cartella},
  user2={NASA SEH, App.~B, p.~193}}
\newglossaryentry{gl-customization}{name={Customization},user1={Customization},
  description={La modifica delle pratiche raccomandate di ingegneria dei sistemi usate per
  soddisfare i requisiti di ingegneria dei sistemi; non richiede deroghe},
  user2={NASA SEH, §3.11.1, p.~34 (da NPR 7123.1)}}
```

---

## 3. Bibliografia (`bib/references.bib`)

Nessuna chiave mancante: i capitoli 2 e 3 usano solo `nasa-seh-2016`, `ecss-m-st-10c`,
`crs-r46925`, `siemens-cole-2024`, `siemens-wp-se`, `siemens-mbse-ep1`, `siemens-mbse-ep4`.

```
RICHIESTA g1 -> bib/references.bib
% motivo: overfull \hbox di 105 pt nella bibliografia (build privata g1): il nome del file nel
%         campo note di siemens-wp-se non si spezza. Probabilmente vale anche per altre voci.
% fonte: build-tmp/g1/driver.log
% proposta: avvolgere i nomi di file del campo note in \path{...} (pacchetto url, già caricato
%           da hyperref), per esempio:
  note         = {Anno dal \textcopyright\ 2017 nel file. File: \path{Siemens_Getting_Started_With_Systems_Engineering_WP.pdf}}
```

---

## 4. Registro (`notes/registro.md`)

```
RICHIESTA g1 -> notes/registro.md
% motivo: label aggiuntive esposte dai capitoli 2 e 3 (oltre a quelle impegnate)
% fonte: chapters/02-complessita-incertezza.tex, chapters/03-ciclo-di-vita-fasi.tex
Cap. 2: sec:compl-sistema, def:compl-sistema, sec:compl-numerosita, sec:compl-rischio,
        sec:compl-multidominio, sec:compl-nasa-ecss, def:compl-margine, sec:compl-mshorad,
        sec:compl-ambiente, sec:compl-validazione, def:compl-validazione
Cap. 3: sec:ciclo-perche, sec:ciclo-nasa-formulazione, def:ciclo-formulation,
        def:ciclo-implementation, sec:ciclo-nasa-sette, tab:ciclo-fasi-nasa, sec:ciclo-nasa-prea,
        sec:ciclo-nasa-a, sec:ciclo-nasa-b, sec:ciclo-nasa-cf, sec:ciclo-revisioni-nasa,
        tab:ciclo-revisioni-nasa, sec:ciclo-costi, sec:ciclo-ecss-fasi, tab:ciclo-fasi-ecss,
        sec:ciclo-ecss-ab, sec:ciclo-ecss-sequenza, sec:ciclo-ecss-contratti,
        sec:ciclo-ecss-requisiti, sec:ciclo-confronto, sec:ciclo-tailoring-nasa,
        def:ciclo-tailoring, def:ciclo-customization, sec:ciclo-tailoring-piccoli,
        sec:ciclo-tailoring-criteri, sec:ciclo-tailoring-tipi, sec:ciclo-tailoring-ecss,
        sec:ciclo-lettura
```

```
RICHIESTA g1 -> notes/registro.md
% motivo: nuovi concetti con proprietario cap. 2 (non assegnati nel registro); gli altri
%         capitoli li richiamano senza ridefinirli
Cap. 2 — Margine (definizione NASA) — nasa-seh-2016, App. B, p. 185 — def:compl-margine.
         Cap. 8 (buffer) e cap. 10 (TPM) lo richiamano con \richiamo{def:compl-margine}{...}.
Cap. 2 — Validazione vs verifica — nasa-seh-2016, §2.4, p. 11 — def:compl-validazione.
         Cap. 7 (modelli) e cap. 10 possono richiamarla.
Cap. 2 — Sistema (definizione NASA) — nasa-seh-2016, App. B, p. 192 — def:compl-sistema.
Cap. 3 — Revisioni NASA fino alla SIR (sintesi Tab. 6.7-1) — tab:ciclo-revisioni-nasa.
         Cap. 10 la richiama per l'uso delle revisioni come misura.
Nota per cap. 5: il cap. 2 cita due frasi del §6.8 (p. 166, condizioni «Complexity» e
«Uncertainty»; p. 168, valore della riduzione dell'incertezza) con \richiamo{sec:trade-nasa}.
Il processo di Decision Analysis resta di proprietà del cap. 5.
```

```
RICHIESTA g1 -> notes/registro.md
% motivo: correzione dell'insidia 0.4 punto 2 (provenienza della Fig. 2.5-1)
% fonte: nasa-seh-2016, §2.5, p. 12 («This figure, obtained from the Defense Acquisition
%        University»); Fig. 2.5-1, p. 13, didascalia («Adapted from INCOSE-TP-2003-002-04, 2015»)
- NASA SEH Fig. 2.5-1 (p. 13, costi «locked in»): il testo (p. 12) la attribuisce alla Defense
  Acquisition University, la didascalia (p. 13) dice «Adapted from INCOSE-TP-2003-002-04, 2015».
  Dichiarare entrambe le provenienze; nessuna delle due fonti è nella cartella.
```

```
RICHIESTA g1 -> notes/registro.md (§0.1, per tutti gli scrittori)
% motivo: insidie di compilazione e di estrazione trovate nella build privata
- Non usare \cite[ivi]{...}: biblatex legge «ivi» come numero romano e stampa «p. ivi».
  Ripetere il localizzatore (§, pagina o sezione web).
- Le voci di glossario NASA impaginate su due colonne (es. «Tailoring», p. 193; «Decision
  Authority», p. 179; «Formulation Phase», p. 182; «Implementation Phase», p. 183) risultano
  spezzate o intercalate nel .flow.txt: leggerle nel .txt layout. Lo script
  build-tmp/g1/verifica.py ricompone le colonne e le ritrova.
```

---

## 5. Gaps (`notes/gaps.md`)

```
RICHIESTA g1 -> notes/gaps.md
% motivo: aggiornare G-15 e G-06; nuove lacune emerse nei capitoli 2 e 3
| G-15 (aggiornamento) | Fonte della Fig. 2.5-1 del NASA SEH | Il testo (p. 12) dice DAU, la didascalia (p. 13) dice «Adapted from INCOSE-TP-2003-002-04, 2015»; nessuna delle due è presente | cap. 3 | dichiarate entrambe nel riquadro attenzione di sec:ciclo-costi |
| G-06 (aggiunta) | Altre direttive NASA richiamate | NPR 7120.8 (ricerca e tecnologia), NPR 8705.4 (classificazione del rischio dei payload, base dei criteri di tailoring, NASA SEH §3.11.2, p. 34), NPR 7120.5 App. (gate products); il glossario ECSS-S-ST-00-01 serve anche per la definizione ECSS di tailoring | cap. 3 | \TBW[definizione ECSS di tailoring] in sec:ciclo-tailoring-ecss |
| G-21 | Figure ECSS-M-ST-10C 4-3 e 4-4 | Il ciclo di vita tipico (Fig. 4-3, p. 19) e il ciclo delle revisioni (Fig. 4-4, p. 21) sono immagini: il testo estratto non ne riporta il contenuto | cap. 3 | citate solo per titolo; il contenuto è preso dal testo di §4.4.1 |
| G-22 | Fonte primaria della citazione «lab vs tactical» | Breaking Defense, 16/05/2024 (CRS R46925, nota 54) non è nella cartella | cap. 2 | frase attribuita a «funzionari citati dal CRS» |
```

---

## Lacune (ciò che non ho trovato nelle fonti)

1. **VUCA** (G-01): risolta con `bennett-lemoine-2014` (Aggiornamento 2). Il `\TBW` di
   sec:compl-vuca e dell'insintesi è stato sostituito; resta la richiesta sul glossario (§6).
2. **Definizione ECSS di tailoring**: rinviata da ECSS-M-ST-10C §3.1 al glossario
   ECSS-S-ST-00-01, assente. Nel cap. 3, sec:ciclo-tailoring-ecss: `\TBW[...]`.
3. **Definizione di complessità**: nessuna fonte della cartella dà una definizione formale di
   complessità; Siemens la descrive (numerosità, interazioni, multi-dominio, rischio), il NASA SEH
   la usa come condizione (§6.8.1.1, p. 166) e come criterio di tailoring (§3.11.2, p. 35).
   Nessuna fonte la definisce in funzione della criticità (regola 7). Non ho scritto alcuna
   definizione.
4. **Definizione di incertezza**: nessuna definizione nel NASA SEH, nell'ECSS-M-ST-10C o nel
   CRS; il capitolo 2 usa solo i passaggi in cui il termine compare (p. 166, p. 168, glossario
   «Margin» p. 185; ECSS p. 22).
5. **Criteri di ingresso e successo delle revisioni NASA**: rinviati alle tabelle G-1…G-16 della
   NPR 7123.1, assente (G-06). Nel cap. 3 sono riportati solo scopo, collocazione ed esito
   (Tab. 6.7-1).
6. **Collocazione della ORR NASA**: la colonna «Timing» della Tab. 6.7-1 per ORR, FRR, PLAR non
   è leggibile nel testo estratto; ho usato i riquadri delle fasi (pp. 30–33). La Fig. 3.0-1
   (p. 18) è estratta in modo disordinato: non l'ho usata per collocare le revisioni D–F.
7. **Numeri della Fig. 2.5-1** oltre a 15% e 75% (es. 3–6×, 20–100×, 500–1000×): presenti
   nell'estrazione della figura ma senza commento nel testo e senza assegnazione certa alle
   curve. Non li ho usati.
8. **Siemens, dato 30–70% sui problemi di integrazione**: presente nell'articolo di Cole, senza
   fonte dichiarata; riportato come affermazione aziendale, con avvertenza.
9. **Siemens ep. 10** (G-08): non usato.

---

## 6. Aggiornamento 2 (24/11/2026, sera)

```
RICHIESTA g1 -> glossary/acronyms.tex
% motivo: la forma estesa di VUCA ora ha fonte (G-01 risolta); sostituire la voce con \TBW
% fonte: bennett-lemoine-2014, p. 1 (abstract e §1); origine: p. 1, nota 1 (bozza non corretta)
% VUCA: bennett-lemoine-2014, p. 1 (bozza non corretta); nella cartella nessun'altra fonte la espande
\newabbreviation[description={volatilità, incertezza, complessità, ambiguità; secondo
  Bennett e Lemoine (2014, bozza) la sigla nasce in ambito militare statunitense
  (\cref{sec:compl-vuca})}]{vuca}{VUCA}{volatility, uncertainty, complexity, and ambiguity}
```

```
RICHIESTA g1 -> notes/registro.md
% motivo: correzione della posizione del tailoring PMBOK in A2.4
% fonte: pmbok-7, p. 197 («3 Tailoring 3.1 OVERVIEW»); p. 217 («4 Models, Methods, and Artifacts»)
Riga «Tailoring (principio e sezione)»: sostituire «sez. 4, da p. 217» con
«Guida, sez. 3, pp. 197–216 (definizione p. 197; quattro passi p. 215)». La p. 217 apre la
sez. 4 «Models, Methods, and Artifacts».
Riga «Development approach and life cycle performance domain»: precisare «§2.3, pp. 110–126»
(§2.4 inizia a p. 127).
```

```
RICHIESTA g1 -> notes/registro.md
% motivo: nuove label esposte dai capitoli 2 e 3 (Aggiornamento 2), per i richiami degli altri capitoli
Cap. 2: sec:compl-vuca, sec:compl-vuca-origine, sec:compl-vuca-componenti, sec:compl-vuca-rimedi,
  sec:compl-pmbok-incertezza, sec:compl-pmbok-principi, sec:compl-vuca-pmbok, sec:compl-vuca-dew;
  tab:compl-vuca-rimedi, tab:compl-vuca-pmbok (corrispondenza indicativa);
  def:compl-volatilita, def:compl-incertezza, def:compl-complessita-vuca, def:compl-ambiguita,
  def:compl-pmbok-uncertainty, def:compl-pmbok-ambiguity, def:compl-pmbok-complexity,
  def:compl-pmbok-volatility.
Cap. 3: sec:ciclo-pmbok, sec:ciclo-pmbok-approcci, sec:ciclo-pmbok-scelta, sec:ciclo-pmbok-fasi,
  sec:ciclo-tailoring-pmbok; tab:ciclo-gate, tab:ciclo-tailoring-confronto (corrispondenze
  indicative); def:ciclo-pmbok-approccio, def:ciclo-pmbok-ciclo, def:ciclo-tailoring-pmbok.
Titolo di sec:ciclo-tailoring cambiato in «Adattare il ciclo di vita al progetto» (label invariata).
```

```
RICHIESTA g1 -> notes/gaps.md
% motivo: G-01 risolta nei capitoli; nuova lacuna sulle cause del riscontro DE M-SHORAD
| G-01 (aggiornamento) | VUCA | Usata nel cap. 2 (sec:compl-vuca) con dichiarazione di bozza; il rapporto di Whiteman (1998) citato per l'origine non è nella cartella | cap. 2; glossario | origine riportata solo come «secondo Bennett e Lemoine» |
| G-26 | Cause del riscontro negativo sul DE M-SHORAD | CRS R46925 p. 10 riporta il giudizio dei soldati e la frase dei funzionari, non le cause; la fonte primaria (Breaking Defense, nota 54) non è nella cartella | cap. 2, sec:compl-vuca-dew | \TBC[cause del riscontro negativo…] |
```

Nota per gli altri gruppi (tramite orchestratore): il cap. 2 richiama `sec:pianif-rolling-wave`
(cap. 8, progressive elaboration secondo PMBOK p. 188), `sec:trade-sbce` (cap. 5, per il
«set-based design» citato dal PMBOK §2.8.1, p. 187, senza fonderlo con Sobek) e
`cap:sviluppo-guidato-rischio` (cap. 6, rischio PMBOK §2.8.5): queste label devono restare.
