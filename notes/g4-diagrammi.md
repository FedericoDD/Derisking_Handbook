# Log dei diagrammi di flusso — unità g4 (lancio B, fase 1)

Proprietario: g4 (capitoli 08–10). Avviato il 26/11/2026.
Regole: registro «Aggiornamento B» (§B.1–B.7), §0.2 (pagina stampata), §0.4 (insidie), A2.2
(citazioni brevi). Per ogni diagramma: una riga per **ogni** nodo e **ogni** freccia.
Esiti: **trova** = frase verificata con `python3 -I notes/tools/trova.py <chiave> "<regex>"`
(pagina stampata come stampata dallo strumento); **grep** = frase verificata con `grep -n` sul
`.txt` di una fonte HTML (riga indicata); **vista** = verificata sull'immagine della pagina
(`pdftoppm -r 110`, immagini in `build-tmp/g4/src/`). Opere protette (PMBOK 7, Leach,
Goldratt, ECSS, Ultralytics): al massimo due frasi per citazione. Le frecce che collegano due
nodi della stessa frase o della stessa sequenza numerata della fonte citano la frase che dà
l'ordine.

Compilazione privata: `build-tmp/g4/driver.tex` (capitoli 08–10) e `build-tmp/g4/prova.tex`
(solo le figure, per i controlli rapidi a vista). Immagini di controllo in `build-tmp/g4/png/`.

---

## FIG-08-01 — PMBOK 7: schedula predittiva e compressione

- File: `figures/08-schedula-pmbok.tex`; label `fig:pianif-schedula-pmbok`; inserita in
  `sec:pianif-pmbok`, sottoparagrafo «Schedula, compressione e dipendenze», con un rimando
  nel testo (`\cref{fig:pianif-schedula-pmbok}`).
- Fonte: `pmbok-7`, §2.4.2.3, pp. 135–137 (scarto 0). Tipo di enunciato: **linea guida**
  (raccomandazione), non requisito. Figura del PMBOK: la Fig. 2-16 (p. 136, «Fast Tracking
  Examples») è un esempio di rete, non il processo; non è stata usata né copiata. Ridisegno
  dal testo.
- Scelte: i quattro tipi di dipendenza sono dentro il nodo N9 (non quattro nodi separati),
  perché sono una classificazione e non passi; il dettaglio resta in
  `tab:pianif-dipendenze-pmbok`, richiamata in didascalia. La guida non dice che cosa
  avviene dopo la compressione: nessuna freccia in uscita da N10 e N11, e la didascalia lo
  dichiara.

| N. | Tipo | Fonte | §/pagina | Frase della fonte | Esito |
|---|---|---|---|---|---|
| N1 «Approccio predittivo» | pm inizio | pmbok-7 | §2.4.2.3, p. 135 | «Schedule planning can use predictive or adaptive approaches. Predictive approaches follow a stepwise process as follows:» | trova |
| N2 «Passo 1» | pm attivita | pmbok-7 | §2.4.2.3, p. 135 | «Step 1. Decompose the project scope into specific activities.» | trova |
| N3 «Passo 2» | pm attivita | pmbok-7 | §2.4.2.3, p. 135 | «Step 2. Sequence related activities.» | trova |
| N4 «Passo 3» | pm attivita | pmbok-7 | §2.4.2.3, p. 135 | «Step 3. Estimate the effort, duration, people, and physical resources required to complete the activities.» | trova |
| N5 «Passo 4» | pm attivita | pmbok-7 | §2.4.2.3, p. 135 | «Step 4. Allocate people and resources to the activities based on availability.» | trova |
| N6 «Passo 5» | pm attivita | pmbok-7 | §2.4.2.3, p. 135 | «Step 5. Adjust the sequence, estimates, and resources until an agreed-upon schedule is achieved.» | trova |
| N7 «Schedula concordata» | pm prodotto | pmbok-7 | §2.4.2.3, p. 135 | come N6 («…until an agreed-upon schedule is achieved.»); definizione: «A schedule is a model for executing the project's activities, including durations, dependencies, and other planning information.» | trova |
| N8 «Rispetta la data finale desiderata?» | pm decisione | pmbok-7 | §2.4.2.3, p. 135 | «If the schedule model does not meet the initial desired end date, schedule compression methods are applied.» | trova |
| N9 «Determinare la natura delle dipendenze…» | pm attivita | pmbok-7 | §2.4.2.3, p. 136 | «When compressing the schedule, it is important to determine the nature of the dependencies between activities. Some activities cannot be fast tracked due to the nature of the work—others can.» | trova |
| N9a *mandatory*: di solito non modificabile | testo in N9 | pmbok-7 | §2.4.2.3, p. 136 | «Mandatory dependency. A relationship that is contractually required or inherent in the nature of the work.» (segue: «This type of dependency usually cannot be modified.») | trova |
| N9b *discretionary*: forse modificabile | testo in N9 | pmbok-7 | §2.4.2.3, p. 136 | «Discretionary dependency. A relationship that is based on best practices or project preferences.» (segue: «This type of dependency may be modifiable.») | trova |
| N9c *external*: di solito non modificabile | testo in N9 | pmbok-7 | §2.4.2.3, p. 136 | «External dependency. A relationship between project activities and nonproject activities.» (segue: «This type of dependency usually cannot be modified.») | trova |
| N9d *internal*: forse modificabile | testo in N9 | pmbok-7 | §2.4.2.3, pp. 136–137 | «Internal dependency. A relationship between one or more project activities.» (p. 136); «This type of dependency may be modifiable.» (inizio di p. 137) | trova |
| N10 «*Crashing*…» | pm attivita | pmbok-7 | §2.4.2.3, p. 135 | «Crashing is a schedule compression method that seeks to shorten the duration for the least incremental cost. Crashing can include adding people to activities, working overtime, or paying to expedite deliveries.» | trova |
| N11 «*Fast tracking*…» | pm attivita | pmbok-7 | §2.4.2.3, p. 135 | «Fast tracking is a schedule compression method in which activities or tasks that are normally done in sequence are performed in parallel, at least for a portion of their duration. Fast tracking often entails applying leads and lags along a network path.» | trova |
| N12 «Nessuna compressione» | pm fine | pmbok-7 | §2.4.2.3, p. 135 | negazione della condizione di N8 («If the schedule model does not meet the initial desired end date, schedule compression methods are applied.»): se la data è rispettata la condizione non si verifica | trova (conseguenza logica della frase, non ipotesi) |
| F1 N1→N2 | pm freccia | pmbok-7 | §2.4.2.3, p. 135 | «Predictive approaches follow a stepwise process as follows:» | trova |
| F2 N2→N3, F3 N3→N4, F4 N4→N5, F5 N5→N6 | pm freccia | pmbok-7 | §2.4.2.3, p. 135 | ordine dei passi numerati 1–5 (frasi di N2–N6) | trova |
| F6 N6→N6 «finché la schedula non è concordata» | pm freccia ritorno | pmbok-7 | §2.4.2.3, p. 135 | «Step 5. Adjust the sequence, estimates, and resources until an agreed-upon schedule is achieved.» | trova |
| F7 N6→N7 | pm freccia | pmbok-7 | §2.4.2.3, p. 135 | come F6 | trova |
| F8 N7→N8 | pm freccia | pmbok-7 | §2.4.2.3, p. 135 | come N8 (la condizione riguarda «the schedule model») | trova |
| F9 N8→N9 «no» | pm freccia | pmbok-7 | §2.4.2.3, pp. 135–136 | frase di N8 + «When compressing the schedule, it is important to determine the nature of the dependencies between activities.» | trova |
| F10 N8→N12 «sì» | pm freccia | pmbok-7 | §2.4.2.3, p. 135 | come N12 | trova |
| F11 N9→N10, F12 N9→N11 | pm freccia | pmbok-7 | §2.4.2.3, pp. 135–136 | «If the schedule model does not meet the initial desired end date, schedule compression methods are applied.» (p. 135; due metodi: N10, N11) e frase di N9 (p. 136) | trova |

Controllo a vista: `build-tmp/g4/png/prova-1.png` (driver rapido) e pagina del driver
completo (vedi sotto, «Controllo finale»). Nessuna sovrapposizione, nessun overfull. Nodi
«ipotesi»: **0**. Marcatori: **0**.

---

## FIG-08-02 — CCPM: costruzione del piano e gestione dei buffer

- File: `figures/08-ccpm.tex`; label `fig:pianif-ccpm`; inserita in `sec:pianif-ccpm`,
  sottoparagrafo «La gestione dei buffer», con un rimando nel testo
  (`\cref{fig:pianif-ccpm}`). **Sotto-diagrammi** (a) costruzione del piano e (b) gestione
  dei buffer, collegati dal connettore 1.
- Fonti: `leach-1999-ccpm` (pagina stampata = PDF − 1; **secondaria su Goldratt**, dichiarato
  in didascalia), pp. 3–4, 6–13; Fig. 9 e Fig. 10 (p. 12) lette **a vista**
  (`build-tmp/g4/src/leach-13.png`): la Fig. 9 è una griglia d'esempio (PB, CCFB-1, CCFB-2
  con «No Action», «Plan», «Act» nei terzi 0/3–3/3), la Fig. 10 un grafico della
  penetrazione nel tempo con la fascia rossa fra 2/3 e 1. Nessuna delle due è un diagramma
  di flusso: il processo è ricostruito dal testo. `goldratt-1997-cc` (romanzo, dialoghi) solo
  in didascalia, come riscontro narrativo; nessun nodo del diagramma è tratto dal romanzo.
- Scelte: (a) segue l'ordine dell'esposizione di Leach, che dichiara di seguire i passi di
  focalizzazione (p. 3, p. 4); le parole *Identify*, *Exploit*, *Subordinate*, *Elevate* sono
  i titoli dei paragrafi di Leach. Il paragrafo «Elevate Date Driven Performance» (pp. 8–10)
  descrive un atteggiamento di gestione (non criticare chi supera la stima), non un passo
  del piano: non è un nodo; è già nel testo del capitolo. La frase che separa i due
  sotto-diagrammi è «Exploit the Plan Using Buffer Management» (p. 11). In (b) l'aggiornamento
  dei buffer (chiedere i giorni mancanti) e il monitoraggio sono un solo nodo, perché Leach
  non ne dà l'ordine.
- Frasi spezzate dal testo della Fig. 9 nel `.flow.txt` (p. 12): verificate **a vista**
  sull'immagine della pagina.

| N. | Tipo | Fonte | §/pagina | Frase della fonte | Esito |
|---|---|---|---|---|---|
| A0 «Passi di focalizzazione della TOC» | pm inizio | leach-1999-ccpm | p. 3; p. 4 | «The following discussion follows the focusing steps.» (p. 3); «The next step follows the five focusing steps to develop and use CCPM.» (p. 4) | trova |
| A1 «*Identify*: catena critica, con dipendenze logiche e di risorsa» | pm attivita | leach-1999-ccpm | p. 3 (titolo «Identify the Project Constraint»); p. 4 | «Thus, the critical chain includes the resource dependencies that define the overall longest path (constraint) of the project. The method resolves all resource constraints while determining the project critical chain.» | trova |
| A2 «*Exploit*: stime delle attività al 50 %» | pm attivita | leach-1999-ccpm | p. 6 (titolo «Exploit Project Activity Estimates»); p. 7 | «CCPM seeks to use best estimate, or 50% probable, individual activity time estimates.» | trova |
| A3 «*Exploit*: buffer di progetto aggregato alla fine della catena critica» | pm attivita | leach-1999-ccpm | p. 7 (titolo «Exploit Statistical Laws Governing Common Cause Variation»); p. 11 | «CCPM exploits the statistical law of aggregation by protecting the project from common cause uncertainty of the individual activities in an activity path with buffers at the end of the path.» (p. 7); «CCPM uses 50% probability activity duration estimates and an aggregated project buffer to deliver the project on time.» (p. 11) | trova |
| A4 «*Subordinate*: buffer di alimentazione dove una catena alimenta la catena critica» | pm attivita | leach-1999-ccpm | p. 7 (titolo «Subordinate Merging Paths»); p. 8; p. 11 | «CCPM protects the critical chain from potential delays by subordinating critical chain feeding paths; placing an aggregated Feeding Buffer on each path that feeds the critical chain.» (p. 8); «Inserting CCFBs where each activity chain feeds the Critical Chain (including the entry to the Project Buffer) immunizes the Critical Chain from delay in these feeding paths.» (p. 11) | trova |
| A5 «*Elevate*: eliminare il multitasking (100 % sull'attività)» | pm attivita | leach-1999-ccpm | p. 10 (titolo «Elevate Activity Performance by Eliminating Multitasking») | «CCPM seeks to eliminate this type of multi-tasking by eliciting 100% focus on the project activity at hand by all resources supporting the project. Thus, eliminating 'fractional head counts' is a primary consideration in planning a critical chain project.» | trova |
| A6 «*Exploit*: inizio al più tardi (*late start*) per tutte le attività» | pm attivita | leach-1999-ccpm | p. 10 (titolo «Early Start vs. Late Finish (Exploit)»); p. 11 | «CCPM uses late start for all project activities.» | trova |
| P1 «Piano: date solo per l'inizio delle catene e la fine del buffer di progetto» | pm prodotto | leach-1999-ccpm | p. 9 | «Critical Chain Project plans only provide dates for the start of activity chains and the end of the project buffer.» | trova |
| Didascalia (a): dimensionamento dei buffer | testo | leach-1999-ccpm | p. 12 | «You size the buffers based on the length of the activity chain they protect. Buffer sizing uses the uncertainty in the duration of the Critical Chain activities to size the Project Buffer.» | trova |
| C1 connettore «1» (fine di (a), inizio di (b)) | pm connettore | leach-1999-ccpm | p. 11 | titolo «Exploit the Plan Using Buffer Management» (il piano costruito si gestisce con i buffer) | trova |
| B1 «Monitorare buffer di progetto e ogni buffer di alimentazione, chiedendo i giorni mancanti…» | pm attivita | leach-1999-ccpm | p. 12 | «Project teams monitor the Project Buffer (PB) and each Critical Chain Feeding Buffer (CCFB) at the appropriate time intervals for the project, usually weekly but at least monthly.»; «Project Managers update the buffers as often as they need by simply asking each of the performing activities how many days they estimate to the completion of their activity.» | vista (la prima frase è spezzata dal testo della Fig. 9 nel `.flow.txt`); trova (la seconda) |
| D1 «Penetrazione del buffer?» | pm decisione | leach-1999-ccpm | p. 12 | «CCPM sets explicit action levels for decisions. The decision levels are in terms of the buffer size, measured in days:» | trova |
| B3 «Nessuna azione» | pm attivita | leach-1999-ccpm | p. 12 | «Within the first third of the buffer: no action.» | trova |
| B4 «Valutare il problema e pianificare azioni per accelerare e recuperare il buffer» | pm attivita | leach-1999-ccpm | p. 12 | «Penetrate the middle third of the buffer: assess the problem and plan for action.»; «If extended durations penetrate the buffer between 1/3 and 2/3, the project team should plan actions for that chain to accelerate the current or future tasks and recover the buffer.» | trova (prima); vista (seconda, spezzata dalla Fig. 9) |
| B5 «Avviare l'azione pianificata» | pm attivita | leach-1999-ccpm | p. 12 | «Penetrate the third third: initiate action.»; «If the activity performance penetrates the buffer by more than 2/3 of the buffer size, the project team should take the planned action.» | trova (prima); vista (seconda: `trova.py` NON TROVATO perché la frase è spezzata dalla didascalia della Fig. 9) |
| B6 «Catene lunghe: tracciare la penetrazione nel tempo come carta di controllo» | pm attivita | leach-1999-ccpm | p. 13; Fig. 10, p. 12 | «An enhancement in the use of the buffer for long critical chains is to plot trends for buffer utilization. The buffer measure then becomes, in essence, a control chart and can use similar rules.» (p. 13) | trova |
| D2 «Zona rossa o 4 punti in tendenza?» | pm decisione | leach-1999-ccpm | p. 13; Fig. 10, p. 12 | «That is, any penetration of the red zone requires action. Four points trending successively in one direction require action.» (p. 13); zona rossa = fascia fra 2/3 e 1 nella Fig. 10 | trova; vista (Fig. 10) |
| Didascalia (b): validità per tutti i buffer; frequenza minima | testo | leach-1999-ccpm | p. 12 | «These measure apply to both the Project Buffer and the Critical Chain Feeding buffers.»; «For this tool to be fully useful, the buffer monitoring time must be at least as frequent as one third of the total buffer time.» | trova (prima); vista (seconda, spezzata dalla Fig. 9) |
| Didascalia: riscontro nel romanzo, buffer di progetto | testo | goldratt-1997-cc | p. 65 | «We put all the safety at the end of the critical path. Stripping the time estimates of each step frees up sufficient time to create a 'project buffer.'» (battuta del narratore) | trova |
| Didascalia: riscontro nel romanzo, buffer di alimentazione | testo | goldratt-1997-cc | p. 67 | «For each feeding path they decide to cut the original time estimates of the steps in half and use half of the trimmed lead time as a 'feeding buffer.'» (narrazione) | trova |
| Didascalia: riscontro nel romanzo, rapporto quotidiano | testo | goldratt-1997-cc | p. 69 | «Fred, can you monitor all the buffers, not just the project buffer?» / «I'll give you a daily report.» (dialogo fra personaggi) | trova |
| F1 A0→A1 | pm freccia | leach-1999-ccpm | p. 3 | «The following discussion follows the focusing steps.» (il primo paragrafo è «Identify the Project Constraint») | trova |
| F2 A1→A2, F3 A2→A3, F4 A3→A4, F5 A4→A5, F6 A5→A6 | pm freccia | leach-1999-ccpm | pp. 3–11 | ordine dei titoli dei paragrafi di Leach (Identify p. 3; Exploit Project Activity Estimates p. 6; Exploit Statistical Laws p. 7; Subordinate Merging Paths p. 7; Elevate … Multitasking p. 10; Early Start vs. Late Finish (Exploit) p. 10), con la frase di A0 | trova |
| F7 A6→P1 | pm freccia | leach-1999-ccpm | p. 11 | titolo «Critical Chain Plan Summary» dopo i paragrafi A1–A6; frase di P1 (p. 9) | trova |
| F8 P1→C1, F9 C1→B1 | pm freccia | leach-1999-ccpm | p. 11 | titolo «Exploit the Plan Using Buffer Management» | trova |
| F10 B1→D1 | pm freccia | leach-1999-ccpm | p. 12 | frase di D1 | trova |
| F11 D1→B3 «negativa o entro 1/3» | pm freccia | leach-1999-ccpm | p. 12 | «If the buffers are negative (i.e., latest activity on the chain is early relative to schedule date) or less than one third of the total buffer late (e.g., less than 10 days if the total buffer is 30 days), you do not need to take action.» | vista (spezzata dalla Fig. 9); trova (coda «you do not need to take action.») |
| F12 D1→B4 «fra 1/3 e 2/3» | pm freccia | leach-1999-ccpm | p. 12 | frase di B4 | vista |
| F13 D1→B5 «oltre 2/3» | pm freccia | leach-1999-ccpm | p. 12 | frase di B5 | vista |
| F14 B1→B6 | pm freccia | leach-1999-ccpm | p. 13 | frase di B6 («An enhancement in the use of the buffer…»: miglioramento dello stesso monitoraggio) | trova |
| F15 B6→D2 | pm freccia | leach-1999-ccpm | p. 13 | «The buffer measure then becomes, in essence, a control chart and can use similar rules.» | trova |
| F16 D2→B5 «sì» | pm freccia | leach-1999-ccpm | p. 13 | frase di D2 («…requires action.», «…require action.») | trova |
| F17 D2→B6 «no: si continua a tracciare» | pm freccia ritorno | leach-1999-ccpm | p. 13; Fig. 10, p. 12 | «An enhancement in the use of the buffer for long critical chains is to plot trends for buffer utilization.» (tracciare l'andamento nel tempo, Fig. 10: punti successivi) | trova; vista |
| F18 B3, B4, B5 → B1 «controllo successivo: di solito settimanale, almeno mensile» | pm freccia ritorno | leach-1999-ccpm | p. 12 | «Project teams monitor the Project Buffer (PB) and each Critical Chain Feeding Buffer (CCFB) at the appropriate time intervals for the project, usually weekly but at least monthly.» | vista |

Controllo a vista: `build-tmp/g4/png/prova-2.png` (driver rapido). Nessuna sovrapposizione,
nessun overfull. Nodi «ipotesi»: **0**. Marcatori: **0**.
