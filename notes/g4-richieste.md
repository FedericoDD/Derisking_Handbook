# Richieste del gruppo g4 [08+09+10] all'orchestratore

Proprietario: gruppo g4. Data: 24/11/2026 (revisione Aggiornamento 2). Formato: `registro.md` §4.
Nessuna di queste voci è stata inserita nei file condivisi: sono proposte pronte da incollare.
Nei capitoli 8–10 le sigle sotto sono scritte in chiaro (senza `\gls`) finché le voci non
esistono; dopo l'inserimento si possono sostituire con `\gls{...}`.
Citazioni dal PMBOK 7 e da Goldratt: brevi (regola A2.2). Ogni forma estesa è stata controllata
con `trova.py` (righe corrispondenti in `notes/g4-verifica.md`).

---

## 1. Acronimi (`glossary/acronyms.tex`)

```
RICHIESTA g4 -> glossary/acronyms.tex
% motivo: strutture di scomposizione e piano, cap. 8 (sec:pianif-strutture) e cap. 9 (sec:squadre-ecss)
% fonte: ecss-m-st-10c, §3.3, p. 11 (WBS, WP, OBS, PMP); nasa-seh-2016, App. A, p. 175 (WBS)
\newabbreviation[description={work breakdown structure (ECSS-M-ST-10C, §4.3.5; anche NASA SEH,
  App.~A, con definizione propria nel glossario, p.~196)}]{wbs}{WBS}{work breakdown structure}
\newabbreviation[description={work package (ECSS-M-ST-10C, §4.3.6)}]{wp}{WP}{work package}
\newabbreviation[description={organizational breakdown structure (ECSS-M-ST-10C, §4.3.7)}]{obs}{OBS}{organizational breakdown structure}
\newabbreviation[description={project management plan (ECSS-M-ST-10C, §4.1.11; requisito §5.1.3 e Annex~A)}]{pmp}{PMP}{project management plan}
```

```
RICHIESTA g4 -> glossary/acronyms.tex
% motivo: misure tecniche NASA, cap. 10 (sec:avanz-tpm, sec:avanz-revisioni, tab:avanz-pmbok-nasa)
% fonte: nasa-seh-2016, App. A, pp. 173-175
\newabbreviation[description={Measure of Effectiveness (NASA)}]{moe}{MOE}{Measure of Effectiveness}
\newabbreviation[description={Measure of Performance (NASA). Il PMBOK~7 usa
  \enquote{measures of performance} con una definizione propria (§2.7.2.1, p.~168)}]{mop}{MOP}{Measure of Performance}
\newabbreviation[description={Key Performance Parameter (NASA)}]{kpp}{KPP}{Key Performance Parameter}
\newabbreviation[description={Systems Engineering Management Plan (NASA)}]{semp}{SEMP}{Systems Engineering Management Plan}
\newabbreviation[description={HardWare-In-the-Loop (NASA; grafia della fonte)}]{hwil}{HWIL}{hardware-in-the-loop}
\newabbreviation[description={Human-In-The-Loop (NASA)}]{hitl}{HITL}{human-in-the-loop}
\newabbreviation[description={Earned Value Management (NASA SEH, App.~A, p.~173; glossario
  pp.~180--181)}]{evm}{EVM}{Earned Value Management}
```

```
RICHIESTA g4 -> glossary/acronyms.tex
% motivo: Measurement performance domain, cap. 10 (sec:avanz-pmbok)
% fonte: pmbok-7, §2.7.1.1, p. 166 (KPI); §2.7.2.3, p. 170 (SV, SPI, CV, CPI); §2.7.2.7, p. 174 (ETC, EAC)
\newabbreviation[description={key performance indicator (PMBOK~7, §2.7.1.1)}]{kpi}{KPI}{key performance indicator}
\newabbreviation[description={schedule variance (PMBOK~7)}]{sv}{SV}{schedule variance}
\newabbreviation[description={schedule performance index (PMBOK~7)}]{spi}{SPI}{schedule performance index}
\newabbreviation[description={cost variance (PMBOK~7)}]{cv}{CV}{cost variance}
\newabbreviation[description={cost performance index (PMBOK~7)}]{cpi}{CPI}{cost performance index}
```

```
RICHIESTA g4 -> glossary/acronyms.tex
% motivo: EAC/ETC citati in cap. 10 (sec:avanz-buffer, sec:avanz-pmbok). Regola 3: la forma
%   estesa di ETC differisce fra le fonti -> due voci; EAC ha la stessa forma estesa.
% fonte: ecss-m-st-10c, §3.3, p. 11 ("estimate at completion", "estimate to completion");
%        pmbok-7, §2.7.2.7, p. 174 ("Estimate at completion (EAC)", "Estimate to complete (ETC)")
\newabbreviation[description={estimate at completion (ECSS-M-ST-10C, §3.3, solo nell'elenco
  delle abbreviazioni; PMBOK~7, §2.7.2.7, misura di earned value)}]{eac}{EAC}{estimate at completion}
\newabbreviation[description={estimate to completion (ECSS-M-ST-10C, §3.3). Il PMBOK~7 usa
  \enquote{estimate to complete}}]{etc-ecss}{ETC}{estimate to completion}
\newabbreviation[description={estimate to complete (PMBOK~7, §2.7.2.7). ECSS-M-ST-10C usa
  \enquote{estimate to completion}}]{etc-pmbok}{ETC}{estimate to complete}
```

```
RICHIESTA g4 -> glossary/acronyms.tex
% motivo: CCPM, cap. 8 (sec:pianif-ccpm)
% fonte: leach-1999-ccpm, p. 2 stampata, PDF 3 ("the Theory of Constraints, or TOC") - fonte secondaria su Goldratt
\newabbreviation[description={Theory of Constraints (Goldratt, riportata da Leach, p.~2)}]{toc}{TOC}{Theory of Constraints}
```

## 2. Termini e definizioni (`glossary/definitions.tex`)

Ogni voce ha già il riquadro `definizione` pubblicato nel capitolo indicato.

```
RICHIESTA g4 -> glossary/definitions.tex
% motivo: riquadri def:pianif-rolling-wave, def:pianif-progressive-elaboration,
%   def:pianif-contingency-reserve, def:pianif-planning-domain (cap. 8)
% fonte: pmbok-7, glossario pp. 323, 318, 308; §2.4, p. 127
\newglossaryentry{gl-rolling-wave}{name={Pianificazione a onde},user1={rolling wave planning},
  description={Metodo di pianificazione iterativo in cui il lavoro a breve termine è
  pianificato in dettaglio e il lavoro futuro a un livello più alto},
  user2={PMBOK~7, glossario, p.~323}}
\newglossaryentry{gl-progressive-elaboration}{name={Elaborazione progressiva},user1={progressive elaboration},
  description={Processo iterativo con cui si aumenta il dettaglio di un piano di gestione
  del progetto man mano che diventano disponibili più informazioni e stime più accurate},
  user2={PMBOK~7, glossario, p.~318}}
\newglossaryentry{gl-contingency-reserve}{name={Riserva di contingenza},user1={contingency reserve},
  description={Tempo o denaro allocato nella baseline di schedula o di costo per rischi
  noti con strategie di risposta attive},
  user2={PMBOK~7, glossario, p.~308}}
\newglossaryentry{gl-planning-domain}{name={Planning performance domain},user1={Planning performance domain},
  description={Dominio del PMBOK~7 in cui la pianificazione organizza, elabora e coordina
  il lavoro di progetto per tutta la durata del progetto},
  user2={PMBOK~7, §2.4, p.~127}}
```

```
RICHIESTA g4 -> glossary/definitions.tex
% motivo: riquadri def:pianif-buffer-goldratt, def:pianif-student-syndrome (cap. 8)
% fonte: goldratt-1997-cc, pp. 54, 65, 67 (ROMANZO: battute del narratore, non definizioni formali)
\newglossaryentry{gl-feeding-buffer}{name={Buffer di alimentazione},user1={feeding buffer},
  description={Nel romanzo di Goldratt: protegge il cammino (poi catena) critico dai ritardi
  dei percorsi non critici che lo alimentano (narrazione, non definizione formale)},
  user2={Goldratt, Critical Chain, p.~67}}
\newglossaryentry{gl-student-syndrome}{name={Sindrome dello studente},user1={student syndrome},
  description={Nel romanzo di Goldratt: non c'è fretta, quindi si comincia all'ultimo
  minuto; uno dei tre meccanismi che sprecano la sicurezza delle stime (battuta del narratore)},
  user2={Goldratt, Critical Chain, p.~54}}
```

```
RICHIESTA g4 -> glossary/definitions.tex
% motivo: riquadri def:squadre-team-domain, def:squadre-project-team (cap. 9),
%   def:avanz-measurement-domain (cap. 10)
% fonte: pmbok-7, §2.2, p. 96; §2.7, p. 164
\newglossaryentry{gl-project-team-pmbok}{name={Gruppo di progetto (PMBOK~7)},user1={project team},
  description={Insieme di persone che svolgono il lavoro del progetto per raggiungerne gli
  obiettivi. Da non confondere con il Technical Team del NASA SEH},
  user2={PMBOK~7, §2.2, p.~96}}
\newglossaryentry{gl-measurement-domain}{name={Measurement performance domain},user1={Measurement performance domain},
  description={Dominio del PMBOK~7: valutare le prestazioni del progetto e attuare le
  risposte adeguate per mantenere prestazioni ottimali},
  user2={PMBOK~7, §2.7, p.~164}}
```

## 3. Bibliografia (`bib/references.bib`)

Nessuna chiave nuova: i capitoli 8–10 usano solo chiavi esistenti (`pmbok-7`,
`goldratt-1997-cc`, `leach-1999-ccpm`, `nasa-seh-2016`, `ecss-m-st-10c`, `esa-pointing-hb`,
`lm-kelly-14`, `siemens-mbse-ep1`, `ultralytics-*`).

## 4. Macro (`style/pmdoc.sty`)

Nessuna macro nuova richiesta. Nota: nei titoli di sezione con `~` o `\,` è stato usato
`\texorpdfstring` per evitare gli avvisi di hyperref.

## 5. Registro (`notes/registro.md`)

```
RICHIESTA g4 -> notes/registro.md (§A2.4, riga «Rolling wave planning; progressive elaboration»)
% motivo: correzione di collocazione. Il passo di p. 126 è nel §2.3.7 «Interactions with other
%   performance domains» del Development approach and life cycle domain; il §2.4 (Planning)
%   inizia a p. 127. Nel cap. 8 è citato come \cite[§2.3.7, p.~126]{pmbok-7}.
% fonte: pmbok-7, p. 126 (intestazione «2.3.7 INTERACTIONS WITH OTHER PERFORMANCE»), p. 127 («2.4 PLANNING PERFORMANCE DOMAIN»)
| Rolling wave planning; progressive elaboration | `pmbok-7` §2.3.7 p. 126 (Development approach domain); glossario p. 323 (rolling wave) e p. 318 (progressive elaboration); p. 188 (progressive elaboration contro l'ambiguità) | cap. 08 (cap. 02 richiama p. 188) |
```

```
RICHIESTA g4 -> notes/registro.md (§1, label dei capitoli 8, 9, 10)
% motivo: nuove label esposte dai capitoli g4 (per i richiami degli altri capitoli e del cap. 12)
Cap. 8: sec:pianif-pmbok, sec:pianif-rolling-wave, def:pianif-planning-domain,
  def:pianif-rolling-wave, def:pianif-progressive-elaboration, def:pianif-contingency-reserve,
  def:pianif-buffer-goldratt, def:pianif-student-syndrome, tab:pianif-dipendenze-pmbok.
Cap. 9: sec:squadre-pmbok, def:squadre-team-domain, def:squadre-project-team.
Cap. 10: sec:avanz-pmbok, def:avanz-measurement-domain, tab:avanz-pmbok-nasa.
Aggiunte dopo la verifica indipendente: def:pianif-management-reserve (cap. 8);
  def:avanz-moe, def:avanz-mop, def:avanz-evm (cap. 10).
```

```
RICHIESTA g4 -> notes/registro.md (§0.2, riga leach-1999-ccpm) e notes/tools/trova.py (OFFSET)
% motivo: lo scarto 0 non corrisponde al file: in testa alla pagina PDF 2 c'è «1», alla PDF 13
%   «12», alla PDF 17 «16»; il frontespizio (PDF 1) non è numerato. Pagina stampata = PDF - 1.
%   Rilievo confermato dalla verifica indipendente. g4 ha GIÀ portato tutte le \cite di Leach
%   dei cap. 8 e 10 alla pagina stampata e chiuso il \TBC del cap. 8.
% azione richiesta: registro §0.2 -> togliere leach-1999-ccpm dalla riga «0» e aggiungere
%   «| leach-1999-ccpm | 1 | numero in testa di pagina; frontespizio non numerato |»;
%   trova.py -> 'leach-1999-ccpm': 1.
% fonte: notes/sources/leach-1999-ccpm.txt, intestazioni di pagina
% stesso aggiornamento nei file condivisi: glossary/acronyms.tex righe 62 e 74
%   («leach-1999-ccpm, Abstract, p. 2» -> «Abstract, p. 1»).
```

## 6. Matrice delle fonti (`appendices/`, Appendice A)

```
RICHIESTA g4 -> appendices (tab:app-matrice)
% motivo: nuove fonti usate nei capitoli g4
pmbok-7: cap. 8 (Planning domain §2.4; §2.3.7 p. 126; glossario pp. 308, 315, 318, 323), cap. 9
  (Team domain §2.2), cap. 10 (Measurement domain §2.7). Tipo: linea guida (should/can).
goldratt-1997-cc: cap. 8 (pp. 4, 54, 64-69, 90-92). Tipo: romanzo (dialoghi e narrazione),
  fonte primaria CCPM; leach-1999-ccpm resta come articolo secondario.
```

## 7. Altri capitoli (solo segnalazioni, nessuna modifica fatta)

- Cap. 2: la p. 188 del PMBOK (progressive elaboration contro l'ambiguità) è citata anche nel
  cap. 8; definizione proprietaria in `def:pianif-progressive-elaboration`: il cap. 2 può
  richiamarla con `\richiamo{def:pianif-progressive-elaboration}{...}`.
- Cap. 6: il cap. 8 tratta le riserve di contingenza e di gestione nel Planning domain
  (§2.4.2.4, p. 138; glossario pp. 308, 315) e rimanda al cap. 6 per il §2.8.5 (risposte al
  rischio) con `\richiamo{sec:rischio-nasa}`. Se il cap. 6 crea una label propria per il PMBOK
  §2.8.5, conviene aggiornare il richiamo.
- Cap. 12: i concetti nuovi del cap. 8 utili alla checklist sono «lavoro nuovo o rischioso per
  primo» (PMBOK §2.4.2.1, p. 131), soglie fissate già nel piano (§2.4.8, p. 141) e ordini a
  lungo termine (`sec:pianif-long-lead`, ora anche con PMBOK §2.4.5–2.4.6).

## 8. Lacune

Da riportare in `notes/gaps.md` (proposte di nuove voci o aggiornamenti).

| Proposta | Lacuna | Dettaglio | Capitoli | Trattamento |
|---|---|---|---|---|
| G-02 (aggiornare) | Rolling wave: collocazione | Il passo di p. 126 è nel §2.3.7, non nel Planning domain; il PMBOK 7 non indica la lunghezza dell'orizzonte pianificato in dettaglio né quando aprire l'onda successiva | cap. 8 | nel testo: riquadro «che cosa il PMBOK 7 non dice» |
| G-03 (aggiornare) | Goldratt è un romanzo | Nessuna definizione formale di project buffer, feeding buffer, student syndrome: solo battute e narrazione (pp. 54, 65, 67); le cifre di pp. 66–67 sono una negoziazione fra personaggi | cap. 8 | riquadri con «dialogo e narrazione, non definizione formale»; riquadro sulle cifre del racconto |
| nuova | PMBOK 7: esiti dei domini non estratti | Fig. 2-13 (p. 128) e Tab. 2-6 (p. 143) per il Planning domain, Tab. 2-3 (p. 110) per il Team domain, Tab. 2-9 (p. 184) per il Measurement domain sono immagini senza testo nel file della cartella | cap. 8, 9, 10 | non riportati; riquadro «che cosa manca nel testo estratto». Possibile verifica a vista se l'orchestratore estrae le immagini delle pagine |
| nuova | PMBOK 7 senza «buffer» e «long-lead» | trova.py: 0 occorrenze di «buffer» e di «long lead»; la guida parla di riserve (§2.4.2.4) e di lead time dei materiali (§2.4.5) | cap. 8 | nessuna equivalenza con la CCPM; riquadro «riserve PMBOK e buffer CCPM» |
| G-09 / §0.2 | Leach: convenzione di pagina | Pagina stampata = PDF − 1; il registro indica ancora scarto 0 | cap. 8, 10 | RISOLTA nei capitoli: \cite alla pagina stampata, `\TBC` chiuso; resta da aggiornare registro e `trova.py` (sezione 5) |
| nuova | Filo DEW nei cap. 8–10 | Prima della revisione i cap. 8–10 non avevano esempi DEW. Il gruppo g4 non ha cercato nelle fonti DEW (CRS, GAO, Rheinmetall, gov.uk) passi su piani, buffer, squadre o metriche: sono fonti del cap. 11. Nei cap. 8–10 il filo DEW è solo un rimando al cap. 11 (esempio nel cap. 8), senza fatti nuovi | cap. 8, 9, 10 | nessun esempio DEW inventato; se l'orchestratore trova nel cap. 11 fatti datati adatti, il cap. 8 può richiamarli |
