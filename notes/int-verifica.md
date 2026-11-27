# Verifica delle affermazioni dell'orchestratore (integrazione)

Proprietario: orchestratore. Data: 25/11/2026. File verificati: `chapters/01-introduzione.tex`,
`chapters/12-checklist-pre-fase-a.tex`, `appendices/A-matrice-fonti.tex` (generato),
`appendices/B-corrispondenza-terminologica.tex`, `appendices/C-fonti-mancanti.tex` (generato),
`glossary/acronyms.tex`, `glossary/definitions.tex`, `bib/references.bib`, `notes/registro.md`,
`notes/gaps.md`, `notes/tools/trova.py`.

## Metodo

- Ogni riga: testo (affermazione) | fonte | §/pagina | citazione (frammento di riscontro, al massimo
  12 parole: regola delle citazioni brevi anche nei log) | esito.
- Citazioni verbatim: verificate in automatico con `notes/tools/verifica_citazioni.py` (testo normalizzato
  cercato pagina per pagina nella fonte citata, pagina stampata come in `trova.py`); i casi non trovati
  in automatico sono stati verificati a mano con `trova.py`/`grep` e sono segnati VERIFICATO (a mano).
- Affermazioni in parafrasi, pagine, sezioni, forme estese e assenze: `trova.py`/`grep` mirati.
- Esiti: VERIFICATO; VERIFICATO (a mano); CORRETTO (la verifica ha cambiato il testo o la pagina);
  ASSENZA CONFERMATA (per le lacune). Nessuna voce NON TROVATO è rimasta nel testo.
- Boehm 1986 (scansione): non citato nei file dell'orchestratore.

## 1. Correzioni al registro e a `trova.py` (verificate prima di applicarle)

| # | Testo | Fonte | §/pagina | Citazione | Esito |
|---|---|---|---|---|---|
| R01 | Tailoring PMBOK: Guida, sez. 3, pp. 197–216; la p. 217 apre la sez. 4 | pmbok-7 | p. 197; p. 217 | «3 Tailoring 3.1 OVERVIEW» (p. 197); «4 Models, Methods, and Artifacts» (p. 217); piè di pagina 197, 216, 217 | VERIFICATO; registro A2.4 CORRETTO |
| R02 | Development approach domain §2.3 fino a p. 126; §2.4 da p. 127 | pmbok-7 | pp. 126–127 | «2.4 PLANNING PERFORMANCE DOMAIN» a p. 127 | VERIFICATO; A2.4 CORRETTO |
| R03 | Rolling wave nel §2.3.7, p. 126, non nel Planning domain | pmbok-7 | §2.3.7, p. 126 | «2.3.7 INTERACTIONS WITH OTHER PERFORMANCE DOMAINS» … «rolling wave planning and progressive elaboration» | VERIFICATO; A2.4 CORRETTO |
| R04 | L'estratto ICSM non contiene il cap. 4 (solo il titolo nell'indice, p. x) | boehm-2014-icsm | pdf 15 (p. x); pdf 34–49 | «Chapter 4 The Fourth Principle: Evidence- and Risk-Based Decisions 97» solo nell'indice; intestazioni delle pagine: solo cap. 3, pp. 81–96 | VERIFICATO; A2.4 CORRETTO |
| R05 | Leach: pagina stampata = PDF − 1 (numero in testa alla pagina; frontespizio non numerato) | leach-1999-ccpm | pdf 1–19 | prima riga delle pagine PDF 2…19: «1»…«18»; PDF 1: frontespizio | VERIFICATO; registro §0.2 e `trova.py` CORRETTI (scarto 1) |
| R06 | Model philosophy §3.2.6 a p. 9 | ecss-e-hb-10-02a | §3.2.6, p. 9 | «3.2.6 model philosophy» (pagina PDF 9, scarto 0) | VERIFICATO; cap. 7 del registro CORRETTO |
| R07 | Trade Study interamente a p. 195 | nasa-seh-2016 | App. B, p. 195 | «Trade Study» (voce del glossario a p. 195) | VERIFICATO; CORRETTO |
| R08 | TRA nella Tab. G.1-1, p. 207; TRAR nel glossario p. 194; AD2 p. 176 | nasa-seh-2016 | pp. 207, 194, 176 | «Initial Technology Readiness Assessment (TRA) is available»; «Technology Readiness Assessment Report: A doc-»; «Advancement Degree of Difficulty Assessment (AD2): The process» | VERIFICATO; CORRETTO |
| R09 | «It is extremely important that a TA process be defined…» e l'elenco per la Pre-Phase A sono nel §G.2, pp. 207–208 | nasa-seh-2016 | §G.2, pp. 207–208 | «G.2 Inputs/Entry Criteria» (p. 207); «at the beginning of Pre-Phase A, the following should be provided» (p. 208) | VERIFICATO; CORRETTO |
| R10 | Definizione SBCE nell'introduzione, prima di «Background» | sobek-1999-sbce | riga 179 (Background: riga 183) | «begins by broadly considering sets of possible solutions» | VERIFICATO; CORRETTO |
| R11 | Fig. 2.5-1: testo DAU, didascalia INCOSE | nasa-seh-2016 | p. 12; p. 13 | «This figure, obtained from the Defense Acquisition University»; «Adapted from INCOSE-TP-2003-002-04, 2015» | VERIFICATO; insidia 0.4 CORRETTA |
| R12 | NASA MDR/SDR fra le revisioni della Fase A (riquadro) | nasa-seh-2016 | §3.4, p. 25 | «Reviews • SRR • MDR/SDR» | VERIFICATO (la p. 24 del registro è il riquadro delle attività; le revisioni sono a p. 25) |

## 2. Acronimi aggiunti a `glossary/acronyms.tex` (forma estesa verificata)

| # | Voce | Fonte | Pagina (trova.py) | Citazione | Esito |
|---|---|---|---|---|---|
| A001 | `sir` | `nasa-seh-2016` | pdf 23 | p. 13 | ical Design Review SRR System Requirements Review SIR System Integration Review SDR … | VERIFICATO |
| A002 | `trr` | `nasa-seh-2016` | pdf 185 | p. 175 | l SECoP Systems Engineering Community of Practice TRR Test Readiness Review SEMP … | VERIFICATO |
| A003 | `sar` | `nasa-seh-2016` | pdf 28 | p. 18 | nt Review PRR – Production Readiness Review SAR – System Acceptance Review … | VERIFICATO |
| A004 | `plar` | `nasa-seh-2016` | pdf 28 | p. 18 | eview PFAR – Post-Flight Assessment Review PLAR – Post-Launch Assessment Review PRR … | VERIFICATO |
| A005 | `cerr` | `nasa-seh-2016` | pdf 28 | p. 18 | ategy Meeting CDR – Critical Design Review CERR – Critical Events Readiness … | VERIFICATO |
| A006 | `dr-nasa` | `nasa-seh-2016` | pdf 28 | p. 18 | view CERR – Critical Events Readiness Review DR – Decommissioning Review DRR … | VERIFICATO |
| A007 | `drr` | `nasa-seh-2016` | pdf 23 | p. 13 | Preliminary Design Review DR/DRR Decommissioning/Disposal Readiness Review Adapted from INCOSE-TP-2003-002-04, 2015 FIGURE … | VERIFICATO |
| A008 | `orr-nasa` | `nasa-seh-2016` | pdf 23 | p. 13 | tegration Review SDR System Definition Review ORR Operational Readiness Review PDR Preliminary … | VERIFICATO |
| A009 | `frr-nasa` | `nasa-seh-2016` | pdf 28 | p. 18 | nt FAD – Formulation Authorization Document FRR – Flight Readiness Review KDP … | VERIFICATO |
| A010 | `orr-ecss` | `ecss-m-st-10c` | pdf 11 | p. 11 | cost plan OBS organizational breakdown structure ORR operational readiness review PDR preliminary … | VERIFICATO |
| A011 | `frr-ecss` | `ecss-m-st-10c` | pdf 11 | p. 11 | ELR end‐of‐life review ETC estimate to completion FRR flight readiness review GSE … | VERIFICATO |
| A012 | `lrr` | `ecss-m-st-10c` | pdf 11 | p. 11 | egrated logistic support ITT invitation to tender LRR launch readiness review MCR … | VERIFICATO |
| A013 | `crr` | `ecss-m-st-10c` | pdf 11 | p. 11 | ent baseline cost plan CDR critical design review CRR commissioning result review … | VERIFICATO |
| A014 | `elr` | `ecss-m-st-10c` | - |  | VERIFICATO (a mano): grafia con trattino tipografico, ECSS-M-ST-10C p. 11 «ELR end‐of‐life review»; HB p. 10 «MU mock‐up» |
| A015 | `semp` | `nasa-seh-2016` | pdf 25 | p. 15 | xpertise needed. This also includes preparing the Systems Engineering Management Plan (SEMP) … | VERIFICATO |
| A016 | `abc` | `nasa-seh-2016` | pdf 35 | p. 25 | and Budget (OMB). This external commitment is the Agency Baseline Commitment (ABC). … | VERIFICATO |
| A017 | `lcc` | `nasa-seh-2016` | pdf 184 | p. 174 | Breakdown Structure KSC Kennedy Space Center PCA LCC Life Cycle Cost Physical … | VERIFICATO |
| A018 | `fa` | `nasa-seh-2016` | pdf 28 | p. 18 | oning Review DRR – Disposal Readiness Review FA – Formulation Agreement FAD … | VERIFICATO |
| A019 | `npr` | `nasa-seh-2016` | pdf 8 | p. -2 | elivery of products, and accommodating updates to NASA Procedural Requirements (NPR) 7123.1. … | VERIFICATO |
| A020 | `dod-crs` | `crs-r46925` | pdf 2 | p. -2 | ce the 1960s, some experts have observed that the Department of Defense … | VERIFICATO |
| A021 | `uas-crs` | `crs-r46925` | pdf 2 | p. -2 | air defense (SHORAD); Specialist in Naval Affairs counter-unmanned aircraft systems (C-UAS); and … | VERIFICATO |
| A022 | `uas-gao` | `gao-23-105868` | pdf 19 | p. 15 | strations to successfully disable, or shoot down, uncrewed aerial systems (UAS), also … | VERIFICATO |
| A023 | `rccto` | `crs-r46925` | pdf 7 | p. 3 | Army Advances 300kW-class Laser Prototype,” Army Rapid Capabilities and Critical Technologies Office, … | VERIFICATO |
| A024 | `de-m-shorad` | `crs-r46925` | pdf 13 | p. 9 | aging three major Army DE weapons programs: • • • Directed Energy … | VERIFICATO |
| A025 | `tma` | `nasa-seh-2016` | pdf 81 | p. 71 | nical reviews of the data and analyses, including technology maturity assessments, are … | VERIFICATO |
| A026 | `ad2` | `nasa-seh-2016` | pdf 183 | p. 173 | EEE Electrical, Electronic, and Electromechanical Advancement Degree of Difficulty Assessment EFFBD Enhanced … | VERIFICATO |
| A027 | `tra` | `nasa-seh-2016` | pdf 49 | p. 39 | ly Compliant Fully Compliant Tailor Tailor Tailor Technology Readiness Assessment Documentation Fully … | VERIFICATO |
| A028 | `trar` | `nasa-seh-2016` | pdf 204 | p. 194 | ls who are assigned to a specific technical task. Technology Readiness Assessment … | VERIFICATO |
| A029 | `pbs` | `nasa-seh-2016` | pdf 64 | p. 54 | an be used for defining a design solution for the Product Breakdown … | VERIFICATO |
| A030 | `dod-gao99` | `gao-nsiad-99-162` | pdf 3 | p. 1 | best practices offer improvements to the way the Department of Defense (DOD) … | VERIFICATO |
| A031 | `afrl` | `gao-nsiad-99-162` | pdf 4 | p. 2 | onal Aeronautics and Space Administration and the Air Force Research Laboratory use … | VERIFICATO |
| A032 | `mta` | `gao-26-108457` | pdf 3 | p. -9 | programs (MDAP). DOD has increased its use of the middle tier of … | VERIFICATO |
| A033 | `st` | `gao-nsiad-99-162` | pdf 10 | p. 8 | DOD Projects May Provide Lessons on How to Enable S&T Organizations to … | VERIFICATO |
| A034 | `seh` | `nasa-seh-2016` | pdf 1 | p. -9 | Aeronautics and Space Administration design test NASA SYSTEMS ENGINEERING HANDBOOK fly integrate … | VERIFICATO |
| A035 | `lco` | `boehm-2000-spiral` | pdf 17 | p. 5 | commitments with three anchor point milestones: − Life Cycle Objectives (LCO) − … | VERIFICATO |
| A036 | `lca` | `boehm-2000-spiral` | pdf 17 | p. 5 | point milestones: − Life Cycle Objectives (LCO) − Life Cycle Architecture (LCA) … | VERIFICATO |
| A037 | `ioc-boehm` | `boehm-2000-spiral` | pdf 17 | p. 5 | bjectives (LCO) − Life Cycle Architecture (LCA) − Initial Operational Capability (IOC) … | VERIFICATO |
| A038 | `ioc-gao` | `gao-26-108457` | pdf 29 | p. 17 | nitial operational capability (IOC). 40 Many of 40IOC usually means that a … | VERIFICATO |
| A039 | `ioc-crs` | `crs-r41526` | riga 138 | ecord in "the FY2018 time frame" and achieving an initial operational capability … | VERIFICATO |
| A040 | `ridm` | `nasa-seh-2016` | pdf 152 | p. 142 | management to entail two complementary processes: Risk-Informed Decision Making (RIDM) and CRM. … | VERIFICATO |
| A041 | `crm` | `nasa-seh-2016` | pdf 152 | p. 142 | ent (RM) approach was based almost exclusively on Continuous Risk Management (CRM), … | VERIFICATO |
| A042 | `bb` | `ecss-e-hb-10-02a` | pdf 10 | p. 10 | Meaning AR acceptance review ARPT analysis report BB Breadboard CDR critical design … | VERIFICATO |
| A043 | `eqm` | `ecss-e-hb-10-02a` | pdf 10 | p. 10 | EMC electromagnetic compatibility EOL end‐of‐life EQM engineering qualification model FM flight model … | VERIFICATO |
| A044 | `qm` | `ecss-e-hb-10-02a` | pdf 11 | p. 11 | review PTR post test review QA quality assurance QM qualification model QR … | VERIFICATO |
| A045 | `fm` | `ecss-e-hb-10-02a` | pdf 10 | p. 10 | L end‐of‐life EQM engineering qualification model FM flight model FMECA failure mode … | VERIFICATO |
| A046 | `fs` | `ecss-e-hb-10-02a` | pdf 10 | p. 10 | criticality analysis FRR flight readiness review FS flight spare GPS global positioning … | VERIFICATO |
| A047 | `ltm` | `ecss-e-hb-10-02a` | pdf 10 | p. 10 | n for Standardisation LRR launch readiness review LTM Life Test Model MU … | VERIFICATO |
| A048 | `mu` | `ecss-e-hb-10-02a` | - |  | VERIFICATO (a mano): grafia con trattino tipografico, ECSS-M-ST-10C p. 11 «ELR end‐of‐life review»; HB p. 10 «MU mock‐up» |
| A049 | `sm` | `ecss-e-hb-10-02a` | pdf 11 | p. 11 | view of design report S/C spacecraft S/W software SM structural model SRR … | VERIFICATO |
| A050 | `thm` | `ecss-e-hb-10-02a` | pdf 11 | p. 11 | e validation facility TCL test configuration list ThM thermal model TPRO Test … | VERIFICATO |
| A051 | `stm` | `ecss-e-hb-10-02a` | pdf 11 | p. 11 | model SRR system requirements review SS subsystem STM structural‐thermal model SVF software … | VERIFICATO |
| A052 | `efm` | `ecss-e-hb-10-02a` | pdf 29 | p. 29 | identifier. See also ECSS‐E‐ ST‐10‐03. 5.2.5.2.8 Electrical and Functional Model (EFM) The … | VERIFICATO |
| A053 | `dod-gao26` | `gao-26-108457` | pdf 3 | p. -9 | s quo of slow, linear development approaches. The Department of Defense (DOD) … | VERIFICATO |
| A054 | `mdap` | `gao-26-108457` | pdf 3 | p. -9 | m events and milestones for some of the costliest major defense acquisition … | VERIFICATO |
| A055 | `pmp` | `ecss-m-st-10c` | pdf 5 | p. 5 | 34 Annex A (normative) Project management plan (PMP) – DRD ............................35 Annex … | VERIFICATO |
| A056 | `pmp-abbr` | `ecss-m-st-10c` | pdf 11 | p. 11 | al readiness review PDR preliminary design review PMP project management plan PRD … | VERIFICATO |
| A057 | `wbs` | `ecss-m-st-10c` | pdf 11 | p. 11 | request for quote SRR system requirements review WBS work breakdown structure WP … | VERIFICATO |
| A058 | `wp` | `ecss-m-st-10c` | pdf 11 | p. 11 | requirements review WBS work breakdown structure WP work package 11 | VERIFICATO |
| A059 | `obs` | `ecss-m-st-10c` | pdf 11 | p. 11 | A not applicable OBCP original baseline cost plan OBS organizational breakdown structure … | VERIFICATO |
| A060 | `wbs-nasa` | `nasa-seh-2016` | pdf 185 | p. 175 | n and Validation SMA Safety and Mission Assurance WBS Work Breakdown Structure … | VERIFICATO |
| A061 | `moe` | `nasa-seh-2016` | pdf 184 | p. 174 | (U.K.) Ministry of Defense Architecture Framework MOE Measure of Effectiveness PPD (U.S.) … | VERIFICATO |
| A062 | `mop` | `nasa-seh-2016` | pdf 184 | p. 174 | tiveness PPD (U.S.) Presidential Policy Directive MOP Measure of Performance PRA Probabilistic … | VERIFICATO |
| A063 | `mop-pmbok` | `pmbok-7` | pdf 95 | p. 95 | managers will focus on measures of performance for the project and its … | VERIFICATO |
| A064 | `kpp` | `nasa-seh-2016` | pdf 184 | p. 174 | Key Driving Requirement OWL Web Ontology Language KPP Key Performance Parameter PBS … | VERIFICATO |
| A065 | `hwil` | `nasa-seh-2016` | pdf 130 | p. 120 | st and schedule overruns. • Hardware-In-the-Loop (HWIL) should be accounted for in … | VERIFICATO; in App. A la grafia è «HardWare-In-the-Loop» (grep sul .txt, riga 9916) |
| A066 | `hitl` | `nasa-seh-2016` | pdf 131 | p. 121 | hnical Management • Similarly, Human-In-The-Loop (HITL) evaluations identify contingency operational iss | VERIFICATO |
| A067 | `evm` | `nasa-seh-2016` | pdf 183 | p. 173 | ence EO (U.S.) Executive Order EOM End of Mission EVM Earned Value … | VERIFICATO |
| A068 | `kpi` | `pmbok-7` | pdf 166 | p. 166 | ctive actions. 2.7.1.1 Key Performance Indicators Key performance indicators (KPIs) for projects … | VERIFICATO |
| A069 | `sv` | `pmbok-7` | pdf 170 | p. 170 | Schedule variance (SV). A simple schedule variance is determined by look | VERIFICATO |
| A070 | `spi` | `pmbok-7` | pdf 170 | p. 170 | d value graph illustrating the schedule variance. Schedule performance index (SPI). Schedule … | VERIFICATO |
| A071 | `cv` | `pmbok-7` | pdf 170 | p. 170 | t. This term may be referred to as the burn rate. Cost … | VERIFICATO |
| A072 | `cpi` | `pmbok-7` | pdf 170 | p. 170 | arned value graph illustrating the cost variance. Cost performance index (CPI). An … | VERIFICATO |
| A073 | `eac-ecss` | `ecss-m-st-10c` | pdf 11 | p. 11 | ning result review DRL document requirements list EAC estimate at completion EGSE … | VERIFICATO |
| A074 | `etc-ecss` | `ecss-m-st-10c` | pdf 11 | p. 11 | l ground support equipment ELR end‐of‐life review ETC estimate to completion FRR … | VERIFICATO |
| A075 | `eac-pmbok` | `pmbok-7` | pdf 174 | p. 174 | see The Standard for Earned Value Management [2]. Estimate at completion (EAC). … | VERIFICATO |
| A076 | `etc-pmbok` | `pmbok-7` | pdf 174 | p. 174 | en in the future. Quantitative forecasts include: Estimate to complete (ETC).3 An … | VERIFICATO |
| A077 | `toc` | `leach-1999-ccpm` | pdf 3 | p. 3 | rlying development of his system improvements the Theory of Constraints, or TOC. … | VERIFICATO |
| A078 | `ccpm` | `leach-1999-ccpm` | pdf 1 | p. 1 | Critical Chain Project Management Improves Project Performance By Larry P. Leach Ad | VERIFICATO |
| A079 | `pmbok-leach` | `leach-1999-ccpm` | pdf 2 | p. 2 | a substantial step in ongoing improvement to the Project Management Body of … | VERIFICATO |
| A080 | `dod-gao23` | `gao-23-105868` | pdf 2 | p. -2 | ch as missiles, including lower per-use cost. The Department of Defense (DOD) … | VERIFICATO |
| A081 | `de` | `crs-r46925` | pdf 2 | p. -2 | nergy Weapons: Background and Issues for Congress Directed energy (DE) weapons use … | VERIFICATO |
| A082 | `dew-crs41` | `crs-r41526` | riga 170 | about 10 nautical miles.2 Lasers are one type of directed energy weapon … | VERIFICATO |
| A083 | `hel-gao` | `gao-23-105868` | pdf 3 | p. -1 | AO Products 40 Tables Table 1: Characteristics of High Energy Laser (HEL) … | VERIFICATO |
| A084 | `hel-crs` | `crs-r46925` | pdf 2 | p. -2 | and issues for Congress on DE weapons, including high-energy lasers (HELs) and … | VERIFICATO |
| A085 | `ldew` | `govuk-2022-dragonfire` | riga 130 | as hosted the UK’s first high-powered, long range laser directed energy weapon … | VERIFICATO |
| A086 | `dstl` | `govuk-2022-dragonfire` | riga 130 | DragonFire laser directed energy weapon The MOD’s Defence Science and Technology Laboratory … | VERIFICATO |
| A087 | `mod` | `govuk-2022-dragonfire` | riga 156 | ination of significant joint investment by the UK Ministry of Defence (MOD) … | VERIFICATO |
| A088 | `baainbw` | `rheinmetall-2022` | riga 31 | rom the air were carried out and organised by the Federal Office … | VERIFICATO |
| A089 | `baainbw-nn` | `navalnews-2021` | riga 71 | have a different design. MBDA picture. Germany’s Federal Office for Bundeswehr Equipment, … | VERIFICATO |
| A090 | `onr` | `crs-r41526` | riga 320 | ing or fired at an operational moving target. The Office of Naval … | VERIFICATO |
| A091 | `por` | `crs-r41526` | riga 1170 | For FY-20-21," Inside the Navy, March 24, 2014. A program of record, … | VERIFICATO |
| A092 | `ssl` | `crs-r41526` | riga 138 | ers for potential use on Navy surface ships—fiber solid state lasers (SSLs), … | VERIFICATO |
| A093 | `ciws` | `crs-r41526` | riga 186 | temporarily withdraw from the battle. The Phalanx Close-In Weapon System (CIWS) that … | VERIFICATO |
| A094 | `lwd` | `rheinmetall-2023` | riga 37 | and GmbH and Rheinmetall After integration of the laser weapon demonstrator (LWD) … | VERIFICATO |
| A095 | `swap` | `crs-r46925` | pdf 21 | p. 17 | control to militarily useful levels, and to meet size, weight, and power … | VERIFICATO |
| A096 | `swap-gao` | `gao-23-105868` | pdf 23 | p. 19 | technologies beyond the development stage include space, weight, and power; testing; and … | VERIFICATO |
| A097 | `vuca` | `bennett-lemoine-2014` | pdf 2 | p. 1 | he business lexicon. The components it refers to–—volatility, uncertainty, complexity, and ambiguity–—are … | VERIFICATO |

Note: `dod` unifica le richieste di g1, g2, g3, g5 (stessa forma estesa in CRS, GAO 1999, 2023, 2026);
`pmp` unifica g3 e g4; `semp` unifica g1 e g4. Per regola 3 restano separate: `ioc-boehm`, `ioc-gao`,
`ioc-crs`; `eac-ecss`, `eac-pmbok`; `etc-ecss`, `etc-pmbok`; `uas` (CRS) con nota sulla forma GAO;
`swap` (CRS) con nota sulla forma GAO. Aggiunta su richiesta facoltativa g1: `pfar` (nasa-seh-2016, Fig. 3.0-1, p. 18 «PFAR – Post-Flight Assessment Review»; p. 32 «(human space flight only)»), VERIFICATO. Aggiunta dall'orchestratore: `dew` (crs-r41526, sez. «Scope,
Sources, and Terminology»: «directed energy weapon (DEW)»), VERIFICATO. Voce `vuca` sostituita (G-01):
bennett-lemoine-2014 p. 1, «volatility, uncertainty, complexity, and ambiguity»; nota 1 «The acronym VUCA
originated in the U.S. military (Whiteman, 1998).», VERIFICATO.

## 3. Voci di `glossary/definitions.tex` (testo originale presente alla pagina dichiarata)

| # | Voce | Fonte | Pagina attesa | Esito |
|---|---|---|---|---|
| D01 | `gl-sistema` | `nasa-seh-2016` | 192 | VERIFICATO (a mano): voce su due colonne o frase cercata con un frammento diverso (vedi nota) |
| D02 | `gl-margine` | `nasa-seh-2016` | 185 | VERIFICATO |
| D03 | `gl-validazione` | `nasa-seh-2016` | 11 | VERIFICATO (a mano): voce su due colonne o frase cercata con un frammento diverso (vedi nota) |
| D04 | `gl-kdp` | `nasa-seh-2016` | 184 | VERIFICATO |
| D05 | `gl-formulation` | `nasa-seh-2016` | 182 | VERIFICATO |
| D06 | `gl-implementation` | `nasa-seh-2016` | 183 | VERIFICATO |
| D07 | `gl-tailoring` | `nasa-seh-2016` | 193 | VERIFICATO |
| D08 | `gl-customization` | `nasa-seh-2016` | 34 | VERIFICATO (a mano): voce su due colonne o frase cercata con un frammento diverso (vedi nota) |
| D09 | `gl-trl` | `nasa-seh-2016` | 195 | VERIFICATO |
| D10 | `gl-technology-assessment` | `nasa-seh-2016` | 194 | VERIFICATO |
| D11 | `gl-tdp` | `nasa-seh-2016` | 194 | VERIFICATO |
| D12 | `gl-tecnologia-critica` | `gao-26-108457` | 22 | VERIFICATO (a mano): voce su due colonne o frase cercata con un frammento diverso (vedi nota) |
| D13 | `gl-trade-study` | `nasa-seh-2016` | 195 | VERIFICATO |
| D14 | `gl-decision-analysis` | `nasa-seh-2016` | 160 | VERIFICATO |
| D15 | `gl-sbce` | `sobek-1999-sbce` | - | VERIFICATO |
| D16 | `gl-rischio-nasa` | `nasa-seh-2016` | 138 | VERIFICATO |
| D17 | `gl-rischio-accettabile` | `nasa-seh-2016` | 176 | VERIFICATO |
| D18 | `gl-spirale` | `boehm-2000-spiral` | 3 | VERIFICATO |
| D19 | `gl-filosofia-modelli` | `ecss-e-hb-10-02a` | 9 | VERIFICATO |
| D20 | `gl-breadboard-124` | `nasa-seh-2016` | 124 | VERIFICATO |
| D21 | `gl-breadboard-177` | `nasa-seh-2016` | 177 | VERIFICATO |
| D22 | `gl-eu-124` | `nasa-seh-2016` | 124 | VERIFICATO |
| D23 | `gl-eu-181` | `nasa-seh-2016` | 181 | VERIFICATO |
| D24 | `gl-rolling-wave` | `pmbok-7` | 323 | VERIFICATO |
| D25 | `gl-progressive-elaboration` | `pmbok-7` | 318 | VERIFICATO |
| D26 | `gl-contingency-reserve` | `pmbok-7` | 308 | VERIFICATO |
| D27 | `gl-planning-domain` | `pmbok-7` | 127 | VERIFICATO |
| D28 | `gl-feeding-buffer` | `goldratt-1997-cc` | 67 | VERIFICATO |
| D29 | `gl-student-syndrome` | `goldratt-1997-cc` | 54 | VERIFICATO |
| D30 | `gl-project-team` | `pmbok-7` | 96 | VERIFICATO |
| D31 | `gl-measurement-domain` | `pmbok-7` | 164 | VERIFICATO |
| D32 | `gl-por` | `crs-r41526` | - | VERIFICATO |
| D33 | `gl-threat` | `crs-r41526` | - | VERIFICATO |

Nota sulle verifiche a mano: «System» (NASA SEH, App. B) è sulla pagina PDF 202 = p. 192, spezzata su due
colonne («The combination of elements that func- / tion together to produce the capability to meet a»);
«Validation of a product shows that the product accomplishes the intended p…» a p. 11; «the modification
of recommended SE practices» a p. 34; «a new or novel technology on which a program or platform depends»
in GAO-26-108457 p. 22. Le traduzioni sono quelle già verificate dai gruppi (log g1–g5); le voci dicono
quando la fonte è secondaria (GAO che riporta il DOD) o un romanzo (Goldratt).

## 4. Bibliografia (`bib/references.bib`)

| # | Testo | Fonte | §/pagina | Citazione | Esito |
|---|---|---|---|---|---|
| B01 | NASA SEH: editore NASA Headquarters, Office of the Chief Engineer, Washington; data non riportata; sostituisce SP-2007-6105 Rev 1 del dicembre 2007 | nasa-seh-2016 | pdf 2; Preface p. viii | «Office of the Chief Engineer NASA Headquarters … Washington, DC»; «supersedes SP-2007-6105 Rev 1 dated December, 2007» | VERIFICATO |
| B02 | Boehm 2000 a cura di Wilfred J. Hansen (campo editor non valido per @report: spostato in note) | boehm-2000-spiral | pdf 1, 3 | «Barry Boehm, edited by Wilfred J. Hansen July 2000» | VERIFICATO |
| B03 | CRS R41526 attribuito a Ronald O'Rourke da CRS R46925 | crs-r46925 | p. 19, nota 99 | «CRS Report R41526, Navy Shipboard Lasers … by Ronald O'Rourke» | VERIFICATO; tenuto l'autore istituzionale, attribuzione nel campo note (la versione non è indicata) |
| B04 | Leach: preprint, © 1997 e 2000, rivista e anno assenti; scarto di pagina 1 | leach-1999-ccpm | pdf 1–2 | «© Advanced Projects Institute, 1997»; «© Advanced Projects Institute, 2000» | VERIFICATO |
| B05 | Kelly: data assente dal poster | lm-kelly-14 | pagina unica | nessuna data nel testo estratto | ASSENZA CONFERMATA (grep su date e anni) |
| B06 | Bennett e Lemoine: bozza BUSHOR 1126, pp. 1–7; volume e pagine assenti; © Kelley School of Business, Elsevier | bennett-lemoine-2014 | pdf 1–2 | «BUSHOR 1126 1–7 Business Horizons (2014) xxx, xxx—xxx»; «Published by Elsevier Inc.» | VERIFICATO |
| B07 | Goldratt: The North River Press, Great Barrington, MA | goldratt-1997-cc | pdf 4 | «THE NORTH RIVER PRESS PUBLISHING CORPORATION … GREAT BARRINGTON. MA» | VERIFICATO |
| B08 | ICSM: Pearson Education, Upper Saddle River; prima stampa maggio 2014 | boehm-2014-icsm | pdf 12–13 | «Upper Saddle River, NJ»; «First printing, May 2014» | VERIFICATO (Addison-Wesley non è indicato come editore: non scritto) |
| B09 | PMBOK 7: Newtown Square, PMI, 2021 | pmbok-7 | p. 4 | «Newtown Square, Pennsylvania: Project Management Institute, Inc., [2021]» | VERIFICATO |
| B10 | Nomi di file con underscore in \path (overfull 36–110 pt nella build): richieste g1, g3, g5 | build/main.log | - | overfull della bibliografia assenti dopo la modifica | VERIFICATO (build del 25/11/2026) |
| B11 | Campi non validi per il modello dati (type su @online, publisher su @article) spostati in note | biber --validate-datamodel | - | restano solo 4 avvisi di data mancante, dichiarata nel campo note | VERIFICATO |

## 5. Lacune (`notes/gaps.md`): assenze ricontrollate

| # | Testo | Fonte | §/pagina | Citazione | Esito |
|---|---|---|---|---|---|
| G01 | G-19: nessuna fonte usa «derisking»/«de-risk» | tutti i notes/sources/*.txt | - | grep -il «de-risk/derisk/de‐risk»: 0 file | ASSENZA CONFERMATA |
| G02 | G-34: il PMBOK 7 non usa «buffer» né «long lead»; G-01/A2.3: non usa «VUCA» | pmbok-7 | - | grep -ci: buffer 0, long[- ]lead 0, vuca 0 | ASSENZA CONFERMATA |
| G03 | G-01: Whiteman 1998 citato per l'origine di VUCA, non nella cartella | bennett-lemoine-2014 | p. 1, nota 1; p. 7 | «The acronym VUCA originated in the U.S. military (Whiteman, 1998).» | VERIFICATO |
| G04 | G-26: CRS p. 10 riporta giudizio e frase dei funzionari, non le cause; fonte primaria Breaking Defense | crs-r46925 | p. 10, nota 54 | «Initial soldier feedback was characterized as “not overwhelmingly positive,”» | VERIFICATO |
| G05 | G-29: GAO-23-106222 (27/07/2023) e GAO-25-107130 (17/09/2025) richiamati da GAO-26-108457 | gao-26-108457 | p. 8, nota 21; p. 9, nota 22 | «GAO-23-106222 (Washington, D.C.: July 27, 2023)»; «GAO-25-107130 (Washington, D.C.: Sept. 17, 2025)» | VERIFICATO |
| G06 | G-24: Prototyping Guidebook v2.0 (nov. 2019) e v3.0 (2022) noti solo tramite GAO | gao-23-105868 | p. 7, nota 9; p. 24, nota 26 | «Prototyping Guidebook, Version 2.0 (Washington, D.C.: November 2019)»; «the 2022 update, Version 3.0» | VERIFICATO |
| G07 | G-39: «Minimum Deployable Capability» usata e non definita | govuk-2025-dragonfire | corpo del comunicato | «contract award to procure a Minimum Deployable Capability of DragonFire» | VERIFICATO (nessuna definizione nella pagina) |
| G08 | G-07: l'estratto ICSM contiene solo il cap. 3 (pp. 81–96) fra i capitoli; il 1988 è la pubblicazione formale | boehm-2014-icsm | p. xxi | «Since the formal publication of this model in 1988» | VERIFICATO |
| G09 | G-43: definizioni di incertezza in Bennett (Tab. 1, p. 3) e PMBOK (§2.8, p. 186) | chapters/02 | righe 437, 565 | riquadri def:compl-incertezza, def:compl-pmbok-uncertainty | VERIFICATO |

Rinumerazione: le proposte dei gruppi con numeri in conflitto sono diventate G-21…G-43 (tabella in
`notes/gaps.md`). Le lacune G-21…G-43 riportano assenze già verificate dai gruppi nei loro log; le righe
sopra ricontrollano quelle usate nei file dell'orchestratore.

## 6. Citazioni verbatim nei file dell'orchestratore (verifica automatica)

| # | File:riga | Fonte | §/pagina citata | Inizio della citazione (max 12 parole) | Parole | Esito |
|---|---|---|---|---|---|---|
| Q01 | `01-introduzione.tex:41` | `boehm-2014-icsm` | §3.2, pp. 86--87 | It would decide that it would be good to use prototyping as | 39 | VERIFICATO (a mano): frase a cavallo fra p. 86 («It would decide … use prototyping») e p. 87 («as a way of buying information …»), con l'intestazione «3.2 Success Story 87» in mezzo; scenario dichiarato ipotetico (p. 84) |
| Q02 | `01-introduzione.tex:54` | `bennett-lemoine-2014` | p. 1 | The components it refers to-volatility, uncertainty, complexity, and ambiguity-are words that have | 26 | VERIFICATO (TROVATA p. 1) |
| Q03 | `01-introduzione.tex:127` | `ecss-m-st-10c` | Foreword, p. 2 | Requirements in this Standard are defined in terms of what shall be | 26 | VERIFICATO (TROVATA p. 2) |
| Q04 | `01-introduzione.tex:131` | `ecss-e-hb-10-02a` | Foreword, p. 2 | The material in this Handbook is defined in terms of description and | 32 | VERIFICATO (TROVATA p. 2) |
| Q05 | `01-introduzione.tex:135` | `nasa-seh-2016` | Preface, p. viii | Finally, it should be noted that this handbook provides top-level guidance for | 27 | VERIFICATO (TROVATA p. -2) |
| Q06 | `01-introduzione.tex:139` | `pmbok-7` | Standard, sez. 3, p. 48 | The principles of project management are not prescriptive in nature. | 10 | VERIFICATO (TROVATA p. 48) |
| Q07 | `01-introduzione.tex:142` | `gao-23-105868` | p. 2 | We conducted this performance audit from February 2022 to April 2023 in | 19 | VERIFICATO (TROVATA p. 2, p. 36) |
| Q08 | `01-introduzione.tex:145` | `crs-r41526` | sez.«Scope, Sources, and Terminology» | This report is based on unclassified, open-domain information from the Navy, industry, | 18 | VERIFICATO (TROVATA (fonte HTML)) |
| Q09 | `01-introduzione.tex:225` | `crs-r46925` | Summary | Directed energy (DE) weapons use concentrated electromagnetic energy, rather than kinetic energy, | 16 | VERIFICATO (TROVATA p. -2) |
| Q10 | `12-checklist-pre-fase-a.tex:25` | `nasa-seh-2016` | §3.3, p. 21 | The purpose of Pre-Phase A is to produce a broad spectrum of | 24 | VERIFICATO (TROVATA p. 21) |
| Q11 | `12-checklist-pre-fase-a.tex:49` | `nasa-seh-2016` | Preface, p. viii | Finally, it should be noted that this handbook provides top-level guidance for | 27 | VERIFICATO (TROVATA p. -2) |
| Q12 | `12-checklist-pre-fase-a.tex:91` | `bennett-lemoine-2014` | p. 2 | Failure to use the right label will lead to a misallocation of | 18 | VERIFICATO (TROVATA p. 2) |
| Q13 | `12-checklist-pre-fase-a.tex:100` | `nasa-seh-2016` | §2.4, p. 11 | Validation of a product shows that the product accomplishes the intended purpose | 37 | VERIFICATO (TROVATA p. 11) |
| Q14 | `12-checklist-pre-fase-a.tex:123` | `nasa-seh-2016` | §3.0, p. 17 | Phase boundaries are defined so that they provide natural points for go | 15 | VERIFICATO (TROVATA p. 17) |
| Q15 | `12-checklist-pre-fase-a.tex:132` | `nasa-seh-2016` | §2.5, p. 12 | FIGURE 2.5-1 shows that the life cycle costs of a program or | 23 | VERIFICATO (TROVATA p. 12) |
| Q16 | `12-checklist-pre-fase-a.tex:147` | `ecss-m-st-10c` | §5.1.2 d, p. 29 | Each customer shall specify by tailoring the minimum requirements within the applicable | 22 | VERIFICATO (TROVATA p. 29) |
| Q17 | `12-checklist-pre-fase-a.tex:165` | `nasa-seh-2016` | App. G, §G.2, p. 207 | It is extremely important that a TA process be defined at the | 34 | VERIFICATO (TROVATA p. 207) |
| Q18 | `12-checklist-pre-fase-a.tex:175` | `ecss-m-st-10c` | §4.4.3.3.2, p. 22 | Identify critical technologies and propose pre-development activities. | 7 | VERIFICATO (TROVATA p. 22) |
| Q19 | `12-checklist-pre-fase-a.tex:193` | `gao-26-108457` | Highlights | Leading practices call for programs to have mature technologies prior to beginning | 13 | VERIFICATO (a mano): Highlights (PDF p. 4) su due colonne; nel .txt layout righe 72–76 |
| Q20 | `12-checklist-pre-fase-a.tex:206` | `nasa-seh-2016` | App. G, §G.1, p. 206 | Although this uncertainty cannot be eliminated, it can be substantially reduced through | 44 | VERIFICATO (TROVATA p. 206) |
| Q21 | `12-checklist-pre-fase-a.tex:217` | `gao-23-105868` | p. 8 | Planning should include a clear articulation of the problem or need to | 46 | VERIFICATO (TROVATA p. 8) |
| Q22 | `12-checklist-pre-fase-a.tex:225` | `gao-23-105868-hl` | Highlights | For prototypes that a military department expects to eventually transition to a | 34 | VERIFICATO (TROVATA pdf 1) |
| Q23 | `12-checklist-pre-fase-a.tex:241` | `nasa-seh-2016` | §3.4, p. 25 | (Trade studies should precede-rather than follow-system design decisions.) | 8 | VERIFICATO (TROVATA p. 25) |
| Q24 | `12-checklist-pre-fase-a.tex:265` | `ecss-m-st-10c` | §4.4.3.2.2, p. 22 | Perform preliminary risk assessment. | 4 | VERIFICATO (TROVATA p. 22) |
| Q25 | `12-checklist-pre-fase-a.tex:267` | `ecss-m-st-10c` | §4.4.3.3.2, p. 22 | Elaborate the risk assessment. | 4 | VERIFICATO (TROVATA p. 22) |
| Q26 | `12-checklist-pre-fase-a.tex:269` | `ecss-m-st-10c` | §4.1.6, p. 13 | Comprehensive risk assessments are conducted at each major project review. | 10 | VERIFICATO (TROVATA p. 13) |
| Q27 | `12-checklist-pre-fase-a.tex:275` | `nasa-seh-2016` | §6.4.1.2.4, p. 143 | This includes selecting the risks that will be mitigated and more closely | 60 | VERIFICATO (TROVATA p. 143) |
| Q28 | `12-checklist-pre-fase-a.tex:295` | `pmbok-7` | §2.4.2.1, p. 131 | Work that is unique, significant, risky, or novel can be prioritized to | 31 | VERIFICATO (TROVATA p. 131) |
| Q29 | `12-checklist-pre-fase-a.tex:316` | `ecss-e-hb-10-02a` | §5.2.1.3.2, p. 18 | Model philosophy should be defined and frozen in project Phase A or | 13 | VERIFICATO (TROVATA p. 18) |
| Q30 | `12-checklist-pre-fase-a.tex:324` | `ecss-e-hb-10-02a` | §5.2.5.3.3, p. 37 | This approach is applied to projects whose characteristics are: a. no critical | 39 | VERIFICATO (TROVATA p. 37) |
| Q31 | `12-checklist-pre-fase-a.tex:341` | `nasa-seh-2016` | §3.4, p. 24 | Develop breadboards, engineering units or models identify and reduce high risk concepts | 12 | VERIFICATO (TROVATA p. 24) |
| Q32 | `12-checklist-pre-fase-a.tex:353` | `ecss-m-st-10c` | §5.3 i, p. 33 | Work related to manufacturing, assembly, integration and test of all product models | 18 | VERIFICATO (TROVATA p. 33) |
| Q33 | `12-checklist-pre-fase-a.tex:362` | `ecss-m-st-10c` | §4.4.3.4.1, p. 23 | Initiate any long-lead item procurement required to meet project schedule needs. | 11 | VERIFICATO (TROVATA p. 23) |
| Q34 | `12-checklist-pre-fase-a.tex:369` | `pmbok-7` | §2.4.2.4, p. 138 | The project budget should include contingency reserve funds to allow for uncertainty. | 12 | VERIFICATO (TROVATA p. 138) |
| Q35 | `12-checklist-pre-fase-a.tex:392` | `nasa-seh-2016` | §2.0, p. 4 | For small projects, the project manager may sometimes perform these practices. But | 23 | VERIFICATO (TROVATA p. 4) |
| Q36 | `12-checklist-pre-fase-a.tex:399` | `lm-kelly-14` | regola 3 | The number of people having any connection with the project must be | 18 | VERIFICATO (TROVATA pdf 1) |
| Q37 | `12-checklist-pre-fase-a.tex:414` | `nasa-seh-2016` | riquadro «Crosscutting Technical Management Keys», p. 114 | Conduct milestone reviews to enable a critical and valuable assessment to be | 41 | VERIFICATO (TROVATA p. 114) |
| Q38 | `12-checklist-pre-fase-a.tex:460` | `crs-r41526` | sez.«Appendix C»; «Footnotes», nota 71 | Another source puts the total power of LaWS at 32 kW. | 11 | VERIFICATO (TROVATA (fonte HTML)) |
| Q39 | `12-checklist-pre-fase-a.tex:556` | `crs-r46925` | p. 10 | Initial soldier feedback was characterized as not overwhelmingly positive, with officials suggesting | 28 | VERIFICATO (TROVATA p. 10) |
| Q40 | `12-checklist-pre-fase-a.tex:575` | `crs-r41526` | sez.«Appendix C» | The Navy's approach to developing LaWS was to maximize reliance on existing | 23 | VERIFICATO (TROVATA (fonte HTML)) |
| Q41 | `12-checklist-pre-fase-a.tex:579` | `crs-r41526` | sez.«Relative Merits of Laser Types» | Supporters of MLD argue that the industrial environments in which commercial fiber | 42 | VERIFICATO (TROVATA (fonte HTML)) |
| Q42 | `12-checklist-pre-fase-a.tex:586` | `crs-r41526` | sez.«Fiber Solid State Lasers (Fiber SSLs)» | The Navy stated that as of June 2010, the Technology Readiness Level | 31 | VERIFICATO (TROVATA (fonte HTML)) |
| Q43 | `12-checklist-pre-fase-a.tex:590` | `crs-r41526` | sez.«Fiber Solid State Lasers (Fiber SSLs)» | The Navy estimated that it might cost roughly $150 million to develop | 27 | VERIFICATO (TROVATA (fonte HTML)) |
| Q44 | `12-checklist-pre-fase-a.tex:610` | `govuk-2022-dragonfire` | corpo del comunicato | The ability to deliver high levels of laser power with sufficient accuracy | 36 | VERIFICATO (TROVATA (fonte HTML)) |
| Q45 | `12-checklist-pre-fase-a.tex:614` | `govuk-2022-dragonfire` | corpo del comunicato | DragonFire has already successfully demonstrated an ability to track targets with very | 26 | VERIFICATO (TROVATA (fonte HTML)) |
| Q46 | `12-checklist-pre-fase-a.tex:630` | `gao-23-105868` | p. 9 | Although not precisely defined, technology transition to an acquisition program generally occurs | 25 | VERIFICATO (TROVATA p. 9) |
| Q47 | `12-checklist-pre-fase-a.tex:633` | `gao-23-105868` | p. 9 | Prototyping efforts may result in different outcomes including transitioning successfully demonstrated technologies | 29 | VERIFICATO (TROVATA p. 9) |
| Q48 | `12-checklist-pre-fase-a.tex:639` | `crs-r41526` | sez.«LaWS Installed and Tested on USS Ponce, Declared Operational» | Data regarding accuracy, lethality and other factors from the Ponce deployment will | 23 | VERIFICATO (TROVATA (fonte HTML)) |
| Q49 | `12-checklist-pre-fase-a.tex:644` | `rheinmetall-2023` | corpo del comunicato | The test results and subsequent analysis will be used for minimizing risks | 26 | VERIFICATO (TROVATA (fonte HTML)) |
| Q50 | `12-checklist-pre-fase-a.tex:649` | `gao-23-105868` | p. 26 | Without early transition planning and drafting transition agreements, the Navy risks developing | 19 | VERIFICATO (TROVATA p. 26) |
| Q51 | `12-checklist-pre-fase-a.tex:651` | `gao-23-105868` | p. 27 | Specifically, one counter-UAS HEL prototype we reviewed was under development and testing | 32 | VERIFICATO (TROVATA p. 27) |
| Q52 | `12-checklist-pre-fase-a.tex:668` | `crs-r41526` | sez.«Implications for Ship Design and Acquisition» | No existing Navy surface combatant designs have enough electrical power or cooling | 25 | VERIFICATO (TROVATA (fonte HTML)) |
| Q53 | `12-checklist-pre-fase-a.tex:673` | `gao-23-105868` | p. 26 | Specifically, the Navy cited several integration challenges that require early planning to | 19 | VERIFICATO (TROVATA p. 26) |
| Q54 | `12-checklist-pre-fase-a.tex:688` | `gao-23-105868` | p. 20 | Because of this, developers must consult a laser clearing house to determine | 31 | VERIFICATO (TROVATA p. 20) |
| Q55 | `12-checklist-pre-fase-a.tex:691` | `govuk-2024-dragonfire` | corpo del comunicato | The latest trial was sponsored by the MOD's Defence Science and Technology | 34 | VERIFICATO (TROVATA (fonte HTML)) |
| Q56 | `12-checklist-pre-fase-a.tex:698` | `gao-23-105868` | p. 30 | Officials said making this change at design would help them avoid costs | 21 | VERIFICATO (TROVATA p. 30) |
| Q57 | `12-checklist-pre-fase-a.tex:701` | `rheinmetall-2022` | corpo del comunicato | Close cooperation with the command team of the Sachsen enabled direct communication | 16 | VERIFICATO (TROVATA (fonte HTML)) |
| Q58 | `12-checklist-pre-fase-a.tex:711` | `navalnews-2021` | testo dell'articolo | The laser weapon demonstrator is to be fabricated, tested and integrated by | 17 | VERIFICATO (TROVATA (fonte HTML)) |
| Q59 | `12-checklist-pre-fase-a.tex:717` | `govuk-2025-dragonfire` | corpo del comunicato | DragonFire will be fitted to a Royal Navy Type 45 destroyer by | 20 | VERIFICATO (TROVATA (fonte HTML)) |

Lunghezza: le citazioni di opere protette (PMBOK, ECSS, Bennett e Lemoine, Sobek, Kelly, ICSM, Boehm,
Rheinmetall) sono di una sola frase completa, tranne la definizione delle condizioni protoflight (una
frase con elenco a, b, c). Le citazioni di più frasi sono solo di fonti del governo USA (NASA, GAO, CRS).
Nessuna citazione è un frammento: dove serviva solo una parte, la frase è stata parafrasata (ICSM,
riquadro FED; NASA, soglie di rischio riportate per intero; titoli di sezione indicati come titoli).

## 7. Affermazioni in parafrasi (capitoli 1 e 12, appendice B)

| # | Dove | Testo | Fonte | §/pagina | Citazione | Esito |
|---|---|---|---|---|---|---|
| P01 | cap. 1 | Molte cause di ritardi ed extra-costi legate all'incertezza iniziale; fattore dominante: maturità tecnologica e riserve | nasa-seh-2016 | App. G, §G.1, p. 206 | «a dominant factor in the degree of uncertainty is the lack of understanding» | VERIFICATO |
| P02 | cap. 1 | L'incertezza non si elimina, si riduce con buone pratiche SE applicate presto | nasa-seh-2016 | App. G, §G.1, p. 206 | «Although this uncertainty cannot be eliminated, it can be substantially reduced» | VERIFICATO |
| P03 | cap. 1 | «derisking» non usato da alcuna fonte | notes/sources/*.txt | - | grep: 0 file | ASSENZA CONFERMATA (G-19) |
| P04 | cap. 1 | La spirale è un generatore di modelli di processo guidato dal rischio | boehm-2000-spiral | §1.2, p. 3 | «risk-driven process model generator» | VERIFICATO |
| P05 | cap. 1 | Scenario RPV dichiarato ipotetico dagli autori del libro ICSM | boehm-2014-icsm | §3.1, p. 84 | «This section presents a hypothetical sequential approach» | VERIFICATO |
| P06 | cap. 1 | Costi del ciclo di vita «locked in» presto | nasa-seh-2016 | §2.5, p. 12 | «tend to get “locked in” early in design and development» | VERIFICATO |
| P07 | cap. 1 | Il PMBOK 7 tratta ambiguità, complessità, volatilità nel dominio dell'incertezza senza la sigla VUCA | pmbok-7 | §2.8, pp. 186–190; grep «vuca»: 0 | «2.8.2 Ambiguity 2.8.3 Complexity 2.8.4 Volatility» (indice, p. 21) | VERIFICATO |
| P08 | cap. 1 | Compiti del system engineer; nei progetti piccoli il project manager | nasa-seh-2016 | §2.0, p. 4 | «For small projects, the project manager may sometimes perform these practices.» | VERIFICATO |
| P09 | cap. 1 | Bennett: prima pagina = modulo di domande all'autore; testata senza volume e pagine | bennett-lemoine-2014 | pdf 1; p. 1 | «AUTHOR QUERY FORM»; «Business Horizons (2014) xxx, xxx—xxx» | VERIFICATO |
| P10 | cap. 1 | Il DOD spende circa 1 miliardo di dollari l'anno in armi DE | gao-23-105868-hl | Highlights | «DOD spends about $1 billion annually on directed energy» | VERIFICATO |
| P11 | cap. 1 | Più dimostratori e prototipi usati con successo contro droni | gao-23-105868-hl | Highlights | «multiple laser weapon system demonstrators and prototypes» | VERIFICATO |
| P12 | cap. 1 | Norme ECSS per i progetti spaziali | ecss-m-st-10c | Foreword, p. 2 | «product assurance in space projects and applications» | VERIFICATO |
| P13 | cap. 1 | Linee guida ECSS sui modelli valide soprattutto per gli elementi di volo | ecss-e-hb-10-02a | §5.2.5.1, p. 28 | «The following guidelines, relevant mainly to flight elements» | VERIFICATO |
| P14 | cap. 1 | Ciclo di vita NASA del SEH = progetti di volo spaziale (NPR 7120.5) | nasa-seh-2016 | §3.0, Fig. 3.0-1, p. 18 | «FIGURE 3.0-1 is taken from NPR 7120.5 and provides the life cycle for NASA space flight proj…» | VERIFICATO |
| P15 | cap. 12, C-03 | Esami mirati delle aree ad alto rischio; fattibilità non ottimo | nasa-seh-2016 | §3.3, pp. 21, 23 | «focused examinations on high-risk or high technology development areas»; «establishing feasibility and desirability rather than optimality» | VERIFICATO |
| P16 | cap. 12, C-04 | Il cliente decide il passaggio di fase sull'esito della revisione di fine fase (shall) | ecss-m-st-10c | §5.4 d, p. 34 | «The customer shall take the decision to move from one phase to the next» | VERIFICATO |
| P17 | cap. 12, C-06 | Fattori di scelta in prodotto, progetto, organizzazione | pmbok-7 | §2.3.4, p. 116; §2.3.4.1, p. 117; §2.3.4.2, p. 118 | «2.3.4 CONSIDERATIONS FOR SELECTING A DEVELOPMENT APPROACH» | VERIFICATO |
| P18 | cap. 12, C-07 | Tailoring e customization NASA; tailoring PMBOK sez. 3 | nasa-seh-2016; pmbok-7 | §3.11.1, p. 34; p. 197 | «the modification of recommended SE practices»; «Tailoring is the deliberate adaptation» | VERIFICATO |
| P19 | cap. 12, C-09 | Identificare presto le tecnologie critiche; 11 programmi MTA senza | gao-26-108457 | p. 22 | «Identifying critical technologies as early as possible helps programs understand» | VERIFICATO |
| P20 | cap. 12, C-10 | TRL dai componenti verso l'alto, il minimo; heritage in nuovo ambiente TRL 5 | nasa-seh-2016 | App. G, pp. 209, 212, 213 | «Assign TRL to subsystems based on lowest TRL of components»; «the TRL drops to TRL 5» | VERIFICATO |
| P21 | cap. 12, C-11 | TRL 7 come esempio di maturità all'avvio dello sviluppo (aziende di riferimento) | gao-26-108457 | p. 24 | «include only those technologies that will be mature—such as those that demonstrate a TRL 7» | VERIFICATO |
| P22 | cap. 12, C-11 | TRL 6 per integrare una tecnologia in un processo SE | nasa-seh-2016 | App. B, p. 195 | «Typically, a TRL of 6 … is required» | VERIFICATO |
| P23 | cap. 12, C-14 | Guida DOD v2.0: accordo di transizione entro il primo anno | gao-23-105868 | p. 24, nota 26 | «should be drafted within the first year of the project» | VERIFICATO |
| P24 | cap. 12, C-16 | Principio 3 della SBCE e restringimento graduale degli insiemi | sobek-1999-sbce | sez. «Principle 3 — Establish Feasibility before Commitment»; «Narrow Sets Gradually While Increasing Detail» | «gradually eliminates possibilities until the final solution remains» | VERIFICATO |
| P25 | cap. 12, C-18 | Soglie di rischio legate alla propensione al rischio | pmbok-7 | §3.10, p. 76 | «Risk threshold is the measure of acceptable variation around an objective» | VERIFICATO |
| P26 | cap. 12, C-19 | Invariante 3: how much is enough; invariante 4: grado di dettaglio | boehm-2000-spiral | §2.3, p. 11; §2.4, p. 13 | «to answer the difficult questions of how-much-is-enough»; «Degree of Detail Driven by Risk Considerations» | VERIFICATO |
| P27 | cap. 12, C-21 | Aziende di riferimento con cicli iterativi; Tab. 1 lineare/iterativo; raccomandazione | gao-26-108457 | pp. 8–9, Tab. 1; Highlights | «leading companies use iterative cycles to design, validate, and deliver»; «fully incorporate iterative development» | VERIFICATO |
| P28 | cap. 12, C-22 | Filosofia dei modelli fra le soluzioni proposte in Fase A | ecss-m-st-10c | §4.4.3.3.2, p. 22 | «including model philosophy and verification approach» | VERIFICATO |
| P29 | cap. 12, C-23 | Linee guida rilevanti soprattutto per gli elementi di volo | ecss-e-hb-10-02a | §5.2.5.1, p. 28 | «relevant mainly to flight elements» | VERIFICATO |
| P30 | cap. 12, C-24 | Quattro categorie di eredità A–D (Tab. 5-1 di ECSS-E-ST-10-02) | ecss-e-hb-10-02a | §5.2.4.2, Tab. 5-1, p. 25 | «Table 5‐1: Product categories according to heritage (Table 5‐1 of ECSS‐E‐ST‐10‐02)» | VERIFICATO |
| P31 | cap. 12, C-26 | Albero di prodotto all'inizio della Fase B | ecss-m-st-10c | §5.3 b, p. 33 | «The product tree shall be established at start of phase B» | VERIFICATO |
| P32 | cap. 12, C-27 | Long-lead items fra i vincoli da pianificare in anticipo | nasa-seh-2016 | p. 114 | «funding, budget, facilities, and long-lead items» | VERIFICATO |
| P33 | cap. 12, C-28 | Buffer di progetto e di alimentazione nella CCPM | leach-1999-ccpm | Abstract, p. 1; p. 8 | «The Project Buffer protects the overall project completion»; «placing an aggregated Feeding Buffer on each path» | VERIFICATO |
| P34 | cap. 12, C-29 | Rolling wave e progressive elaboration: §2.3.7 e glossario | pmbok-7 | §2.3.7, p. 126; pp. 318, 323 | «Rolling Wave Planning. An iterative planning method» | VERIFICATO |
| P35 | cap. 12, C-31 | Regola 5: pochi rapporti, lavoro importante registrato | lm-kelly-14 | regola 5 | «There must be a minimum number of reports required» | VERIFICATO |
| P36 | cap. 12, C-32 | TPM: confronto con il previsto; carenze a rischio di costo o di tempo | nasa-seh-2016 | App. B, p. 194; §4.2.1.2.5, p. 61 | «monitored by comparing the current actual achievement»; «or put the project at cost or schedule risk» | VERIFICATO |
| P37 | cap. 12, C-34 | Indicatori anticipatori e a consuntivo; piano di eccezione | pmbok-7 | §2.7.1.1, p. 166; §2.7.5, pp. 182–183 | «There are two types of KPIs»; «An exception plan is an agreed-upon set of actions» | VERIFICATO |
| P38 | cap. 12, C-35 | Ship impact: spazio, peso, carico su potenza e raffreddamento | crs-r41526 | sez. «Potential Advantages and Limitations of Shipboard Lasers» | «These considerations—referred to collectively as ship impact» | VERIFICATO |
| P39 | cap. 12, C-35 | Navy: navi attuali e future senza potenza e raffreddamento per armi DE significative | gao-23-105868 | p. 26 | «current and future Navy ships would not be able to provide the necessary power and cooling» | VERIFICATO |
| P40 | cap. 12, C-36 | Il vincolo del clearing house può impedire il tiro in poligono | gao-23-105868 | p. 20 | «may prohibit an HEL weapon from firing in a test range» | VERIFICATO |
| P41 | cap. 12, C-37 | Quattro raccomandazioni a Navy e Air Force; pratiche diverse nei tre dipartimenti | gao-23-105868 | p. 32; pp. 28–31 | «We are making a total of four recommendations» | VERIFICATO |
| P42 | cap. 12, C-38 | LaWS 33 kW nel corpo; 30 kW in CRS R46925 | crs-r41526; crs-r46925 | sez. «Appendix C»; p. 13 | «a laser with a total power of 33 kW»; «a 30 kW laser capable of countering» | VERIFICATO |
| P43 | cap. 12, DEW | LaWS circa 25% efficiente; 400 kW per 100 kW di luce | crs-r41526 | sez. «Appendix C» | «LaWS is about 25% efficient» | VERIFICATO |
| P44 | cap. 12, DEW | Prova 2022 sulla potenza del laser | govuk-2022-dragonfire | corpo del comunicato | «This trial has assessed the performance of the laser itself» | VERIFICATO |
| P45 | cap. 12, DEW | FAT a Unterlüß dopo integrazione da nov. 2021; poi installazione a Kiel | rheinmetall-2022 | corpo del comunicato | «concluded with a successful factory acceptance test at Rheinmetall’s Unterlüß proving ground» | VERIFICATO |
| P46 | cap. 12, DEW | Integrazione a bordo giugno 2022; sei campagne in quasi un anno | rheinmetall-2023 | corpo del comunicato | «overall six campaigns lasting nearly a year»; «in June 2022» | VERIFICATO |
| P47 | cap. 12, DEW | Esempio Army: laser nel percorso dei gas di scarico | gao-23-105868 | p. 30 | «originally positioned the laser to fire through what would be the likely pathway» | VERIFICATO |
| P48 | cap. 12, DEW | DE M-SHORAD: quattro prototipi in Medio Oriente, feb. 2024 | crs-r46925 | p. 10 | «in February 2024, the Army deployed four Stryker-mounted DE M-SHORAD prototypes» | VERIFICATO |
| P49 | cap. 12, DEW | Funzionari citati da CRS tramite Breaking Defense (nota 54) | crs-r46925 | p. 10, nota 54 | «Army Soldiers not Impressed with Strykers Outfitted with 50-kilowatt Lasers» | VERIFICATO |
| P50 | cap. 12, uso | Pre-Phase A NASA ↔ Fase 0 ECSS come corrispondenza indicativa; nomi delle fasi ECSS | ecss-m-st-10c | §4.4.1, p. 19 | «Phase 0 ‐ Mission analysis/needs identification • Phase A ‐ Feasibility» | VERIFICATO (corrispondenza: analisi degli autori, tab:ciclo-nasa-ecss) |
| P51 | app. B | Fasi GAO: sviluppo tecnologia, sviluppo prodotto, produzione | gao-nsiad-99-162 | Fig. 1.1, p. 13 | «Technology Development Product Development Production» | VERIFICATO |
| P52 | app. B | Phase gate PMBOK | pmbok-7 | §2.3.5, p. 119; glossario p. 317 | «Phase Gate. A review at the end of a phase» | VERIFICATO |
| P53 | app. B | Fase 0 ECSS e MDR | ecss-m-st-10c | §4.4.3.2, pp. 21–22 | «4.4.3.2 Phase 0 (Mission analysis/needs identification)»; «The mission definition review (MDR) is held at the end of phase 0» | VERIFICATO |
| P54 | app. B | Risk nel PMBOK: §2.8.5 e glossario | pmbok-7 | p. 190; p. 321 | «A risk is an uncertain event or condition» | VERIFICATO |
| P55 | app. B | Scala TRL GAO 1999 | gao-nsiad-99-162 | App. I, p. 68 | «Appendix I Technology Readiness Levels and Their Definitions» | VERIFICATO |
| P56 | app. B | Il PMBOK 7 non usa la scala TRL | pmbok-7 | - | trova.py «technology readiness/TRL»: NON TROVATO | ASSENZA CONFERMATA |
| P57 | app. B | Prototipi PMBOK fra i rimedi all'ambiguità | pmbok-7 | §2.8.2, p. 188 | «Solutions for exploration of ambiguity include progressive elaboration, experimentation, and the use of prototypes.» | VERIFICATO |
| P58 | app. B | Progress report ECSS (DRD) | ecss-m-st-10c | Annex E, p. 44 | «Annex E (normative) Progress report – DRD» | VERIFICATO |
| P59 | app. B | WBS: NASA glossario; ECSS §4.3.5; PMBOK §2.6 | nasa-seh-2016; ecss-m-st-10c; pmbok-7 | p. 196; p. 17; p. 154 | «Work Breakdown Structure (WBS): A product-ori-»; «4.3.5 Work breakdown structure (WBS)»; «Work Breakdown Structure (WBS). A hierarchical decomposition» | VERIFICATO |
| P60 | app. B | Glossario ECSS-S-ST-00-01 richiamato per i termini | ecss-m-st-10c | §3.1, p. 10 | «the terms and definitions from ECSS‐S‐ST‐00‐01 apply» | VERIFICATO |
| P61 | app. B | Development approach ECSS definito da cliente e fornitore | ecss-m-st-10c | §4.1.7, p. 13 | «The development approach for a project is jointly defined by the customer and supplier» | VERIFICATO |
| P62 | app. B | Approcci predittivo, ibrido, adattivo | pmbok-7 | §2.3.3, pp. 112–114 | «2.3.3 DEVELOPMENT APPROACHES» (p. 112); «Predictive approach.» (p. 113); «A hybrid approach» (p. 114) | VERIFICATO |
| P63 | app. B | MVP nel PMBOK | pmbok-7 | §2.3.4.2, p. 118 | «A minimum viable product can be released with less investment» | VERIFICATO |
| P64 | app. B | MCR, PRR, MDR, DM: due accezioni | nasa-seh-2016; ecss-m-st-10c; ecss-e-hb-10-02a | NASA p. 18, p. 151; ECSS pp. 22, 23, 27; HB p. 10 | «MCR – Mission Concept Review»; «The mission close‐out review (MCR)»; «Data Management (DM)»; «DM development model» | VERIFICATO |

## 8. Appendici generate

- Appendice A: `notes/tools/appendici.py` conta, per ogni chiave della bibliografia, i comandi `\cite`
  di ciascun capitolo (01–12) e delle appendici B e C (commenti esclusi). Unica chiave mai citata:
  `ultralytics-docs` (dichiarato nell'appendice). Tipo di enunciato per chiave dal registro (regola 4).
- Appendice C: 43 lacune da `notes/gaps.md` e i marcatori `\TBD`/`\TBC`/`\TBW` con motivo presenti nei
  sorgenti (file e riga), più il `\TBC` di `config/metadata.tex` con il commento del sorgente. Esclusi
  gli esempi senza motivo della guida alla lettura e dei capitoli 1 e 12.
- Appendice B: scritta a mano; ogni cella verificata (righe P50–P63 e sezione 6).

## 9. Compilazione finale (25/11/2026)

- `python3 -I notes/tools/appendici.py`: 43 lacune, 11 marcatori, 36 chiavi bibliografiche.
- `latexmk -g main.tex`: completato senza errori; 190 pagine.
- `make check`: «Warning LaTeX rilevanti: nessuno»; «Warning biber: nessuno». Zero overfull, zero
  riferimenti o citazioni indefiniti (prima dell'integrazione: `sec:intro-fonti` indefinita in 5 punti e 4
  overfull da 11 a 111 pt nella bibliografia).
- Citazioni verbatim nei file dell'orchestratore: 59, di cui 57 trovate in automatico e 2 a mano (sezione 6).

## 10. Problemi rilevati nei capitoli 02–11 (non modificati: proprietari dei gruppi)

- Regola 12 (citazioni complete): stima automatica di citazioni inglesi che non sono frasi complete
  (non iniziano con maiuscola o non finiscono con punto): cap. 2 circa 45 su 48; cap. 3 circa 48 su 53;
  cap. 4: 5 su 9; cap. 5: 4 su 6; cap. 6: 80 su 94; cap. 7: 25 su 38; cap. 8: 29 su 51; cap. 9: 30 su 43;
  cap. 10: 31 su 41; cap. 11: 63 su 73. La stima conta anche titoli e termini fra virgolette: serve una
  revisione a mano dei proprietari.
- Regola 12 (localizzatore): `\cite` senza § o pagina: cap. 2: 5; cap. 4: 4; cap. 5: 8; cap. 6: 5;
  cap. 8: 22; cap. 9: 14; cap. 10: 13; cap. 11: 78 (soprattutto comunicati web citati senza sezione).
- Sigle: le voci richieste sono ora nel glossario; i capitoli le scrivono ancora in chiaro.
