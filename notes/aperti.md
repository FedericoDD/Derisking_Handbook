# Registro dei punti aperti

File generato da `notes/tools/registro_aperti.py`: non modificare a mano.
Stato e note dell'utente si scrivono in `notes/aperti.csv` (colonne `stato` e
`note_utente`) e si conservano a ogni esecuzione. Regole: `notes/registro.md`,
«Aggiornamento B».

Riepilogo: TBD (formato nuovo) 0; TBD (da migrare) 0; TBC (formato nuovo) 4; TBC (da migrare) 3; TBW (formato nuovo) 1; TBW (da migrare) 3; figure delle fonti 6; dati bibliografici 8; lacune 43.

## Punti presenti nei sorgenti

| id | tipo | capitolo | posizione | descrizione | materiale | dove_cercarlo | lacuna | stato | note_utente |
|---|---|---|---|---|---|---|---|---|---|
| Q-FR-001 | TBC | FR | frontmatter/document-control.tex:21 | codice del documento PM-HB-0001 da confermare | decisione dell'autore sul sistema di codifica dei documenti | da individuare |  | aperto |  |
| da migrare: chapters/02-complessita-incertezza.tex:1 | TBC | 02 | chapters/02-complessita-incertezza.tex:744 | cause del riscontro negativo sul DE M-SHORAD: non riportate dal CRS né da altre fonti della cartella |  |  | G-26 | da migrare |  |
| da migrare: chapters/03-ciclo-di-vita-fasi.tex:1 | TBW | 03 | chapters/03-ciclo-di-vita-fasi.tex:860 | definizione ECSS di tailoring: ECSS-S-ST-00-01 non presente nella cartella delle fonti |  |  | G-06 | da migrare |  |
| da migrare: chapters/04-maturita-tecnologica.tex:1 | TBW | 04 | chapters/04-maturita-tecnologica.tex:332 | metodo AD2 e TRL software: fonti non presenti nella cartella |  |  | G-23 | da migrare |  |
| da migrare: chapters/04-maturita-tecnologica.tex:2 | TBC | 04 | chapters/04-maturita-tecnologica.tex:876 | soglia di TRL per l'avvio dello sviluppo in un progetto critico fuori dai contesti NASA, DOD e GAO citati: nessuna fonte nella cartella |  |  | G-27 | da migrare |  |
| da migrare: chapters/05-trade-off-set-based.tex:1 | TBW | 05 | chapters/05-trade-off-set-based.tex:270 | metodi di dettaglio di decision analysis: NASA Expanded Guidance non disponibile |  |  | G-05 | da migrare |  |
| da migrare: chapters/05-trade-off-set-based.tex:2 | TBC | 05 | chapters/05-trade-off-set-based.tex:592 | costo delle alternative parallele in hardware a basso TRL: nessuna fonte nella cartella |  |  | G-28 | da migrare |  |
| Q-12-001 | TBW | 12 | chapters/12-checklist-pre-fase-a.tex:154 | definizione ECSS di tailoring: il glossario ECSS non è nella cartella (lacuna G-06) | testo della definizione di tailoring nel glossario ECSS | ECSS-S-ST-00-01 ECSS system – Glossary of terms, riferimento normativo di ECSS-M-ST-10C (§2, p. 9; §3.1, p. 10) | G-06 | aperto |  |
| Q-12-002 | TBC | 12 | chapters/12-checklist-pre-fase-a.tex:201 | soglia di TRL per l'avvio dello sviluppo fuori dai contesti NASA, DOD e GAO: nessuna fonte nella cartella (lacuna G-27) | una fonte che indichi una soglia di TRL per un progetto critico di piccola dimensione, con il suo contesto | da individuare | G-27 | aperto |  |
| Q-12-003 | TBC | 12 | chapters/12-checklist-pre-fase-a.tex:258 | costo delle alternative hardware in parallelo: nessuna fonte nella cartella (lacuna G-28) | dati sul costo di mantenere aperte più alternative hardware, anche a basso TRL, fino alla scelta | da individuare | G-28 | aperto |  |
| Q-12-004 | TBC | 12 | chapters/12-checklist-pre-fase-a.tex:569 | cause del riscontro negativo sul DE M-SHORAD: non riportate dal CRS né da altre fonti della cartella (lacuna G-26) | resoconto delle cause del giudizio iniziale dei soldati e del divario fra laboratorio e ambiente tattico | A. Roque, Breaking Defense, 16/05/2024, citato da CRS R46925 (p. 10, nota 54); da verificare se riporta le cause | G-26 | aperto |  |
| IMG:G-12 | figura fonte | 9 | notes/gaps.md | Kelly's 14 Rules: numerazione e titolo: Presenti solo come grafica; testo estratto senza numeri. Ricostruiti a vista in lm-kelly-14.numerata.txt. Data del poster non riportata | lettura a vista sul PDF originale (pdftoppm) e trascrizione verificata, oppure una versione testuale | file della fonte nella cartella: lm-kelly-14 | G-12 | aperto |  |
| IMG:G-14 | figura fonte | 4 | notes/gaps.md | Rapporto GAO del 1998 sui knowledge point: GAO/NSIAD-98-56, citato da GAO/NSIAD-99-162 (p. 13), non presente. Nella Fig. 1.1 (p. 13) la posizione del «Product launch» rispetto ai knowledge point non è leggibile con certezza dal testo estratto | lettura a vista sul PDF originale (pdftoppm) e trascrizione verificata, oppure una versione testuale | file della fonte nella cartella: gao-nsiad-99-162 | G-14 | aperto |  |
| IMG:G-21 | figura fonte | 3 | notes/gaps.md | Figure ECSS-M-ST-10C 4-3 e 4-4: Il ciclo di vita tipico (Fig. 4-3, p. 19) e il ciclo delle revisioni (Fig. 4-4, p. 21) sono immagini: il testo estratto non ne riporta il contenuto | lettura a vista sul PDF originale (pdftoppm) e trascrizione verificata, oppure una versione testuale | file della fonte nella cartella: ecss-m-st-10c | G-21 | aperto |  |
| IMG:G-25 | figura fonte | 6 | notes/gaps.md | Boehm 1986: testo non estraibile: Il PDF boehm-spiral.pdf è una scansione con strato di testo illeggibile e sul sistema non c'è un OCR: nessuna ricerca automatica possibile | lettura a vista sul PDF originale (pdftoppm) e trascrizione verificata, oppure una versione testuale | file della fonte nella cartella: boehm-1986-spiral | G-25 | aperto |  |
| IMG:G-30 | figura fonte | 6 | notes/gaps.md | Figure 46 e 47 di GAO-26-108457: Cicli di progetto–validazione–produzione e principi chiave (App. III, pp. 216–217) sono immagini: nessun testo estraibile | lettura a vista sul PDF originale (pdftoppm) e trascrizione verificata, oppure una versione testuale | file della fonte nella cartella: gao-26-108457 | G-30 | aperto |  |
| IMG:G-33 | figura fonte | 8, 9, 10 | notes/gaps.md | PMBOK 7: esiti dei domini non estratti: Fig. 2-13 (p. 128) e Tab. 2-6 (p. 143) del Planning domain, Tab. 2-3 (p. 110) del Team domain, Tab. 2-9 (p. 184) del Measurement domain sono immagini senza testo nel file della cartella | lettura a vista sul PDF originale (pdftoppm) e trascrizione verificata, oppure una versione testuale | file della fonte nella cartella: pmbok-7 | G-33 | aperto |  |
| BIB:nasa-seh-2016 | bib | Bibl. | bib/references.bib | Voce nasa-seh-2016: Data di pubblicazione non riportata nel file (sostituisce la SP-2007-6105 Rev 1 del dicembre 2007). | il dato bibliografico mancante, da una copia della fonte o da un catalogo | da individuare | G-11 | aperto |  |
| BIB:esa-pointing-hb | bib | Bibl. | bib/references.bib | Voce esa-pointing-hb: URL non riportato nella cartella delle fonti. | il dato bibliografico mancante, da una copia della fonte o da un catalogo | da individuare | G-17 | aperto |  |
| BIB:crs-r41526 | bib | Bibl. | bib/references.bib | Voce crs-r41526: Autore non riportato nella copia HTML. CRS R46925 (p. 19, nota 99) attribuisce il rapporto R41526 a Ronald O'Rourke, senza indicarne la versione. | il dato bibliografico mancante, da una copia della fonte o da un catalogo | da individuare | G-10 | aperto |  |
| BIB:leach-1999-ccpm | bib | Bibl. | bib/references.bib | Voce leach-1999-ccpm: Rivista e anno di pubblicazione non riportati nel file (metadati PDF PMJOURN_R7). | il dato bibliografico mancante, da una copia della fonte o da un catalogo | da individuare | G-09 | aperto |  |
| BIB:lm-kelly-14 | bib | Bibl. | bib/references.bib | Voce lm-kelly-14: Poster di una pagina; data non riportata nel file; numerazione delle regole verificata sull'immagine. | il dato bibliografico mancante, da una copia della fonte o da un catalogo | da individuare | G-12 | aperto |  |
| BIB:ultralytics-product-dev | bib | Bibl. | bib/references.bib | Voce ultralytics-product-dev: Pagina workflows/product-development; data non riportata nel file. | il dato bibliografico mancante, da una copia della fonte o da un catalogo | da individuare |  | aperto |  |
| BIB:pmbok-7 | bib | Bibl. | bib/references.bib | Voce pmbok-7: URL non riportato: copia nella cartella delle fonti. | il dato bibliografico mancante, da una copia della fonte o da un catalogo | da individuare |  | aperto |  |
| BIB:boehm-2014-icsm | bib | Bibl. | bib/references.bib | Voce boehm-2014-icsm: URL non riportato. | il dato bibliografico mancante, da una copia della fonte o da un catalogo | da individuare |  | aperto |  |
| G-01 | lacuna | 2, GL | notes/gaps.md | VUCA | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-01 | chiuso |  |
| G-02 | lacuna | 8 | notes/gaps.md | PMBOK: rolling wave planning, progressive elaboration | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-02 | chiuso |  |
| G-03 | lacuna | 8 | notes/gaps.md | Goldratt, Critical Chain (1997) | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-03 | chiuso |  |
| G-04 | lacuna | 8, 10 | notes/gaps.md | Margini e riserve di schedula in ambito ECSS | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-04 | aperto |  |
| G-05 | lacuna | 5, 6, 10 | notes/gaps.md | NASA Expanded Guidance for Systems Engineering | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-05 ↔ da migrare: chapters/05-trade-off-set-based.tex:1 | aperto |  |
| G-06 | lacuna | 3, 6, 7 | notes/gaps.md | Norme, direttive e manuali richiamati ma assenti | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-06 ↔ Q-12-001, da migrare: chapters/03-ciclo-di-vita-fasi.tex:1 | aperto |  |
| G-07 | lacuna | 6 | notes/gaps.md | Libro ICSM e Boehm 1988 (IEEE Computer 21(5)) | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-07 | in corso |  |
| G-08 | lacuna | 2 | notes/gaps.md | Siemens, The application of MBSE, ep. 10 | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-08 | aperto |  |
| G-09 | lacuna | Bibl. | notes/gaps.md | Leach 1999: dati bibliografici | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-09 | aperto |  |
| G-10 | lacuna | Bibl. | notes/gaps.md | CRS R41526: autore | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-10 | aperto |  |
| G-11 | lacuna | Bibl. | notes/gaps.md | NASA SEH: data di pubblicazione | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-11 | aperto |  |
| G-12 | lacuna | 9 | notes/gaps.md | Kelly's 14 Rules: numerazione e titolo | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-12 | aperto |  |
| G-13 | lacuna | GL | notes/gaps.md | GAO: cambio di nome | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-13 | aperto |  |
| G-14 | lacuna | 4 | notes/gaps.md | Rapporto GAO del 1998 sui knowledge point | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-14 | aperto |  |
| G-15 | lacuna | 3 | notes/gaps.md | Fonte della Fig. 2.5-1 del NASA SEH | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-15 | aperto |  |
| G-16 | lacuna | 6, 9, 10, 12, B | notes/gaps.md | Trasferibilità delle pratiche software all'hardware | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-16 | aperto |  |
| G-17 | lacuna | Bibl. | notes/gaps.md | ESA Pointing Error Engineering Handbook: URL | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-17 | aperto |  |
| G-18 | lacuna | 11, 12 | notes/gaps.md | Dettagli tecnici e dati di prova dei casi di studio | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-18 | aperto |  |
| G-19 | lacuna | 1 | notes/gaps.md | Definizione di «derisking» | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-19 | aperto |  |
| G-20 | lacuna | 4, 10, 11 | notes/gaps.md | MVP: due accezioni | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-20 | aperto |  |
| G-21 | lacuna | 3 | notes/gaps.md | Figure ECSS-M-ST-10C 4-3 e 4-4 | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-21 | aperto |  |
| G-22 | lacuna | 2 | notes/gaps.md | Fonte primaria della frase «lab vs tactical» | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-22 | aperto |  |
| G-23 | lacuna | 4 | notes/gaps.md | NASA TRA Handbook, metodo AD2, TRL software | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-23 ↔ da migrare: chapters/04-maturita-tecnologica.tex:1 | aperto |  |
| G-24 | lacuna | 4, 11, 12 | notes/gaps.md | Guide DOD e GAO su maturità e prototipazione | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-24 | aperto |  |
| G-25 | lacuna | 6 | notes/gaps.md | Boehm 1986: testo non estraibile | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-25 | aperto |  |
| G-26 | lacuna | 2, 12 | notes/gaps.md | Cause del riscontro negativo sul DE M-SHORAD | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-26 ↔ Q-12-004, da migrare: chapters/02-complessita-incertezza.tex:1 | aperto |  |
| G-27 | lacuna | 4, 12 | notes/gaps.md | Soglia di TRL per un progetto critico di piccola dimensione | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-27 ↔ Q-12-002, da migrare: chapters/04-maturita-tecnologica.tex:2 | aperto |  |
| G-28 | lacuna | 5 | notes/gaps.md | SBCE con tecnologie immature; costo delle alternative hardware in parallelo | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-28 ↔ Q-12-003, da migrare: chapters/05-trade-off-set-based.tex:2 | aperto |  |
| G-29 | lacuna | 6 | notes/gaps.md | Studi GAO di origine sullo sviluppo iterativo | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-29 | aperto |  |
| G-30 | lacuna | 6 | notes/gaps.md | Figure 46 e 47 di GAO-26-108457 | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-30 | aperto |  |
| G-31 | lacuna | 7, B | notes/gaps.md | Corrispondenza modelli ECSS ↔ tipi di hardware NASA | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-31 | aperto |  |
| G-32 | lacuna | 7, 11, 12 | notes/gaps.md | Filosofia dei modelli fuori dal volo spaziale | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-32 | aperto |  |
| G-33 | lacuna | 8, 9, 10 | notes/gaps.md | PMBOK 7: esiti dei domini non estratti | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-33 | aperto |  |
| G-34 | lacuna | 8 | notes/gaps.md | PMBOK 7 senza «buffer» e «long lead» | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-34 | aperto |  |
| G-35 | lacuna | 8, 9, 10 | notes/gaps.md | Filo DEW nei capitoli 8–10 | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-35 | aperto |  |
| G-36 | lacuna | 11, 12 | notes/gaps.md | LaWS dopo il 2015 | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-36 | aperto |  |
| G-37 | lacuna | 11, 12 | notes/gaps.md | Rheinmetall–MBDA: date intermedie e seguito | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-37 | aperto |  |
| G-38 | lacuna | 11, 12 | notes/gaps.md | DragonFire: piano originale e date delle prove | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-38 | aperto |  |
| G-39 | lacuna | 11, 12 | notes/gaps.md | «Minimum Deployable Capability» | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-39 | aperto |  |
| G-40 | lacuna | 11, 12 | notes/gaps.md | Programmi esaminati da GAO-23-105868 | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-40 | aperto |  |
| G-41 | lacuna | 11, 12 | notes/gaps.md | DE M-SHORAD dopo febbraio 2024 | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-41 | aperto |  |
| G-42 | lacuna | 6 | notes/gaps.md | Fonti citate da Boehm 1986 | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-42 | aperto |  |
| G-43 | lacuna | 1, 2 | notes/gaps.md | Definizioni formali di complessità e di incertezza | fonte o dato mancante: tab:app-fonti-mancanti | vedi la lacuna in app:C | G-43 | aperto |  |

## Punti chiusi o non più presenti

Nessuno.

