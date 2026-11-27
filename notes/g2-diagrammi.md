# g2 — log dei diagrammi di flusso (lancio B, fase 1; cap. 04–05)

Proprietario: g2. Avvio: 26/11/2026. Regole: registro.md «Aggiornamento B», §0, §0.2, §0.4;
processi.md (FIG-04-01…FIG-05-03). Pagine sempre **stampate** (NASA SEH = PDF − 10;
GAO/NSIAD-99-162 = PDF − 2; GAO-23-105868 = PDF − 4). Sobek: fonte HTML, localizzatore =
titolo di sezione.

Metodo di verifica: «trova» = `python3 -I notes/tools/trova.py <chiave> "<regex>"` con esito
positivo sulla pagina indicata; «vista» = lettura a vista del PDF originale rasterizzato
(`pdftoppm -r 110`, ritagli a 200–300 dpi in `build-tmp/g2/src/`); «grep» = ricerca nel
`.txt` della fonte HTML. Testo dei nodi: traduzione degli autori. Le frasi originali
riportate qui sono complete; per le opere protette (Sobek) al massimo due frasi per riga.
Le fonti NASA e GAO sono del governo USA (pubblico dominio).

Tipi: I = inizio; F = fine; A = attività; D = decisione; P = prodotto; G = gate;
C = connettore; E = etichetta/annotazione; Fr = freccia; R = freccia di ritorno;
Z = zona o corsia.

## FIG-04-01 — NASA: domande per assegnare il TRL (TMA thought process)

File `figures/04-tma.tex`; label `fig:maturita-tma` (parte a) e `fig:maturita-tma-b`
(parte b, seguito: i 10 rombi con testo completo non entrano in una pagina; divisi al
connettore 1). Inserimento: `sec:maturita-trl-domande`. Fonte: `nasa-seh-2016`, App. G,
Fig. G.4-2 e testo, p. 212 (PDF 222). Figura letta a vista (`build-tmp/g2/src/nasa-222.png`,
`tma-top-222.png`, `tma-bot-222.png`); testo della figura anche estratto (trova, PDF 222).
Nella figura originale le domande sono rettangoli: qui sono `pm decisione` (rombi) per la
legenda comune; nessun nodo di inizio nella figura: il nodo I1 viene dal testo.

| n. | tipo | fonte | §/pagina | frase della fonte | esito |
|---|---|---|---|---|---|
| I1 «Determinare il TRL, a qualsiasi livello della valutazione» | I | nasa-seh-2016 | App. G, §G.4, p. 212 | «The flowchart depicted in FIGURE G.4-2 demonstrates the questions to ask to determine TRL at any level in the assessment.» | trova, OK |
| D1 | D | nasa-seh-2016 | Fig. G.4-2, p. 212 | «Has an identical unit been successfully operated/launched in identical configuration/environment?» | vista + trova, OK |
| D2 | D | idem | idem | «Has an identical unit in a different configuration/system architecture been successfully operated in space or the target environment or launched?» | vista + trova, OK |
| E1 (sotto TRL 5 di D2) «inizialmente, finché le differenze non sono valutate» | E | idem | idem | «If so, then this initially drops to TRL 5 until differences are evaulated.» (refuso «evaulated» nell'originale) | vista + trova, OK |
| D3 | D | idem | idem | «Has an identical unit been flight qualified but not yet operated in space or the target environment or launched?» | vista + trova, OK |
| D4 | D | idem | idem | «Has a prototype unit (or one similar enough to be considered a prototype) been successfully operated in space or the target environment or launched?» | vista + trova, OK |
| D5 | D | idem | idem | «Has a prototype unit (or one similar enough to be considered a prototype) been demonstrated in a relevant environment?» | vista + trova, OK |
| D6 | D | idem | idem | «Has a breadboard unit been demonstrated in a relevant environment?» | vista + trova, OK |
| D7 | D | idem | idem | «Has a breadboard unit been demonstrated in a laboratory environment?» | vista + trova, OK |
| D8 | D | idem | idem | «Has analytical and experimental proof-of-concept been demonstrated?» | vista + trova, OK |
| D9 | D | idem | idem | «Has concept or application been formulated?» | vista + trova, OK |
| D10 | D | idem | idem | «Have basic principles been observed and reported?» | vista + trova, OK |
| F1…F10 «TRL 9», «TRL 5», «TRL 8», «TRL 7», «TRL 6», «TRL 5», «TRL 4», «TRL 3», «TRL 2», «TRL 1» (esiti «sì» di D1…D10, nell'ordine) | F | idem | idem | caselle «TRL 9», «TRL 5», «TRL 8», «TRL 7», «TRL 6», «TRL 5», «TRL 4», «TRL 3», «TRL 2», «TRL 1» a destra di ciascuna domanda, collegate dalla freccia «YES» | vista, OK (ordine verificato sul ritaglio) |
| F11 «Ripensare la posizione su questa tecnologia!» | F | idem | idem | «RETHINK POSITION REGARDING THIS TECHNOLOGY!» | vista + trova, OK |
| C1 (connettore 1, fra parte a e parte b) | C | — | — | elemento di impaginazione: la freccia «NO» di D5 prosegue su D6 nella figura originale | vista, OK (nessun contenuto aggiunto) |
| Fr1 I1→D1 | Fr | nasa-seh-2016 | p. 212 | la frase di I1: il diagramma è la sequenza di domande per determinare il TRL | trova, OK |
| Fr2…Fr11 «no»: D1→D2, D2→D3, D3→D4, D4→D5, D5→C1, C1→D6, D6→D7, D7→D8, D8→D9, D9→D10 | Fr | idem | Fig. G.4-2, p. 212 | frecce «NO» verticali fra le caselle consecutive | vista, OK |
| Fr12 D10→F11 «no» | Fr | idem | idem | freccia «NO» dall'ultima domanda a «RETHINK POSITION…» | vista, OK |
| Fr13…Fr22 D1…D10→F1…F10 «sì» | Fr | idem | idem | frecce «YES» orizzontali verso le caselle TRL | vista, OK |

Didascalia (regola heritage), frasi verificate (trova, p. 212): «If the architecture and the
environment have changed, then the TRL drops to TRL 5—at least initially.» «If in subsequent
analysis the new environment is sufficiently close to the old environment or the new
architecture sufficiently close to the old architecture, then the resulting evaluation could
be TRL 6 or 7, but the most important thing to realize is that it is no longer at TRL 9.»

Nodi «ipotesi»: nessuno. Totale nodi + frecce: 24 nodi (I1, D1–D10, F1–F11, E1, C1) + 22
frecce (Fr1–Fr22) = 46 elementi; verificati 46.

