# Log dei diagrammi dell'unità g5 (cap. 11) — lancio B, fase 1

Proprietario: g5. Iniziato il 26/11/2026. Regole: registro «Aggiornamento B» (§B.1–B.7),
§0.2 (pagina stampata), §0.3 (label), §0.4; `notes/processi.md` (FIG-11-01, FIG-11-02).
Verifiche: `python3 -I notes/tools/trova.py <chiave> "<regex>"` (esito «trova», con pagina PDF e
stampata) e lettura a vista delle figure con `pdftoppm -r 110` / `-r 200` sul PDF originale
(immagini di lavoro in `build-tmp/g5/src/`), esito «vista». Le fonti di questa unità sono
pubblicazioni del governo USA (GAO, CRS: pubblico dominio, anche più frasi) e comunicati
aziendali o governativi (Rheinmetall, Naval News, gov.uk: al massimo due frasi per citazione).

Tipi: N = nodo, F = freccia, C = connettore, H = intestazione di colonna, L = corsia, T = asse
o tacca (solo FIG-11-02).

---

## FIG-11-01 — GAO 2023: riscontro degli utenti nello sviluppo dei prototipi DE

- File: `figures/11-riscontro-gao.tex`; label `fig:casi-riscontro-gao`; inserimento:
  `sec:casi-gao`, sottoparagrafo «Il riscontro degli utenti» (cap. 11).
- Fonte: `gao-23-105868`, Fig. 5, p. 29 (PDF 33, letta a vista a 110 e 200 dpi:
  `build-tmp/g5/src/gao23-33.png`, `build-tmp/g5/src/gao23fig5-33.png`); testo pp. 28–32
  (PDF 32–36). Scarto 4 (registro §0.2). Tipo di enunciato: **pratica osservata** (audit GAO),
  la Fig. 5 è «Source: GAO analysis of Department of Defense information» (vista).
- Struttura: (a) Fig. 5 ridisegnata (3 stadi, 1 barra di riscontro, 3 punti di riscontro);
  (b) pratiche dei tre dipartimenti militari, una corsia per dipartimento (i ruoli sono
  nominati dalla fonte), colonne secondo la terna del GAO «collecting, tracking, and
  incorporating». Collegamento (a)–(b) con il connettore 1.
- Una sola istituzione (GAO): nessuna fusione (regola 2).

| n. | tipo | fonte | §/pagina stampata | frase della fonte (completa) | esito |
|---|---|---|---|---|---|
| A1 | N, attività «Progetto della tecnologia e del prototipo» | gao-23-105868 | Fig. 5, p. 29 | Etichetta della casella: «Technology and Prototype Design». Didascalia: «Figure 5: Opportunities for Warfighter Feedback throughout Prototype Development» | vista (etichetta, immagine senza testo estraibile); didascalia: trova (PDF 33, p. 29) |
| A2 | N, attività «Sviluppo del prototipo» | gao-23-105868 | Fig. 5, p. 29 | Etichetta della casella: «Prototype Development» | vista |
| A3 | N, attività «Prototipo finale» | gao-23-105868 | Fig. 5, p. 29 | Etichetta della casella: «Final Prototype». Nella figura ha la stessa forma degli altri due stadi: resa come attività, non come prodotto | vista |
| A4 | N, attività (barra) «Opportunità di riscontro dei combattenti» | gao-23-105868 | Fig. 5, p. 29 | Etichetta della barra: «OPPORTUNITY FOR WARFIGHTER FEEDBACK». Testo, p. 29: «Figure 5 shows that feedback can be incorporated at multiple points throughout the development of prototypes.» | vista (etichetta); trova (frase, PDF 33, p. 29) |
| F1 | F, A1 → A2 | gao-23-105868 | Fig. 5, p. 29 | Freccia nera fra «Technology and Prototype Design» e «Prototype Development» | vista |
| F2 | F, A2 → A3 | gao-23-105868 | Fig. 5, p. 29 | Freccia nera fra «Prototype Development» e «Final Prototype» | vista |
| F3 | F, A4 → A1 | gao-23-105868 | Fig. 5, p. 29 | Freccia verde verso l'alto dalla barra alla prima casella. «Figure 5 shows that feedback can be incorporated at multiple points throughout the development of prototypes.» | vista; trova |
| F4 | F, A4 → A2 | gao-23-105868 | Fig. 5, p. 29 | Freccia verde verso l'alto dalla barra alla seconda casella (stessa frase di F3) | vista |
| F5 | F, A4 → A3 | gao-23-105868 | Fig. 5, p. 29 | Freccia verde verso l'alto dalla barra alla terza casella (stessa frase di F3) | vista |
| C1 | C, connettore 1 sulla barra A4 e all'inizio di (b) | gao-23-105868 | p. 28 | «Each of the military departments report soliciting user feedback throughout the design and development of demonstrators and prototypes.» (le pratiche di (b) sono il riscontro di (a)) | trova (PDF 32, p. 28) |
| L1 | L, corsia «Army» | gao-23-105868 | p. 28 | «Each of the military departments report soliciting user feedback throughout the design and development of demonstrators and prototypes.» Titolo del paragrafo, p. 29: «Army Tracks How User Feedback Is Collected and Incorporated» | trova (PDF 32, p. 28; PDF 33, p. 29) |
| L2 | L, corsia «Navy» | gao-23-105868 | p. 28; p. 30 | Come L1; p. 30: «Navy officials described receiving operator feedback on prototypes but did not formally document the way they collect, track, and incorporate user feedback.» | trova (PDF 34, p. 30) |
| L3 | L, corsia «Air Force» | gao-23-105868 | p. 28; p. 30 | Come L1; p. 30: «Air Force officials described inconsistent processes for collecting feedback, and an instance where feedback was not incorporated into technology design.» | trova (PDF 34, p. 30) |
| H1 | H, colonna «Raccolta» | gao-23-105868 | p. 28 | «However, the Air Force and Navy do not have a formal process for collecting, tracking, and incorporating feedback during the design and prototyping phases of DE development.» | trova (PDF 32, p. 28) |
| H2 | H, colonna «Tracciamento e documentazione» | gao-23-105868 | p. 28; p. 32 | Come H1. Raccomandazione 3, p. 32: «The Secretary of the Navy should ensure the Assistant Secretary of the Navy for Research, Development and Acquisition documents how the Navy collects, tracks, and incorporates DE prototype user feedback during development and testing.» | trova (PDF 36, p. 32) |
| H3 | H, colonna «Recepimento nel progetto» | gao-23-105868 | p. 28 | Come H1 | trova |
| B1 | N, Army, raccolta: ore STP (ore d'uso del sistema da parte dei soldati) durante progetto e sviluppo | gao-23-105868 | p. 29 | «The Army documents how user feedback for DE development efforts is collected and incorporated throughout the development process through recorded “soldier touch points” (STP) that represent the number of hours a system has been used by soldiers. This includes incorporating feedback throughout the design and development of a prototype, which helps to ensure feedback is gathered and incorporated early in the process in a variety of areas.» | trova (PDF 33, p. 29) |
| B2 | N, Army, tracciamento: ore STP per area di sviluppo; commenti ricevuti e se recepiti | gao-23-105868 | pp. 29–30 | «For one system we reviewed, Army officials said they documented thousands of STP hours and tracked the number of hours spent on specific aspects and focus areas of development.» p. 30: «The Army also tracks the number of comments received and whether they have been incorporated into design.» | trova (PDF 33, p. 29; PDF 34, p. 30) |
| B3 | N, Army, recepimento: nel progetto, es. laser spostato fuori dal percorso dei gas di scarico | gao-23-105868 | p. 30 | «Officials said that developers originally positioned the laser to fire through what would be the likely pathway of the vehicle’s exhaust.» «Development officials said this design problem had been overlooked by the developers, and they were able to integrate the feedback into the design, positioning the laser through another path.» | trova (PDF 34, p. 30) |
| B4 | N, Navy, raccolta: riscontro regolare e informale dagli operatori dei prototipi | gao-23-105868 | p. 30 | «The Navy described ongoing efforts to collect regular informal feedback from prototype operators that was incorporated into design modifications.» | trova (PDF 34, p. 30) |
| B5 | N, Navy, tracciamento: riscontro non documentato | gao-23-105868 | p. 30 | «However, Navy officials reported that, although they collect and incorporate feedback into prototype designs, they do not specifically document the feedback from operators because they said it wasn’t necessary.» | trova (PDF 34, p. 30) |
| B6 | N, Navy, recepimento: nelle modifiche di progetto, mentre i prototipi erano completati e installati | gao-23-105868 | p. 30 | «During this time, officials report that operators provided regular feedback that has been incorporated as the prototypes were finalized and installed.» (e la frase di B4: «…that was incorporated into design modifications.») | trova (PDF 34, p. 30) |
| B7 | N, Air Force, raccolta: esercitazione semestrale di modellazione e simulazione; altri sforzi informali | gao-23-105868 | pp. 30–31 | «Air Force officials described one formal effort to collect feedback, a semiannual modeling and simulation exercise that focused on specific scenarios.» p. 31: «These efforts included looking to “see who was around” to have them test out the demonstrators or prototype.» | trova (PDF 34, p. 30; PDF 35, p. 31) |
| B8 | N, Air Force, tracciamento: non documentato in modo coerente | gao-23-105868 | p. 31 | «However, because the Air Force does not consistently document how it collects, tracks, and incorporates feedback on design efforts, the military department risks developing DE designs that do not meet the needs of the ultimate end-user.» | trova (PDF 35, p. 31) |
| B9 | N, Air Force, recepimento: in un caso non recepito, requisiti del dimostratore già fissati dal partner di transizione (Air Combat Command) | gao-23-105868 | p. 31 | «Air Force officials said that, although they understood the concern, they did not factor that feedback into design because the transition partner, the Air Force Air Combat Command, had already provided design requirements for the demonstrator.» | trova (PDF 35, p. 31) |
| G1 | F, B1 → B2 (Army) | gao-23-105868 | p. 28 | Ordine della terna del GAO: «…a formal process for collecting, tracking, and incorporating feedback…» (frase completa in H1) | trova |
| G2 | F, B2 → B3 (Army) | gao-23-105868 | p. 28 | Come G1 | trova |
| G3 | F, B4 → B5 (Navy) | gao-23-105868 | p. 28; p. 30 | Come G1; la casella B5 dice che il passo non è documentato (frase di B5) | trova |
| G4 | F, B5 → B6 (Navy) | gao-23-105868 | p. 28 | Come G1 | trova |
| G5 | F, B7 → B8 (Air Force) | gao-23-105868 | p. 28; p. 31 | Come G1; la casella B8 dice che il passo non è documentato in modo coerente (frase di B8) | trova |
| G6 | F, B8 → B9 (Air Force) | gao-23-105868 | p. 28 | Come G1 | trova |

Escluso di proposito (non è parte del processo di riscontro): la chiusura dello sviluppo
dell'Air Force (p. 31, nota 29: «The Air Force subsequently decided not to proceed with the
flight demonstration and ended development due to cost increases and other technology
challenges.»). Il GAO la attribuisce ai costi e alle sfide tecnologiche, non al riscontro non
recepito: disegnarla come esito di B9 creerebbe una causalità che la fonte non afferma.

Nodi «ipotesi»: nessuno.

Disegno e controllo (26/11/2026): `figures/11-riscontro-gao.tex`, inserita nel cap. 11 dopo la
prima frase di «Il riscontro degli utenti» (una frase nuova con `\cref`, nessun altro testo
toccato). Compilazione privata `build-tmp/g5/driver.tex`: 0 errori, 0 overfull. Pagina PDF 17
rasterizzata a 110 dpi (`build-tmp/g5/png/fig1101-17.png`) e controllata a vista: primo giro con
sillabazione nei nodi («tecno-logia», «simula-zione»), corretta con `\hyphenpenalty=10000` nei
nodi e intestazioni di colonna allineate (`text height`/`text depth`); secondo giro pulito
(nessuna sovrapposizione, frecce leggibili, testo intero, larghezza entro `\textwidth`).

---

## FIG-11-02 — Cronologia dei casi DEW dalla prova a terra alla prova in mare (cronologia documentata, non processo)

- File: `figures/11-cronologia.tex`; label `fig:casi-cronologia`; inserimento:
  `sec:casi-cronologia` (cap. 11), dopo la frase che introduce la `tab:casi-cronologia`.
- Natura: **non è un processo**. Le fonti riportano fatti datati di quattro programmi distinti,
  senza passi, decisioni o ritorni comuni (`notes/processi.md`, FIG-11-02). La figura è una
  cronologia: una corsia per programma, i riquadri sono fatti datati (stile `pm attivita`, unico
  stile rettangolare neutro), le frecce sottili (stile locale `tempo`, colore della palette)
  indicano **solo l'ordine di data dentro la corsia**; nessuna freccia fra corsie, nessun legame
  causale (dichiarato in didascalia). Posizioni non in scala.
- Insieme dei fatti: quelli della `tab:casi-cronologia`, con la stessa fonte; l'unica differenza
  è che la riga «2022; 2023» del DE M-SHORAD è divisa in due riquadri (stessa frase della fonte,
  due date e due luoghi). Sotto-diagrammi: (a) LaWS, 2004–2014 (9 fatti); (b) 2017–2027,
  DragonFire, Rheinmetall–MBDA, DE M-SHORAD (17 fatti). Nessun connettore fra (a) e (b): non c'è
  flusso fra i programmi e un connettore suggerirebbe una continuità che le fonti non affermano
  (regola 2 dell'inventario: nessuna freccia causale fra programmi).
- Tipo di enunciato per corsia: LaWS = dichiarazioni della Navy, comunicato ONR e stampa
  **riportati dal CRS** (CRS R41526); DragonFire = comunicati governativi (gov.uk) e un commento
  della redazione di Naval News; Rheinmetall–MBDA = affermazioni aziendali (Rheinmetall) e
  articolo di stampa (Naval News, che riporta il comunicato Rheinmetall); DE M-SHORAD = fatti
  riportati dal CRS, spesso tramite la stampa (CRS R46925).
- Fonti HTML: localizzatore = sezione della pagina (registro §0.2); `trova.py` stampa la riga del
  `.txt`, riportata qui solo come traccia di verifica.

| n. | tipo | fonte | §/pagina stampata | frase della fonte (completa) | esito |
|---|---|---|---|---|---|
| L-LaWS | L, corsia «LaWS» | crs-r41526 | sez. «Laser Weapon System (LaWS)» | «One fiber SSL prototype demonstrator developed by the Navy, called the Laser Weapon System (LaWS), had a beam power of 33 kW.» | trova (riga 276) |
| E01 | N, 2004–2006: esperimenti, la combinazione coerente dei fasci non è necessaria (Penn State, NRL) | crs-r41526 | sez. «Appendix C. Additional Information on Laser Weapon System (LaWS)» | «The conceptual breakthrough underpinning LaWS was made by scientists at the Pennsylvania State Electronic-Optic Center in 2004 and 2005 during some simple experiments, and by scientists at the Naval Research Laboratory (NRL) in 2006, in detailed analysis and subsequent experiments. Both groups showed that coherently combining light beams was not necessary to create a militarily useful laser from commercial fiber SSLs—that this could be done through the technically simpler approach of incoherently combining their beams.» | trova (riga 860) |
| E02 | N, giu 2009: 5 UAV su 5; deserto, China Lake | crs-r41526 | sez. «Fiber Solid State Lasers (Fiber SSLs)» | «In June 2009, LaWS successfully engaged five threat-representative UAVs in five attempts in tests in combat-representative scenarios in a desert setting at the Naval Air Weapons Station at China Lake, in southern California.» (preceduta da «The Navy has stated the following regarding tests of LaWS:») | trova (righe 278–280) |
| E03 | N, mag 2010: 4 UAV su 4 a circa 1 miglio nautico; sopra l'acqua, da San Nicholas Island | crs-r41526 | sez. «Fiber Solid State Lasers (Fiber SSLs)» | «In May 2010, LaWS successfully engaged four threat-representative UAVs in four attempts in combat-representative scenarios at a range of about one nautical mile in an over-the-water setting conducted from San Nicholas Island, off the coast of southern California.» | trova (riga 282) |
| E04 | N, giu 2010: TRL dichiarato «approaching 6»; «relevant (maritime) environment» | crs-r41526 | sez. «Fiber Solid State Lasers (Fiber SSLs)» | «The Navy stated that as of June 2010, the Technology Readiness Level (TRL) of the LaWS prototype "is approaching 6, based on a system prototype demonstration in a relevant (maritime) environment."» | trova (riga 288) |
| E05 | N, lug–set 2012: 3 UAV su 3; a bordo della USS Dewey | crs-r41526 | sez. «Fiber Solid State Lasers (Fiber SSLs)» | «Between July and September 2012, LaWS successfully engaged three UAVs in three attempts in tests during which the system was aboard the Arleigh Burke (DDG-51) class destroyer Dewey (DDG-105) in waters off San Diego.» | trova (riga 284) |
| E06 | N, 8 apr 2013: annuncio dell'installazione sulla USS Ponce | crs-r41526 | sez. «LaWS Installed and Tested on USS Ponce, Declared Operational» | «On April 8, 2013, the Navy announced that it would install LaWS on the USS Ponce (pronounced pon-SAY), a converted amphibious ship that is operating in the Persian Gulf as an interim Afloat Forward Staging Base (AFSB[I]), to conduct evaluation of shipboard lasers in an operational setting against swarming boats and swarming UAVs.» | trova (riga 462) |
| E07 | N, ago 2014: installazione sulla Ponce; Golfo Persico | crs-r41526 | sez. «LaWS Installed and Tested on USS Ponce, Declared Operational»; sez. «Fiber Solid State Lasers (Fiber SSLs)» | «The system was installed on the Ponce in August 2014.» «The Navy in August 2014 installed a LaWS system on the USS Ponce, a ship operating in the Persian Gulf as an interim Afloat Forward Staging Base (AFSB[I]), to conduct continued evaluation of shipboard lasers in an operational setting.» | trova (righe 464, 290) |
| E08 | N, set–nov 2014: dimostrazioni operative a bordo (comunicato ONR) | crs-r41526 | sez. «LaWS Installed and Tested on USS Ponce, Declared Operational» | «The operational demonstrations, which took place from September to November [2014] aboard USS Ponce (AFSB[I] 15), were historic not only because they showed a laser weapon working aboard a deployed U.S. Navy ship, but also because LaWS operated seamlessly with existing ship defense systems....» (comunicato ONR del 10/12/2014 riportato dal CRS; parentesi quadre del CRS) | trova (righe 464–468) |
| E09 | N, dic 2014: dichiarato operativo (stampa) | crs-r41526 | sez. «LaWS Installed and Tested on USS Ponce, Declared Operational» | «A December 11, 2014, trade press report stated:» «The Navy's first-of-a-kind laser deployed on a vessel sailing in the Persian Gulf has been declared operational and can be used by the crew to defend itself against potential threats, the service's head of the Office of Naval Research said on Wednesday.» | trova (righe 484–486) |
| L-DF | L, corsia «DragonFire» | govuk-2022-dragonfire | testo del comunicato | «The MOD’s Defence Science and Technology Laboratory (Dstl) has hosted the UK’s first high-powered, long range laser directed energy weapon (LDEW) trial on its ranges at Porton Down.» | trova (riga 130) |
| E10 | N, 2017: contratto di 30 milioni di sterline al consorzio | govuk-2024-dragonfire | testo del comunicato | «In 2017 the MOD’s Chief Scientific Advisor’s Research Programme awarded a £30 million contract to the DragonFire consortium to demonstrate the potential of LDEWs.» | trova (riga 173) |
| E11 | N, 2019 (previsto): prove in ambito marittimo e terrestre; esito non riportato | navalnews-2021 | sez. «Naval News comments» | «MBDA UK alongside its partners (including Leonardo) is working on the DRAGONFIRE. Also known as known as the Laser Directed Energy Weapon (LDEW) Capability Demonstrator Programme (CDP), testing of DRAGONFIRE was set to take place in the maritime and land domains in 2019.» (refuso «known as known as» dell'originale) | trova (riga 99) |
| E12 | N, pubbl. 8 nov 2022: prova ad alta potenza e lungo raggio, fino a 3,4 km; Porton Down, tipo di ambiente non detto | govuk-2022-dragonfire | testo del comunicato; sez. «Notes to editors» | «The MOD’s Defence Science and Technology Laboratory (Dstl) has hosted the UK’s first high-powered, long range laser directed energy weapon (LDEW) trial on its ranges at Porton Down.» «The Range has defined distances over which the trial serials were conducted to a maximum distance of 3.4km from DragonFire.» Data: «Published: 8 November 2022» | trova (righe 130, 174) |
| E13 | N, pubbl. 19 gen 2024: primo tiro ad alta potenza contro bersagli aerei; Ebridi, tipo di ambiente non detto | govuk-2024-dragonfire | testo del comunicato | «During a trial at the MOD’s Hebrides Range, the DragonFire laser directed energy weapon (LDEW) system achieved the UK’s first high-power firing of a laser weapon against aerial targets.» Data: «Published: 19 January 2024» | trova (riga 135) |
| E14 | N, pubbl. 20 nov 2025: droni fino a 650 km/h; contratto di 316 milioni di sterline; Ebridi | govuk-2025-dragonfire | testo del comunicato | «MBDA awarded £316 million contract to deliver new DragonFire systems to the Royal Navy from 2027, after achieving UK first in latest testing by shooting down high-speed drones with new laser system.» «Its most recent trials at the MOD’s Hebrides range involved drones which can fly up to 650km/h - twice the top speed of a Formula 1 car - including a UK first of above-the-horizon tracking, targeting and shooting down such drones.» Data: «Published: 20 November 2025» | trova (righe 116, 138–140) |
| E15 | N, entro il 2027 (previsto): installazione su un cacciatorpediniere Type 45 | govuk-2025-dragonfire | testo del comunicato | «DragonFire will be fitted to a Royal Navy Type 45 destroyer by 2027 – five years faster than originally planned.» | trova (riga 142) |
| L-RM | L, corsia «Rheinmetall–MBDA» | rheinmetall-2022 | testo del comunicato | «The laser weapon demonstrator was developed by the High-Energy Laser Naval Demonstrator working committee (“ARGE”), consisting of MBDA Deutschland GmbH and Rheinmetall Waffe Munition GmbH.» | grep sul `.txt` (riga 27) |
| E16 | N, pubbl. 28 gen 2021: contratto per un dimostratore in ambiente marittimo | navalnews-2021 | testo dell'articolo (comunicato Rheinmetall riportato) | «Germany’s Federal Office for Bundeswehr Equipment, Information Technology and In-Service Support (BAAINBw) has awarded a consortium, or ARGE, consisting of MBDA Deutschland GmbH and Rheinmetall Waffe Munition GmbH a contract to fabricate, integrate and support testing of a laser weapon demonstrator in the maritime environment.» Data: «Published on 28/01/2021» | trova (riga 71) |
| E17 | N, nov 2021: inizio della fase congiunta di integrazione e prova | rheinmetall-2022 | testo del comunicato | «The joint integration and test phase of the naval demonstrator started in November 2021, which the ARGE integration team concluded with a successful factory acceptance test at Rheinmetall’s Unterlüß proving ground.» | trova (riga 31) |
| E18 | N, data non riportata: collaudo in fabbrica, poligono di Unterlüß | rheinmetall-2022 | testo del comunicato | Come E17, e: «The demonstrator was then installed onboard the frigate Sachsen in Kiel.» Nota: la fonte dice «proving ground», non «terra»: nel riquadro scriviamo solo «poligono di Unterlüß» (la `tab:casi-cronologia` scrive «terra: poligono di Unterlüß»: segnalato per il lancio A, testo non toccato) | trova (riga 31) |
| E19 | N, giu 2022: integrazione a bordo della Sachsen | rheinmetall-2023 | testo del comunicato | «After integration of the laser weapon demonstrator (LWD) onboard the German frigate “SACHSEN” in June 2022, the trials of the LWD at sea have successfully been completed.» | trova (riga 37) |
| E20 | N, lug 2022: prima campagna di prova; baia di Eckernförde | rheinmetall-2022 | testo del comunicato | «In July 2022 the first test campaign took place in Eckernförde Bay near the Bundeswehr’s Technical Centre for Ships and Naval Weapons, Marine Technology and Research, WTD 71, in Surendorf.» | trova (riga 31) |
| E21 | N, 30 ago 2022: primo tiro contro droni; Baltico, presso Putlos | rheinmetall-2022 | testo del comunicato | «For the time ever, the German Armed Forces fired a shipboard laser weapon. On August 30th 2022, the German frigate Sachsen successfully engaged drones at short and very short range in the Baltic Sea near Putlos Major Training Area.» («For the time ever» come nell'originale) | trova (riga 27) |
| E22 | N, pubbl. 22 set 2023: sei campagne in quasi un anno concluse; più di cento tiri a bordo | rheinmetall-2023 | testo del comunicato | «During the trials with overall six campaigns lasting nearly a year, the combat effectiveness of the laser weapon demonstrator, or LWD, has been proven in increasingly complex scenarios under realistic operating conditions against different target types.» «The LWD has performed more than a hundred test firings onboard the Sachsen and proved that a laser is capable of successfully engaging targets in a maritime environment.» Data: «22/09/2023 \| Press release» | trova (righe 37–39) |
| L-MS | L, corsia «DE M-SHORAD» (laser su veicolo Stryker) | crs-r46925 | p. 9 | «DE M-SHORAD, also known as Guardian (see Figure 7), seeks to integrate a 50 kW laser on a Stryker combat vehicle to provide short-range air defense support to the Army’s combat brigades.» | trova (PDF 13, p. 9) |
| E23 | N, lug 2021: «shoot-off» fra due prototipi; Fort Sill | crs-r46925 | p. 10 | «The Army reportedly tested two DE M-SHORAD prototypes—one from Raytheon/Kord and one from Northrop Grumman—in a “shoot-off” at Ft. Sill, Oklahoma, in July 2021.» | trova (PDF 14, p. 10) |
| E24 | N, 2022: esercitazione di quattro settimane del prototipo Raytheon/Kord; White Sands | crs-r46925 | p. 10 | «The Army tested the Raytheon/Kord prototype again in 2022 during a four-week exercise at White Sands Missile Range, New Mexico and in 2023 during a live-fire test at Yuma Proving Ground.» | trova (PDF 14, p. 10) |
| E25 | N, 2023: prova a fuoco; Yuma | crs-r46925 | p. 10 | Come E24 | trova |
| E26 | N, feb 2024 (stampa): quattro prototipi su Stryker schierati in Medio Oriente perché i soldati ne provino le prestazioni | crs-r46925 | p. 10 | «Reportedly, in February 2024, the Army deployed four Stryker-mounted DE M-SHORAD prototypes to the Middle East for soldiers to test the system’s performance against aerial threats.» | trova (PDF 14, p. 10) |
| T01–T08 | F (ordine di data), E01→E02→…→E09 | crs-r41526 | come E01–E09 | Ordine dato dalle date delle righe E01–E09 (2004–2006 < giu 2009 < mag 2010 < giu 2010 < lug–set 2012 < 8 apr 2013 < ago 2014 < set–nov 2014 < dic 2014) | verificato sulle date |
| T09–T13 | F (ordine di data), E10→E11→E12→E13→E14→E15 | govuk-2024/2022/2025-dragonfire, navalnews-2021 | come E10–E15 | 2017 < 2019 (previsto) < 8 nov 2022 < 19 gen 2024 < 20 nov 2025 < entro il 2027 (previsto); date di pubblicazione per E12–E14 | verificato sulle date |
| T14 | F (ordine), E16 → E17 | navalnews-2021, rheinmetall-2022 | come E16–E17 | 28 gen 2021 < nov 2021 | verificato sulle date |
| T15 | F (ordine), E17 → E18 | rheinmetall-2022 | testo del comunicato | Frase di E17: la fase iniziata a novembre 2021 «concluded with a successful factory acceptance test» | trova |
| T16 | F (ordine), E18 → E19 | rheinmetall-2022; rheinmetall-2023 | testi dei comunicati | Rheinmetall 2022: collaudo in fabbrica, «then installed onboard the frigate Sachsen in Kiel» (senza data); Rheinmetall 2023: integrazione a bordo «in June 2022». L'ordine E18 → E19 vale **se** l'installazione a Kiel del 2022 e l'integrazione a bordo di giugno 2022 del 2023 sono lo stesso passo: nessuno dei due comunicati lo dice. **Marcatore `\TBC[Q-11-101 | …]` in didascalia** (lacuna G-37) | da confermare (Q-11-101) |
| T17–T19 | F (ordine), E19→E20→E21→E22 | rheinmetall-2022/2023 | come E19–E22 | giu 2022 < lug 2022 < 30 ago 2022 < 22 set 2023 (pubblicazione) | verificato sulle date |
| T20–T22 | F (ordine), E23→E24→E25→E26 | crs-r46925 | p. 10 | lug 2021 < 2022 < 2023 < feb 2024 | verificato sulle date |

Esclusi di proposito (coerenza con la `tab:casi-cronologia`; fatti o previsioni nominati dalle
fonti ma non nella tabella, segnalati al lancio A per un'eventuale aggiunta al testo):
- `crs-r46925`, p. 10: «Army plans called for DE MSHORAD to start a user assessment beginning in
  the fourth quarter of FY2023, running through the first quarter of FY2024.» (piano; la tabella
  riporta solo i fatti).
- `navalnews-2021`, testo: «The laser weapon demonstrator is to be fabricated, tested and
  integrated by the end of the 2021. Trials onboard the German Navy frigate F-124 Sachsen are to
  take place in 2022.» (piano, già nella `tab:casi-rheinmetall-confronto`).
- `rheinmetall-2022`: «Testing of the high-energy laser weapon will continue until mid-2023.»
  (previsione, già nella `tab:casi-rheinmetall-confronto`).
- `govuk-2025-dragonfire`: consegne «to the Royal Navy from 2027» (nel riquadro E14 come parte del
  contratto, non come evento separato).
