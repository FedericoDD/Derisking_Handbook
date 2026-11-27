# Log dei diagrammi dell'unità orc (lancio B, fase 1)

Proprietario: unità orc (per l'orchestratore). Capitoli 01 e 12. Avvio: 26/11/2026.
Regole: registro «Aggiornamento B» (§B.1–B.7), §0.2 (pagina stampata), §0.4; regole di
fedeltà 1–6 del lancio. Pagine: pagina stampata (trova.py stampa PDF e stampata).
Verifiche: `python3 -I notes/tools/trova.py` con la frase intera (regex tollerante a spazi,
trattini e virgolette, script di lavoro nello scratchpad); lettura a vista con
`pdftoppm -r 110` sul PDF originale (immagini in `build-tmp/orc/src/`) o sulle immagini della
fase 0 (`build-tmp/f0-inv/`). Opere protette: al massimo due frasi per citazione.

Esiti: **OK-trova** (frase intera trovata con trova.py alla pagina indicata);
**OK-vista** (letta sull'immagine della pagina); **OK-cap** (frase del capitolo del manuale,
letta nel `.tex`); **dedotto** (elemento che discende da frasi citate, senza parola propria
della fonte: giustificazione nella riga); **ipotesi** (stile `pm ipotesi`, marcatore).

---

## FIG-12-01 — Uso della checklist prima della Fase A

- File: `figures/12-check-uso.tex`; label `fig:check-uso`; inserimento: `sec:check-uso`
  (cap. 12), dopo il riquadro di richiamo a `sec:rischio-icsm`.
- Fonte del processo: cap. 12, `sec:check-uso` (testo dell'orchestratore, verificato in
  `notes/int-verifica.md`) e le fonti che il paragrafo cita: `nasa-seh-2016` §3.3, p. 21, e
  Preface, p. viii; `ecss-m-st-10c` §4.4.1, p. 19; `boehm-2014-icsm`, risguardo «Feasibility
  Evidence Description Content». Aggiunta una sola fonte per il nome della Fase A NASA
  (`nasa-seh-2016` §3.4, p. 23), necessaria perché la corsia NASA mostri il passaggio di fase.
- Natura: processo **del manuale** (analisi degli autori dichiarata nel capitolo: «Applicato
  alla checklist (analisi degli autori)»). Le corsie NASA ed ECSS sono una «corrispondenza
  indicativa» (il capitolo lo dice: «Le due fasi non coincidono: l'accostamento è una
  corrispondenza indicativa»), una corsia per istituzione, fonte per corsia, nessuna freccia
  fra corsie. Il PMBOK 7 non ha corsia: `sec:check-uso` non lo cita con pagina (dice solo che
  non ha una fase con questo nome) e il processo non ne usa il contenuto.
- Lettura a vista: NASA p. 21 (PDF 31, `build-tmp/orc/src/nasa-031.png`); ECSS p. 19 con
  Fig. 4-3 (`build-tmp/orc/src/ecss-19.png`); ICSM risguardo (PDF 2,
  `build-tmp/orc/src/icsm-02.png`).

| n. | tipo | fonte | §/pagina stampata | frase della fonte (completa) | esito |
|---|---|---|---|---|---|
| N1 | attività (corsia NASA) «Pre-Phase A: Concept Studies» | nasa-seh-2016 | §3.3, p. 21 (titolo «3.3 Project Pre-Phase A: Concept Studies») | «The purpose of Pre-Phase A is to produce a broad spectrum of ideas and alternatives for missions from which new programs/projects can be selected.» | OK-trova (PDF 31) |
| N2 | attività (corsia NASA) «Phase A: Concept and Technology Development» | nasa-seh-2016 | §3.4, p. 23 (titolo «3.4 Project Phase A: Concept and Technology Development») | «The purpose of Phase A is to develop a proposed mission/system architecture that is credible and responsive to program expectations, requirements, and constraints on the project, including resources.» | OK-trova (PDF 33) |
| F1 | freccia N1→N2, etichetta «fine della Pre-Phase A: checklist» | cap. 12 | `sec:check-uso`, «Quale momento» | «Per la NASA il momento è la fine della Pre-Phase~A» (cap. 12, prima della citazione di §3.3, p. 21) | OK-cap |
| E1 | attività (corsia ECSS) «Fase 0: Mission analysis/needs identification» | ecss-m-st-10c | §4.4.1, p. 19 | «The life cycle of space projects is typically divided into 7 phases, as follows: • Phase 0 ‐ Mission analysis/needs identification • Phase A ‐ Feasibility […]» (una frase, elenco troncato dopo le due voci usate) | OK-trova + OK-vista |
| E2 | attività (corsia ECSS) «Fase A: Feasibility» | ecss-m-st-10c | §4.4.1, p. 19 | stessa frase di E1 | OK-trova + OK-vista |
| F2 | freccia E1→E2, etichetta «fine della Fase 0: checklist» | cap. 12 | `sec:check-uso`, «Quale momento» | «Per l'ECSS è la fine della Fase~0 (\emph{Mission analysis/needs identification}), che precede la Fase~A (\emph{Feasibility}) \cite[§4.4.1, p.~19]{ecss-m-st-10c}.» | OK-cap |
| M1 | inizio «Prima di entrare nella Fase A» | cap. 12 | `sec:check-uso`, «Che cosa contiene una voce», elemento 1 | «una \textbf{domanda} a cui rispondere prima di entrare nella Fase~A;» | OK-cap |
| M2 | prodotto «Voce C-nn (C-01…C-38)»: domanda; tipo di enunciato (N, L, P, A, Au); fonte con paragrafo e pagina; rimando al paragrafo | cap. 12 | `sec:check-uso` («Ogni voce ha quattro elementi», elenco 1–4); voci C-01…C-38 in `tab:check-lista` | «Ogni voce ha quattro elementi:» seguito dall'elenco: domanda; tipo di enunciato con le sigle N, L, P, A, Au; «la \textbf{fonte}, con paragrafo e pagina;» «il \textbf{rimando} al paragrafo del capitolo che tratta il concetto.» | OK-cap |
| M3 | attività «Rispondere alla domanda; il tipo di enunciato conta» (N: vale se il contratto rende applicabile la norma; L NASA: non è una direttiva; P: descrive i programmi esaminati) | cap. 12; nasa-seh-2016 | `sec:check-uso`; NASA Preface, p. viii | cap. 12: «Il tipo di enunciato conta per la risposta. Un requisito ECSS vale se il contratto rende applicabile la norma.» «Una pratica osservata dal GAO descrive ciò che è successo nei programmi esaminati.» NASA: «Finally, it should be noted that this handbook provides top-level guidance for good systems engineering practices; it is not intended in any way to be a directive.» | OK-cap; NASA OK-trova (PDF 8, p. viii) |
| F3 | freccia M1→M2 | cap. 12 | `sec:check-uso` | la voce si usa prima della Fase A (M1): frase di M1 | OK-cap |
| F4 | freccia M2→M3 | cap. 12 | `sec:check-uso` | la voce contiene la domanda a cui rispondere: frase di M1 | OK-cap |
| M4 | decisione «Risposta?» con uscite «sì», «no», «non so» | cap. 12 | `sec:check-uso`, «Una risposta negativa è un rischio, non un fallimento» | «Applicato alla checklist (analisi degli autori): ogni \enquote{no} e ogni \enquote{non so} va scritto nel registro dei rischi del progetto, con un responsabile e una data, invece di essere nascosto.» | OK-cap. «sì»: complemento delle due risposte nominate; le domande sono chiuse (es. C-01: «Abbiamo dato un nome a ogni incertezza principale del programma […] prima di scegliere il rimedio?»); inventario `processi.md`: «1 decisione (sì / no / non so)» |
| F5 | freccia M3→M4 | cap. 12 | `sec:check-uso` | frase di M4 (la risposta è «no», «non so» o «sì») | OK-cap |
| M5 | attività «Scrivere la voce nel registro dei rischi, con un responsabile e una data» | cap. 12 | `sec:check-uso` | frase di M4 | OK-cap (analisi degli autori **dichiarata** nel capitolo: la corsia è «Questo manuale») |
| F6 | freccia M4→M5, etichetta «no, non so» | cap. 12 | `sec:check-uso` | frase di M4 | OK-cap |
| M6 | prodotto «Registro dei rischi del progetto» | cap. 12 | `sec:check-uso` | frase di M4 («nel registro dei rischi del progetto») | OK-cap |
| F7 | freccia M5→M6 | cap. 12 | `sec:check-uso` | frase di M4 | OK-cap |
| M7 | decisione «Altre voci senza risposta?» | cap. 12 | `sec:check-uso`, «Che cosa contiene una voce»; `tab:check-lista` (C-01…C-38) | «Ogni voce ha quattro elementi:» + elemento 1 «una \textbf{domanda} a cui rispondere prima di entrare nella Fase~A;» | **dedotto**: ogni voce ha una domanda da rispondere prima della Fase A, quindi si ripete per tutte le voci prima di uscire. Nessuna parola nuova di contenuto: è il controllo del ciclo «per ogni voce». Non è `pm ipotesi` perché non aggiunge contenuto non detto (vedi «Elenco delle ipotesi») |
| F8 | freccia M4→M7, etichetta «sì» | cap. 12 | `sec:check-uso` | frase di M4 (la risposta «sì» non va nel registro) | dedotto (come M4) |
| F9 | freccia M5→M7 | cap. 12 | `sec:check-uso` | frasi di M4 e M7 | dedotto (come M7) |
| F10 | freccia ritorno M7→M2, etichetta «sì: voce successiva» | cap. 12 | `sec:check-uso` | frase di M7 | dedotto (come M7) |
| M8 | fine «Tutte le voci hanno una risposta» | cap. 12 | `sec:check-uso` | frase di M1 (rispondere «prima di entrare nella Fase~A») | dedotto (come M7) |
| F11 | freccia M7→M8, etichetta «no» | cap. 12 | `sec:check-uso` | frase di M7 | dedotto (come M7) |
| I1 | prodotto (corsia ICSM) «Feasibility Evidence Description»: risolvere i rischi principali trattando le carenze di evidenza come rischi, coperte da piani di gestione del rischio | boehm-2014-icsm | risguardo «Feasibility Evidence Description Content» (PDF 2, non numerato) | «Evidence provided by the developer and validated by independent experts that, if the system is built to the specified architecture, it will: […] Resolve all major risks by treating shortfalls in evidence as risks and covering them by risk management plans» (una frase in forma di elenco; omesse le altre voci) | OK-trova + OK-vista (`icsm-02.png`) |

Conteggio: 13 nodi (N1, N2, E1, E2, M1–M8, I1) e 11 frecce (F1–F11): 24 righe.
Ipotesi: 0. Marcatori nuovi: nessuno.
Corsie: NASA (nasa-seh-2016), ECSS (ecss-m-st-10c), Questo manuale (cap. 12), ICSM
(boehm-2014-icsm). Nessuna freccia fra corsie: il legame fra la FED e il registro dei rischi
è scritto nel nodo M5 («(analisi degli autori)») e nella didascalia («analisi degli autori,
ricavata dal contenuto della \emph{Feasibility Evidence Description} nella corsia ICSM»),
come nel capitolo («Applicato alla checklist (analisi degli autori)»).

Disegno e controllo (passo 2): `figures/12-check-uso.tex`, inserito in `sec:check-uso` dopo
il richiamo a `sec:rischio-icsm`, con una frase di rimando («La \cref{fig:check-uso}
riassume questo uso della checklist.»). Didascalia con `\caption[breve]{lunga}` (nessun
marcatore). Compilazione privata (`build-tmp/orc/driver.tex`): figura 12.1, pagina PDF 12;
PNG `build-tmp/orc/png/f1201-12.png` controllato a vista 5 volte. Correzioni: (1) overfull
di 14,9 pt e corsia ICSM sovrapposta alla corsia del manuale → colonna destra spostata a
sinistra, corsie larghe 14,6 cm + intestazione, corsia ICSM sotto la fine; (2) didascalia
oltre il piè di pagina → nodi più larghi (60 mm), rombo «Altre voci» più basso, didascalia
più corta; (3) etichetta «sì: voce successiva» sopra l'intestazione della corsia → ruotata
lungo la freccia di ritorno; (4) sillabazioni brutte → a capo manuali. Esito finale: nessun
overfull, nessuna sovrapposizione, frecce ed etichette leggibili, testo non tagliato.

---

## FIG-01-01 — Mappa dei processi del manuale

- File: `figures/01-mappa-processi.tex`; label `fig:intro-mappa-processi`; inserimento:
  `sec:intro-lettura` (cap. 01), dopo l'elenco dei tre modi di usare il manuale.
- Fonte: l'inventario `notes/processi.md` (§1 tabella, §2 frasi attestanti), chiuso
  dall'orchestratore il 26/11/2026; per ogni nodo, la fonte del FIG corrispondente. La mappa
  non descrive un processo delle fonti: è un indice grafico dei 32 diagrammi FIG-03-01…FIG-12-01
  (5 + 5 + 3 + 6 + 2 + 3 + 1 + 4 + 2 + 1 = 32), uno per nodo, ordinati per capitolo dentro
  ogni corsia. Ogni nodo porta il titolo breve del processo e il numero della sezione di
  inserimento (`sez.~\ref{sec:…}`): le label `sec:` esistono tutte (controllo del 26/11/2026,
  `grep` sui capitoli). Non si usano i `\ref{fig:…}` dei gruppi, perché un FIG potrebbe
  risultare «non disegnabile» e lasciare un riferimento indefinito.
- Corsie (una per istituzione o tipo di fonte, come chiede l'inventario): NASA, ECSS, GAO,
  PMBOK 7, Boehm e ICSM, CCPM (Leach, secondario; Goldratt, romanzo), SBCE (Sobek et al.),
  Ultralytics (affermazioni aziendali, la sola azienda con processi nell'inventario), Casi DEW
  (FIG-11-02: cronologia con una fonte per programma, **non** processo; è la sola corsia con
  più istituzioni, perché lo è il FIG stesso: inventario, riga FIG-11-02), Questo manuale
  (FIG-12-01, analisi degli autori). Scostamento dall'elenco dell'inventario: la corsia
  «aziende» si chiama «Ultralytics» (Rheinmetall è nella corsia dei casi DEW con il FIG-11-02);
  la corsia «analisi degli autori» si chiama «Questo manuale».
- **Nessuna freccia** (inventario: «nessuna freccia fra corsie»; dentro una corsia i FIG sono
  processi distinti che le fonti non collegano fra loro). Per lo stesso motivo **nessun
  connettore numerato**: i due sotto-diagrammi (a) e (b) non hanno flussi da collegare; la
  divisione serve solo a stare sotto ~15–18 nodi per blocco.
- Sotto-diagrammi: (a) NASA, ECSS, GAO (18 nodi); (b) PMBOK 7, Boehm e ICSM, CCPM, SBCE,
  Ultralytics, Casi DEW, Questo manuale (14 nodi).
- Verifica delle frasi attestanti (§2 dell'inventario) ripetuta il 26/11/2026: 35 frasi con
  `trova.py`, frase intera (script di lavoro nello scratchpad, regex tollerante a spazi,
  trattini e virgolette): 35 trovate; 2 con differenza solo di estrazione (NASA p. 159
  «FIGURE 6.7-2 .» con spazio; CRS «UAVs20» con il numero di nota), confermate con contesto.
  Boehm 1986: a vista su `build-tmp/f0-inv/b86crop-03.png` (p. 16) e `b86p10-10.png` (p. 23).
  ICSM p. 87: intestazione «3.2 Success Story 87» della pagina PDF 40 del `.flow.txt`.

| n. | tipo | fonte | §/pagina stampata | frase della fonte (completa, regola 5) | esito |
|---|---|---|---|---|---|
| C1 | corsia «NASA» | nasa-seh-2016 | (righe A1–A9) | — | contenitore |
| A1 | nodo FIG-03-01 «Ciclo di vita, KDP e go/no-go», sez. `sec:ciclo-kdp` | processi.md; nasa-seh-2016 | §3.0, p. 17; Fig. 3.0-1, p. 18 | «Phase boundaries are defined so that they provide natural points for “go” or “no-go” decisions.» «A program or project that fails to pass a KDP may be allowed to try again later after addressing deficiencies that precluded passing the KDP, or it may be terminated.» | OK-trova |
| A2 | nodo FIG-03-04 «Tailoring dei requisiti SE», `sec:ciclo-tailoring-criteri` | processi.md; nasa-seh-2016 | §3.11.3, p. 35; Fig. 3.11-1, p. 36 | «FIGURE 3.11-1 illustrates a notional tailoring process for a space flight project.» (p. 35) «Once the tailoring is finalized and recorded in the Compliance Matrix with appropriate rationales, the requested tailoring proceeds through the appropriate governance model for approval.» (p. 36) | OK-trova |
| A3 | nodo FIG-04-01 «Domande per assegnare il TRL», `sec:maturita-trl-domande` | processi.md; nasa-seh-2016 | App. G, Fig. G.4-2, p. 212 | «The flowchart depicted in FIGURE G.4-2 demonstrates the questions to ask to determine TRL at any level in the assessment.» | OK-trova |
| A4 | nodo FIG-04-02 «Valutazione tecnologica e studi di architettura», `sec:maturita-ta-architettura` | processi.md; nasa-seh-2016 | App. G, §G.3, p. 209 | «The overall process is iterative, starting at the conceptual level during program Formulation, establishing the initial identification of critical technologies, and establishing the preliminary cost, schedule, and risk mitigation plans.» | OK-trova |
| A5 | nodo FIG-05-01 «Ciclo dello studio di trade-off», `sec:trade-nasa` | processi.md; nasa-seh-2016 | §4.4.1.2.3, p. 69 | «The purpose of the trade study process is to ensure that the system architecture, intended operations (i.e., the ConOps) and design decisions move toward the best solution that can be achieved with the available resources.» | OK-trova |
| A6 | nodo FIG-05-02 «Decision Analysis», `sec:trade-da-passi` | processi.md; nasa-seh-2016 | §6.8.1, p. 164 | «A typical process flow diagram is provided in FIGURE 6.8-1, including inputs, activities, and outputs.» | OK-trova |
| A7 | nodo FIG-06-01 «Gestione del rischio tecnico (RIDM e CRM)», `sec:rischio-nasa` | processi.md; nasa-seh-2016 | §6.4.1, p. 141 | «FIGURE 6.4-3 provides a typical flow diagram for the Risk Management Process and identifies typical inputs, activities, and outputs to consider in addressing risk management.» | OK-trova |
| A8 | nodo FIG-10-01 «Monitoraggio delle TPM», `sec:avanz-tpm` | processi.md; nasa-seh-2016 | App. B (glossario), p. 194 | «Assessed parameter values that fall outside an expected range around the anticipated values indicate a need for evaluation and corrective action.» | OK-trova |
| A9 | nodo FIG-10-02 «Technical Assessment», `sec:avanz-revisioni` | processi.md; nasa-seh-2016 | §6.7.1.2.1, p. 159 | «These activities together form the feedback loop depicted in FIGURE 6.7-2.» «This loop takes place on a continual basis throughout the project life cycle.» | OK-trova (estrazione «6.7-2 .») |
| C2 | corsia «ECSS» | ecss-m-st-10c; ecss-e-hb-10-02a | (righe B1–B4) | — | contenitore; due documenti ECSS, stessa istituzione |
| B1 | nodo FIG-03-02 «Fasi 0–F e revisioni», `sec:ciclo-ecss-sequenza` | processi.md; ecss-m-st-10c | §5.4, p. 34; §4.4.1, p. 20 | «d. The customer shall take the decision to move from one phase to the next on the basis of the outcome of the associated “end of phase” review.» «From the PRR to the PDR, the sequence of the reviews is “top down”, starting with the top level customer and his top level supplier, and continuing down the customer‐supplier chain to the lowest level supplier.» | OK-trova |
| B2 | nodo FIG-07-01 «Definizione iterativa della filosofia dei modelli», `sec:modelli-filosofia` | processi.md; ecss-e-hb-10-02a | §5.2.5.3.1, p. 34 | «The model philosophy is defined by means of an iterative process which combines programmatic constraints, verification strategies and the integration and test programme, taking into account the development status of the candidate design solution.» | OK-trova |
| B3 | nodo FIG-07-02 «Flussi dei modelli», `sec:modelli-protoflight` | processi.md; ecss-e-hb-10-02a | §5.2.5.3.2, p. 36 | «In the figures the different models and their flow at several verification levels together with the respective test activities and the final utilization are identified.» | OK-trova |
| B4 | nodo FIG-09-01 «Riunioni cliente–fornitore e azioni», `sec:squadre-ecss` | processi.md; ecss-m-st-10c | §5.2.2.1, p. 31 | «c. Formal meetings between the customer and his supplier(s) shall be held to review progress against approved project planning and address major deviations or changes proposed to the project requirements documents.» «j. Action items shall be reviewed at each meeting.» | OK-trova |
| C3 | corsia «GAO» | gao-nsiad-99-162; gao-23-105868; gao-26-108457 | (righe G1–G5) | — | contenitore; anno del rapporto nel nodo |
| G1 | nodo FIG-04-03 «Tre knowledge point (1999)», `sec:maturita-gao-knowledge-point` | processi.md; gao-nsiad-99-162 | cap. 1, p. 13 | «We found that this knowledge, when obtained at the right time and in the right sequence—technology, design, and manufacturing—was a best practice.» | OK-trova |
| G2 | nodo FIG-04-04 «Divario di maturità e opzioni (1999)», `sec:maturita-gao-soglie` | processi.md; gao-nsiad-99-162 | cap. 2, p. 24 | «With TRLs as guides, the options available to decisionmakers can be framed.» | OK-trova |
| G3 | nodo FIG-04-05 «Transizione ed esiti del prototipo (2023)», `sec:maturita-valle` | processi.md; gao-23-105868 | p. 10 | «For transitioning from prototyping to operational use, the DOD Prototyping Guidebook states that transition planning should be initiated as early as possible through collaborative efforts by the innovator, project management, and the warfighter.» (frase che il GAO attribuisce alla guida del DOD, assente: G-24) | OK-trova |
| G4 | nodo FIG-06-06 «Cicli progetto–validazione–produzione (2026)», `sec:rischio-iterativo` | processi.md; gao-26-108457 | App. III, p. 215 | «Leading companies use an iterative development approach to gain early and continuous knowledge about complex systems through iterative cycles of design, validation, and production (see fig. 46).» | OK-trova |
| G5 | nodo FIG-11-01 «Riscontro degli utenti nei prototipi DE (2023)», `sec:casi-gao` | processi.md; gao-23-105868 | p. 29 | «Figure 5 shows that feedback can be incorporated at multiple points throughout the development of prototypes.» | OK-trova |
| C4 | corsia «PMBOK 7» | pmbok-7 | (righe P1–P4) | — | contenitore |
| P1 | nodo FIG-03-03 «Cicli di vita e phase gate», `sec:ciclo-pmbok-fasi` | processi.md; pmbok-7 | §2.3.5, p. 119 | «Project phases often have a phase gate review (also known as stage gate) to check that the desired outcomes or exit criteria for the phase have been achieved before proceeding to the next phase.» | OK-trova (1 frase, opera protetta) |
| P2 | nodo FIG-03-05 «Tailoring in quattro passi», `sec:ciclo-tailoring-pmbok` | processi.md; pmbok-7 | sez. 3.4, p. 202 | «Tailoring typically begins by selecting a development and delivery approach, tailoring it for the organization, tailoring it for the project, and then implementing its ongoing improvement.» | OK-trova |
| P3 | nodo FIG-08-01 «Schedula predittiva e compressione», `sec:pianif-pmbok` | processi.md; pmbok-7 | §2.4.2.3, p. 135 | «If the schedule model does not meet the initial desired end date, schedule compression methods are applied.» | OK-trova |
| P4 | nodo FIG-08-03 «Rolling wave planning», `sec:pianif-rolling-wave` | processi.md; pmbok-7 | glossario, p. 323 | «Rolling Wave Planning. An iterative planning method in which the work to be accomplished in the near term is planned in detail, while the work in the future is planned at a higher level.» | OK-trova |
| C5 | corsia «Boehm, ICSM» | boehm-1986-spiral; boehm-2000-spiral; boehm-2014-icsm | (righe S1–S4) | — | contenitore; anno nel nodo; software-intensive (registro §0.4 punto 6) |
| S1 | nodo FIG-06-02 «Modello a spirale (1986)», `sec:rischio-spirale-1986` | processi.md; boehm-1986-spiral | §2.1, p. 16 | «An important feature of the spiral model is that each cycle is completed by a review involving the primary people or organizations concerned with the product.» | OK-vista (`b86crop-03.png`) |
| S2 | nodo FIG-06-03 «Piano di gestione del rischio (1986)», `sec:rischio-spirale-rmp` | processi.md; boehm-1986-spiral | §4.3, p. 23 | «The Risk Management Plan basically ensures that each project make an early identification of its top risk items (the number 10 is not an absolute requirement), develop a plan for resolving the risk items, identify and plan to resolve new risk items as they surface, and highlight the project's progress vs. plans in monthly reviews.» | OK-vista (`b86p10-10.png`) |
| S3 | nodo FIG-06-04 «Traguardi LCO, LCA, IOC (2000)», `sec:rischio-spirale-2000` | processi.md; boehm-2000-spiral | §2.5, p. 15 | «The LCA milestone is particularly important, as its pass/fail criteria enable stakeholders to hold up projects attempting to proceed into evolutionary or incremental development without a life cycle architecture.» | OK-trova |
| S4 | nodo FIG-06-05 «ICSM: revisioni di impegno e rischio (2014)», `sec:rischio-icsm` | processi.md; boehm-2014-icsm | §3.2, p. 87 | «Based on the results, it would perform an evidence- and risk-based Valuation Commitment Review to determine whether the technology was too immature to merit further current investment as an acquisition program, or whether the system performance, cost, and risk were acceptable for investing the next level of resources in addressing the problems identified and developing initial prototype physical capabilities.» (scenario ipotetico, p. 84) | OK-trova + intestazione p. 87 |
| C6 | corsia «CCPM» | leach-1999-ccpm (secondario); goldratt-1997-cc (romanzo) | (riga K1) | — | contenitore |
| K1 | nodo FIG-08-02 «Piano a catena critica e buffer», `sec:pianif-ccpm` | processi.md; leach-1999-ccpm | p. 12; p. 3 | «CCPM sets explicit action levels for decisions.» (p. 12) «The following discussion follows the focusing steps.» (p. 3) | OK-trova (Leach secondario su Goldratt) |
| C7 | corsia «SBCE» | sobek-1999-sbce | (riga W1) | — | contenitore |
| W1 | nodo FIG-05-03 «Restringimento degli insiemi e porte», `sec:trade-sbce-principi` | processi.md; sobek-1999-sbce | sez. «Control by Managing Uncertainty at Process Gates»; sez. «Conclusion» | «Toyota manages this process through a series of gates, each tied to an integrating event that brings all the pieces together, e.g., a vehicle prototype.» «The principles outlined above are not steps, prescriptions, or recipes.» | OK-trova (righe 411, 425 del `.txt`) |
| C8 | corsia «Ultralytics» | ultralytics-okrs; ultralytics-product-dev | (righe U1–U2) | — | contenitore; affermazioni aziendali, software |
| U1 | nodo FIG-10-03 «Ciclo trimestrale degli OKR», `sec:avanz-okr` | processi.md; ultralytics-okrs | sez. «OKR Cycle» | «Annual Strategy: Company-level goals inform quarterly OKRs → Year-end review evaluates annual progress → Strategic planning for next year.» | OK-trova (riga 135) |
| U2 | nodo FIG-10-04 «Ciclo di sviluppo delle funzioni», `sec:avanz-ultralytics` | processi.md; ultralytics-product-dev | sez. «Product Development Workflow» | «This guide covers product planning, development cycles, and release processes for Ultralytics products.» | OK-trova (riga 71) |
| C9 | corsia «Casi DEW» | crs-r41526, crs-r46925, navalnews-2021, rheinmetall-2022, rheinmetall-2023, govuk-2022/2024/2025-dragonfire | (riga D1) | — | contenitore; fonte per programma nel FIG-11-02 |
| D1 | nodo FIG-11-02 «Cronologia dei casi DEW (non è un processo)», `sec:casi-cronologia` | processi.md; crs-r41526; rheinmetall-2022 | sez. «Laser Weapon System (LaWS)»; corpo del comunicato | «In June 2009, LaWS successfully engaged five threat-representative UAVs in five attempts in tests in combat-representative scenarios in a desert setting at the Naval Air Weapons Station at China Lake, in southern California.» (dichiarazione della Navy riportata dal CRS) «The joint integration and test phase of the naval demonstrator started in November 2021, which the ARGE integration team concluded with a successful factory acceptance test at Rheinmetall’s Unterlüß proving ground.» (affermazione aziendale) | OK-trova (CRS riga 278, «UAVs20»; Rheinmetall riga 29) |
| C10 | corsia «Questo manuale» | cap. 12 | (riga M1) | — | contenitore; analisi degli autori |
| M1 | nodo FIG-12-01 «Uso della checklist prima della Fase A», `sec:check-uso` | processi.md; cap. 12 | `sec:check-uso` | «Applicato alla checklist (analisi degli autori): ogni \enquote{no} e ogni \enquote{non so} va scritto nel registro dei rischi del progetto, con un responsabile e una data, invece di essere nascosto.» | OK-cap |

Conteggio: 32 nodi (A1–A9, B1–B4, G1–G5, P1–P4, S1–S4, K1, W1, U1–U2, D1, M1) e 10
corsie (C1–C10); 0 frecce; 42 righe. Ipotesi: 0. Marcatori nuovi: nessuno.
