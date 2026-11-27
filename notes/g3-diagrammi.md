# Log dei diagrammi di processo del gruppo g3 (cap. 06–07), lancio B, fase 1

Proprietario: g3. Avvio: 26/11/2026. Regole: registro «Aggiornamento B» (§B.1–B.7),
«Aggiornamento 2», §0.1–0.4; `notes/processi.md` (FIG-06-01…FIG-06-06, FIG-07-01, FIG-07-02).
Stato e ripresa: `notes/stato-g3.md`.

Convenzioni del log:
- una riga per ogni nodo (N…) e per ogni freccia (F…); «tipo» = stile `pm` usato;
- «frase della fonte» = frase completa (fonti USA di pubblico dominio: anche più frasi; opere
  protette: al massimo due frasi). Per le etichette lette in una figura si riporta il testo
  dell'elemento fra «» con l'indicazione «(etichetta di figura, a vista)» e, quando il testo
  lo descrive, la frase completa del testo;
- «esito»: `trova` = verificata con `python3 -I notes/tools/trova.py`; `a vista` = letta
  sull'immagine (pdftoppm -r 110, `build-tmp/g3/src-*.png` o `notes/sources/boehm-1986-spiral-pagine/`);
  `derivata` = elemento che discende direttamente dalla frase citata (spiegato);
  `ipotesi` = non detto dalla fonte (stile `pm ipotesi` e marcatore \TBC).
- pagine: pagina stampata (registro §0.2); fra parentesi la pagina PDF quando utile.

---

## FIG-06-01 — NASA: gestione del rischio tecnico (RIDM e CRM)

File: `figures/06-processo-nasa.tex` (due ambienti `figure`, il secondo con `\ContinuedFloat`).
Label: `fig:rischio-processo-nasa`. Inserita in `chapters/06-sviluppo-guidato-rischio.tex`,
`\subsection{Il processo di gestione del rischio tecnico}` (`sec:rischio-nasa`), dopo l'elenco
dei sette passi, con una frase di rimando (`\cref`).
Fonte: `nasa-seh-2016` (pubblico dominio, USA). Figure lette a vista: Fig. 6.4-3 (PDF 151,
`build-tmp/g3/src-nasa-151.png`), Fig. 6.4-4 (PDF 152, `build-tmp/g3/src-nasa-152.png`).
Testo: `notes/sources/nasa-seh-2016.flow.txt`, PDF 151–153.

Frase che attesta il processo (§6.4.1, p. 141, trova): «FIGURE 6.4-3 provides a typical flow
diagram for the Risk Management Process and identifies typical inputs, activities, and outputs
to consider in addressing risk management.»

Struttura: (a) Fig. 6.4-3 ridisegnata e tradotta (7 attività in un riquadro, 4 ingressi con
provenienza, 3 uscite con destinazione, più i 2 «additional inputs» del testo); (b) Fig. 6.4-4
ridisegnata; (c) dettaglio dei passi 4–6 dal testo (§6.4.1.2.4–6.4.1.2.6, p. 143), unito ad (a)
dal connettore 1. Nella Fig. 6.4-3 le frecce di ingresso e di uscita toccano il riquadro delle
attività, non una singola attività: il ridisegno fa lo stesso.

### (a) Fig. 6.4-3

| n. | tipo | fonte | §/pagina | frase della fonte | esito |
|---|---|---|---|---|---|
| N1 | pm attivita | nasa-seh-2016 | Fig. 6.4-3, p. 141; §6.4.1.2.1, p. 142 | «Prepare a strategy to conduct technical risk management» (etichetta di figura, a vista). «This strategy would include documenting how the program/project risk management plan (as developed during the Technical Planning Process) will be implemented, identifying any additional technical risk sources and categories not captured in the plan, identifying what will trigger actions and how these activities will be communicated to the internal and external teams.» | a vista + trova |
| N2 | pm attivita | nasa-seh-2016 | Fig. 6.4-3, p. 141; §6.4.1.2.2, p. 142 | «Identify technical risks» (etichetta, a vista). «On a continuing basis, the technical team will identify technical risks including their source, analyze the potential consequence and likelihood of the risks occurring, and prepare clear risk statements for entry into the program/project risk management system.» | a vista + trova |
| N3 | pm attivita | nasa-seh-2016 | Fig. 6.4-3, p. 141 | «Conduct technical risk assessment» (etichetta, a vista). Il §6.4.1.2.3 (p. 142) ha questo titolo ma il suo testo tratta RIDM e CRM (vedi (b)) | a vista |
| N4 | pm attivita | nasa-seh-2016 | Fig. 6.4-3, p. 141; §6.4.1.2.4, p. 143 | «Prepare for technical risk mitigation» (etichetta, a vista). Dettaglio in (c), N-c2 | a vista + trova |
| N5 | pm attivita | nasa-seh-2016 | Fig. 6.4-3, p. 141; §6.4.1.2.5, p. 143 | «Monitor the status of each technical risk periodically» (etichetta, a vista). «Risk status will need to be monitored periodically at a frequency identified in the risk plan.» | a vista + trova |
| N6 | pm attivita | nasa-seh-2016 | Fig. 6.4-3, p. 141; §6.4.1.2.6, p. 143 | «Implement technical risk mitigation and contingency action plans as triggered» (etichetta, a vista). «When the applicable thresholds are triggered, the technical risk mitigation and contingency action plans are implemented.» | a vista + trova |
| N7 | pm attivita | nasa-seh-2016 | Fig. 6.4-3, p. 141; §6.4.1.2.7, p. 143 | «Capture work products from technical risk management activities» (etichetta, a vista). «Work products include the strategy and procedures for conducting technical risk management; the rationale for decisions made; assumptions made in prioritizing, handling, and reporting technical risks and action plan effectiveness; actions taken to correct action plan implementation anomalies; and lessons learned.» | a vista + trova |
| N8 | riquadro (draw) | nasa-seh-2016 | Fig. 6.4-3, p. 141 | riquadro che racchiude le sette attività (a vista); le frecce di ingresso e uscita lo toccano | a vista |
| N9 | pm prodotto (ingresso) | nasa-seh-2016 | Fig. 6.4-3, p. 141; §6.4.1.1, p. 141 | «From project» / «Project Risk Management Plan» (etichette, a vista). «Project Risk Management Plan: The Risk Management Plan is developed under the Technical Planning Process and defines how risk will be identified, mitigated, monitored, and controlled within the project.» | a vista + trova |
| N10 | pm prodotto (ingresso) | nasa-seh-2016 | Fig. 6.4-3, p. 141; §6.4.1.1, p. 141 | «From project and all technical processes» / «Technical Risk Issues» (a vista). «Technical Risk Issues: These will be the technical issues identified as the project progresses that pose a risk to the successful accomplishment of the project mission/goals.» | a vista + trova |
| N11 | pm prodotto (ingresso) | nasa-seh-2016 | Fig. 6.4-3, p. 141; §6.4.1.1, p. 141 | «From Technical Assessment and Decision Analysis Processes» / «Technical Risk Status Measurements» (a vista). «Technical Risk Status Measurements: These are any measures that are established that help to monitor and report the status of project technical risks.» | a vista + trova |
| N12 | pm prodotto (ingresso) | nasa-seh-2016 | Fig. 6.4-3, p. 141; §6.4.1.1, p. 142 | «From project and Technical Assessment Process» / «Technical Risk Reporting Requirements» (a vista). «Technical Risk Reporting Requirements: Includes requirements of how technical risks will be reported, how often, and to whom.» | a vista + trova |
| N13 | pm prodotto (uscita) | nasa-seh-2016 | Fig. 6.4-3, p. 141; §6.4.1.3, p. 143 | «To Technical Planning Process» / «Technical Risk Mitigation and/or Contingency Actions» (a vista). «Technical Risk Mitigation and/or Contingency Actions: Actions taken to mitigate identified risks or contingency actions taken in case risks are realized.» | a vista + trova |
| N14 | pm prodotto (uscita) | nasa-seh-2016 | Fig. 6.4-3, p. 141; §6.4.1.3, p. 143 | «To project and Technical Data Management Process» / «Technical Risk Reports» (a vista). «Technical Risk Reports: Reports of the technical risk policies, status, remaining residual risks, actions taken, etc. Output at the agreed-to frequency and recipients.» | a vista + trova |
| N15 | pm prodotto (uscita) | nasa-seh-2016 | Fig. 6.4-3, p. 141; §6.4.1.3, p. 143 | «To Technical Data Management Process» / «Work Products of Technical Risk Management» (a vista). «Work Products: Includes the procedures for conducting technical risk management; rationale for decisions made; selected decision alternatives; assumptions made in prioritizing, handling, and reporting technical risks; and lessons learned.» | a vista + trova |
| N16 | pm prodotto (ingresso aggiuntivo) | nasa-seh-2016 | §6.4.1.1, p. 142 | «Additional inputs that may be useful:» (intestazione dell'elenco). «Other Plans and Policies: Systems Engineering Management Plan, form of technical data products, and policy input to metrics and thresholds.» | trova |
| N17 | pm prodotto (ingresso aggiuntivo) | nasa-seh-2016 | §6.4.1.1, p. 142 | «Technical Inputs: Stakeholder expectations, concept of operations, imposed constraints, tracked observables, current program baseline, performance requirements, and relevant experience data.» | trova |
| N18 | pm connettore 1 | — | — | rimando grafico al dettaglio (c) dei passi 4–6; nessun contenuto | derivata (convenzione grafica, legenda) |
| F1–F6 | pm freccia | nasa-seh-2016 | Fig. 6.4-3, p. 141 | sei frecce verticali N1→N2→…→N7 (a vista: una freccia fra ogni coppia di riquadri consecutivi) | a vista |
| F7–F10 | pm freccia | nasa-seh-2016 | Fig. 6.4-3, p. 141 | N9, N10, N11, N12 → riquadro N8 (a vista: frecce dal documento di ingresso al riquadro) | a vista |
| F11–F13 | pm freccia | nasa-seh-2016 | Fig. 6.4-3, p. 141 | riquadro N8 → N13, N14, N15 (a vista: frecce dal riquadro al documento di uscita) | a vista |
| F14–F15 | pm freccia | nasa-seh-2016 | §6.4.1.1, p. 142 | N16, N17 → riquadro N8. «Additional inputs that may be useful:» — sono ingressi del processo come gli altri; nella Fig. 6.4-3 non compaiono, perciò sono disegnati sotto il riquadro e la didascalia ne cita la pagina | derivata (dal testo) |
| F16 | linea al connettore | — | — | N4 → connettore 1 (rimando a (c), che dettaglia i passi 4–6) | derivata (convenzione grafica) |

### (b) Fig. 6.4-4

| n. | tipo | fonte | §/pagina | frase della fonte | esito |
|---|---|---|---|---|---|
| N19 | riquadro con titolo «RM ≡ RIDM + CRM» | nasa-seh-2016 | Fig. 6.4-4, p. 142 | «RM ≡ RIDM + CRM» (testo della figura, a vista). «In the past, RM was considered equivalent to the CRM process; now, RM is defined as comprising both the RIDM and CRM processes, which work together to assure proactive risk management as NASA programs and projects are conceived, developed, and executed.» | a vista + trova |
| N20 | pm attivita (RIDM) | nasa-seh-2016 | §6.4.1.2.3, p. 142 | «RIDM is intended to inform direction-setting systems engineering (SE) decisions (e.g., design decisions) through better use of risk and uncertainty information in selecting alternatives and establishing baseline performance requirements (for additional RIDM technical information, guidance, and process description, see NASA/SP-2010-576 Version 1, NASA Risk-Informed Decision Making Handbook).» | trova |
| N21 | pm attivita (CRM) | nasa-seh-2016 | §6.4.1.2.3, p. 142 | «CRM is then used to manage risks over the course of the development and implementation phases of the life cycle to assure that requirements related to safety, technical, cost, and schedule are met.» | trova |
| F17–F18 | pm freccia (curve, versi opposti) | nasa-seh-2016 | Fig. 6.4-4, p. 142 | due frecce curve in versi opposti attorno all'uguaglianza (a vista); la didascalia della figura: «Risk Management as the Interaction of Risk-Informed Decision Making and Continuous Risk Management (Source: NASA/SP-2011-3422)» (titolo di figura). Nel ridisegno le frecce collegano i due riquadri RIDM e CRM, che nella figura sono solo sigle | a vista |

### (c) Passi 4–6 dal testo (§6.4.1.2.4–6.4.1.2.6, p. 143)

| n. | tipo | fonte | §/pagina | frase della fonte | esito |
|---|---|---|---|---|---|
| N22 | pm connettore 1 | — | — | rimando al passo 4 di (a) | derivata (convenzione grafica) |
| N23 | pm attivita | nasa-seh-2016 | §6.4.1.2.4, p. 143 | «This includes selecting the risks that will be mitigated and more closely monitored, identifying the risk level or threshold that will trigger a risk mitigation action plan, and identifying for each risk which stakeholders will need to be informed that a mitigation/contingency action is determined as well as which organizations will need to become involved to perform the mitigation/contingency action.» | trova |
| N24 | pm attivita | nasa-seh-2016 | §6.4.1.2.5, p. 143 | «Risk status will need to be monitored periodically at a frequency identified in the risk plan.» | trova |
| N25 | pm prodotto | nasa-seh-2016 | §6.4.1.2.5, p. 143 | «Reports of the status are made to the appropriate program/project management or board for communication and for decisions whether to trigger a mitigation action early.» | trova |
| N26 | pm gate | nasa-seh-2016 | §6.4.1.2.5, p. 143 | «Risk status will also be reported at most life cycle reviews.» | trova |
| N27 | pm decisione «Soglia di attivazione raggiunta?» | nasa-seh-2016 | §6.4.1.2.6, p. 143 | «When the applicable thresholds are triggered, the technical risk mitigation and contingency action plans are implemented.» | trova |
| N28 | pm decisione «La direzione o il board decide di attivare in anticipo?» | nasa-seh-2016 | §6.4.1.2.5, p. 143 | «Reports of the status are made to the appropriate program/project management or board for communication and for decisions whether to trigger a mitigation action early.» Collocata sul ramo «no» di N27: «early» significa prima che la soglia scatti | trova; posizione derivata |
| N29 | pm attivita | nasa-seh-2016 | §6.4.1.2.6, p. 143 | «When the applicable thresholds are triggered, the technical risk mitigation and contingency action plans are implemented.» «This includes monitoring the results of the action plan implementation and modifying them as necessary, continuing the mitigation until the residual risk and/or consequence impacts are acceptable, and communicating the actions and results to the identified stakeholders.» | trova |
| N30 | pm prodotto | nasa-seh-2016 | §6.4.1.2.6, p. 143 | «Action plan reports are prepared and results reported at appropriate boards and at life cycle reviews.» | trova |
| N31 | pm gate | nasa-seh-2016 | §6.4.1.2.6, p. 143 | stessa frase di N30 («…reported at appropriate boards and at life cycle reviews.») | trova |
| N32 | pm attivita | nasa-seh-2016 | §6.4.1.2.6, p. 143 | stessa frase di N29, prima parte: «This includes monitoring the results of the action plan implementation and modifying them as necessary, …» (frase completa in N29) | trova |
| N33 | pm decisione «Rischio residuo e/o impatti accettabili?» | nasa-seh-2016 | §6.4.1.2.6, p. 143 | frase di N29: «…continuing the mitigation until the residual risk and/or consequence impacts are acceptable…» | trova |
| N34 | pm fine «Mitigazione conclusa» | nasa-seh-2016 | §6.4.1.2.6, p. 143 | frase di N29: la mitigazione continua «until» il rischio residuo è accettabile, quindi termina quando lo è; il SEH non dice che cosa segue | derivata |
| F19 | pm freccia | — | — | connettore 1 → N23 | derivata (convenzione) |
| F20 | pm freccia | nasa-seh-2016 | Fig. 6.4-3, p. 141 | N23 → N24 (stessa sequenza dei passi 4 e 5 di (a)) | a vista |
| F21 | pm freccia | nasa-seh-2016 | §6.4.1.2.5, p. 143 | N24 → N25: frase di N25 | trova |
| F22 | pm freccia | nasa-seh-2016 | §6.4.1.2.5, p. 143 | N25 → N26: frase di N26 | trova |
| F23 | pm freccia | nasa-seh-2016 | §6.4.1.2.5–6, p. 143 | N24 → N27: il monitoraggio confronta lo stato con le soglie: «Risks that are approaching the trigger thresholds will be monitored on a more frequent basis.» | trova |
| F24 | pm freccia «sì» | nasa-seh-2016 | §6.4.1.2.6, p. 143 | N27 → N29: frase di N27 | trova |
| F25 | pm freccia «no» | nasa-seh-2016 | §6.4.1.2.5, p. 143 | N27 → N28: frase di N28 | trova; posizione derivata |
| F26 | pm freccia «sì» | nasa-seh-2016 | §6.4.1.2.5, p. 143 | N28 → N29: decisione di attivare in anticipo, frase di N28 | trova |
| F27 | pm freccia ritorno «no: più spesso se vicino alla soglia» | nasa-seh-2016 | §6.4.1.2.5, p. 143 | N28 → N24. «Risk status will need to be monitored periodically at a frequency identified in the risk plan.» «Risks that are approaching the trigger thresholds will be monitored on a more frequent basis.» | trova |
| F28 | pm freccia | nasa-seh-2016 | §6.4.1.2.6, p. 143 | N29 → N30: frase di N30 | trova |
| F29 | pm freccia | nasa-seh-2016 | §6.4.1.2.6, p. 143 | N30 → N31: frase di N30 | trova |
| F30 | pm freccia | nasa-seh-2016 | §6.4.1.2.6, p. 143 | N29 → N32: frase di N29 («This includes monitoring the results…») | trova |
| F31 | pm freccia | nasa-seh-2016 | §6.4.1.2.6, p. 143 | N32 → N33: frase di N29 («…continuing the mitigation until…») | trova |
| F32 | pm freccia «sì» | nasa-seh-2016 | §6.4.1.2.6, p. 143 | N33 → N34: frase di N29 | derivata |
| F33 | pm freccia ritorno «no: continuare la mitigazione» | nasa-seh-2016 | §6.4.1.2.6, p. 143 | N33 → N32: frase di N29 («…modifying them as necessary, continuing the mitigation until…») | trova |

Conteggio: (a) 18 nodi + 16 frecce = 34; (b) 3 nodi + 2 frecce = 5; (c) 13 nodi + 15 frecce
= 28. Totale 67 elementi (le righe F1–F6, F7–F10, F11–F13, F14–F15, F17–F18 raggruppano frecce
dello stesso tipo, tutte verificate a vista o con trova). Ipotesi: 0.

Controllo a vista del PDF privato: `build-tmp/g3/png/f0601-09.png` (parti a, b) e
`f0601-10.png` (parte c), pagine 9–10 di `build-tmp/g3/driver.pdf`: nessuna sovrapposizione,
frecce leggibili, testo intero; nessun overfull. Tre iterazioni di correzione (uscite troppo
vicine al riquadro; etichette dei ritorni sopra i nodi; connettore spostato dal passo 5 al passo 4
per coerenza con (c)).
