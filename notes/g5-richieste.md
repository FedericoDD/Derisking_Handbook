# Richieste del gruppo g5 (cap. 11 «Casi di studio») all'orchestratore

Proprietario: g5. Data: 24/11/2026. Formato: `notes/registro.md` §4.
Ogni forma estesa e ogni testo è stato controllato con `notes/tools/trova.py`
(dettaglio in `notes/g5-verifica.md`). Il capitolo **non** usa `\gls` per le sigle
qui sotto: le scrive in chiaro. Se le voci entrano nel glossario, il capitolo resta
valido così com'è; g5 può poi passare a `\gls{...}` in una revisione successiva.

---

## 1. Acronimi (`glossary/acronyms.tex`)

```
RICHIESTA g5 -> glossary/acronyms.tex
% motivo: sigle usate nel cap. 11 (casi di studio), oggi scritte in chiaro
% fonte: indicata nel commento di ogni voce

% --- Casi di studio (aggiunte g5) -----------------------------------------------
% gao-23-105868, Highlights e p. 1 ("The Department of Defense (DOD)")
\newabbreviation{dod}{DOD}{Department of Defense}
% crs-r46925, Summary ("Directed energy (DE) weapons"); crs-r41526 usa anche
% "directed energy weapon (DEW)" (sez. «Scope, Sources, and Terminology»)
\newabbreviation{de}{DE}{directed energy}
% gao-23-105868, elenco delle tabelle ("High Energy Laser (HEL)"); crs-r46925, Summary
% scrive "high-energy lasers (HELs)"
\newabbreviation{hel}{HEL}{high energy laser}
% govuk-2022-dragonfire ("laser directed energy weapon (LDEW)")
\newabbreviation{ldew}{LDEW}{laser directed energy weapon}
% govuk-2022-dragonfire ("Defence Science and Technology Laboratory (Dstl)")
\newabbreviation[description={Defence Science and Technology Laboratory (Regno Unito)}]{dstl}{Dstl}{Defence Science and Technology Laboratory}
% govuk-2022-dragonfire ("UK Ministry of Defence (MOD)")
\newabbreviation[description={Ministry of Defence (Regno Unito)}]{mod}{MOD}{Ministry of Defence}
% rheinmetall-2022 ("Federal Office of Bundeswehr Equipment, ..."); navalnews-2021 scrive
% "Federal Office for Bundeswehr Equipment, ..." (stessa sigla)
\newabbreviation[description={Federal Office of Bundeswehr Equipment, Information
  Technology and In-Service Support (Germania). Naval News 2021 scrive «Federal Office
  for»}]{baainbw}{BAAINBw}{Federal Office of Bundeswehr Equipment, Information Technology and In-Service Support}
% crs-r41526, sez. «Recent Developments» ("The Office of Naval Research (ONR)")
\newabbreviation{onr}{ONR}{Office of Naval Research}
% crs-r41526, sez. «Summary» e «Introduction» ("initial operational capability (IOC)");
% stessa espansione in boehm-2000-spiral, p. 5 ("Initial Operational Capability (IOC)"),
% ma con significato di anchor point: se il cap. 6 usa IOC, valutare due voci (regola 3)
\newabbreviation[description={initial operational capability (CRS R41526). In Boehm
  2000 \enquote{Initial Operational Capability} è un anchor point del modello a spirale}]{ioc}{IOC}{initial operational capability}
% crs-r41526, sez. «Footnotes», nota 1 ("A program of record, or POR")
\newabbreviation{por}{POR}{program of record}
% crs-r41526, sez. «Types of Lasers...» ("fiber solid state lasers (SSLs)")
\newabbreviation{ssl}{SSL}{solid state laser}
% crs-r41526, sez. «Potential Advantages...» ("Phalanx Close-In Weapon System (CIWS)")
\newabbreviation{ciws}{CIWS}{Close-In Weapon System}
% rheinmetall-2023 ("laser weapon demonstrator (LWD)")
\newabbreviation{lwd}{LWD}{laser weapon demonstrator}
```

Attenzione (regola 3), da non fondere in una sola voce:

- **UAS**: GAO-23-105868, p. 15, «uncrewed aerial systems (UAS)» (il GAO dichiara di usare
  *uncrewed* al posto di *unmanned*, nota 20); CRS R46925, Summary e p. 1,
  «counter-unmanned aircraft systems (C-UAS)». Il cap. 11 scrive «droni» o «UAV» come le
  fonti; nessuna voce richiesta.
- **SWaP**: CRS R46925, p. 17, «size, weight, and power (SWaP)»; GAO-23-105868, p. 19,
  scrive «Space, weight, and power» e non usa la sigla. Il cap. 11 lo segnala in un
  riquadro `attenzione`. Se serve una voce, va attribuita al solo CRS:

```
RICHIESTA g5 -> glossary/acronyms.tex (facoltativa)
% crs-r46925, p. 17. GAO-23-105868, p. 19, scrive "space, weight, and power" senza sigla
\newabbreviation[description={size, weight, and power (CRS R46925, p.~17). Il GAO
  (GAO-23-105868, p.~19) scrive \enquote{space, weight, and power}}]{swap}{SWaP}{size, weight, and power}
```

## 2. Definizioni (`glossary/definitions.tex`)

Entrambi i riquadri `definizione` sono pubblicati nel cap. 11 (§ 11.2) con il testo
originale verificato (C039, C044 in `g5-verifica.md`).

```
RICHIESTA g5 -> glossary/definitions.tex
% motivo: riquadri definizione pubblicati in cap. 11, sec:casi-laws
% fonte: crs-r41526, sez. «Footnotes», nota 1 e nota 20
\newglossaryentry{gl-programma-di-record}{name={Programma di record},user1={program of record},
  description={Termine usato talvolta dai funzionari del DOD per indicare, in generale, un
  programma inserito nel piano pluriennale della difesa (FYDP) destinato a fornire una
  capacità nuova, migliorata o continuativa (materiale, arma, sistema informativo o
  servizio) in risposta a un bisogno approvato},
  user2={CRS R41526, sez.~«Footnotes», nota~1}}
\newglossaryentry{gl-rappresentativo-minaccia}{name={Rappresentativo della minaccia},user1={threat-representative},
  description={Detto di un UAV in generale simile, per progetto e capacità, agli UAV
  impiegati da potenziali avversari},
  user2={CRS R41526, sez.~«Footnotes», nota~20}}
```

## 3. Bibliografia (`bib/references.bib`)

### 3.1 Autore di CRS R41526 (proposta di chiusura della lacuna G-10)

Il CRS R46925 attribuisce il rapporto R41526 a Ronald O'Rourke:
«CRS Report R41526, Navy Shipboard Lasers for Surface, Air, and Missile Defense:
Background and Issues for Congress, by Ronald O'Rourke» (crs-r46925, p. 19, nota 99;
verificato con `trova.py`). È un'attribuzione di seconda mano, da un altro rapporto CRS.

```
RICHIESTA g5 -> bib/references.bib (voce crs-r41526)
% motivo: lacuna G-10 (autore assente nella copia HTML)
% fonte: crs-r46925, p. 19, nota 99
  author       = {O'Rourke, Ronald},
  note         = {Autore non riportato nel file HTML; attribuito da CRS R46925, p.~19,
                  nota~99. File: web/CRS\_R41526\_Navy\_Shipboard\_Lasers\_2015-06-12.html}
```

Se l'orchestratore preferisce mantenere l'autore istituzionale, basta aggiornare il campo
`note` con l'attribuzione e lasciare `author = {{Congressional Research Service}}`.

### 3.2 Riga troppo lunga in bibliografia (overfull 36,5 pt)

Nella build privata g5 l'unico overfull (36,5 pt) è nella bibliografia, voce
`rheinmetall-2022`: il nome del file nel campo `note` non va a capo. Proposta: racchiudere
i nomi dei file in `\path{...}` (pacchetto `url`, già caricato da `hyperref`) in tutte le
voci, per esempio:

```
RICHIESTA g5 -> bib/references.bib (voce rheinmetall-2022, e in generale)
  note         = {Comunicato aziendale. File:
                  \path{web/Rheinmetall_2022-10-27_first_operational_tests_laser.html}}
```

## 4. Registro (`notes/registro.md`), cap. 11

### 4.1 Label esposte dal cap. 11

Impegni del registro, tutti presenti: `cap:casi-di-studio`, `sec:casi-laws`,
`sec:casi-rheinmetall`, `sec:casi-dragonfire`, `sec:casi-gao`, `tab:casi-cronologia`.

Label aggiuntive (prefisso `casi`):

```
RICHIESTA g5 -> notes/registro.md (cap. 11, riga «Label»)
sec:casi-lettura, sec:casi-mshorad, sec:casi-cronologia, sec:casi-osservazioni,
tab:casi-fonti, tab:casi-rheinmetall-confronto, tab:casi-gao-barriere, tab:casi-osservazioni
```

### 4.2 Concetto aggiunto: DE M-SHORAD

Il cap. 11 (`sec:casi-mshorad`) riporta i fatti datati del DE M-SHORAD (CRS R46925,
pp. 9–10: luglio 2021, 2022, 2023, febbraio 2024) e rimanda a `sec:compl-lab-tattico`
per la frase dei funzionari sul laboratorio e l'ambiente tattico, senza citarla. Proposta
per il registro: il cap. 2 resta proprietario della citazione, il cap. 11 della cronologia.

```
RICHIESTA g5 -> notes/registro.md (tabella cap. 11)
| DE M-SHORAD: fatti datati (shoot-off lug. 2021, prove 2022-2023, schieramento feb. 2024) | crs-r46925, pp. 9–10 | pratica osservata riferita (stampa); la frase «lab vs tactical» resta al cap. 2 |
```

### 4.3 Label di altri capitoli usate dal cap. 11

Da controllare nella build completa (nella build privata risultano indefinite, come
previsto): `sec:intro-fonti`, `app:C`, `sec:maturita-trl-nasa`, `tab:maturita-trl`,
`sec:maturita-transizione`, `sec:maturita-gao`, `sec:rischio-icsm`, `sec:rischio-spirale`,
`sec:avanz-ultralytics`, `sec:compl-lab-tattico`, `cap:maturita-tecnologica`,
`cap:filosofia-modelli`, `cap:sviluppo-guidato-rischio`, `cap:misurare-avanzamento`,
`cap:trade-off-set-based`, `cap:pianificazione-buffer`.

## 5. Proposte per la checklist del cap. 12 (tracciate al cap. 11)

Solo proposte: la checklist è dell'orchestratore. Ogni voce ha fonte e paragrafo.

| Voce proposta | Paragrafo | Fonte | Tipo di enunciato |
|---|---|---|---|
| Se il prototipo deve diventare un programma, individuare il partner di transizione e redigere un accordo entro il primo anno | `sec:casi-gao` | gao-23-105868, p. 24, nota 26 (DOD Prototyping Guidebook v2.0 riportata dal GAO) e p. 32 (raccomandazioni 1–2) | raccomandazione di un ente di controllo; guida DOD nota solo tramite GAO |
| Documentare come si raccoglie, si traccia e si incorpora il riscontro degli utenti | `sec:casi-gao` | gao-23-105868, pp. 28–32 (raccomandazioni 3–4) | raccomandazione di un ente di controllo |
| Verificare presto potenza, raffreddamento, ventilazione e antincendio della piattaforma | `sec:casi-laws`, `sec:casi-gao` | crs-r41526, sez. «Implications for Ship Design and Acquisition», «Appendix C»; gao-23-105868, pp. 19–20, 26 | pratica osservata |
| Prevedere nel calendario le autorizzazioni di sicurezza e regolamentari per le prove | `sec:casi-dragonfire` | gao-23-105868, p. 20; govuk-2024-dragonfire | pratica osservata (GAO, USA); comunicato governativo (UK) |
| Riportare ogni numero con la sua fonte; non scegliere fra valori discordanti | `sec:casi-lettura` | crs-r41526 (33 kW; nota 71: 32 kW; stampa: 30 kW); crs-r46925, p. 13 (30 kW) | analisi degli autori su fatti verificati |

## 6. Macro

Nessuna macro obbligatoria. Facoltativa, per alleggerire il sorgente (il cap. 11 usa
`\enquote{\foreignlanguage{english}{...}}` circa 90 volte):

```
RICHIESTA g5 -> style/pmdoc.sty (facoltativa)
% Citazione breve in inglese nel testo italiano: virgolette italiane, sillabazione inglese
\newcommand{\citen}[1]{\enquote{\foreignlanguage{english}{#1}}}
```

---

## Lacune

Nuove lacune trovate scrivendo il cap. 11 (proposta di testo per `notes/gaps.md`). Tutte
controllate con `grep` su `notes/sources/*.txt` (24/11/2026).

| ID proposto | Argomento | Che cosa manca | Dove serve | Trattamento nel testo |
|---|---|---|---|---|
| G-21 | LaWS dopo il 2015 | Nessuna fonte dice se il programma di record (previsto «in the FY2018 time frame») e la IOC (FY2020 o FY2021) si siano realizzati. CRS R46925 cita solo l'installazione 2014 sulla Ponce (p. 13) e i programmi successivi | cap. 11, `sec:casi-laws` | scritto «Le fonti della cartella non dicono se queste previsioni si siano realizzate» |
| G-22 | Rheinmetall–MBDA: date intermedie | Data del collaudo in fabbrica a Unterlüß e data dell'installazione a Kiel non riportate (rheinmetall-2022); il comunicato 2023 dà solo «June 2022» per l'integrazione a bordo. Nessuna fonte sul seguito dopo settembre 2023 | cap. 11, Tab. `tab:casi-rheinmetall-confronto`, `tab:casi-cronologia` | «data non riportata» |
| G-23 | DragonFire: piano originale e date delle prove | Nessuna fonte riporta la data prevista in origine (base di «five years faster than originally planned»); i comunicati non datano le prove (solo la pubblicazione); non dicono se il poligono delle Ebridi sia a terra o in mare | cap. 11, `sec:casi-dragonfire` | riquadro `attenzione`; in tabella «pubblicazione:» e «tipo di ambiente non specificato» |
| G-24 | «Minimum Deployable Capability» | Usata in govuk-2025-dragonfire (citazione di un dirigente Leonardo UK), mai definita. Rischio di confusione con MVP (G-20) | cap. 11 | nessuna definizione; rimando a G-20 |
| G-25 | DOD Prototyping Guidebook (v2.0, 2019; v3.0, 2022) | Nota solo tramite GAO-23-105868 (pp. 10, 23–24, nota 26); non nella cartella | cap. 11; eventualmente cap. 4 e 12 | «secondo il GAO, la guida…» (fonte secondaria) |
| G-26 | Programmi esaminati dal GAO | GAO-23-105868 non nomina i sette programmi esaminati: non si possono collegare i suoi esempi (per esempio «eight prototypes … starting in 2020», p. 30) a LaWS, ODIN o HELIOS | cap. 11 | nessun collegamento scritto |
| G-27 | DE M-SHORAD dopo febbraio 2024 | Esito della valutazione dei soldati e decisione successiva non riportati (CRS R46925 è aggiornato all'11/07/2024) | cap. 11, `sec:casi-mshorad` | solo fatti fino a febbraio 2024 |
| G-28 | Dati di prova dei casi | Nessuna fonte riporta criteri di successo, dati quantitativi di prova o problemi incontrati per Rheinmetall–MBDA e DragonFire (capacità di DragonFire «classified») | cap. 11 | estende G-18 |
| G-10 (aggiornamento) | Autore di CRS R41526 | Attribuito a Ronald O'Rourke da CRS R46925, p. 19, nota 99 | bibliografia | vedi richiesta 3.1 |
