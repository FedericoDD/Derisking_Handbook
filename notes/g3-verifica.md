# Verifica delle affermazioni — gruppo g3 (capitoli 6 e 7)

Proprietario: g3. Data: 24/11/2026 (rev. 2, sera).
File verificati: `chapters/06-sviluppo-guidato-rischio.tex`, `chapters/07-filosofia-modelli.tex`.

## Metodo

1. Ogni affermazione dei due capitoli ha una riga con un estratto **verbatim** della fonte
   che la sostiene (colonna «Citazione verbatim»).
2. L'esito è calcolato con uno script: testo della fonte (`notes/sources/<chiave>.flow.txt`,
   o `.txt` per le pagine web) normalizzato (minuscole, solo lettere e cifre) e ricerca
   dell'estratto **nella pagina stampata indicata** (scarti di `registro.md` §0.2).
   - VERIFICATO: estratto trovato nella pagina indicata (fonti HTML: trovato nel testo).
   - PARZIALE: affermazione che è sintesi o analisi degli autori, o estratto trovato ma in
     pagina diversa (nessun caso di questo secondo tipo).
   - NON TROVATO: estratto assente (nessun caso; nessuna voce tolta).
3. Controllo separato di **tutte** le citazioni del testo (`\enquote{...}` e
   `\testooriginale{...}`) contro le fonti: tutte trovate, salvo le virgolette italiane
   non citazionali («prima i requisiti», «prima l'hardware», «non specificare», «dot.com»).
4. Numeri controllati con grep: 25 super-minicomputer, quasi 100 milioni di dollari,
   90 percento, 30 milioni di dollari, duemila pagine, primi anni Ottanta (Boehm, pp. 7–8);
   dicembre 2008 (NASA SEH p. 142); 12 anni, nota 40, 14 aziende (GAO-26-108457 pp. 8, 17);
   27 agosto 2014 (InfoQ); 9 febbraio e luglio 2000 (Boehm, frontespizio).

## Esito

Revisione 2 (24/11/2026, sera): nuove fonti `pmbok-7`, `boehm-1986-spiral`, `boehm-2014-icsm`
(registro, Aggiornamento 2, A2.3–A2.4); righe 221–340.

Totale righe: 340, di cui 3 non più attive (n. 102 e 103 rimosse dal testo; n. 133 superata
dalla n. 339). Righe attive: 337. VERIFICATO: 276. VERIFICATO A VISTA: 54. PARZIALE: 7.
NON TROVATO: 0.

Le voci PARZIALE sono dichiarate nel testo come analisi o osservazioni degli autori:
- n. 99: «il rapporto non contiene un caso di sviluppo hardware» è una lettura degli autori
  sugli esempi di Boehm (sistemi informativi, biblioteca digitale USC, Scientific American);
  formulata nel testo come constatazione sugli esempi del rapporto.
- n. 220: colonna «Note» e accostamento della `tab:modelli-ecss-nasa`, dichiarata
  «corrispondenza indicativa costruita dagli autori».
- n. 336: `tab:rischio-definizioni`, «corrispondenza indicativa», fonte per colonna.
- n. 337, 338: due «osservazioni degli autori» esplicite nel testo.
- n. 339: riquadro «analisi degli autori, non fonte» (`sec:rischio-trasferibilita`), con il
  filo DEW; lacuna G-16.
- n. 340: frase dell'introduzione del cap. 7, dichiarata «scelta degli autori».

### Verifica a vista (boehm-1986-spiral)

La scansione non ha testo estraibile. Ogni citazione delle righe 279–332 è stata letta
sull'immagine della pagina. Per leggere il corpo minuto le pagine sono state ristampate a
220 dpi dallo stesso PDF (`pdftoppm`), ruotate e divise in due metà: il contenuto è quello di
`notes/sources/boehm-1986-spiral-pagine/p-NN.png`. Corrispondenza: immagine p-NN = pagina
della rivista 13 + NN (p-01 = p. 14, p-11 = p. 24); ogni immagine contiene due pagine degli
atti (numerazione interna 21–42, non usata nelle citazioni). L'intestazione di alcune pagine,
nella scansione, sembra leggere «1988»: è un difetto della scansione; nella maggior parte
delle pagine (per esempio pp. 14, 15, 24) si legge «Aug 1986», coerente con vol. 11 n. 4. Nessuna affermazione è presa dall'articolo di IEEE Computer del
1988, che non è nella cartella.

### Citazioni brevi (registro A2.2)

Le citazioni da `pmbok-7` e `boehm-2014-icsm`, nel testo e in questo registro, sono di una
sola frase o di un frammento (al massimo circa 25 parole). Le tabelle del PMBOK (strategie
di risposta) e di Boehm 1986 (Tab. 1–4) sono riassunte in italiano, non trascritte.
Le pagine sono state lette con `trova.py` o `awk` su singole pagine, senza stampare pagine
intere. Le righe 221–278 (fonti con testo) sono state controllate con lo script del metodo,
pagina per pagina: tutte trovate.

## Tabella

| N. | Cap. | Affermazione | Fonte | §/pagina | Citazione verbatim | Esito |
|---|---|---|---|---|---|---|
| 1 | 6 | Il rischio tecnico è uno dei processi trasversali di gestione tecnica | nasa-seh-2016 | §6.4, p. 138 | «The Technical Risk Management Process is one of the crosscutting technical management processes» | VERIFICATO |
| 2 | 6 | Le NPR sono documenti di governo; ci si può discostare con processo di deroga | nasa-seh-2016 | §6.4, p. 138 | «if deviating from NPR “requirements,” the responsible engineer must follow the deviation approval process» | VERIFICATO |
| 3 | 6 | Definizione di rischio (riquadro def:rischio-nasa) | nasa-seh-2016 | §6.4, p. 138 | «Risk is the potential for performance shortfalls, which may be realized in the future, with respect to achieving explicitly established and stated performance requirements» | VERIFICATO |
| 4 | 6 | Domini: safety, technical, cost, schedule | nasa-seh-2016 | §6.4, p. 138 | «mission execution domains» | VERIFICATO |
| 5 | 6 | Rischio = scenario, probabilità, conseguenza (tre componenti) | nasa-seh-2016 | §6.4, p. 139 | «Risk is characterized by three basic components» | VERIFICATO |
| 6 | 6 | Le incertezze entrano nella valutazione di probabilità e conseguenze | nasa-seh-2016 | §6.4, p. 139 | «Uncertainties are included in the evaluation of likelihoods and consequences» | VERIFICATO |
| 7 | 6 | Terna detta «risk triplet» | nasa-seh-2016 | §6.4, p. 139 | «This “risk triplet” conceptualization of risk» | VERIFICATO |
| 8 | 6 | Gli scenari partono da eventi iniziatori; insieme formano il profilo di rischio | nasa-seh-2016 | §6.4, p. 139 | «Scenarios begin with a set of initiating events that cause the activity to depart from its intended state» | VERIFICATO |
| 9 | 6 | Profilo di rischio del sistema | nasa-seh-2016 | §6.4, p. 139 | «to create the risk profile of the system» | VERIFICATO |
| 10 | 6 | Riquadro Key Concepts in Risk Management | nasa-seh-2016 | §6.4 riquadro, p. 140 | «Key Concepts in Risk Management» | VERIFICATO |
| 11 | 6 | Tab. tipi di rischio: Cost Risk | nasa-seh-2016 | §6.4 riquadro, p. 140 | «Cost Risk: This is the risk associated with the ability of the program/project to achieve its life-cycle cost objectives and secure appropriate funding» | VERIFICATO |
| 12 | 6 | Tab. tipi di rischio: Schedule Risk | nasa-seh-2016 | §6.4 riquadro, p. 140 | «Schedule risks are those associated with the adequacy of the time estimated and allocated for the development, production, implementation, and operation of the system» | VERIFICATO |
| 13 | 6 | Tab. tipi di rischio: Technical Risk, rischio di processo e di prodotto | nasa-seh-2016 | §6.4 riquadro, p. 140 | «The design, test, and production processes (process risk) influence the technical risk and the nature of the product» | VERIFICATO |
| 14 | 6 | Tab. tipi di rischio: Programmatic Risk ed esempi ITAR, OMB | nasa-seh-2016 | §6.4 riquadro, p. 140 | «Programmatic Risk: This is the risk associated with action or inaction from outside the project, over which the project manager has no control» | VERIFICATO |
| 15 | 6 | Passi del processo (Fig. 6.4-3): strategia, identificazione, valutazione, preparazione, monitoraggio, attuazione, prodotti | nasa-seh-2016 | §6.4.1, Fig. 6.4-3, p. 141 | «Prepare a strategy to conduct technical risk management» | VERIFICATO |
| 16 | 6 | Identificazione su base continua con dichiarazioni di rischio chiare | nasa-seh-2016 | §6.4.1.2.2, p. 142 | «On a continuing basis, the technical team will identify technical risks including their source» | VERIFICATO |
| 17 | 6 | Soglia che fa scattare un piano di mitigazione | nasa-seh-2016 | §6.4.1.2.4, p. 143 | «identifying the risk level or threshold that will trigger a risk mitigation action plan» | VERIFICATO |
| 18 | 6 | Rischi vicini alla soglia monitorati più spesso | nasa-seh-2016 | §6.4.1.2.5, p. 143 | «Risks that are approaching the trigger thresholds will be monitored on a more frequent basis» | VERIFICATO |
| 19 | 6 | Stato dei rischi riportato alla maggior parte delle revisioni | nasa-seh-2016 | §6.4.1.2.5, p. 143 | «Risk status will also be reported at most life cycle reviews» | VERIFICATO |
| 20 | 6 | Prodotti del lavoro: strategia, motivazioni, ipotesi, lezioni apprese | nasa-seh-2016 | §6.4.1.2.7, p. 143 | «the rationale for decisions made; assumptions made in prioritizing» | VERIFICATO |
| 21 | 6 | Più o meno rigore e formalità delle NPR | nasa-seh-2016 | §6.4, p. 138 | «This may involve more or less rigor and formality than that specified in governing documents such as NPRs» | VERIFICATO |
| 22 | 6 | Revisione dell'approccio NASA nel dicembre 2008; RIDM e CRM complementari | nasa-seh-2016 | §6.4.1.2.3, p. 142 | «In December of 2008, NASA revised its RM approach» | VERIFICATO |
| 23 | 6 | Due processi complementari RIDM e CRM | nasa-seh-2016 | §6.4.1.2.3, p. 142 | «two complementary processes: Risk-Informed Decision Making (RIDM) and CRM» | VERIFICATO |
| 24 | 6 | RIDM per decisioni di direzione (testo verbatim) | nasa-seh-2016 | §6.4.1.2.3, p. 142 | «RIDM is intended to inform direction-setting systems engineering (SE) decisions (e.g., design decisions) through better use of risk and uncertainty information in selecting alternatives and establishing baseline performance requirements» | VERIFICATO |
| 25 | 6 | CRM durante sviluppo e realizzazione (testo verbatim) | nasa-seh-2016 | §6.4.1.2.3, p. 142 | «CRM is then used to manage risks over the course of the development and implementation phases of the life cycle» | VERIFICATO |
| 26 | 6 | NPR 8000.4, SP-2011-3422, SP-2010-576 richiamati | nasa-seh-2016 | §6.4.1.2.3, p. 142 | «NASA/SP-2010-576 Version 1, NASA Risk-Informed Decision Making Handbook» | VERIFICATO |
| 27 | 6 | Definizione di rischio accettabile | nasa-seh-2016 | App. B, p. 176 | «The risk that is understood and agreed to by the program/project, governing authority, mission directorate, and other customer(s) such that no further specific mitigating action is required» | VERIFICATO |
| 28 | 6 | Threats list e riserve di progetto (citazione verbatim) | nasa-seh-2016 | §6.2.1.2.5, p. 133 | «A threats list is normally used to identify the costs associated with all the risks for the project. Project reserves are used to mitigate the appropriate risk» | VERIFICATO |
| 29 | 6 | Analisi riserve vs bisogni per priorità | nasa-seh-2016 | §6.2.1.2.5, p. 133 | «Analyses of the reserves available versus the needs identified by the threats list assist in the prioritization for reserve use» | VERIFICATO |
| 30 | 6 | ECSS: prime valutazioni di rischio svolte dal cliente | ecss-m-st-10c | §4.1.6, p. 13 | «The initial assessments of the technical and programmatic risks of a project are carried out by the customer» | VERIFICATO |
| 31 | 6 | ECSS: valutazione ampliata man mano che il progetto matura | ecss-m-st-10c | §4.1.6, p. 13 | «The initial assessment is subsequently regularly expanded to include other relevant parameters as they become available, and as the project matures» | VERIFICATO |
| 32 | 6 | ECSS: valutazione completa a ogni revisione maggiore | ecss-m-st-10c | §4.1.6, p. 13 | «Comprehensive risk assessments are conducted at each major project review» | VERIFICATO |
| 33 | 6 | Fase 0: preliminary risk assessment | ecss-m-st-10c | §4.4.3.2.2, p. 22 | «Perform preliminary risk assessment» | VERIFICATO |
| 34 | 6 | Fase A: livelli di incertezza e rischio | ecss-m-st-10c | §4.4.3.3.2, p. 22 | «to determine levels of uncertainty and risks» | VERIFICATO |
| 35 | 6 | Fase A: Elaborate the risk assessment | ecss-m-st-10c | §4.4.3.3.2, p. 22 | «Elaborate the risk assessment» | VERIFICATO |
| 36 | 6 | Fase B: pre-sviluppo per ridurre i rischi di sviluppo | ecss-m-st-10c | §4.4.3.4.1, p. 23 | «Initiate pre‐development work on critical technologies or system design areas when it is necessary to reduce the development risks» | VERIFICATO |
| 37 | 6 | Fase B: Update the risk assessment | ecss-m-st-10c | §4.4.3.4.1, p. 23 | «Update the risk assessment» | VERIFICATO |
| 38 | 6 | Fase C: Update of the risk assessment | ecss-m-st-10c | §4.4.3.5.1, p. 24 | «Update of the risk assessment» | VERIFICATO |
| 39 | 6 | Sovrapposizione delle fasi secondo il rischio accettato | ecss-m-st-10c | §4.4.1, p. 19 | «Depending on the specific circumstances of a project and the acceptance of involved risk, activities can overlap project phases» | VERIFICATO |
| 40 | 6 | PMP shall descrivere l'approccio alla gestione del rischio (normativo) | ecss-m-st-10c | Annex A §A.2.1 <9>, p. 36 | «The PMP shall briefly describe the risk management approach which is described in more detail in a rolled‐out risk management policy and plan, as defined in ECSS‐M‐ST‐80, Annexes A and B» | VERIFICATO |
| 41 | 6 | Annex A è normativa | ecss-m-st-10c | Annex A, p. 35 | «Annex A (normative)» | VERIFICATO |
| 42 | 6 | Rapporto Boehm, luglio 2000, curato da Hansen, workshop 9 febbraio 2000 | boehm-2000-spiral | frontespizio | «Spiral Development Workshop February 9, 2000 Barry Boehm, edited by Wilfred J. Hansen July 2000» | VERIFICATO |
| 43 | 6 | Fig. 1 riprende il diagramma originale Boehm 88 | boehm-2000-spiral | §1.2, p. 3 | «Figure 1 is a redrawing of the original spiral model diagram published by Boehm» | VERIFICATO |
| 44 | 6 | Definizione del modello a spirale (riquadro def:rischio-spirale) | boehm-2000-spiral | §1.2, p. 3 | «The spiral development model is a risk-driven process model generator. It is used to guide multi-stakeholder concurrent engineering of softwareintensive systems» | VERIFICATO |
| 45 | 6 | Processi diversi secondo il profilo di rischio (incremental, waterfall, evolutionary prototyping) | boehm-2000-spiral | §1.2, p. 3 | «different risk patterns can lead to choosing incremental, waterfall, evolutionary prototyping, or other subsets» | VERIFICATO |
| 46 | 6 | Due domande del modello di processo | boehm-2000-spiral | §1.2, p. 3 | «What should be done next?» | VERIFICATO |
| 47 | 6 | Risposte guidate dal rischio, variano da ciclo a ciclo | boehm-2000-spiral | §1.2, p. 4 | «Under the spiral model the answers to these questions are driven by risk considerations and vary from project to project and sometimes from one spiral cycle to the next» | VERIFICATO |
| 48 | 6 | Definizione di rischio di Boehm | boehm-2000-spiral | §1.2, p. 3 | «Risks are situations or possible events that can cause a project to fail to meet its goals» | VERIFICATO |
| 49 | 6 | Piano di gestione: elenca, ordina per impatto e probabilità, strategia di mitigazione | boehm-2000-spiral | §1.2, p. 3 | «A risk management plan enumerates the risks and prioritizes them in degree of importance» | VERIFICATO |
| 50 | 6 | Tecnologia non pronta mitigata con prototipo in un ciclo iniziale | boehm-2000-spiral | §1.2, p. 3 | «the risk that technology is unready may be mitigated by an appropriate prototype implementation in an early spiral cycle» | VERIFICATO |
| 51 | 6 | Quattro idee sbagliate | boehm-2000-spiral | §1.2, p. 3 | «that the spiral is just a sequence of waterfall increments; that everything on the project follows a single spiral sequence» | VERIFICATO |
| 52 | 6 | Sei invarianti (elenco) | boehm-2000-spiral | §2, p. 5 | «Those successfully following the spiral model discipline will find that their cycles invariantly display these six characteristics» | VERIFICATO |
| 53 | 6 | Hazardous spiral look-alikes | boehm-2000-spiral | §2, p. 5 | «which we call “hazardous spiral lookalikes.”» | VERIFICATO |
| 54 | 6 | Tab. invarianti: Inv. 1 esclude incremental sequential waterfalls | boehm-2000-spiral | §2.1, p. 6 | «Incremental sequential waterfalls with high risk of violating waterfall model assumptions» | VERIFICATO |
| 55 | 6 | Tab. invarianti: Inv. 2 esclude fasi sequenziali senza stakeholder chiave | boehm-2000-spiral | §2.2, p. 9 | «Sequential phases with key stakeholders excluded» | VERIFICATO |
| 56 | 6 | Tab. invarianti: Inv. 3 esclude sviluppo insensibile al rischio | boehm-2000-spiral | §2.3, p. 11 | «Risk-insensitive evolutionary or incremental development» | VERIFICATO |
| 57 | 6 | Tab. invarianti: piani impeccabili senza impegno a gestire i rischi | boehm-2000-spiral | §2.3, p. 12 | «impeccable spiral plans with no commitment to managing the risks identified» | VERIFICATO |
| 58 | 6 | Tab. invarianti: Inv. 4 esclude specifica completa per GUI, COTS, decisioni rinviate | boehm-2000-spiral | §2.4, p. 13 | «Complete, consistent, traceable, testable requirements specification for systems involving significant levels of GUI, COTS, or deferred decisions» | VERIFICATO |
| 59 | 6 | Tab. invarianti: Inv. 5 esclude sviluppo senza life cycle architecture | boehm-2000-spiral | §2.5, p. 14 | «Evolutionary or incremental development with no life cycle architecture» | VERIFICATO |
| 60 | 6 | Tab. invarianti: Inv. 6 esclude metodi OO puramente logici | boehm-2000-spiral | §2.6, p. 17 | «Purely logical object-oriented methods (because they are insensitive to operational, performance, and cost risks)» | VERIFICATO |
| 61 | 6 | Esempio TRW: primi anni Ottanta | boehm-2000-spiral | §2.1, p. 7 | «In the early 1980s, a large government organization contracted with TRW» | VERIFICATO |
| 62 | 6 | Requisito di risposta inferiore a un secondo fissato nel contratto | boehm-2000-spiral | §2.1, p. 7 | «they fixed into the contract a requirement for a system response time of less than one second» | VERIFICATO |
| 63 | 6 | Two thousand pages of requirements | boehm-2000-spiral | §2.1, p. 7 | «Two thousand pages of requirements later» | VERIFICATO |
| 64 | 6 | Più di 25 super-minicomputer | boehm-2000-spiral | §2.1, p. 7 | «more than 25 super-minicomputers busy caching data» | VERIFICATO |
| 65 | 6 | Costo stimato quasi 100 milioni di dollari | boehm-2000-spiral | §2.1, p. 7 | «brought the estimated cost of the system to nearly $100 million» | VERIFICATO |
| 66 | 6 | Quattro secondi soddisfano il 90% delle volte | boehm-2000-spiral | §2.1, p. 8 | «showed that a four-second response time would satisfy users 90 percent of the time» | VERIFICATO |
| 67 | 6 | Costo ridotto a 30 milioni di dollari | boehm-2000-spiral | §2.1, p. 8 | «cutting development costs to $30 million» | VERIFICATO |
| 68 | 6 | Rischio nascosto della specifica prematura | boehm-2000-spiral | §2.1, p. 8 | «inserted the hidden risk of creating an overly expensive and time-consuming system development» | VERIFICATO |
| 69 | 6 | Sei ipotesi della cascata | boehm-2000-spiral | §2.1, p. 8 | «There is enough calendar time to proceed sequentially» | VERIFICATO |
| 70 | 6 | Se tutte vere, la cascata è caso particolare della spirale | boehm-2000-spiral | §2.1, p. 8 | «the waterfall model becomes a risk-driven special case of the spiral model» | VERIFICATO |
| 71 | 6 | Se una è falsa, impegno su ipotesi/requisiti incompatibili | boehm-2000-spiral | §2.1, p. 8 | «will commit a project to assumptions/requirements mismatches» | VERIFICATO |
| 72 | 6 | Tecniche di risoluzione del rischio (Inv. 2) | boehm-2000-spiral | §2.2, p. 9 | «prototyping, simulation, modeling, benchmarking, reference checking» | VERIFICATO |
| 73 | 6 | Bilanciare imparare troppo poco e sprecare tempo | boehm-2000-spiral | §2.2, p. 10 | «Levels must be balanced between the risks of learning too little and the risks of wasting time and effort gathering marginally useful information» | VERIFICATO |
| 74 | 6 | Esposizione al rischio minima in funzione del tempo di prototipazione; overkill/underkill | boehm-2000-spiral | §2.3, p. 11 | «there is a point at which risk exposure is minimized» | VERIFICATO |
| 75 | 6 | Overkill porta a ingresso tardivo sul mercato | boehm-2000-spiral | §2.3, p. 11 | «overkill leading to late market entry» | VERIFICATO |
| 76 | 6 | Underkill porta a sviluppo prematuro con ritardi | boehm-2000-spiral | §2.3, p. 11 | «underkill, leading to premature development with significant delays» | VERIFICATO |
| 77 | 6 | RE = Probability(Loss) · Size(Loss); minimo a livello intermedio di prove | boehm-2000-spiral | §2.3, p. 12 | «the sum of these risk exposures achieves a minimum at some intermediate level of testing» | VERIFICATO |
| 78 | 6 | Formula RE | boehm-2000-spiral | §2.3, p. 12 | «Risk Exposure, RE = Probability (Loss) • Size (Loss)» | VERIFICATO |
| 79 | 6 | dot.com vs centrale nucleare | boehm-2000-spiral | §2.3, p. 12 | «considerably shorter for a “dot.com” company than it will for a safety-critical product such as a nuclear power plant» | VERIFICATO |
| 80 | 6 | If it's risky to not specify precisely, DO specify | boehm-2000-spiral | §2.4, p. 13 | «If it's risky to not specify precisely, DO specify» | VERIFICATO |
| 81 | 6 | If it's risky to specify precisely, DO NOT specify | boehm-2000-spiral | §2.4, p. 13 | «If it's risky to specify precisely, DO NOT specify» | VERIFICATO |
| 82 | 6 | GUI-builder tools | boehm-2000-spiral | §2.4, p. 13 | «given the general availability of flexible GUI-builder tools» | VERIFICATO |
| 83 | 6 | Interfacce hardware-software critiche per la sicurezza richiedono specifica precisa | boehm-2000-spiral | §2.4, p. 13 | «safety-critical interface mismatches between hardware and software components» | VERIFICATO |
| 84 | 6 | Mancanza di traguardi intermedi nel modello originale | boehm-2000-spiral | §2.5, p. 14 | «A major difficulty of the original spiral model was its lack of intermediate milestones» | VERIFICATO |
| 85 | 6 | LCO, LCA, IOC come punti di impegno | boehm-2000-spiral | §2.5, p. 14 | «LCO is the stakeholders’commitment to support architecting; LCA is the stakeholders' commitment to support full life cycle; and IOC is the stakeholders' commitment to support operations» | VERIFICATO |
| 86 | 6 | Sei elaborati alle revisioni LCO e LCA | boehm-2000-spiral | §2.5, p. 15 | «At each of these anchor points the key stakeholders review six artifacts» | VERIFICATO |
| 87 | 6 | Domanda passa/non passa della feasibility rationale | boehm-2000-spiral | §2.5, p. 15 | «If I build this product using the specified architecture and processes, will it support the operational concept» | VERIFICATO |
| 88 | 6 | Se no, il pacchetto va rifatto | boehm-2000-spiral | §2.5, p. 15 | «If not, the package should be reworked» | VERIFICATO |
| 89 | 6 | LCO: almeno un'architettura sostenibile economicamente | boehm-2000-spiral | §2.5, p. 15 | «at least one architecture choice is viable from a business perspective» | VERIFICATO |
| 90 | 6 | LCA: eliminati i rischi significativi o piano accettabile | boehm-2000-spiral | §2.5, p. 15 | «The project must have either eliminated all significant risks or put in place an acceptable risk-management plan» | VERIFICATO |
| 91 | 6 | LCA: escalation di personale e risorse per sistemi grandi | boehm-2000-spiral | §3.1, p. 21 | «For large systems, passing the LCA milestone is the point of significant escalation of staff level and resource commitments» | VERIFICATO |
| 92 | 6 | Rischi non affrontati alla LCA hanno portato al disastro | boehm-2000-spiral | §3.1, p. 21 | «Proceeding into this stage with major risks unaddressed has led to disaster for many large projects» | VERIFICATO |
| 93 | 6 | Analogia dello stud poker | boehm-2000-spiral | §2.5, p. 15 | «Funding a spiral development can thus be likened to the game of stud poker» | VERIFICATO |
| 94 | 6 | Comprare più informazione (poker) | boehm-2000-spiral | §2.5, p. 16 | «to buy more information about your prospects for a win» | VERIFICATO |
| 95 | 6 | Regole del poker: valutare, informazione incompleta, anticipare, impegnarsi per incrementi | boehm-2000-spiral | §2.5, p. 16 | «Commit incrementally rather than all at once» | VERIFICATO |
| 96 | 6 | Inv. 6: mix di software e hardware | boehm-2000-spiral | §2.6, p. 16 | «makes it possible to tailor each spiral cycle to whatever mix of software and hardware» | VERIFICATO |
| 97 | 6 | Variante 6a | boehm-2000-spiral | §2.6, p. 17 | «Relative amount of hardware and software determined in each cycle» | VERIFICATO |
| 98 | 6 | Software-intensive systems | boehm-2000-spiral | §1.2, p. 3 | «multi-stakeholder concurrent engineering of softwareintensive systems» | VERIFICATO |
| 99 | 6 | Il rapporto non contiene un caso di sviluppo hardware (esempi: sistemi informativi, biblioteche digitali, prodotti commerciali) | boehm-2000-spiral | §2.1-2.6 | «USC digital library projects» | PARZIALE |
| 100 | 6 | ICSM: libro di Boehm, Lane, Koolmanojwong, Turner | infoq-2014-icsm | introduzione | «by Barry Boehm, Jo Ann Lane, Supannika Koolmanojwong and Richard Turner» | VERIFICATO |
| 101 | 6 | Intervista InfoQ del 27 agosto 2014 | infoq-2014-icsm | intestazione | «Aug 27, 2014» | VERIFICATO |
| 102 | 6 | Turner: ultima istanza del modello a spirale; cyber-physical-human | infoq-2014-icsm | risposta 1 | «The ICSM is the latest instantiation of the original software-oriented spiral model concepts» | RIMOSSA (rev. 2: citazione di Turner tolta dal testo) |
| 103 | 6 | Estensioni ai sistemi cyber-physical-human | infoq-2014-icsm | risposta 1 | «including extensions to cyber-physical-human systems» | RIMOSSA (rev. 2: citazione di Turner tolta dal testo) |
| 104 | 6 | Boehm: process model generator, best-fit process | infoq-2014-icsm | risposta 1 | «It is not a single one-size-fits-all process model, but a process model generator that enables projects to use their risk patterns to determine their best-fit process» | VERIFICATO |
| 105 | 6 | Principio 1 | infoq-2014-icsm | four key principles | «Stakeholder value-based guidance. Neglecting success-critical stakeholders generally leads to an unsuccessful project or enterprise» | VERIFICATO |
| 106 | 6 | Principio 2 | infoq-2014-icsm | four key principles | «Incremental commitment and accountability. In an era of increasingly rapid change, single-step, fixed requirements projects generally lead to obsolete systems» | VERIFICATO |
| 107 | 6 | Principio 3 (hardware-first) | infoq-2014-icsm | four key principles | «Sequential requirements-first or hardware-first approaches take too long and often over-constrain attractive cyber-physical-human systems solutions» | VERIFICATO |
| 108 | 6 | Principio 4 | infoq-2014-icsm | four key principles | «Shortfalls in evidence of a proposed system’s superiority or feasibility are uncertainties and risks of unsuccessful projects» | VERIFICATO |
| 109 | 6 | Rischio non affrontato -> impegni rischiosi e debito tecnico | infoq-2014-icsm | risks and opportunities | «The longer a risk is not addressed, the more risky commitments the project will make, causing an increasing buildup of technical debt» | VERIFICATO |
| 110 | 6 | Capitolo 15: cinque modi | infoq-2014-icsm | risks and opportunities | «Chapter 15 addresses the five major ways of dealing with risk: buying information, risk avoidance, risk transfer, risk reduction, and risk acceptance» | VERIFICATO |
| 111 | 6 | Buying information è il modo migliore | infoq-2014-icsm | risks and opportunities | «Buying information via prototyping, modeling, simulation, stakeholder interviews, reference checking, or other methods is the best way to determine which of the other four approaches to take» | VERIFICATO |
| 112 | 6 | Exploration, Valuation, Foundations | infoq-2014-icsm | risks and opportunities | «The three ICSM system definition stages, Exploration, Valuation, and Foundations, are all about buying information to reduce risk and acting on it» | VERIFICATO |
| 113 | 6 | Feasibility evidence alle milestone decisionali | infoq-2014-icsm | come cominciare | «adding feasibility evidence to the items to be evaluated at decision milestones» | VERIFICATO |
| 114 | 6 | Pompa medicale per infusione: hardware, software, fattori umani | infoq-2014-icsm | casi di studio | «Intravenous Medical Pump project in Chapter 1. It had complex combinations of hardware, software, and human factors to address, stringent safety requirements, and a very competitive schedule» | VERIFICATO |
| 115 | 6 | Pompa: linea di prodotti premiata e di successo | infoq-2014-icsm | casi di studio | «technical award-winning and highly successful marketplace product line» | VERIFICATO |
| 116 | 6 | GAO-26: aziende di riferimento usano cicli iterativi per prodotti cyber-fisici | gao-26-108457 | p. 8 | «leading companies use iterative cycles to design, validate, and deliver complex cyber-physical products with speed» | VERIFICATO |
| 117 | 6 | GAO-23-106222, 14 aziende (nota 21) | gao-26-108457 | p. 8, nota 21 | «We identified 14 leading product development companies» | VERIFICATO |
| 118 | 6 | Definizione di sistemi cyber-fisici e esempi | gao-26-108457 | p. 8 | «For example, satellites, robotic autonomous systems, and aircraft are cyber-physical systems» | VERIFICATO |
| 119 | 6 | Tab. 1 lineare vs iterativo: requisiti | gao-26-108457 | Tab. 1, p. 9 | «Requirements are fully defined and fixed up front» | VERIFICATO |
| 120 | 6 | Tab. 1: requisiti evolvono con risultati dimostrati | gao-26-108457 | Tab. 1, p. 9 | «Requirements evolve and are defined in concert with demonstrated achievement» | VERIFICATO |
| 121 | 6 | Tab. 1: sviluppo focalizzato su conformità vs utenti | gao-26-108457 | Tab. 1, p. 9 | «Development is focused on users and mission effect» | VERIFICATO |
| 122 | 6 | Tab. 1: prestazione misurata con value assessments | gao-26-108457 | Tab. 1, p. 9 | «Performance is measured through multiple value assessments—a determination of whether the outcomes are worth continued investment» | VERIFICATO |
| 123 | 6 | Iterativo: requisiti definiti su risultati dimostrati | gao-26-108457 | p. 8 | «Iterative development allows companies to evolve and define requirements based on demonstrated achievement» | VERIFICATO |
| 124 | 6 | Lineare: hardware e software separati per traguardi sequenziali | gao-26-108457 | pp. 8-9, p. 9 | «approach that develops hardware and software separately through sequential milestones» | VERIFICATO |
| 125 | 6 | Cicli ripetuti fino a un MVP | gao-26-108457 | p. 9 | «product teams at leading companies refine the design to achieve a minimum viable product» | VERIFICATO |
| 126 | 6 | App. III: conoscenza precoce e continua | gao-26-108457 | App. III, p. 215 | «Leading companies use an iterative development approach to gain early and continuous knowledge about complex systems through iterative cycles of design, validation, and production» | VERIFICATO |
| 127 | 6 | Fig. 46 e 47 sono immagini senza testo | gao-26-108457 | App. III, p. 216 | «Figure 46: Iterative Cycles of Design, Validation, and Production Used for Product Development» | VERIFICATO |
| 128 | 6 | MDAP con approccio lineare; tempo di ciclo oltre 12 anni | gao-26-108457 | p. 17 | «The expected cycle time of DOD’s MDAP portfolio increased to just over 12 years from program start to delivery» | VERIFICATO |
| 129 | 6 | Ritardi per tecnologia immatura, software, prove | gao-26-108457 | p. 17 | «they have been delayed due to immature technology, software deficiencies, or poor test results» | VERIFICATO |
| 130 | 6 | IOC nel senso GAO (nota 40) | gao-26-108457 | p. 17, nota 40 | «IOC usually means that a capability is available in its minimum, usefully deployable form» | VERIFICATO |
| 131 | 6 | Department of Defense (DOD) | gao-26-108457 | Highlights | «The Department of Defense (DOD)» | VERIFICATO |
| 132 | 6 | MDAP: major defense acquisition programs | gao-26-108457 | Highlights | «major defense acquisition programs (MDAP)» | VERIFICATO |
| 133 | 6 | Analisi degli autori sulla trasferibilità (riquadro): nessuna fonte confronta direttamente | - | G-16 | «» | SUPERATA (rev. 2: vedi n. 339) |
| 134 | 7 | Handbook: description and recommendation | ecss-e-hb-10-02a | Foreword, p. 2 | «The material in this Handbook is defined in terms of description and recommendation» | VERIFICATO |
| 135 | 7 | Lo shall citato è della ECSS-E-ST-10-02C | ecss-e-hb-10-02a | §5.2.5.1, p. 27 | «ECSS‐E‐ST‐10‐02C clause 5.2.5 specifies that: a. The model philosophy shall be defined as part of the overall verification planning» | VERIFICATO |
| 136 | 7 | Definizione di model philosophy | ecss-e-hb-10-02a | §3.2.6, p. 9 | «definition of the optimum number and the characteristics of physical models required to achieve confidence in the product verification with the shortest planning and a suitable weighing of costs and risks» | VERIFICATO |
| 137 | 7 | Qualifica: dimostrare che il progetto soddisfa i requisiti con margini | ecss-e-hb-10-02a | §3.2.9, p. 9 | «verification stage with the objective to demonstrate that the design fulfils the applicable requirements including proper margins» | VERIFICATO |
| 138 | 7 | Accettazione: privo di difetti di lavorazione | ecss-e-hb-10-02a | §3.2.1, p. 8 | «verification stage with the objective of demonstrating that the product is free of workmanship defects, is in accordance with the qualified design and is ready for its intended use» | VERIFICATO |
| 139 | 7 | Unità di qualifica NASA di solito non vola per gli stress | nasa-seh-2016 | riquadro p. 124 | «The unit will typically not be flown due to these off-nominal stresses» | VERIFICATO |
| 140 | 7 | Model philosophy should be defined and frozen in Phase A or B | ecss-e-hb-10-02a | §5.2.1.3.2, p. 18 | «Model philosophy should be defined and frozen in project Phase A or B» | VERIFICATO |
| 141 | 7 | Numero di modelli minimizzato e riuso massimizzato | ecss-e-hb-10-02a | §5.2.1.3.2, p. 18 | «The number of models is minimized and their reuse between different levels maximized to reduce costs» | VERIFICATO |
| 142 | 7 | Modelli paralleli per ridurre rischi di slittamento | ecss-e-hb-10-02a | §5.2.1.3.2, p. 18 | «Parallel models are utilized in order to suitably separate the test activities from each other and consequently to reduce risks of schedule slippage» | VERIFICATO |
| 143 | 7 | Approvazione del cliente con modelli di sviluppo | ecss-e-hb-10-02a | §5.2.1.3.2, p. 18 | «Customer approval is necessary when design parameters, are verified using development models» | VERIFICATO |
| 144 | 7 | Requisiti critici al livello di integrazione più basso | ecss-e-hb-10-02a | §5.2.1.3.2, p. 17 | «verification of critical requirements (for instance related to new technologies) should be achieved at the lowest level of integration of the product to which the critical requirement applies» | VERIFICATO |
| 145 | 7 | ECSS-M Fase A: propose ... model philosophy | ecss-m-st-10c | §4.4.3.3.2, p. 22 | «Propose the system and operations concept(s) and technical solutions, including model philosophy and verification approach, to be further elaborated during Phase B» | VERIFICATO |
| 146 | 7 | ECSS-M PRR: selection ... model philosophy | ecss-m-st-10c | §4.4.3.3.4, p. 23 | «Selection of system and operations concept(s) and technical solutions, including model philosophy and verification approach, to be carried forward into Phase B» | VERIFICATO |
| 147 | 7 | ECSS-M Fase B: determine verification program incl. model philosophy | ecss-m-st-10c | §4.4.3.4.1, p. 23 | «Determine the verification program including model philosophy» | VERIFICATO |
| 148 | 7 | ECSS-M PDR: release of verification plan | ecss-m-st-10c | §4.4.3.4.4, p. 24 | «Release of the verification plan (including model philosophy)» | VERIFICATO |
| 149 | 7 | ECSS-M Fase C guidata dalla model philosophy | ecss-m-st-10c | §4.4.3.5.1, p. 24 | «The scope and type of tasks undertaken during this phase are driven by the model philosophy selected for the project» | VERIFICATO |
| 150 | 7 | HB Fase A: model philosophy e product matrix | ecss-e-hb-10-02a | §5.2.7.2, p. 46 | «including the model philosophy and the associated product matrix» | VERIFICATO |
| 151 | 7 | HB Fase A: risultati discussi alla PRR | ecss-e-hb-10-02a | §5.2.7.2, p. 46 | «The results are discussed at the Preliminary Requirement Review (PRR) in order to assess the feasibility of the development and verification programme» | VERIFICATO |
| 152 | 7 | HB Fase A: personale di verifica coinvolto (concurrent engineering) | ecss-e-hb-10-02a | §5.2.7.2, p. 46 | «The verification personnel should be involved in order to follow a concurrent engineering approach which avoids separation between design and verification» | VERIFICATO |
| 153 | 7 | HB Fase B: prove C/D anticipate per elementi critici | ecss-e-hb-10-02a | §5.2.7.3, p. 46 | «some C/D development tests are anticipated for critical items» | VERIFICATO |
| 154 | 7 | Processo iterativo per definire la model philosophy | ecss-e-hb-10-02a | §5.2.5.3.1, p. 34 | «The model philosophy is defined by means of an iterative process which combines programmatic constraints, verification strategies and the integration and test programme» | VERIFICATO |
| 155 | 7 | Fig. 5-2: parametri (Programmatic Constraints ... Potential Suppliers) | ecss-e-hb-10-02a | Fig. 5-2, p. 34 | «Development Status New Technologies Design Qualification Heritage Potential Suppliers» | VERIFICATO |
| 156 | 7 | Fig. 5-2: Verification Strategy | ecss-e-hb-10-02a | Fig. 5-2, p. 34 | «Verification Strategy Requirements Categories Verification methods Verification levels Verification stages» | VERIFICATO |
| 157 | 7 | Fig. 5-2: Integration and Test programme | ecss-e-hb-10-02a | Fig. 5-2, p. 34 | «Integration and Test programme Test Requirements Test Sequence Test Configurations Test Facilities» | VERIFICATO |
| 158 | 7 | Fig. 5-2: Programmatic constraints | ecss-e-hb-10-02a | Fig. 5-2, p. 34 | «Programmatic Constraints Schedule / Cost Industrial Architecture Reviews Interfaces Customer requirements» | VERIFICATO |
| 159 | 7 | Nuova tecnologia richiede filosofia estesa; breadboard e DM per problemi precoci | ecss-e-hb-10-02a | §5.2.5.3.1, p. 34 | «Development of a new product with new technology requires an extensive model philosophy which allows full qualification» | VERIFICATO |
| 160 | 7 | Uso sequenziale allunga, parallelo accorcia | ecss-e-hb-10-02a | §5.2.5.3.1, p. 35 | «A sequential use of a model on different levels and for different purposes can increase the schedule duration, whereas parallel work on various models can shorten it» | VERIFICATO |
| 161 | 7 | Equilibrio costo, tempo, rischio | ecss-e-hb-10-02a | §5.2.5.3.1, p. 35 | «The selection of a model philosophy for a specific project is always a balance between the cost and the schedule of the program and the risk which can be taken» | VERIFICATO |
| 162 | 7 | Tab. 5-1 di ECSS-E-ST-10-02 riprodotta | ecss-e-hb-10-02a | Tab. 5-1, p. 25 | «Table 5‐1: Product categories according to heritage (Table 5‐1 of ECSS‐E‐ST‐10‐02)» | VERIFICATO |
| 163 | 7 | Qualifica shall considerare la categoria (citata da E-ST-10-02C) | ecss-e-hb-10-02a | §5.2.4.2, p. 24 | «The qualification programme shall be prepared considering the product category according to heritage as defined in Table 5‐1» | VERIFICATO |
| 164 | 7 | Cat. A: nessuna qualifica | ecss-e-hb-10-02a | Tab. 5-1, p. 25 | «produced by the same manufacturer or supplier and using the same tools and manufacturing processes and procedures» | VERIFICATO |
| 165 | 7 | Cat. B: delta qualification caso per caso | ecss-e-hb-10-02a | Tab. 5-1, p. 25 | «Delta qualification programme, decided on a case by case basis» | VERIFICATO |
| 166 | 7 | Cat. C: modifiche; delta o completa | ecss-e-hb-10-02a | Tab. 5-1, p. 25 | «Modification includes changes to design, parts, materials, tools, processes, procedures, supplier, or manufacturer» | VERIFICATO |
| 167 | 7 | Cat. D: nuovo, qualifica completa | ecss-e-hb-10-02a | Tab. 5-1, p. 25 | «Newly designed and developed product» | VERIFICATO |
| 168 | 7 | Modelli fisici, virtuali, ibridi; configurazione controllata tranne sviluppo | ecss-e-hb-10-02a | §5.2.5.2.1, p. 28 | «These models are maintained under configuration control (except models used for development purposes)» | VERIFICATO |
| 169 | 7 | Linee guida relative soprattutto agli elementi di volo | ecss-e-hb-10-02a | §5.2.5.1, p. 28 | «relevant mainly to flight elements» | VERIFICATO |
| 170 | 7 | Definizione DM | ecss-e-hb-10-02a | §5.2.5.2.3, p. 28 | «In general the Development Models are used in the development areas of new design or where substantial redesign is performed» | VERIFICATO |
| 171 | 7 | DM detto anche Bread Board model | ecss-e-hb-10-02a | §5.2.5.2.3, p. 28 | «The DM is sometimes also called Bread Board model (BB)» | VERIFICATO |
| 172 | 7 | Definizione EM | ecss-e-hb-10-02a | §5.2.5.2.9, p. 29 | «The Engineering Model is flight representative in form, fit and function, without high reliability parts and usually without full redundancy» | VERIFICATO |
| 173 | 7 | Definizione PFM | ecss-e-hb-10-02a | §5.2.5.2.13, p. 30 | «The Proto‐Flight Model is the flight end product on which a partial or complete protoflight qualification test campaign is performed before flight» | VERIFICATO |
| 174 | 7 | DM in NASA = Data Management | nasa-seh-2016 | §6.6, p. 151 | «Data Management (DM) includes the development, deployment, operations and support» | VERIFICATO |
| 175 | 7 | Tab. modelli: Mock-up | ecss-e-hb-10-02a | §5.2.5.2.2, p. 28 | «Mock‐Ups are used in support of design definition for overall architecture analyses» | VERIFICATO |
| 176 | 7 | Tab. modelli: SM | ecss-e-hb-10-02a | §5.2.5.2.4, p. 29 | «The Structural Model is fully representative of the end product for structural aspects» | VERIFICATO |
| 177 | 7 | Tab. modelli: ThM | ecss-e-hb-10-02a | §5.2.5.2.5, p. 29 | «The Thermal Model is fully representative of the thermal properties of the end product» | VERIFICATO |
| 178 | 7 | Tab. modelli: STM | ecss-e-hb-10-02a | §5.2.5.2.6, p. 29 | «The Structural‐Thermal Model combines the objectives of the Structural Model and Thermal Model» | VERIFICATO |
| 179 | 7 | Tab. modelli: EFM | ecss-e-hb-10-02a | §5.2.5.2.8, p. 29 | «They are used for functional and interface tests and for failure mode investigations» | VERIFICATO |
| 180 | 7 | Tab. modelli: EQM | ecss-e-hb-10-02a | §5.2.5.2.10, p. 29 | «The Engineering Qualification Model fully reflects the design of the end product except for the parts standard» | VERIFICATO |
| 181 | 7 | Tab. modelli: QM non per il volo | ecss-e-hb-10-02a | §5.2.5.2.11, p. 30 | «Qualification Model is not intended to be used for flight» | VERIFICATO |
| 182 | 7 | Tab. modelli: LTM per meccanismi in protoflight | ecss-e-hb-10-02a | §5.2.5.2.12, p. 30 | «This model is required for mechanisms, if a protoflight approach is applied and a high number of operation cycles are required» | VERIFICATO |
| 183 | 7 | Tab. modelli: FM | ecss-e-hb-10-02a | §5.2.5.2.14, p. 30 | «It is subjected to formal functional and environmental acceptance testing» | VERIFICATO |
| 184 | 7 | Tab. modelli: FS | ecss-e-hb-10-02a | §5.2.5.2.15, p. 30 | «The Flight Spare is the spare end product for flight. It is subjected to formal acceptance testing» | VERIFICATO |
| 185 | 7 | Tab. modelli: virtuali e ibridi | ecss-e-hb-10-02a | §5.2.5.2.18, p. 31 | «Their composition may change in course of the project life cycle» | VERIFICATO |
| 186 | 7 | Prototype: minimo rischio | ecss-e-hb-10-02a | §5.2.5.3.2, p. 35 | «This approach is generally used in projects for which all affordable measures are taken to achieve minimum risk» | VERIFICATO |
| 187 | 7 | Prototype: caratteristiche a-c | ecss-e-hb-10-02a | §5.2.5.3.2, p. 35 | «impossibility to be recovered or repaired after launch» | VERIFICATO |
| 188 | 7 | Prototype: svantaggio costo | ecss-e-hb-10-02a | §5.2.5.3.2, p. 35 | «The disadvantage is high cost» | VERIFICATO |
| 189 | 7 | Prototype: vantaggi | ecss-e-hb-10-02a | §5.2.5.3.2, p. 35 | «capability to use QM or EQM (see Table B‐1) as integration spare during higher level activities» | VERIFICATO |
| 190 | 7 | Protoflight: condizioni a-c | ecss-e-hb-10-02a | §5.2.5.3.3, p. 37 | «This approach is applied to projects whose characteristics are: a. no critical technology is employed in the design, b. qualified products are extensively used, and c. compromise is permitted to reduce cost by accepting a moderate level of risk» | VERIFICATO |
| 191 | 7 | Fase A: identificare tecnologie critiche | ecss-m-st-10c | §4.4.3.3.2, p. 22 | «Identify critical technologies and propose pre‐development activities» | VERIFICATO |
| 192 | 7 | Protoflight: un solo modello | ecss-e-hb-10-02a | §5.2.5.3.3, p. 37 | «The pure protoflight approach is based on a single model» | VERIFICATO |
| 193 | 7 | Protoflight: vantaggio costo, svantaggi | ecss-e-hb-10-02a | §5.2.5.3.3, p. 37 | «The advantage of this approach is its lower cost. The disadvantages are a. increased risk, b. serial activity flow on the same model, c. mixed qualification and acceptance activities, and d. no integration spares» | VERIFICATO |
| 194 | 7 | Ibrida: compromesso | ecss-e-hb-10-02a | §5.2.5.3.4, p. 38 | «The hybrid philosophy is a compromise between prototype and protoflight approaches» | VERIFICATO |
| 195 | 7 | Ibrida: qualifica anticipata in aree nuove o critiche | ecss-e-hb-10-02a | §5.2.5.3.4, p. 38 | «advanced qualification activities are performed in areas of new design or in areas having a critical impact on the verification programme» | VERIFICATO |
| 196 | 7 | Ibrida: vola un PFM con campagna ridotta | ecss-e-hb-10-02a | §5.2.5.3.4, p. 38 | «The hybrid approach always results in a protoflight model be flown after a protoflight test campaign whose scope is reduced» | VERIFICATO |
| 197 | 7 | Ibrida: spesso scelta | ecss-e-hb-10-02a | §5.2.5.3.4, p. 38 | «It represents a good compromise; in fact this is the reason why it is often selected» | VERIFICATO |
| 198 | 7 | Ibrida: vantaggi a-c | ecss-e-hb-10-02a | §5.2.5.3.4, p. 39 | «conform to the delivery dates of high reliability components» | VERIFICATO |
| 199 | 7 | Ibrida virtuale: rappresentazione numerica sostituita da hardware | ecss-e-hb-10-02a | §5.2.5.3.5, p. 39 | «the system starts with a pure numerical representation in which critical components are gradually replaced by hardware product (breadboards or EMs)» | VERIFICATO |
| 200 | 7 | Ibrida virtuale: vantaggio flusso continuo | ecss-e-hb-10-02a | §5.2.5.3.5, p. 39 | «The advantage is a continuous flow from design into verification which avoids a break due to unavailable hardware» | VERIFICATO |
| 201 | 7 | Ibrida virtuale: incertezza residua | ecss-e-hb-10-02a | §5.2.5.3.5, p. 39 | «there always remains a level of uncertainty no matter how well the simulation represents the actual final product» | VERIFICATO |
| 202 | 7 | Progetti unici -> protoflight + virtuali; serie -> prototype | ecss-e-hb-10-02a | §5.2.5.3.6, p. 39 | «In the case of one‐of‐a‐kind projects (typically scientific missions), the tendency is to go in the direction of a pure protoflight approach supported by virtual models» | VERIFICATO |
| 203 | 7 | Costellazione: QM qualifica completa, FM accettazione limitata | ecss-e-hb-10-02a | §5.2.5.3.6, p. 39 | «a pure prototype approach is normally used where a QM undergoes a full qualification test campaign» | VERIFICATO |
| 204 | 7 | model philosophy non compare nel NASA SEH | nasa-seh-2016 | ricerca | «» | VERIFICATO |
| 205 | 7 | Forme di prodotto: simulato, mock-up, concept, engineering unit, prototype | nasa-seh-2016 | p. 124 | «engineering unit (fully functional but may not be same form/fit)» | VERIFICATO |
| 206 | 7 | Definizione Breadboard (riquadro) | nasa-seh-2016 | riquadro p. 124 | «Breadboard: A low fidelity unit that demonstrates function only without considering form or fit in the case of hardware or platform in the case of software» | VERIFICATO |
| 207 | 7 | Glossario Breadboard: without respect to form or fit | nasa-seh-2016 | App. B, p. 177 | «Breadboard: A low fidelity unit that demonstrates function only, without respect to form or fit» | VERIFICATO |
| 208 | 7 | Definizione Engineering Unit | nasa-seh-2016 | riquadro p. 124 | «Engineering Unit: A high fidelity unit that demonstrates critical aspects of the engineering processes involved in the development of the operational unit» | VERIFICATO |
| 209 | 7 | Engineering Unit anche nel glossario | nasa-seh-2016 | App. B, p. 181 | «Engineering Unit: A high fidelity unit that demon- strates critical aspects» | VERIFICATO |
| 210 | 7 | Brassboard | nasa-seh-2016 | riquadro p. 124 | «Brassboard: A medium fidelity functional unit that typically tries to make use of as much operational hardware/software as possible» | VERIFICATO |
| 211 | 7 | Prototype Unit | nasa-seh-2016 | riquadro p. 124 | «The prototype unit demonstrates form, fit, and function at a scale deemed to be representative of the final product» | VERIFICATO |
| 212 | 7 | Qualification Unit | nasa-seh-2016 | riquadro p. 124 | «Qualification Unit: A unit that is the same as the flight unit» | VERIFICATO |
| 213 | 7 | Protoflight Unit | nasa-seh-2016 | riquadro p. 124 | «In projects that will not develop a qualification unit, the flight unit may be designated as a protoflight unit» | VERIFICATO |
| 214 | 7 | Flight Unit | nasa-seh-2016 | riquadro p. 124 | «Flight Unit: The end product that will be flown and will typically undergo acceptance level testing» | VERIFICATO |
| 215 | 7 | Fase A NASA: breadboard/engineering units per concetti ad alto rischio | nasa-seh-2016 | §3.4 riquadro, p. 24 | «Develop breadboards, engineering units or models identify and reduce high risk concepts» | VERIFICATO |
| 216 | 7 | Fase A NASA: engineering units e modelli fisici | nasa-seh-2016 | §3.4, p. 25 | «including engineering units and physical models, as appropriate» | VERIFICATO |
| 217 | 7 | TRL usa breadboard e prototipo (Fig. G.4-1) | nasa-seh-2016 | App. G, Fig. G.4-1, p. 211 | «TRL 4 __ Component and/or breadboard validation in laboratory environment» | VERIFICATO |
| 218 | 7 | Non tutti hanno la stessa definizione di breadboard | nasa-seh-2016 | App. G, p. 210 | «everyone knows what a breadboard is, but not everyone has the same definition» | VERIFICATO |
| 219 | 7 | Piano V&V: definire i termini | nasa-seh-2016 | App. I, p. 219 | «A definition of what is meant by these terms needs to be included to ensure clear understanding of the expected pedigree of each type of test article» | VERIFICATO |
| 220 | 7 | Tab. corrispondenza: corrispondenza costruita dagli autori | - | analisi | «» | PARZIALE |
| 221 | 6 | PMBOK: rischio nel §2.8.5 e nel principio §3.10 | pmbok-7 | §3.10, p. 75 | «Optimize Risk Responses» | VERIFICATO |
| 222 | 6 | Definizione di rischio (def:rischio-pmbok) | pmbok-7 | §2.8.5, p. 190 | «A risk is an uncertain event or condition that, if it occurs, has a positive or negative effect on one or more project objectives» | VERIFICATO |
| 223 | 6 | Variante del §3.10 («can have», «objectives») | pmbok-7 | §3.10, p. 75 | «if it occurs, can have a positive or negative effect on one or more objectives» | VERIFICATO |
| 224 | 6 | Minacce e opportunità | pmbok-7 | §2.8.5, p. 190 | «Negative risks are called threats, and positive risks are called opportunities» | VERIFICATO |
| 225 | 6 | Rischio complessivo del progetto | pmbok-7 | §3.10, p. 75 | «Overall project risk is the effect of uncertainty on the project as a whole» | VERIFICATO |
| 226 | 6 | Rischio complessivo funzione di complessità, ambiguità, volatilità | pmbok-7 | §2.8.5, p. 191 | «Overall risk is often a function of complexity, ambiguity, and volatility» | VERIFICATO |
| 227 | 6 | Rischio troppo alto: si può cancellare il progetto | pmbok-7 | §2.8.5, p. 191 | «the organization may choose to cancel the project» | VERIFICATO |
| 228 | 6 | Propensione al rischio (risk appetite) | pmbok-7 | §3.10, p. 76 | «Risk appetite describes the degree of uncertainty an organization or individual is willing to accept in anticipation of a reward» | VERIFICATO |
| 229 | 6 | Soglia di rischio ed esempio ±5 % / ±10 % | pmbok-7 | §3.10, p. 76 | «a risk threshold of ±5% around a cost objective reflects a lower risk appetite than a risk threshold of ±10%» | VERIFICATO |
| 230 | 6 | Soglie comunicate e riflesse nei livelli di impatto | pmbok-7 | §2.8.5, p. 191 | «reflected in the definitions of risk impact levels for the project» | VERIFICATO |
| 231 | 6 | Cinque strategie per le minacce | pmbok-7 | §2.8.5.1, p. 191 | «Five alternative strategies may be considered for dealing with threats» | VERIFICATO |
| 232 | 6 | Tab. risposte: Avoid | pmbok-7 | §2.8.5.1, p. 191 | «Threat avoidance is when the project team acts to eliminate the threat or protect the project from its impact» | VERIFICATO |
| 233 | 6 | Tab. risposte: Escalate (minacce) | pmbok-7 | §2.8.5.1, p. 191 | «would exceed the project manager's authority» | VERIFICATO |
| 234 | 6 | Tab. risposte: Transfer | pmbok-7 | §2.8.5.1, p. 191 | «Transfer involves shifting ownership of a threat to a third party to manage the risk and to bear the impact» | VERIFICATO |
| 235 | 6 | Tab. risposte: Mitigate | pmbok-7 | §2.8.5.1, p. 191 | «action is taken to reduce the probability of occurrence and/or impact of a threat» | VERIFICATO |
| 236 | 6 | Tab. risposte: Accept e piano di contingenza | pmbok-7 | §2.8.5.1, p. 191 | «Actively accepting a risk can include developing a contingency plan» | VERIFICATO |
| 237 | 6 | Opportunità: inizio §2.8.5.2 | pmbok-7 | §2.8.5.2, p. 192 | «An opportunity is an event or condition that, if it occurs, has a positive impact on one or more project objectives» | VERIFICATO |
| 238 | 6 | Tab. risposte: Exploit | pmbok-7 | §2.8.5.2, p. 193 | «Exploit. A response strategy whereby the project team acts to ensure that an opportunity occurs» | VERIFICATO |
| 239 | 6 | Tab. risposte: Escalate (opportunità), come per le minacce | pmbok-7 | §2.8.5.2, p. 193 | «As with threats, this opportunity response strategy is used» | VERIFICATO |
| 240 | 6 | Tab. risposte: Share | pmbok-7 | §2.8.5.2, p. 193 | «allocating ownership of an opportunity to a third party who is best able to capture the benefit» | VERIFICATO |
| 241 | 6 | Tab. risposte: Enhance | pmbok-7 | §2.8.5.2, p. 193 | «the project team acts to increase the probability of occurrence or impact of an opportunity» | VERIFICATO |
| 242 | 6 | Tab. risposte: Accept (opportunità) | pmbok-7 | §2.8.5.2, p. 193 | «accepting an opportunity acknowledges its existence but no proactive action is planned» | VERIFICATO |
| 243 | 6 | Caratteristiche delle risposte (adeguate, convenienti, realistiche, concordate, con responsabile) | pmbok-7 | §3.10, p. 76 | «Agreed to by relevant stakeholders, and Owned by a responsible person» | VERIFICATO |
| 244 | 6 | Rischi secondari e residui; ripetere la pianificazione | pmbok-7 | §2.8.5.2, p. 193 | «Response planning should be repeated until residual risk is compatible with the organization's risk appetite» | VERIFICATO |
| 245 | 6 | Mitigazione precoce più efficace | pmbok-7 | §2.8.5.1, p. 191 | «Early mitigation action is often more effective than trying to repair the damage after the threat has occurred» | VERIFICATO |
| 246 | 6 | Riserva di contingenza | pmbok-7 | §2.8.5.3, p. 194 | «Contingency reserve is set aside to address identified risks should they occur» | VERIFICATO |
| 247 | 6 | Riserva di gestione | pmbok-7 | §2.8.5.3, p. 194 | «Management reserve is a budget category used for unknown events» | VERIFICATO |
| 248 | 6 | Dimostrazioni frequenti fanno emergere minacce e opportunità | pmbok-7 | §2.8.5.4, p. 194 | «Frequent demonstrations of increments of the product or service, interim designs, or proof of concepts can surface threats and opportunities» | VERIFICATO |
| 249 | 6 | Uncertainty performance domain: ambiguità, complessità, volatilità (richiamo cap. 2) | pmbok-7 | §2.8, indice p. 21 | «2.8.2 Ambiguity 2.8.3 Complexity 2.8.4 Volatility» | VERIFICATO |
| 250 | 6 | 1988: pubblicazione formale del modello (secondo il libro) | boehm-2014-icsm | About the Authors, p. xxi | «Since the formal publication of this model in 1988» | VERIFICATO |
| 251 | 6 | ICSM più generale e più specifico della spirale originale | boehm-2014-icsm | Prefazione, p. xvi | «The ICSM is both more general and more specific than the original spiral» | VERIFICATO |
| 252 | 6 | ICSM: anche sistemi cyber-fisico-umani | boehm-2014-icsm | Prefazione, p. xvi | «addresses not only software projects but also cyber–physical–human systems and enterprises» | VERIFICATO |
| 253 | 6 | Risguardo «Principles Trump Diagrams»: i quattro principi | boehm-2014-icsm | risguardo | «The Four ICSM Principles» | VERIFICATO |
| 254 | 6 | Nome del quarto principio nel risguardo | boehm-2014-icsm | risguardo | «Evidence and risk-based decisions» | VERIFICATO |
| 255 | 6 | Un capitolo per principio (1-4) | boehm-2014-icsm | Indice generale | «Chapter 1 The First Principle: Stakeholder Value-Based Guidance» | VERIFICATO |
| 256 | 6 | Capitolo 4: titolo | boehm-2014-icsm | Indice generale, p. x | «Chapter 4 The Fourth Principle: Evidence- and Risk-Based Decisions» | VERIFICATO |
| 257 | 6 | Risk Meta-Principle of Balance | boehm-2014-icsm | risguardo | «Balancing the risk of doing too little and the risk of doing too much» | VERIFICATO |
| 258 | 6 | FED: evidenza dello sviluppatore validata da esperti indipendenti | boehm-2014-icsm | risguardo | «Evidence provided by the developer and validated by independent experts» | VERIFICATO |
| 259 | 6 | FED: voci (requisiti, concetto operativo, costi e tempi, ROI, parti interessate, impegno) | boehm-2014-icsm | risguardo | «Generate a viable return on investment» | VERIFICATO |
| 260 | 6 | FED: base per l'impegno a procedere | boehm-2014-icsm | risguardo | «Serve as a basis for stakeholders’ commitment to proceed» | VERIFICATO |
| 261 | 6 | Lacune di evidenza trattate come rischi | boehm-2014-icsm | risguardo | «Resolve all major risks by treating shortfalls in evidence as risks and covering them by risk management plans» | VERIFICATO |
| 262 | 6 | Scenario RPV: ipotetico, rappresentativo di programmi governativi | boehm-2014-icsm | §3.1, p. 84 | «a hypothetical sequential approach representative of several recent government acquisition programs» | VERIFICATO |
| 263 | 6 | RPV: sistema governativo cyber-fisico-umano | boehm-2014-icsm | cap. 3, p. 83 | «government system acquisition involving remotely piloted vehicles» | VERIFICATO |
| 264 | 6 | RPV concorrente: comprare informazione, 25 milioni in Exploration | boehm-2014-icsm | §3.2, p. 87 | «as a way of buying information to reduce the risks» … «invest $25 million in an Exploration phase» | VERIFICATO |
| 265 | 6 | RPV: rischi dal dimostratore di principio al sistema schierabile | boehm-2014-icsm | §3.2, p. 86 | «going from a single-scenario proof-of-principle demo to a fieldable» | VERIFICATO |
| 266 | 6 | RPV: due concorrenti, pacchetto DCR | boehm-2014-icsm | §3.2, p. 87 | «they developed an ICSM Development Commitment Review package» | VERIFICATO |
| 267 | 6 | RPV: FED nel pacchetto | boehm-2014-icsm | §3.2, p. 88 | «along with a Feasibility Evidence Description» | VERIFICATO |
| 268 | 6 | RPV: meno rilavorazioni tardive | boehm-2014-icsm | §3.2, p. 89 | «much less late rework than the sequential total commitment approach» | VERIFICATO |
| 269 | 6 | RPV: 155 milioni in prototipi non usati; 1 miliardo contro 3 | boehm-2014-icsm | §3.2, p. 89 | «spent about $155 million on unused prototypes, but the overall expenditure was only $1 billion as compared to $3» | VERIFICATO |
| 270 | 6 | RPV: comprare informazione presto | boehm-2014-icsm | §3.2, p. 89 | «by “buying information” early» | VERIFICATO |
| 271 | 6 | Aspetti hardware, software, umani: in modo concorrente | boehm-2014-icsm | §3.4, p. 92 | «it is important to address them concurrently rather than sequentially» | VERIFICATO |
| 272 | 6 | Approccio prima l'hardware | boehm-2014-icsm | §3.4, p. 92 | «A hardware-first approach will often choose best-of-breed hardware components with incompatible software or user interfaces» | VERIFICATO |
| 273 | 6 | Tabella 3-2 differenze hardware/software/umani | boehm-2014-icsm | §3.4, p. 93 | «Table 3-2 Differences in Hardware, Software, and Human System Components» | VERIFICATO |
| 274 | 6 | Indice: caso Hospira Symbiq IV Pump | boehm-2014-icsm | Indice, p. 304 | «Hospira Symbiq IV Pump (case study)» | VERIFICATO |
| 275 | 6 | InfoQ: Boehm rimanda al capitolo 15 (secondaria) | infoq-2014-icsm | risks and opportunities | «Chapter 15 addresses the five major ways of dealing with risk» | VERIFICATO |
| 276 | 6 | InfoQ: «is the best way to determine which of the other four approaches to take» (citazione accorciata) | infoq-2014-icsm | risks and opportunities | «is the best way to determine which of the other four approaches to take» | VERIFICATO |
| 277 | 6 | DE M-SHORAD: laser da 50 kW su Stryker | crs-r46925 | p. 9 | «seeks to integrate a 50 kW laser on a Stryker combat vehicle» | VERIFICATO |
| 278 | 6 | DE M-SHORAD: funzionari, laboratorio e poligono diversi dall'ambiente tattico | crs-r46925 | p. 10 | «results from the lab environment and test ranges are very different from the tactical environment» | VERIFICATO |
| 279 | 6 | Rivista, volume, numero, data, pagina iniziale | boehm-1986-spiral | intestazione, p. 14 (immagine p-01) | «ACM SIGSOFT SOFTWARE ENGINEERING NOTES vol 11 no 4 Aug 1986 Page 14» | VERIFICATO A VISTA |
| 280 | 6 | Boehm, TRW Defense Systems Group | boehm-1986-spiral | p. 14 (immagine p-01) | «Barry W. Boehm TRW Defense Systems Group» | VERIFICATO A VISTA |
| 281 | 6 | Tratto distintivo: approccio guidato dal rischio (riquadro concettochiave) | boehm-1986-spiral | §1.1, p. 14 (immagine p-01) | «Its major distinguishing feature is that it creates a risk-driven approach to the software process, rather than a strictly specification-driven or prototype-driven process» | VERIFICATO A VISTA |
| 282 | 6 | Evoluto alla TRW da raffinamenti della cascata su grandi progetti governativi | boehm-1986-spiral | §2, p. 15 (immagine p-02) | «based on experience with various refinements of the waterfall model as applied to large government projects» | VERIFICATO A VISTA |
| 283 | 6 | Include i modelli precedenti come casi particolari | boehm-1986-spiral | §2, p. 15 (immagine p-02) | «it includes most previous models as special cases» | VERIFICATO A VISTA |
| 284 | 6 | Dimensione radiale e angolare della Fig. 1 | boehm-1986-spiral | §2, p. 15 (immagine p-02) | «The radial dimension in Figure 1 represents the cumulative cost incurred in accomplishing the steps to date; the angular dimension represents the progress» | VERIFICATO A VISTA |
| 285 | 6 | Quadranti della Fig. 1 | boehm-1986-spiral | Fig. 1, p. 16 (immagine p-03) | «DETERMINE OBJECTIVES, ALTERNATIVES, CONSTRAINTS / EVALUATE ALTERNATIVES; IDENTIFY, RESOLVE RISKS / DEVELOP, VERIFY NEXT-LEVEL PRODUCT / PLAN NEXT PHASES» | VERIFICATO A VISTA |
| 286 | 6 | Analisi del rischio a ogni giro; asse «commitment partition» | boehm-1986-spiral | Fig. 1, p. 16 (immagine p-03) | «RISK ANALYSIS / COMMITMENT PARTITION» | VERIFICATO A VISTA |
| 287 | 6 | Ogni ciclo inizia con obiettivi, alternative, vincoli | boehm-1986-spiral | §2.1, pp. 15-16 (immagine p-02, p-03) | «Each cycle of the spiral begins with the identification of» | VERIFICATO A VISTA |
| 288 | 6 | Aree di incertezza come fonti di rischio; strategia conveniente | boehm-1986-spiral | §2.1, p. 16 (immagine p-03) | «the next step should involve the formulation of a cost-effective strategy for resolving the sources of risk» | VERIFICATO A VISTA |
| 289 | 6 | Tecniche di risoluzione del rischio | boehm-1986-spiral | §2.1, p. 16 (immagine p-03) | «This may involve prototyping, simulation, administering user questionnaires, analytic modeling, or combinations» | VERIFICATO A VISTA |
| 290 | 6 | Passo successivo deciso dai rischi rimasti | boehm-1986-spiral | §2.1, p. 16 (immagine p-03) | «Once the risks are evaluated, the next step is determined by the relative risks remaining.» | VERIFICATO A VISTA |
| 291 | 6 | Passo evolutivo o cascata con sviluppo incrementale | boehm-1986-spiral | §2.1, p. 16 (immagine p-03) | «the next step follows the basic waterfall approach, modified as appropriate to incorporate incremental development» | VERIFICATO A VISTA |
| 292 | 6 | Il rischio decide tempo e sforzo per pianificazione, CM, QA, verifica formale, prove | boehm-1986-spiral | §2.1, p. 16 (immagine p-03) | «risk-management considerations determine the amount of time and effort which should be devoted to such other project activities» | VERIFICATO A VISTA |
| 293 | 6 | Revisione a fine ciclo e impegno reciproco | boehm-1986-spiral | §2.1, p. 16 (immagine p-03) | «to ensure that all concerned parties are mutually committed to the approach to be taken for the next phase» | VERIFICATO A VISTA |
| 294 | 6 | Revisione: da walkthrough individuale a grande revisione dei requisiti | boehm-1986-spiral | §2.1, p. 16 (immagine p-03) | «may range from an individual walkthrough of the design of a single programmer component, to a major requirements review» | VERIFICATO A VISTA |
| 295 | 6 | Ipotesi di partenza e terminazione della spirale | boehm-1986-spiral | §2.2, p. 17 (immagine p-04) | «at any time, if the hypothesis fails the test, the spiral is terminated» | VERIFICATO A VISTA |
| 296 | 6 | Mission Opportunity Model, Fig. 2 | boehm-1986-spiral | §2.2, p. 17 (immagine p-04) | «Figure 2 : The Mission Opportunity Model» | VERIFICATO A VISTA |
| 297 | 6 | Nota 2: giri preliminari per la fattibilità | boehm-1986-spiral | §2.2, nota 2, p. 17 (immagine p-04) | «to establish feasibility and to reduce the range of alternative solutions quickly and inexpensively» | VERIFICATO A VISTA |
| 298 | 6 | Esempio: TRW SPS, ambiente di ingegneria del software | boehm-1986-spiral | §3, p. 17 (immagine p-04) | «an integrated software engineering environment» | VERIFICATO A VISTA |
| 299 | 6 | Giro 0: cinque partecipanti a tempo parziale, 2-3 mesi | boehm-1986-spiral | §3.1, p. 18 (immagine p-05) | «This study involved five part-time participants over roughly a 2-3 month time span» | VERIFICATO A VISTA |
| 300 | 6 | Giro 0: obiettivi e vincoli qualitativi | boehm-1986-spiral | §3.1, p. 18 (immagine p-05) | «in more qualitative terms» | VERIFICATO A VISTA |
| 301 | 6 | Giro 0: soprattutto indagini e analisi | boehm-1986-spiral | §3.1, p. 18 (immagine p-05) | «were primarily surveys and analyses» | VERIFICATO A VISTA |
| 302 | 6 | Giro 0: risultato | boehm-1986-spiral | §3.1, p. 18 (immagine p-05) | «Round 0 was able to answer basic feasibility questions and eliminate significant classes of candidate solutions» | VERIFICATO A VISTA |
| 303 | 6 | Giro 1: 12 mesi-uomo contro 2 | boehm-1986-spiral | §3.1, p. 18 (immagine p-05) | «on the order of 12 man-months as compared to the 2 man-months invested in Round 0» | VERIFICATO A VISTA |
| 304 | 6 | Giro 1: obiettivi, vincoli, alternative, rischi più specifici | boehm-1986-spiral | §3.2, p. 19 (immagine p-06) | «The objectives and constraints were more specific» | VERIFICATO A VISTA |
| 305 | 6 | Giro 1: scelte rinviate (sistema operativo, strumenti) | boehm-1986-spiral | §3.2, p. 19 (immagine p-06) | «Some choices were specifically deferred to the next round, such as the choice of operating system and specific tools» | VERIFICATO A VISTA |
| 306 | 6 | Giro 2: mini-spirale | boehm-1986-spiral | §3.3, p. 20 (immagine p-07) | «a special mini-spiral was initiated to address and resolve these issues» | VERIFICATO A VISTA |
| 307 | 6 | Tabelle 1-3: righe | boehm-1986-spiral | Tab. 1-3, pp. 18-20 (immagine p-05, p-06, p-07) | «Objectives / Constraints / Alternatives / Risks / Risk Resolution / Risk Resolution Results / Plan for Next Phase / Commitment» | VERIFICATO A VISTA |
| 308 | 6 | Specifica RTT guidata dal rischio | boehm-1986-spiral | §3.4, p. 20 (immagine p-07) | «Instead, the level of detail of the RTT specification was risk-driven» | VERIFICATO A VISTA |
| 309 | 6 | Rischio alto: progetto di dettaglio con prototipi rapidi | boehm-1986-spiral | §3.4, p. 20 (immagine p-07) | «In areas involving a high risk if the design was wrong, the design was carried down to the detailed design level» | VERIFICATO A VISTA |
| 310 | 6 | Rischio moderato: progetto preliminare | boehm-1986-spiral | §3.4, p. 20 (immagine p-07) | «the design was carried down to a preliminary-design level» | VERIFICATO A VISTA |
| 311 | 6 | Rischio basso: elaborazione minima | boehm-1986-spiral | §3.4, p. 21 (immagine p-08) | «very little design elaboration was done» | VERIFICATO A VISTA |
| 312 | 6 | Prototipi in qualunque fase; ritorni | boehm-1986-spiral | §3.4, p. 21 (immagine p-08) | «Incorporates prototyping as a risk-reduction option at any stage of development» | VERIFICATO A VISTA |
| 313 | 6 | Equivalenza con la cascata (condizioni) | boehm-1986-spiral | §4.1, p. 21 (immagine p-08) | «then these risk considerations drive the spiral model into an equivalence to the waterfall model» | VERIFICATO A VISTA |
| 314 | 6 | Partire in piccolo | boehm-1986-spiral | §4.1, p. 21 (immagine p-08) | «to start small, keep the spiral as tight as possible» | VERIFICATO A VISTA |
| 315 | 6 | Quanto basta | boehm-1986-spiral | §4.1, p. 22 (immagine p-09) | «the appropriate level of effort is determined by the level of risk incurred by not doing enough» | VERIFICATO A VISTA |
| 316 | 6 | Quadro per sistemi hardware-software | boehm-1986-spiral | §4.1, p. 22 (immagine p-09) | «It provides a viable framework for integrated hardware-software system development» | VERIFICATO A VISTA |
| 317 | 6 | Vale allo stesso modo per hardware e software | boehm-1986-spiral | §4.1, p. 22 (immagine p-09) | «The focus on risk-management and on eliminating unattractive alternatives early and inexpensively is equally applicable to hardware and software» | VERIFICATO A VISTA |
| 318 | 6 | CDR critica per l'hardware | boehm-1986-spiral | §4.1, p. 22 (immagine p-09) | «it is the final review before the project begins to commit the bulk of its resources into producing hardware» | VERIFICATO A VISTA |
| 319 | 6 | Software: PDR critica; ispezioni individuali | boehm-1986-spiral | §4.1, Fig. 3, p. 22 (immagine p-09) | «Thus, the critical review for a software project is the PDR» | VERIFICATO A VISTA |
| 320 | 6 | Tre sfide | boehm-1986-spiral | §4.2, p. 22 (immagine p-09) | «The three primary spiral model challenges are summarized below» | VERIFICATO A VISTA |
| 321 | 6 | Sfida 1: contratti di acquisizione | boehm-1986-spiral | §4.2, p. 22 (immagine p-09) | «it needs further work to match it to the world of contract software acquisition» | VERIFICATO A VISTA |
| 322 | 6 | Sfida 2: dipendenza dalla capacità di identificare i rischi | boehm-1986-spiral | §4.2, p. 23 (immagine p-10) | «The spiral model places a great deal of reliance on the ability of software developers to identify and manage sources of project risk» | VERIFICATO A VISTA |
| 323 | 6 | Illusione di avanzamento | boehm-1986-spiral | §4.2, p. 23 (immagine p-10) | «will proceed to give an illusion of progress during a period in which it is actually heading for disaster» | VERIFICATO A VISTA |
| 324 | 6 | Sfida 3: passi da elaborare per un contesto coerente | boehm-1986-spiral | §4.2, p. 23 (immagine p-10) | «the spiral model process steps need further elaboration to ensure that all of the participants» | VERIFICATO A VISTA |
| 325 | 6 | Piano di gestione del rischio adattabile a ogni modello | boehm-1986-spiral | §4.3, p. 23 (immagine p-10) | «there is one characteristic spiral model technique which can easily be adapted to any life-cycle model» | VERIFICATO A VISTA |
| 326 | 6 | Il numero 10 non è assoluto | boehm-1986-spiral | §4.3, p. 23 (immagine p-10) | «(the number 10 is not an absolute requirement)» | VERIFICATO A VISTA |
| 327 | 6 | Tab. 4: cinque passi | boehm-1986-spiral | Tab. 4, p. 24 (immagine p-11) | «1. Identify the Project's Top 10 Risk Items ... 5. Initiate Appropriate Corrective Actions» | VERIFICATO A VISTA |
| 328 | 6 | Aggiornamento mensile e revisioni mensili | boehm-1986-spiral | Tab. 4, p. 24 (immagine p-11) | «Update List of Top Risk Items, Plan, and Results Monthly» | VERIFICATO A VISTA |
| 329 | 6 | Usato con successo alla TRW e altrove | boehm-1986-spiral | §4.3, p. 23 (immagine p-10) | «The Risk Management Plan has been used successfully at TRW and other organizations» | VERIFICATO A VISTA |
| 330 | 6 | AFSAB 1983: raccomandato come pratica standard dell'Air Force | boehm-1986-spiral | §4.3, p. 23 (immagine p-10) | «recommended that the Air Force adopt the Risk Management Plan as standard practice» | VERIFICATO A VISTA |
| 331 | 6 | Conclusione 4: compatibile con la maggior parte dei modelli | boehm-1986-spiral | §5, p. 24 (immagine p-11) | «Partial implementations of the spiral model such as the Risk Management Plan are compatible with most current process models» | VERIFICATO A VISTA |
| 332 | 6 | Il termine «derisking» non compare (lettura a vista) | boehm-1986-spiral | pp. 14-24 (immagine p-01...p-11) | «» | VERIFICATO A VISTA |
| 333 | 6 | PMBOK 7: nessuna occorrenza di «VUCA» (richiamato nell'intro: corrispondenza solo nel cap. 2) | pmbok-7 | ricerca | «» (trova.py: NON TROVATO) | VERIFICATO |
| 334 | 6 | «derisking» assente in tutte le fonti con testo | tutte | ricerca grep -i 'de-?risk' | «» (0 file) | VERIFICATO |
| 335 | 6 | Il PMBOK non ha «buying information» fra le strategie | pmbok-7 | ricerca | «» (trova.py: NON TROVATO) | VERIFICATO |
| 336 | 6 | Tab. tab:rischio-definizioni: corrispondenza indicativa (colonne con fonte; confronto degli autori) | - | analisi | «» | PARZIALE |
| 337 | 6 | Soglia PMBOK e soglia NASA: stesso ruolo (osservazione degli autori) | - | analisi | «» | PARZIALE |
| 338 | 6 | Meta-principio di equilibrio = invariante 3 e «quanto basta?» (osservazione degli autori) | - | analisi | «» | PARZIALE |
| 339 | 6 | §6.x trasferibilità: nessuna fonte documenta con dati un caso hardware a spirale; filo DEW | - | analisi (G-16) | «» | PARZIALE |
| 340 | 7 | Cap. 7, intro: fonti spaziali; uso per un dimostratore DEW è scelta degli autori | - | analisi | «» | PARZIALE |

## Correzioni dopo la verifica indipendente (rilievi R1–R7)

Ogni rilievo è stato ricontrollato sulla fonte con `trova.py`. Tutti fondati, tutti corretti.

| Rilievo | File | Controllo sulla fonte | Correzione |
|---|---|---|---|
| R1 caso hardware | 06, sez. trasferibilità | `boehm-2014-icsm` p. 93 (pdf 46): «the Hospira medical infusion pump success story in Chapter 1»; Indice p. 304 | «nelle parti disponibili nella cartella»; «quello dell'estratto del libro è uno scenario ipotetico»; caso Hospira nel cap. 1 del libro ma non nell'estratto, con rimando a `sec:rischio-icsm` |
| R2 rischio nel PMBOK | 06, `sec:rischio-pmbok` | `pmbok-7` p. 138 «contingency reserve»; p. 248 «Risk register. A risk register is a repository…» | «vi è trattato soprattutto in due punti» + frase sulle altre occorrenze `\cite[pp.~138, 248]{pmbok-7}` |
| R3 IEEE Computer | 06, `sec:rischio-spirale` | `boehm-2014-icsm` p. xxi: solo «formal publication of this model in 1988»; `boehm-2000-spiral` p. 31: «Computer (May 1988): 61-72» | testata attribuita a `\cite[Riferimenti, p.~31]{boehm-2000-spiral}`; ICSM citato solo per l'anno |
| R4 definizioni fuori riquadro | 06 e 07 | `boehm-2000-spiral` §1.2 p. 3; `pmbok-7` §3.10 pp. 75–76; `ecss-e-hb-10-02a` §3.2.9 p. 9, §3.2.1 p. 8 | nuovi riquadri `definizione` con testo originale e traduzione: `def:rischio-boehm`, `def:rischio-complessivo-pmbok`, `def:rischio-propensione-pmbok` (cap. 6); `def:modelli-qualifica`, `def:modelli-accettazione` (cap. 7, *qualification stage* / *acceptance stage*) |
| R5 Engineering Unit | 07, `sec:modelli-nasa` | `nasa-seh-2016` p. 181: «assuming that proper traceability has been exercised»; p. 124: «assuming proper traceability» | riquadro cita solo p. 124; variante del glossario (App. B, p. 181) dichiarata come per il breadboard |
| R6 ECSS Fase 0 | 06, insintesi | `ecss-m-st-10c` §4.4.3.2.2 p. 22: «Perform preliminary risk assessment.»; §4.1.6 p. 13: «regularly expanded … as the project matures» | «valutazione preliminare fra i compiti della Fase 0; si amplia via via che il progetto matura»; citazione + `§4.4.3.2.2, p.~22` |
| R7 data workshop | 06, `sec:rischio-spirale-2000` | `boehm-2000-spiral` frontespizio «February 9, 2000»; p. 1 «on February 9-11, 2000 at USC» | «workshop tenuto dal 9 all'11 febbraio 2000» `\cite[frontespizio; p.~1]` |
