# Verifica indipendente — cap. 6 «Sviluppo guidato dal rischio» e cap. 7 «Filosofia dei modelli» (gruppo g3)

Proprietario: verificatore indipendente g3. File verificati: `chapters/06-sviluppo-guidato-rischio.tex`,
`chapters/07-filosofia-modelli.tex`. Data: 24/11/2026. Log dell'autore confrontato: `notes/g3-verifica.md`.

## Metodo

- Citazioni verbatim: tutte (circa 150 frasi o frammenti in inglese tra `\enquote` e `\testooriginale`,
  definizioni comprese) confrontate con il testo appiattito della fonte (`.flow.txt`, spazi, trattini e
  apici normalizzati); posizioni e pagine stampate con `trova.py`. Le uniche mancate corrispondenze
  automatiche erano dovute a elenchi puntati (definizione NASA di rischio), sillabazione
  («softwareintensive», Boehm 2000), simbolo «•» (formula RE) e trattino morbido (ICSM p. 92): tutte
  confermate a mano.
- Boehm 1986: tutte le 22 citazioni controllate A VISTA sulle pagine 14, 15, 16, 17, 18, 19, 20, 21, 22,
  23, 24 della scansione (rese a 110–220 dpi dallo stesso PDF, mezze pagine ruotate). Tutte presenti,
  con sezione e pagina corrette. Le intestazioni delle pp. 14 e 23 leggono «Aug 1988» (difetto già
  dichiarato nel log dell'autore).
- ICSM: pagina stampata letta nell'intestazione di ciascuna pagina dell'estratto (pp. x, xvi, xxi, 84–93,
  304); confini di §3.2/§3.3 a p. 89 controllati (le frasi citate precedono il titolo del §3.3).
- Altre affermazioni: campionate circa 95 (oltre il 30%), con priorità a numeri (25 super-minicomputer,
  100 e 30 milioni, 4 s e 90%, 155 milioni, 1 contro 3 miliardi, 25 milioni, 12 mesi-uomo, 12 anni,
  50 kW), date (dicembre 2008, luglio 2000, 27/08/2014), sigle (LCO/LCA/IOC, PRR/PDR, RIDM/CRM),
  numeri di paragrafo (NASA §6.4.1.2.x, ECSS-M §4.4.3.x, PMBOK §2.8.5.x) e attribuzioni (Barry o
  Richard nell'intervista InfoQ).
- Regole 3, 4, 5, 7, 8, 9, 10, 11 controllate sui due file interi; regola 11 anche sul log dell'autore
  (nessuna citazione da PMBOK o ICSM oltre 24 parole).

## Esito

- Citazioni verbatim: nessuna citazione mancante o alterata; pagine stampate e paragrafi corretti
  (anche §6.4.1.2.3 per RIDM/CRM, che nel layout a due colonne prosegue nella colonna destra di p. 142).
- PMBOK: la più lunga è la definizione di rischio (24 parole); ICSM: massimo 18 parole. Tabella delle
  strategie PMBOK e riquadro FED dell'ICSM riassunti con parole proprie.
- Nessun contenuto aziendale interno; VUCA solo come rimando al cap. 2; Siemens e Goldratt non usati;
  Ultralytics solo come rimando; InfoQ dichiarata secondaria a ogni uso; tabelle di corrispondenza
  marcate «indicative» con fonte per colonna.

## Rilievi

| # | File, riga | Tipo | Rilievo | Evidenza | Correzione proposta |
|---|---|---|---|---|---|
| R1 | 06, 1021–1027 | affermazione non sostenuta | «Nessuna delle due [fonti] documenta con dati un caso di sviluppo hardware»: il libro ICSM contiene il caso Hospira (cap. 1, hardware+software+fattori umani), che lo stesso capitolo cita alle righe 939–946; manca solo nell'estratto. | `boehm-2014-icsm`, Indice p. 304: «Hospira Symbiq IV Pump (case study)»; p. 93: «the Hospira medical infusion pump success story in Chapter 1» | «Nessuna delle due, *nelle parti disponibili nella cartella*, documenta…; il caso Hospira del libro non è nell'estratto». |
| R2 | 06, 239–243 | affermazione non sostenuta | «Il rischio vi compare in due punti»: nel PMBOK 7 «risk» ricorre su 79 pagine (Planning p. 138, registro dei rischi p. 248, glossario p. 321…). | `pmbok-7` p. 248: «Risk register. A risk register is a repository…» | «Il rischio vi è trattato soprattutto in due punti». |
| R3 | 06, 373–376 | citazione/posizione | La testata «IEEE Computer» non è nell'estratto ICSM a p. xxi, che dice solo «formal publication of this model in 1988». La testata è nei riferimenti di Boehm 2000. | `boehm-2014-icsm` p. xxi: «Since the formal publication of this model in 1988»; `boehm-2000-spiral` p. 31: «Computer (May 1988): 61-72» | Aggiungere `\cite[Riferimenti, p.~31]{boehm-2000-spiral}` per la testata, oppure «l'articolo del 1988, che il libro indica come…». |
| R4 | 06, 593–599; 270, 279; 07, 46–50 | altro (regola 2) | Definizioni date nel testo senza riquadro `definizione` (testo originale + traduzione): rischio di Boehm 2000 (usato come colonna della tab. di confronto), *overall project risk* e *risk appetite* PMBOK (senza traduzione), *qualification* e *acceptance* ECSS (§3.2.9, §3.2.1, solo parafrasi). | `boehm-2000-spiral` p. 3: «Risks are situations or possible events that can cause a project to fail to meet its goals.» | Riquadro `definizione` per Boehm 2000 (e PMBOK/ECSS), o dichiararle come citazioni e non definizioni. |
| R5 | 07, 418–425 | posizione | La definizione di Engineering Unit cita riquadro p. 124 e App. B p. 181, ma il testo verbatim è quello del riquadro: il glossario ha «assuming that proper traceability». Per Breadboard la differenza è dichiarata; qui no. | `nasa-seh-2016` p. 181: «assuming that proper traceability has been exercised» | Citare solo p. 124, o segnalare la variante come per il breadboard. |
| R6 | 06, 1081–1084 | posizione | Insintesi: «inizia in Fase 0» non è sostenuto da §4.1.6 p. 13 (lì le prime valutazioni sono del cliente); la Fase 0 è a §4.4.3.2.2 p. 22. | `ecss-m-st-10c` p. 22: «Perform preliminary risk assessment.» | Aggiungere `§4.4.3.2.2, p.~22` alla citazione. |
| R7 | 06, 559–561 | altro (data) | «workshop del 9 febbraio 2000» viene dal frontespizio; il testo del rapporto dà 9–11 febbraio. | `boehm-2000-spiral` p. 1: «on February 9-11, 2000 at USC» | «dopo un workshop tenuto dal 9 all'11 febbraio 2000 \cite[p.~1]{…}». |
