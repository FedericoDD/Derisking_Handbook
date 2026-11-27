# Log dei diagrammi di processo — unità g1 (cap. 02–03), lancio B, fase 1

Proprietario: g1. Data: 26/11/2026. Regole: registro «Aggiornamento B» (§B.1–B.7), A2.2, §0.2,
§0.4; inventario `notes/processi.md` (FIG-03-01…FIG-03-05). Pagine = pagina stampata.
Esiti: «trova» = frase verificata con `notes/tools/trova.py` (pagina PDF − scarto = pagina
stampata); «a vista» = letta sull'immagine della pagina del PDF originale rasterizzata con
`pdftoppm` (immagini di lavoro in `build-tmp/g1/src/`). Le frasi delle opere protette (PMBOK 7,
ECSS) sono al massimo due per riga; per la NASA (pubblico dominio) anche più frasi.
Il cap. 02 non ha processi assegnati (registro §B.7; `notes/processi.md` §3, rimedi VUCA scartati).

Tipi: `inizio`, `fine`, `attività`, `decisione`, `prodotto`, `gate`, `etichetta`, `connettore`,
`freccia`, `ritorno` = stili `pm ...` di `style/pmdoc.sty`. «Linea di confine» = linea verticale
sottile (`guideframe`) che ripete le colonne delle fasi della figura originale, senza contenuto.

---

## FIG-03-01 — NASA: ciclo di vita, KDP e decisione go/no-go

- File: `figures/03-kdp-nasa.tex`; label `fig:ciclo-kdp-nasa`; inserita in `sec:ciclo-kdp`
  (dopo il paragrafo sui KDP indicati con le lettere A–F), un rimando `\cref` nello stesso paragrafo.
- Fonte: `nasa-seh-2016`, §3.0, p. 17 (testo) e Fig. 3.0-1, p. 18 (PDF 28), letta a vista a 110,
  220, 300 e 400 dpi (`build-tmp/g1/src/nasa-028.png`, `nasaL-028.png`, `nasaR-028.png`,
  `nasaRF-028.png`, `nasaRE-028.png`); riquadro della Fase E, §3.8, p. 32 (PLAR, DR, PFAR).
- Sotto-diagrammi: (a) *Formulation* (Pre-Phase A, A, B; KDP A–C); (b) *Implementation*
  (C–F; KDP D–F; ri-voli); (c) decisione a ogni KDP. Connettori: 1 = da (a) a (b); 2 = rientro
  dei ri-voli nella Fase B. Figura su pagina intera (`[p]`).

| n. | tipo | fonte | §/pagina | frase della fonte (completa) | esito |
|---|---|---|---|---|---|
| N01 «Riconoscimento di un bisogno o scoperta di un'opportunità» | inizio | nasa-seh-2016 | §3.0, p. 17 | «All systems start with the recognition of a need or the discovery of an opportunity and proceed through various stages of development to the end of the project.» | trova |
| N02 Pre-Phase A, *Concept Studies* | attività (fase) | nasa-seh-2016 | §3.0, p. 18; Fig. 3.0-1, p. 18 | «For space flight systems projects, the NASA life cycle phases of Formulation and Implementation divide into the following seven incremental pieces.» Elenco: «Pre-Phase A: Concept Studies». Colonna della figura: «Pre-Phase A: Concept Studies». | trova + a vista |
| N03 KDP A | gate | nasa-seh-2016 | Fig. 3.0-1, p. 18; §3.0, p. 17 | Figura, riga «Project Life-Cycle Gates, Documents, and Major Events»: «KDP A» sul confine Pre-Phase A / Phase A. Testo: «KDPs are the events at which the decision authority determines the readiness of a program/project to progress to the next phase of the life cycle (or to the next KDP).» | a vista + trova |
| N04 Phase A, *Concept and Technology Development* | attività (fase) | nasa-seh-2016 | §3.0, p. 18; Fig. 3.0-1 | Elenco: «Phase A: Concept and Technology Development». | trova + a vista |
| N05 KDP B | gate | nasa-seh-2016 | Fig. 3.0-1 | «KDP B» sul confine Phase A / Phase B. | a vista |
| N06 Phase B, *Preliminary Design and Technology Completion* | attività (fase) | nasa-seh-2016 | §3.0, p. 18; Fig. 3.0-1 | Elenco: «Phase B: Preliminary Design and Technology Completion». | trova + a vista |
| N07 KDP C | gate | nasa-seh-2016 | Fig. 3.0-1 | «KDP C» sul confine Phase B / Phase C. | a vista |
| N08 connettore 1 (uscita da (a)) | connettore | — | — | Rimando grafico verso (b): continua la sequenza delle fasi della figura (KDP C → Phase C). | regola §B.6 |
| N09 «Approval for Formulation» | etichetta | nasa-seh-2016 | Fig. 3.0-1 | Bandiera «Approval for Formulation» sopra il confine Pre-Phase A / Phase A, in corrispondenza di KDP A. | a vista |
| N10 «Approval for Implementation» | etichetta | nasa-seh-2016 | Fig. 3.0-1 | Bandiera «Approval for Implementation» sopra il confine Phase B / Phase C, in corrispondenza di KDP C. | a vista |
| N11 connettore 2 (ingresso in (a)) | connettore | nasa-seh-2016 | Fig. 3.0-1 | Arriva dal rientro dei ri-voli (N38): nella figura due frecce del rientro puntano verso l'alto nella colonna della Phase B (subito dopo il confine A/B e a metà della fase). | a vista |
| N12 «FAD, FA; Preliminary Project Requirements» | prodotto | nasa-seh-2016 | Fig. 3.0-1 (riga dei documenti; elenco degli acronimi) | Triangoli «FAD», «FA» e «Preliminary Project Requirements» alla fine della Pre-Phase A, a ridosso di KDP A. Acronimi: «FA – Formulation Agreement», «FAD – Formulation Authorization Document». | a vista + trova |
| N13 «Preliminary Project Plan» | prodotto | nasa-seh-2016 | Fig. 3.0-1 | Triangolo «Preliminary Project Plan» alla fine della Phase A. | a vista |
| N14 «Baseline Project Plan» | prodotto | nasa-seh-2016 | Fig. 3.0-1 | Triangolo «Baseline Project Plan» alla fine della Phase B. | a vista |
| N15 MCR | gate (revisione) | nasa-seh-2016 | Fig. 3.0-1 | «MCR» nella Pre-Phase A, righe del volo umano e delle missioni robotiche (triangolo bianco). Acronimo: «MCR – Mission Concept Review». | a vista + trova |
| N16 «SRR*; SDR* (umano); MDR* (robotico); ASM (agenzia)» | gate (revisioni) | nasa-seh-2016 | Fig. 3.0-1, note 5 e 7 | Volo umano: «SRR», «SDR» (rossi); robotiche: «SRR», «MDR5» (rossi); «Agency Reviews»: «ASM7». Nota 7: «Timing of the ASM is determined by the MDAA. It may take place at any time during Phase A.» Nota 5 (citata nel testo del capitolo, non disegnata): «For robotic missions, the SRR and the MDR may be combined.» | a vista + trova |
| N17 PDR* | gate (revisione) | nasa-seh-2016 | Fig. 3.0-1 | «PDR» (rosso) nella Phase B, entrambe le righe. | a vista |
| N18 Revisioni di supporto, fasi A–D | gate (revisioni) | nasa-seh-2016 | Fig. 3.0-1 | Riga «Supporting Reviews»: «Peer Reviews, Subsystem PDFs, Subsystem CDRs, and System Reviews», riquadro che va dalla Phase A alla Phase D. «PDFs» è scritto così nella fonte (probabile refuso per PDRs, non corretto: «(sic)»). | trova + a vista |
| N19 connettore 1 (ingresso in (b)) | connettore | — | — | Stesso numero di N08. | regola §B.6 |
| N20 Phase C, *Final Design and Fabrication* | attività (fase) | nasa-seh-2016 | §3.0, p. 18; Fig. 3.0-1 | Elenco: «Phase C: Final Design and Fabrication». | trova + a vista |
| N21 KDP D | gate | nasa-seh-2016 | Fig. 3.0-1 | «KDP D» sul confine Phase C / Phase D. | a vista |
| N22 Phase D, *System Assembly, Integration & Test, Launch & Checkout* | attività (fase) | nasa-seh-2016 | Fig. 3.0-1 | Colonna della figura: «Phase D: System Assembly, Integration & Test, Launch & Checkout» (nel testo «Phase D: System Assembly, Integration and Test, Launch»: variante già trattata nel capitolo). | a vista + trova |
| N23 KDP E | gate | nasa-seh-2016 | Fig. 3.0-1 | «KDP E» **dentro** la colonna della Phase D, verso la fine (a 300 dpi: triangolo a x≈612–662 px, confine D/E a 681 px), alla stessa ascissa del triangolo «Launch». Reso con la linea di confine D/E spostata a destra di KDP E. | a vista |
| N24 Phase E, *Operations and Sustainment* | attività (fase) | nasa-seh-2016 | §3.0, p. 18; Fig. 3.0-1 | Elenco: «Phase E: Operations and Sustainment». | trova + a vista |
| N25 KDP F | gate | nasa-seh-2016 | Fig. 3.0-1 | «KDP F» sul confine Phase E / Phase F. | a vista |
| N26 Phase F, *Closeout* | attività (fase) | nasa-seh-2016 | §3.0, p. 18; Fig. 3.0-1 | Elenco: «Phase F: Closeout». | trova + a vista |
| N27 *Launch* | attività (evento) | nasa-seh-2016 | Fig. 3.0-1 | Triangolo «Launch» nella riga «Documents, and Major Events», Phase D. | a vista |
| N28 *End of Mission* | attività (evento) | nasa-seh-2016 | Fig. 3.0-1 | Triangolo «End of Mission» alla fine della Phase E. | a vista |
| N29 *Final Archival of Data* | attività (evento) | nasa-seh-2016 | Fig. 3.0-1 | Triangolo «Final Archival of Data» nella Phase F. | a vista |
| N30 «CDR*/PRR; SIR*» | gate (revisioni) | nasa-seh-2016 | Fig. 3.0-1, nota 3; §3.6, p. 29 | «CDR/PRR3» (rosso) e «SIR» (rosso, sul confine C/D) in entrambe le righe. Nota 3: «PRR is needed only when there are multiple copies of systems. It does not require an SRB. Timing is notional.» Riquadro della Phase C (p. 29): «Reviews • CDR • PRR • SIR • Safety review». Per questo l'asterisco è solo su CDR. | a vista + trova |
| N31 «ORR*; FRR (umano); MRR (robotico); altre: SAR, SMSR, LRR (LV), FRR (LV)» | gate (revisioni) | nasa-seh-2016 | Fig. 3.0-1, nota 6 | Volo umano: «ORR» (rosso), «FRR»; robotiche: «ORR» (rosso), «MRR»; riga «Other Reviews»: «SAR6», «SMSR, LRR (LV), FRR (LV)», nella Phase D. Nota 6: «SAR generally applies to human space flight.» Acronimi: «SMSR – Safety and Mission Success Review», «LRR – Launch Readiness Review», «LV – Launch Vehicle». | a vista + trova |
| N32 «PLAR; CERR; DR» | gate (revisioni) | nasa-seh-2016 | Fig. 3.0-1, nota 4; §3.8, p. 32 | Nella figura PLAR è sul confine D/E e DR sul confine E/F; il riquadro della Fase E li colloca nella Fase E: «Reviews • Post-Launch Assessment Review (PLAR) • Critical Event Readiness Review (CERR) • Post-Flight Assessment Review (PFAR) (human space flight only) • DR • System upgrade review • Safety review». Nota 4: «CERRs are established at the discretion of program .» (spazio prima del punto come nell'originale) | a vista + trova |
| N33 DRR | gate (revisione) | nasa-seh-2016 | Fig. 3.0-1; §3.9, p. 33 | «DRR» nella Phase F, entrambe le righe; riquadro della Fase F: «Reviews • DRR». | a vista + trova |
| N34 «Fine del progetto» | fine | nasa-seh-2016 | §3.0, p. 17 | Stessa frase di N01 («… proceed through various stages of development to the end of the project.»). | trova |
| N35 *End of Flight* | attività (evento) | nasa-seh-2016 | Fig. 3.0-1 | Testo «End of Flight» nella colonna della Phase E, riga dei ri-voli, con freccia verso il basso al triangolo PFAR. | a vista |
| N36 PFAR | gate (revisione) | nasa-seh-2016 | Fig. 3.0-1; §3.8, p. 32 | Triangolo «PFAR» sotto «End of Flight»; acronimo «PFAR – Post-Flight Assessment Review»; p. 32: «Post-Flight Assessment Review (PFAR) (human space flight only)». | a vista + trova |
| N37 *Inspections and Refurbishment* | attività | nasa-seh-2016 | Fig. 3.0-1 | Testo «Inspections and Refurbishment» nella colonna della Phase D, riga «Re-flights». | a vista + trova |
| N38 «Rientro nella fase appropriata se servono modifiche fra i voli» | attività | nasa-seh-2016 | Fig. 3.0-1 | «Re-enters appropriate life-cycle phase if modifications are needed between flights» (testo della figura). | trova + a vista |
| N39 connettore 2 (uscita da (b)) | connettore | — | — | Stesso numero di N11. | regola §B.6 |
| N40 «ri-voli (volo umano)» | etichetta | nasa-seh-2016 | Fig. 3.0-1 | Riga «Re-flights» dentro il blocco «Human Space Flight Project Life-Cycle Reviews». | a vista |
| N41 asterisco «*» (didascalia) | etichetta | nasa-seh-2016 | Fig. 3.0-1, note | «Red triangles represent life-cycle reviews that require SRBs.» Acronimo «SRB – Standing Review Board». Triangoli rossi a vista: SRR, SDR/MDR, PDR, CDR/PRR, SIR, ORR. | a vista + trova |
| N42 KDP (generico) | gate | nasa-seh-2016 | §3.0, p. 17 | «…into distinct phases that are separated by Key Decision Points (KDPs).» | trova |
| N43 «Progetto pronto per la fase successiva?» con etichetta *decision authority* | decisione | nasa-seh-2016 | §3.0, p. 17 | «KDPs are the events at which the decision authority determines the readiness of a program/project to progress to the next phase of the life cycle (or to the next KDP). Phase boundaries are defined so that they provide natural points for “go” or “no-go” decisions.» | trova |
| N44 «Passare alla fase successiva (o al KDP successivo); eventuali *liens* da rimuovere entro un periodo concordato» | attività | nasa-seh-2016 | §3.0, p. 17 | «Decisions to proceed may be qualified by liens that should be removed within an agreed-to time period.» | trova |
| N45 «Nuovo tentativo consentito?» | decisione | nasa-seh-2016 | §3.0, p. 17 | «A program or project that fails to pass a KDP may be allowed to try again later after addressing deficiencies that precluded passing the KDP, or it may be terminated.» | trova |
| N46 «Rimuovere le carenze che hanno impedito il passaggio» | attività | nasa-seh-2016 | §3.0, p. 17 | Stessa frase di N45 («after addressing deficiencies that precluded passing the KDP»). | trova |
| N47 «Progetto terminato» | fine | nasa-seh-2016 | §3.0, p. 17 | Stessa frase di N45 («or it may be terminated»). | trova |
| L1 linee di confine (a), (b) | linea di confine | nasa-seh-2016 | Fig. 3.0-1 | Colonne delle fasi della figura; in (b) il confine D/E è a destra di KDP E (vedi N23). | a vista |
| F01 N01 → N02 | freccia | nasa-seh-2016 | §3.0, p. 17 | Frase di N01 («start with … and proceed through various stages»). | trova |
| F02 N02 → N03 | freccia | nasa-seh-2016 | Fig. 3.0-1; §3.0, p. 17 | Ordine delle colonne della figura; KDP fra le fasi (frase di N42). | a vista + trova |
| F03 N03 → N04 | freccia | nasa-seh-2016 | idem | idem | a vista + trova |
| F04 N04 → N05 | freccia | nasa-seh-2016 | idem | idem | a vista + trova |
| F05 N05 → N06 | freccia | nasa-seh-2016 | idem | idem | a vista + trova |
| F06 N06 → N07 | freccia | nasa-seh-2016 | idem | idem | a vista + trova |
| F07 N07 → N08 | freccia | nasa-seh-2016 | idem | Continua verso la Phase C (F08). | a vista |
| F08 N19 → N20 | freccia | nasa-seh-2016 | idem | KDP C precede la Phase C (colonna). | a vista |
| F09 N20 → N21 | freccia | nasa-seh-2016 | idem | idem | a vista + trova |
| F10 N21 → N22 | freccia | nasa-seh-2016 | idem | idem | a vista + trova |
| F11 N22 → N23 | freccia | nasa-seh-2016 | idem | KDP E dentro la Phase D, verso la fine (N23). | a vista |
| F12 N23 → N24 | freccia | nasa-seh-2016 | idem | idem | a vista |
| F13 N24 → N25 | freccia | nasa-seh-2016 | idem | idem | a vista + trova |
| F14 N25 → N26 | freccia | nasa-seh-2016 | idem | idem | a vista + trova |
| F15 N33 → N34 | freccia | nasa-seh-2016 | §3.0, p. 17; Fig. 3.0-1 | DRR è l'ultima revisione della figura (Phase F); fine del progetto dalla frase di N01. | a vista + trova |
| F16 N35 → N36 | freccia | nasa-seh-2016 | Fig. 3.0-1 | Freccia verso il basso da «End of Flight» al triangolo PFAR. | a vista (400 dpi) |
| F17 N36 → N37 | freccia | nasa-seh-2016 | Fig. 3.0-1 | Linea da PFAR verso sinistra e freccia verso l'alto a «Inspections and Refurbishment». | a vista (400 dpi) |
| F18 N37 → N31 (FRR) | freccia | nasa-seh-2016 | Fig. 3.0-1 | Freccia verso l'alto da «Inspections and Refurbishment» al triangolo FRR (nuovo volo). | a vista (400 dpi) |
| F19 diramazione → N38 | ritorno | nasa-seh-2016 | Fig. 3.0-1 | Freccia punteggiata verso sinistra, dalla linea PFAR → ispezioni al testo «Re-enters appropriate life-cycle phase if modifications are needed between flights». | a vista (400 dpi) |
| F20 N38 → N20 (Phase C) | ritorno | nasa-seh-2016 | Fig. 3.0-1 | Una delle frecce verso l'alto del testo di N38 entra nella colonna della Phase C (subito dopo il confine B/C). | a vista (220 dpi) |
| F21 N38 → N39 | ritorno | nasa-seh-2016 | Fig. 3.0-1 | Le altre due frecce entrano nella colonna della Phase B (vedi N11). | a vista (220 dpi) |
| F22 N11 → N06 (Phase B) | ritorno | nasa-seh-2016 | Fig. 3.0-1 | idem | a vista (220 dpi) |
| F23 N42 → N43 | freccia | nasa-seh-2016 | §3.0, p. 17 | Frase di N43 (al KDP l'autorità decide la prontezza). | trova |
| F24 N43 → N44, «go» | freccia | nasa-seh-2016 | §3.0, p. 17 | Frasi di N43 e N44. | trova |
| F25 N43 → N45, «no-go» | freccia | nasa-seh-2016 | §3.0, p. 17 | Frase di N45 («fails to pass a KDP»). | trova |
| F26 N45 → N47, «no» | freccia | nasa-seh-2016 | §3.0, p. 17 | Frase di N45 («or it may be terminated»). | trova |
| F27 N45 → N46, «sì» | freccia | nasa-seh-2016 | §3.0, p. 17 | Frase di N45 («may be allowed to try again later after addressing deficiencies»). | trova |
| F28 N46 → N42, «ritentare più tardi» | ritorno | nasa-seh-2016 | §3.0, p. 17 | Frase di N45 («try again later»). | trova |

Note di fedeltà (FIG-03-01):
- Non disegnati (fuori dalla Fig. 3.0-1, che è la base del FIG): le revisioni dei riquadri di fase
  che la figura non riporta (p. es. «Informal proposal review», p. 22; «Safety review», pp. 26,
  29, 32; «Test Readiness Reviews (TRRs)», p. 30; «System upgrade review», p. 32).
- Nota 1 (flessibilità) e nota 5 (SRR e MDR combinabili) restano nel testo del capitolo, che le
  cita già; nota 2 rimanda a una tabella della NPR 7120.5, non presente.
- (c) è l'unica parte non ridisegnata: è costruita dalle tre frasi del §3.0, p. 17; la seconda
  decisione (N45) rende «may be allowed … or it may be terminated». Nessun nodo «ipotesi».
- Esito del controllo a vista: `build-tmp/g1/png/t01-3.png` (driver di prova) e pagina del driver
  dell'unità (vedi «Compilazione»).
