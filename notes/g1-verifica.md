# Verifica delle affermazioni — gruppo g1 [02+03]

Proprietario: scrittore g1. Capitoli: `chapters/02-complessita-incertezza.tex`,
`chapters/03-ciclo-di-vita-fasi.tex`. Data: 24/11/2026.

Metodo: ogni citazione verbatim e ogni numero sono stati cercati in `notes/sources/<chiave>.flow.txt`
(o `.txt` per le fonti HTML) con `notes/tools/trova.py`; la pagina indicata è la **pagina stampata**
riportata da `trova.py`. Lo script `build-tmp/g1/verifica.py` rilegge la colonna «Citazione verbatim»
di questa tabella e la cerca di nuovo nella fonte (normalizzando apostrofi tipografici, trattini
‐ – — e sillabazioni a fine riga); l'ultimo controllo automatico è riportato in fondo.

Convenzioni della colonna «Citazione verbatim»: i frammenti separati da ` [...] ` sono cercati uno
per uno; `(assenza)` indica una verifica di assenza (la parola o il concetto **non** compare);
`(lettura)` indica un dato letto nel testo senza frase da citare (struttura, intestazioni).
Le righe marcate «analisi degli autori» riportano deduzioni dichiarate come tali nel testo.

Esiti: VERIFICATO = testo, numero e pagina corrispondono; PARZIALE = corrisponde con una
riserva indicata; NON TROVATO = non presente (nessuna voce NON TROVATO è rimasta nei capitoli).

## Capitolo 2 — Complessità e incertezza

| ID | Affermazione (nel testo) | Fonte | §/pagina | Citazione verbatim | Esito |
|---|---|---|---|---|---|
| C2-01 | Definizione NASA di sistema, punto (1) | nasa-seh-2016 | App. B, p. 192 | The combination of elements that function together to produce the capability to meet a need. [...] The elements include all hardware, software, equipment, facilities, personnel, processes, and procedures needed for this purpose. | VERIFICATO (voce su due colonne di p. 192; nel testo estratto la frase è interrotta dal piè di pagina) |
| C2-02 | Definizione NASA di sistema, punto (2) | nasa-seh-2016 | App. B, p. 192 | The end product (which performs operational functions) and enabling products (which provide life cycle support services to the operational end products) that make up a system. | VERIFICATO |
| C2-03 | Il §2.6 riporta la definizione da NPR 7123.1 con «required» | nasa-seh-2016 | §2.6, p. 13 | the capability required to meet a need | VERIFICATO |
| C2-04 | NPR 7123.1 non è nella cartella | notes/gaps.md | G-06 | (lettura) | VERIFICATO |
| C2-05 | Siemens PLM Software si presenta come fornitore di software PLM e MOM | siemens-wp-se | p. 13 | a leading global provider of product lifecycle management (PLM) and manufacturing operations management (MOM) software | VERIFICATO |
| C2-06 | Le fonti Siemens sono white paper, articolo di blog, trascrizioni di podcast | README-fonti.md; bib | — | (lettura) | VERIFICATO |
| C2-07 | Articolo firmato da Claire Cole, blog Siemens aerospazio e difesa | siemens-cole-2024 | riga 236 | By Claire Cole | VERIFICATO |
| C2-08 | Apertura: la complessità è esplosa | siemens-cole-2024 | testo d'apertura | Product complexity in aerospace and defense has exploded. | VERIFICATO |
| C2-09 | Complessità = numerosità + interazioni funzionali (milioni o miliardi) | siemens-cole-2024 | testo d'apertura | This complexity manifests not only in the numbers of systems, subsystems and parts, but also in the millions – or even billions – of functional interactions between these areas. | VERIFICATO |
| C2-10 | Pressione esterna su tempi e costi | siemens-cole-2024 | testo d'apertura | companies are expected to deliver products faster and at lower costs | VERIFICATO |
| C2-11 | Interfacce e rischio di errore «exponentially» | siemens-cole-2024 | sez. «Ensure program success with mission-driven aerospace MBSE» | there are also multiple interfaces and intersections between systems and components. It’s here where the risk of errors grows exponentially, putting entire projects and programs at risk | VERIFICATO |
| C2-12 | «increasingly perilous» | siemens-cole-2024 | sez. «Ensure program success…» | aerospace systems engineering is increasingly perilous | VERIFICATO |
| C2-13 | Problemi di integrazione 30–70% di tempi e budget; approccio «spec-design-integrate» | siemens-cole-2024 | sez. «Integrate early to keep aerospace programs on track» | Integration issues can consume large parts of a program schedule and budget – anywhere between 30-70% [...] spec-design-integrate | VERIFICATO |
| C2-14 | L'articolo non indica la provenienza del 30–70% | siemens-cole-2024 | riga 250 | (assenza) nessun riferimento, nota o link a una fonte nel paragrafo | VERIFICATO (lettura del paragrafo) |
| C2-15 | «It is safe to say…» complessità → rischio su tutto il ciclo di vita | siemens-wp-se | «Business challenges», p. 4 | It is safe to say that the more complex a product, the higher the risk associated with planning, developing, manufacturing, marketing, selling and sustaining that product in a highly competitive global marketplace. | VERIFICATO |
| C2-16 | Ogni nuova generazione è più complessa | siemens-wp-se | p. 4 | more sophisticated and complex than the previous | VERIFICATO |
| C2-17 | Crescita esponenziale dei fornitori esterni | siemens-wp-se | p. 4 | exponential growth in the number and location of external suppliers | VERIFICATO |
| C2-18 | Elettronica guidata dal software richiede integrazione più efficace | siemens-wp-se | p. 4 | the growth in software-driven electronics creates the need for more efficient and effective sub-system integration | VERIFICATO |
| C2-19 | Dipendenze fra domini (Executive summary) | siemens-wp-se | Executive summary, p. 3 | cross-domain dependencies (mechanical, electronic, software and wire harness) | VERIFICATO |
| C2-20 | Progettazione concettuale non coordinata → progetto fuori controllo | siemens-wp-se | p. 4 | start-overs, redesign and rework can result in a runaway project | VERIFICATO |
| C2-21 | Interfacce non gestite → riuso limitato, errori di integrazione tardivi | siemens-wp-se | p. 4 | interfaces are not documented and managed, then design reuse is severely limited and the discovery of late stage integration errors will occur | VERIFICATO |
| C2-22 | Matt Bromley, titolo, Siemens EDA | siemens-mbse-ep4 | intro e intervento di M. Bromley | Matt Bromley, Vice President, Product Strategy and Technology [...] within Siemens EDA | VERIFICATO |
| C2-23 | Nel singolo dominio crescita «somewhat linear» | siemens-mbse-ep4 | intervento di M. Bromley | as the single domain complexity increases somewhat linear | VERIFICATO |
| C2-24 | Multi-dominio: «no longer linear; it becomes exponential» | siemens-mbse-ep4 | intervento di M. Bromley | when bringing this multi-domain problem together, the complexity increase is no longer linear; it becomes exponential | VERIFICATO |
| C2-25 | Esempio telefono 4K tre ore; GPU, batteria, termico | siemens-mbse-ep4 | intervento di M. Bromley | watch a video at 4K for three hours on a battery charge [...] you’ve got GPUs [...] impact the battery and the power consumption, further impacting the thermal characteristics | VERIFICATO |
| C2-26 | I pezzi si incontrano solo al prototipo; costo considerevole | siemens-mbse-ep4 | intervento di M. Bromley | those pieces only come together when you’ve got a prototype. If it doesn’t fit together at that point, it is already a considerable expense | VERIFICATO |
| C2-27 | Tim Kinman, titolo | siemens-mbse-ep1 | introduzione | Tim Kinman, Vice President of Trending Solutions | VERIFICATO |
| C2-28 | Catena sensore–rete–centralina–software–freni; quattro domini | siemens-mbse-ep1 | intervento di T. Kinman | there is an ECU, there’s a board somewhere that’s listening for that signal [...] mechanical, electrical, electronic, and software | VERIFICATO |
| C2-29 | «information explosion» nella gestione delle informazioni | siemens-mbse-ep1 | intervento di T. Kinman | there’s an information explosion as one thing. I think if you’re talking about the management of the information | VERIFICATO |
| C2-30 | Sistema di sistemi e comportamento emergente | siemens-mbse-ep1 | intervento di T. Kinman | there’s this idea of emergent behavior [...] there’s a resulting behavior that results only by the combination of those systems working in concert | VERIFICATO |
| C2-31 | Siemens non definisce la complessità in funzione della criticità | siemens-* (4 file) | — | (assenza) «critical»/«criticality» non compaiono come attributo di complessità; nessuna definizione formale di complessità | VERIFICATO (grep su tutti i file siemens-*) |
| C2-32 | Molte decisioni non richiedono analisi estese; analisi formale costosa | nasa-seh-2016 | §6.8.1.1, p. 166 | many decisions do not require extensive analysis [...] formal decision analysis has the potential to consume significant resources and time | VERIFICATO |
| C2-33 | Condizione «Complexity» | nasa-seh-2016 | §6.8.1.1, p. 166 | Complexity: The actual ramifications of alternatives are difficult to understand without detailed analysis | VERIFICATO |
| C2-34 | Condizione «Uncertainty» | nasa-seh-2016 | §6.8.1.1, p. 166 | Uncertainty: Uncertainty in key inputs creates substantial uncertainty in the ranking of alternatives and points to risks that may need to be managed | VERIFICATO |
| C2-35 | Altre due condizioni: attributi multipli, varietà di stakeholder | nasa-seh-2016 | §6.8.1.1, p. 166 | Multiple Attributes: [...] Diversity of Stakeholders | VERIFICATO |
| C2-36 | Criterio di tailoring «Complexity» | nasa-seh-2016 | §3.11.2, p. 35 | Highly complex missions may require more NPR requirements in order to keep systems compatible, whereas simpler ones may not require the same level of rigor | VERIFICATO |
| C2-37 | ECSS Fase A: determinare livelli di incertezza e rischi | ecss-m-st-10c | §4.4.3.3.2, p. 22 | to determine levels of uncertainty and risks | VERIFICATO |
| C2-38 | La clausola 4 ECSS è descrittiva | ecss-m-st-10c | pp. 12–28 | (assenza) nessun «shall» alle pp. 12–28 | VERIFICATO (conteggio automatico per pagina) |
| C2-39 | L'incertezza conta solo se può cambiare la classifica delle alternative | nasa-seh-2016 | §6.8.1.2.4, p. 168 | Uncertainty matters in a particular analysis only if there is a non-zero probability that uncertainty reduction could alter the ranking of alternatives. If this condition is obtained, then it is necessary to consider the value of reducing that uncertainty, and act accordingly. | VERIFICATO |
| C2-40 | Definizione NASA di margine | nasa-seh-2016 | App. B, p. 185 | The allowances carried in budget, projected schedules, and technical performance parameters (e.g., weight, power, or memory) to account for uncertainties and risks. Margins are allocated in the formulation process based on assessments of risks and are typically consumed as the program/project proceeds through the life cycle. | VERIFICATO |
| C2-41 | Sottotitolo del rapporto CRS | crs-r46925 | copertina/Summary | Background and Issues for Congress | VERIFICATO |
| C2-42 | RCCTO gestisce tre programmi principali, fra cui DE M-SHORAD | crs-r46925 | p. 9 | The Army Rapid Capabilities and Critical Technologies Office (RCCTO) is currently managing three major Army DE weapons programs | VERIFICATO |
| C2-43 | Luglio 2021: shoot-off a Ft. Sill fra Raytheon/Kord e Northrop Grumman | crs-r46925 | p. 10 | The Army reportedly tested two DE M-SHORAD prototypes—one from Raytheon/Kord and one from Northrop Grumman—in a “shoot-off” at Ft. Sill, Oklahoma, in July 2021 | VERIFICATO |
| C2-44 | Neutralizzati UAS, non i mortai; ritiro di Northrop Grumman (secondo il direttore RCCTO) | crs-r46925 | p. 10 | DE M-SHORAD successfully defeated UAS but failed to defeat mortar rounds during this test; Northrop Grumman subsequently withdrew from the program | VERIFICATO |
| C2-45 | 2022 White Sands (4 settimane); 2023 Yuma | crs-r46925 | p. 10 | in 2022 during a four-week exercise at White Sands Missile Range, New Mexico and in 2023 during a live-fire test at Yuma Proving Ground | VERIFICATO |
| C2-46 | Febbraio 2024: quattro prototipi su Stryker in Medio Oriente | crs-r46925 | p. 10 | Reportedly, in February 2024, the Army deployed four Stryker-mounted DE M-SHORAD prototypes to the Middle East for soldiers to test the system’s performance against aerial threats | VERIFICATO |
| C2-47 | Citazione sul feedback e sui funzionari | crs-r46925 | p. 10, nota 54 | Initial soldier feedback was characterized as “not overwhelmingly positive,” with officials suggesting that “results from the lab environment and test ranges are very different from the tactical environment.” | VERIFICATO |
| C2-48 | Nota 54: Breaking Defense, 16 maggio 2024 | crs-r46925 | p. 10 | Breaking Defense, May 16, 2024 | VERIFICATO |
| C2-49 | App. A scritta da O'Rourke (HEL) | crs-r46925 | p. 20, nota 103 | This appendix was written by Ronald O’Rourke (HEL weapons) | VERIFICATO |
| C2-50 | Sostanze atmosferiche e turbolenza | crs-r46925 | App. A, p. 20 | particularly water vapor, but also sand, dust, salt particles, smoke, and other air pollution—absorb and scatter light, and atmospheric turbulence can defocus a laser beam | VERIFICATO |
| C2-51 | Vapore acqueo e laser imbarcati | crs-r46925 | App. A, p. 21 | Absorption by water vapor is a particular consideration for shipboard lasers because marine environments feature substantial amounts of water vapor in the air | VERIFICATO |
| C2-52 | Pioggia e nebbia, nemmeno con ottiche adattive | crs-r46925 | App. A, p. 21 | Adaptive optics [...] lasers might not work well, or at all, in rain or fog, preventing lasers from being an all-weather solution | VERIFICATO |
| C2-53 | Thermal blooming, bersagli frontali | crs-r46925 | App. A, p. 21 | can heat up the air it is passing through, which in turn can defocus the laser beam [...] less effective for countering targets that are coming straight at them | VERIFICATO |
| C2-54 | La maggior parte delle prove contro bersagli trasversali | crs-r46925 | App. A, p. 21 | Most tests of laser systems have been against crossing targets rather than “down-the-throat” shots | VERIFICATO |
| C2-55 | «più sfavorevole/provata meno spesso»: deduzione | — | — | analisi degli autori, dichiarata nel testo | VERIFICATO (dichiarata) |
| C2-56 | Saturazione: un bersaglio alla volta, secondi per neutralizzare e ripuntare | crs-r46925 | App. A, p. 21 | a HEL weapon can attack only one target at a time, requires several seconds to disable the target, and requires several more to be redirected | VERIFICATO |
| C2-57 | Summary: condizioni atmosferiche | crs-r46925 | Summary | atmospheric conditions (e.g., rain, fog, obscurants) could potentially limit the range and beam quality of DE weapons | VERIFICATO |
| C2-58 | Summary: esperti, miliardi in programmi cancellati | crs-r46925 | Summary | some experts have observed [...] has invested billions of dollars in DE programs that failed to reach maturity and were ultimately cancelled | VERIFICATO |
| C2-59 | Definizione NASA di validazione | nasa-seh-2016 | §2.4, p. 11 | Validation of a product shows that the product accomplishes the intended purpose in the intended environment—that it meets the expectations of the customer and other stakeholders as shown through performance of a test, analysis, inspection, or demonstration. | VERIFICATO |
| C2-60 | Verifica: prova di conformità ai requisiti | nasa-seh-2016 | §2.4, p. 11 | shows proof of compliance with requirements | VERIFICATO |
| C2-61 | Validazione in condizioni realistiche o simulate | nasa-seh-2016 | §2.4, p. 11 | Validation testing is conducted under realistic conditions (or simulated conditions) | VERIFICATO |
| C2-62 | Validazione in ogni fase con prodotti intermedi | nasa-seh-2016 | §2.4, p. 11 | Validation can be performed in each development phase using phase products (e.g., models) and not only at delivery using end products. | VERIFICATO |
| C2-63 | Successo legato a frequenza e cura della validazione, specie Pre-A e A | nasa-seh-2016 | §2.4, p. 11 | may relate to the frequency and diligence of validation efforts during the design process, especially in Pre-Phase A and Phase A during which corrections in the direction of product design might still be made cost-effectively | VERIFICATO |
| C2-64 | Domanda «Are we building the right product…» | nasa-seh-2016 | §2.4, p. 11 | Are we building the right product for our users and other stakeholders? | VERIFICATO |
| C2-65 | VUCA: nessuna fonte nella cartella; articolo HBR non scaricato (paywall) | README-fonti.md; notes/gaps.md | G-01 | Paywall | VERIFICATO (→ \TBW) |

## Capitolo 3 — Ciclo di vita e fasi

| ID | Affermazione (nel testo) | Fonte | §/pagina | Citazione verbatim | Esito |
|---|---|---|---|---|---|
| C3-01 | Le fasi rendono il processo più gestibile | nasa-seh-2016 | §3.0, p. 17 | Decomposing the program/project life cycle into phases organizes the entire process into more manageable pieces | VERIFICATO |
| C3-02 | Visibilità incrementale | nasa-seh-2016 | §3.0, p. 17 | should provide managers with incremental visibility into the progress being made at points in time that fit with the management and budgetary environments | VERIFICATO |
| C3-03 | ECSS: revisioni di fine fase decidono la prontezza | ecss-m-st-10c | §4.4.1, p. 20 | the outcome of which determines readiness of the project to move forward to the next phase | VERIFICATO |
| C3-04 | NPR 7120.5: Formulation e Implementation | nasa-seh-2016 | §3.0, p. 18 | NPR 7120.5 defines the major NASA life cycle phases as Formulation and Implementation | VERIFICATO |
| C3-05 | Definizione Formulation Phase | nasa-seh-2016 | App. B, p. 182 | The first part of the NASA management life cycle defined in NPR 7120.5 where system requirements are baselined, feasible concepts are determined, a system definition is baselined for the selected concept(s), and preparation is made for progressing to the Implementation Phase. | VERIFICATO |
| C3-06 | Definizione Implementation Phase | nasa-seh-2016 | App. B, p. 183 | The part of the NASA management life cycle defined in NPR 7120.5 where the detailed design of system products is completed and the products to be deployed are fabricated, assembled, integrated, and tested and the products are deployed to their customers or users for their assigned use or mission. | VERIFICATO |
| C3-07 | Sette fasi | nasa-seh-2016 | §3.0, p. 18 | divide into the following seven incremental pieces | VERIFICATO |
| C3-08 | Nomi delle fasi (Pre-A…F) | nasa-seh-2016 | §3.0, p. 18; §3.3–3.9 | Pre-Phase A: Concept Studies [...] Phase A: Concept and Technology Development [...] Phase B: Preliminary Design and Technology Completion [...] Phase C: Final Design and Fabrication [...] Phase E: Operations and Sustainment [...] Phase F: Closeout | VERIFICATO |
| C3-09 | Scopo Pre-A (Tab. 2.2-1) | nasa-seh-2016 | Tab. 2.2-1, p. 9 | To produce a broad spectrum of ideas and alternatives for missions from which new programs/projects can be selected. Determine feasibility of desired system, develop mission concepts, draft system-level requirements, assess performance, cost, and schedule feasibility; identify potential technology needs, and scope. | VERIFICATO |
| C3-10 | Scopo A (Tab. 2.2-1) | nasa-seh-2016 | Tab. 2.2-1, p. 9 | To determine the feasibility and desirability of a suggested new system and establish an initial baseline compatibility with NASA’s strategic plans. Develop final mission concept, system-level requirements, needed system technology developments | VERIFICATO |
| C3-11 | Scopo B (Tab. 2.2-1) | nasa-seh-2016 | Tab. 2.2-1, p. 9 | To define the project in enough detail to establish an initial baseline capable of meeting mission needs. Develop system structure end product (and enabling product) requirements and generate a preliminary design for each system structure end product. | VERIFICATO |
| C3-12 | Scopo C (Tab. 2.2-1) | nasa-seh-2016 | Tab. 2.2-1, p. 9 | To complete the detailed design of the system (and its associated subsystems, including its operations systems), fabricate hardware, and code software. | VERIFICATO |
| C3-13 | Scopo D (Tab. 2.2-1) | nasa-seh-2016 | Tab. 2.2-1, p. 9 | To assemble and integrate the system (hardware, software, and humans), meanwhile developing confidence that it is able to meet the system requirements. Launch and prepare for operations. | VERIFICATO (il riquadro di p. 30 dice «will be able to»: variante) |
| C3-14 | Scopo E (Tab. 2.2-1) | nasa-seh-2016 | Tab. 2.2-1, p. 9 | To conduct the mission and meet the initially identified need and maintain support for that need. | VERIFICATO |
| C3-15 | Scopo F (Tab. 2.2-1) | nasa-seh-2016 | Tab. 2.2-1, p. 9 | To implement the systems decommissioning/disposal plan developed in Phase E and perform analyses of the returned data and any returned samples. | VERIFICATO |
| C3-16 | Varianti del nome della Fase D: testo | nasa-seh-2016 | §3.7, p. 29 | 3.7 Project Phase D: System Assembly, Integration and Test, Launch | VERIFICATO |
| C3-17 | Varianti del nome della Fase D: figura | nasa-seh-2016 | Fig. 3.0-1, p. 18 | System Assembly, Integration & Test, Launch & Checkout | VERIFICATO |
| C3-18 | Scopo Pre-A (testo §3.3) | nasa-seh-2016 | §3.3, p. 21 | The purpose of Pre-Phase A is to produce a broad spectrum of ideas and alternatives for missions from which new programs/projects can be selected. | VERIFICATO |
| C3-19 | Esami mirati su aree ad alto rischio | nasa-seh-2016 | §3.3, p. 21 | Pre-Phase A effort could include focused examinations on high-risk or high technology development areas. | VERIFICATO |
| C3-20 | Fattibilità e desiderabilità, non ottimo | nasa-seh-2016 | §3.3, p. 23 | The emphasis is on establishing feasibility [...] and desirability rather than optimality | VERIFICATO (nel testo estratto la frase è interrotta dal piè di pagina) |
| C3-21 | Analisi limitate, ma ogni opzione valutata sull'intero ciclo di vita | nasa-seh-2016 | §3.3, p. 23 | Analyses and designs are accordingly limited in both depth and number of options, but each option should be evaluated for its implications through the full life cycle | VERIFICATO |
| C3-22 | Studi possono durare diversi anni | nasa-seh-2016 | §3.3, p. 23 | Advanced studies may extend for several years | VERIFICATO |
| C3-23 | Descope options | nasa-seh-2016 | §3.3, p. 23 | the descope options define what the system can accomplish if the resources are not available to accomplish the entire mission | VERIFICATO |
| C3-24 | Attività tipiche Pre-A | nasa-seh-2016 | §3.3, riquadro, p. 22 | Identify initial technical risks [...] Develop and baseline Technology Development Plan [...] Life cycle rough order of magnitude (ROM) cost, schedule, and risk estimates [...] Technology assessment and maturation strategies | VERIFICATO |
| C3-25 | Revisione Pre-A: MCR | nasa-seh-2016 | riquadro, p. 22 | Satisfy MCR entrance/success criteria from NPR 7123.1 [...] Informal proposal review | VERIFICATO |
| C3-26 | Scopo Fase A (riquadro) | nasa-seh-2016 | §3.4, riquadro, p. 24 | To determine the feasibility and desirability of a suggested new system and establish an initial baseline compatibility with NASA’s strategic plans | VERIFICATO |
| C3-27 | Attività formali, ottimizzazione | nasa-seh-2016 | §3.4, p. 23 | Activities become formal, and the emphasis shifts toward optimizing the concept design | VERIFICATO |
| C3-28 | Rischi più dettagliati, bisogni tecnologici focalizzati | nasa-seh-2016 | §3.4, p. 25 | Technical risks are identified in more detail, and technology development needs become focused | VERIFICATO |
| C3-29 | SEMP fissato in Fase A | nasa-seh-2016 | §3.4, p. 25 | A Systems Engineering Management Plan (SEMP) is baselined in Phase A | VERIFICATO |
| C3-30 | Breadboard/unità ingegneristiche per i concetti ad alto rischio; trade study | nasa-seh-2016 | §3.4, riquadro, p. 24 | Develop breadboards, engineering units or models identify and reduce high risk concepts [...] Perform and archive trade studies | VERIFICATO (nell'originale manca «to» prima di «identify»: parafrasato, non citato) |
| C3-31 | Revisioni Fase A: SRR, MDR/SDR | nasa-seh-2016 | riquadro, p. 25 | Reviews • SRR • MDR/SDR | VERIFICATO |
| C3-32 | Scopo Fase B (testo) | nasa-seh-2016 | §3.5, p. 25 | The purpose of Phase B is for the project team to complete the technology development, engineering prototyping, heritage hardware and software assessments, and other risk-mitigation activities identified in the project Formulation Agreement (FA) and the preliminary design | VERIFICATO |
| C3-33 | Impegno a fine Fase B | nasa-seh-2016 | §3.5, p. 25 | It is at the conclusion of this phase that the project and the Agency commit to accomplishing the project’s objectives for a given cost and schedule. | VERIFICATO |
| C3-34 | ABC per LCC > 250 milioni di dollari, Congresso e OMB | nasa-seh-2016 | §3.5, p. 25 | For projects with a Life Cycle Cost (LCC) greater than $250 million, this commitment is made with the Congress and the U.S. Office of Management and Budget (OMB). This external commitment is the Agency Baseline Commitment (ABC). | VERIFICATO |
| C3-35 | Requisiti abbastanza dettagliati per stime ferme | nasa-seh-2016 | §3.5, p. 27 | The technical requirements should be sufficiently detailed to establish firm schedule and cost estimates for the project. | VERIFICATO |
| C3-36 | Dopo la PDR solo raffinamenti | nasa-seh-2016 | §3.5, p. 27 | Phase B culminates in a series of PDRs [...] almost all changes to the baseline are expected to represent successive refinements, not fundamental changes | VERIFICATO |
| C3-37 | Fase C: unità di prova ingegneristiche | nasa-seh-2016 | §3.6, p. 27 | Engineering test units more closely resembling actual hardware are built and tested to establish confidence that the design will function in the expected environments. | VERIFICATO |
| C3-38 | Fase D: conclusione | nasa-seh-2016 | §3.7, p. 31 | Phase D concludes with a system that has been shown to be capable of accomplishing the purpose for which it was created. | VERIFICATO |
| C3-39 | Fase E: cambi di architettura = nuovi bisogni | nasa-seh-2016 | §3.8, p. 31 | This phase encompasses the evolution of the system only insofar as that evolution does not involve major changes to the system architecture. Changes of that scope constitute new “needs,” and the project life cycle starts over. | VERIFICATO |
| C3-40 | Fase F: dismissione | nasa-seh-2016 | §3.9, p. 31 | The purpose of Phase F is to implement the systems decommissioning and disposal planning | VERIFICATO |
| C3-41 | Definizione KDP | nasa-seh-2016 | App. B, p. 184 | Key Decision Point: The event at which the decision authority determines the readiness of a program/project to progress to the next phase of the life cycle (or to the next KDP). | VERIFICATO |
| C3-42 | Definizione Decision Authority | nasa-seh-2016 | App. B, p. 179 | Decision Authority: The individual authorized by the Agency to make important decisions for programs and projects under his or her authority. | VERIFICATO (nel .flow.txt la voce è spezzata da un'altra colonna; letta per intero nel .txt layout, righe 10205–10207) |
| C3-43 | Punti naturali per go/no-go | nasa-seh-2016 | §3.0, p. 17 | Phase boundaries are defined so that they provide natural points for “go” or “no-go” decisions | VERIFICATO |
| C3-44 | Decisioni con condizioni (liens) | nasa-seh-2016 | §3.0, p. 17 | Decisions to proceed may be qualified by liens that should be removed within an agreed-to time period | VERIFICATO |
| C3-45 | Riprovare o terminare | nasa-seh-2016 | §3.0, p. 17 | may be allowed to try again later after addressing deficiencies that precluded passing the KDP, or it may be terminated | VERIFICATO |
| C3-46 | KDP da A a F nella Fig. 3.0-1 | nasa-seh-2016 | Fig. 3.0-1, p. 18 | KDP A [...] KDP B [...] KDP C [...] KDP D [...] KDP E [...] KDP F | VERIFICATO |
| C3-47 | MDR/SDR prima del KDP B | nasa-seh-2016 | Tab. 6.7-1, p. 161 | prior to KDP B and the start of preliminary design | VERIFICATO |
| C3-48 | ABC «at KDP C» | nasa-seh-2016 | §3.5, riquadro, p. 26 | at KDP C this will turn into the Agency Baseline Commitment | VERIFICATO |
| C3-49 | Il KDP con la lettera della fase ne precede l'inizio | nasa-seh-2016 | p. 161; p. 26 | deduzione da C3-47 e C3-48 | VERIFICATO (deduzione dichiarata con le due fonti nel testo) |
| C3-50 | Note Fig. 3.0-1: flessibilità sulle revisioni | nasa-seh-2016 | Fig. 3.0-1, note, p. 18 | Flexibility is allowed as to the timing, number, and content of reviews as long as the equivalent information is provided at each KDP and the approach is fully documented in the Project Plan. | VERIFICATO |
| C3-51 | Note Fig. 3.0-1: SRR e MDR combinabili (missioni robotiche) | nasa-seh-2016 | Fig. 3.0-1, note, p. 18 | For robotic missions, the SRR and the MDR may be combined. | VERIFICATO |
| C3-52 | Note Fig. 3.0-1: PRR solo con più esemplari | nasa-seh-2016 | Fig. 3.0-1, note, p. 18 | PRR is needed only when there are multiple copies of systems. | VERIFICATO |
| C3-53 | Concetto chiave: data obiettivo, contenuto vincolo | — | — | analisi degli autori, dichiarata nel testo | VERIFICATO (dichiarata) |
| C3-54 | Tab. 6.7-1: criteri rinviati a NPR 7123.1 | nasa-seh-2016 | Tab. 6.7-1, p. 161 | The MCR entrance and success criteria are defined in Table G-3 of NPR 7123.1. | VERIFICATO |
| C3-55 | MCR: scopo e collocazione | nasa-seh-2016 | Tab. 6.7-1, p. 161 | The MCR will affirm the mission need and evaluates the proposed objectives and the concept for meeting those objectives. [...] The MCR should be completed prior to entering the concept development phase (Phase A) | VERIFICATO |
| C3-56 | SRR: scopo, «freezes», collocazione | nasa-seh-2016 | Tab. 6.7-1, p. 161 | The SRR evaluates the functional and performance requirements defined for the system and the preliminary program or project plan [...] freezes program/project requirements [...] The SRR is conducted during the concept development phase (Phase A) and before conducting the SDR or MDR. | VERIFICATO |
| C3-57 | MDR/SDR: scopo | nasa-seh-2016 | Tab. 6.7-1, p. 161 | evaluates whether the proposed architecture is responsive to the functional and performance requirements and that the requirements have been allocated to all functional elements of the mission/system | VERIFICATO |
| C3-58 | PDR: scopo, design-to baseline, collocazione | nasa-seh-2016 | Tab. 6.7-1, p. 161 | The PDR demonstrates that the preliminary design meets all system requirements with acceptable risk and within the cost and schedule constraints [...] the design-to baseline is approved [...] PDR occurs near the completion of the preliminary design phase (Phase B) as the last review in the Formulation Phase. | VERIFICATO |
| C3-59 | CDR: scopo, build-to baseline, Fase C | nasa-seh-2016 | Tab. 6.7-1, p. 162 | The CDR demonstrates that the maturity of the design is appropriate to support proceeding with full scale fabrication, assembly, integration, and test. [...] the build-to baseline, production, and verification plans are approved [...] CDR occurs during the final design phase (Phase C). | VERIFICATO |
| C3-60 | PRR NASA: più di tre esemplari, Fase C | nasa-seh-2016 | Tab. 6.7-1, p. 162 | A PRR is held for projects developing or acquiring multiple or similar systems greater than three or as determined by the project. [...] PRR occurs during the final design phase (Phase C). | VERIFICATO |
| C3-61 | SIR: scopo e collocazione (testo corretto: «nei tempi per l'integrazione», non «pronti») | nasa-seh-2016 | Tab. 6.7-1, p. 162 | An SIR ensures segments, components, and subsystems are on schedule to be integrated into the system. [...] SIR occurs at the end of the final design phase (Phase C) and before the systems assembly, integration, and test phase (Phase D) begins. | VERIFICATO |
| C3-62 | Effetti più forti all'inizio | nasa-seh-2016 | §3.0, p. 17 | the most dramatic impacts of the analysis and optimization activities associated with systems engineering are obtained in the early stages | VERIFICATO |
| C3-63 | Costi «locked in» | nasa-seh-2016 | §2.5, p. 12 | the life cycle costs of a program or project tend to get “locked in” early in design and development. | VERIFICATO |
| C3-64 | 15% speso, 75% impegnato | nasa-seh-2016 | §2.5, p. 12 | during design, only about 15% of the costs might be expended, but the design itself will commit about 75% of the life cycle costs | VERIFICATO |
| C3-65 | Perché: il progetto determina i costi di prova, produzione ecc. | nasa-seh-2016 | §2.5, p. 12 | the way the system is designed will determine how expensive it will be to test, manufacture, integrate, operate, and sustain | VERIFICATO |
| C3-66 | Avvertenza sulla variabilità dei numeri | nasa-seh-2016 | §2.5, p. 12 | The numbers will vary from project to project, but the general shape of the curves and the message they send will be similar. | VERIFICATO |
| C3-67 | Costo del cambiamento crescente; attendere la verifica è costoso | nasa-seh-2016 | §2.5, p. 12 | the cost to change the design increases as you get later in the life cycle. If the project waits until verification to do any type of test or analysis, any problems found will have a significant cost impact to redesign and reverify. | VERIFICATO |
| C3-68 | Provenienza della figura: DAU (testo) | nasa-seh-2016 | §2.5, p. 12 | This figure, obtained from the Defense Acquisition University | VERIFICATO |
| C3-69 | Provenienza della figura: INCOSE (didascalia) | nasa-seh-2016 | Fig. 2.5-1, p. 13 | Adapted from INCOSE-TP-2003-002-04, 2015 | VERIFICATO (discordanza con C3-68 segnalata in g1-richieste.md) |
| C3-70 | Modifiche dopo la Fase B sempre più costose | nasa-seh-2016 | §3.5, p. 27 | significant design changes at and beyond Phase B become increasingly expensive | VERIFICATO |
| C3-71 | ECSS: 7 fasi e nomi | ecss-m-st-10c | §4.4.1, p. 19 | is typically divided into 7 phases [...] Phase 0 ‐ Mission analysis/needs identification [...] Phase A ‐ Feasibility [...] Phase B ‐ Preliminary Definition [...] Phase C ‐ Detailed Definition [...] Phase D ‐ Qualification and Production [...] Phase E –Utilization [...] Phase F – Disposal | VERIFICATO |
| C3-72 | Clausola 4 descrittiva, nessun «shall» | ecss-m-st-10c | pp. 12–28 | (assenza) | VERIFICATO (conteggio per pagina: 0 «shall») |
| C3-73 | Sovrapposizione delle fasi e accettazione del rischio | ecss-m-st-10c | §4.4.1, p. 19 | Depending on the specific circumstances of a project and the acceptance of involved risk, activities can overlap project phases. | VERIFICATO |
| C3-74 | Fasi 0, A, B: requisiti, attività e risorse, rischio, pre-sviluppo | ecss-m-st-10c | §4.4.1, p. 20 | Phases 0, A, and B are focused mainly on [...] the initial assessments of technical and programmatic risk [...] initiation of pre‐development activities | VERIFICATO |
| C3-75 | Fase 0: compiti e MDR | ecss-m-st-10c | §4.4.3.2, p. 22 | Elaborate the mission statement [...] Develop the preliminary technical requirements specification. [...] Identify possible mission concepts. [...] Perform preliminary risk assessment. [...] The mission definition review (MDR) is held at the end of phase 0. | VERIFICATO |
| C3-76 | Fase A: compiti (tabella) | ecss-m-st-10c | §4.4.3.3.2, p. 22 | Establish the preliminary management plan, system engineering plan and product assurance plan for the project. | VERIFICATO |
| C3-77 | Fase A: tre compiti citati | ecss-m-st-10c | §4.4.3.3.2, p. 22 | Elaborate possible system and operations concepts and system architectures and compare these against the identified needs, to determine levels of uncertainty and risks. [...] Identify critical technologies and propose pre‐development activities. [...] including model philosophy and verification approach, to be further elaborated during Phase B. | VERIFICATO |
| C3-78 | PRR a fine Fase A | ecss-m-st-10c | §4.4.3.3.3, p. 23 | The preliminary requirements review (PRR) is held at the end of Phase A. | VERIFICATO |
| C3-79 | Obiettivi PRR: fattibilità e selezione, compresa filosofia dei modelli | ecss-m-st-10c | §4.4.3.3.4, p. 23 | Confirmation of the technical and programmatic feasibility of the system concept(s). [...] Selection of system and operations concept(s) and technical solutions, including model philosophy and verification approach, to be carried forward into Phase B. | VERIFICATO |
| C3-80 | Fase B: compiti citati | ecss-m-st-10c | §4.4.3.4.1, p. 23 | Establish the baseline master schedule. [...] Elaborate the baseline cost at completion. [...] Conduct “trade‐off” studies and select the preferred system concept [...] Determine the verification program including model philosophy. [...] Initiate pre‐development work on critical technologies or system design areas when it is necessary to reduce the development risks. [...] Initiate any long‐lead item procurement required to meet project schedule needs. | VERIFICATO |
| C3-81 | Fase B: SRR durante, PDR a fine fase | ecss-m-st-10c | §4.4.3.4.2, p. 24 | The system requirements review (SRR) held during the course of Phase B. [...] The preliminary design review (PDR) held at the end of Phase B. | VERIFICATO |
| C3-82 | Fase C: compiti e CDR | ecss-m-st-10c | §4.4.3.5, p. 24 | Completion of the detailed design definition of the system at all levels in the customer‐supplier chain. [...] Production, development testing and pre‐qualification of selected critical elements and components. [...] Production and development testing of engineering models [...] The critical design review (CDR) is held at the end of phase C. | VERIFICATO |
| C3-83 | Fase D: compiti; QR, AR, ORR | ecss-m-st-10c | §4.4.3.6, p. 25 | Complete qualification testing and associated verification activities. [...] The qualification review (QR) held during the course of the phase. [...] The acceptance review (AR) held at the end of the phase. [...] The operational readiness review (ORR), held at the end of the phase. | VERIFICATO |
| C3-84 | Fase D: fabbricazione dell'hardware di volo | ecss-m-st-10c | §4.4.3.6.1, p. 25 | (lettura) «Complete manufacturing, assembly and testing of flight hardware/software» (nel testo estratto le parole sono spaziate) [...] flight hardware/software and associated ground support hardware/software | VERIFICATO |
| C3-85 | Fase E: lancio, operazioni iniziali, verifica in orbita | ecss-m-st-10c | §4.4.3.7.1, p. 26 | in order to prepare the launch. [...] Conduct all launch and early orbital operations. [...] Perform on‐orbit verification (including commissioning) activities. | VERIFICATO |
| C3-86 | Fase E: FRR, LRR, CRR, ELR | ecss-m-st-10c | §4.4.3.7.2, p. 27 | There are 4 project reviews associated with phase E. | VERIFICATO |
| C3-87 | Fase F: piano di dismissione; MCR di chiusura | ecss-m-st-10c | §4.4.3.8, p. 27 | Implement the disposal plan. [...] The mission close‐out review (MCR) is held at the end of this phase. | VERIFICATO |
| C3-88 | Varianti nome Fase E | ecss-m-st-10c | p. 19; §4.4.3.7, p. 26 | Phase E –Utilization [...] Phase E (Operations/utilization) | VERIFICATO |
| C3-89 | MDR solo iniziatore e cliente di livello più alto; le altre fino all'AR coinvolgono tutti | ecss-m-st-10c | §4.4.1, p. 20 | With the exception of the MDR which normally involves only the project initiator, and the top level customer, all other project reviews up to and including the AR are typically carried out by all project actors down to the lowest level supplier | VERIFICATO |
| C3-90 | Top down PRR→PDR; bottom up CDR→AR; V model (Fig. 4-4) | ecss-m-st-10c | §4.4.1, p. 20 | From the PRR to the PDR, the sequence of the reviews is “top down” [...] From the CDR to the AR, the sequence of reviews is reversed to “bottom up” [...] This so called “V model” is illustrated in Figure 4‐4. | VERIFICATO |
| C3-91 | Requisiti sulle revisioni in ECSS-M-ST-10-01 (non in cartella) | ecss-m-st-10c; gaps G-06 | §4.4.1, p. 20 | Requirements on organization and conduct of reviews are provided in ECSS‐M‐ST‐10‐01. | VERIFICATO |
| C3-92 | Accordi commerciali per fase o gruppi di fasi | ecss-m-st-10c | §4.4.2, p. 21 | A business agreement can cover a single project phase, a sequential grouping of project phases or sub‐phases (e.g. phase B1/phase B2; phase B2/phase C1/phase C2), depending on such factors as funding availability, competitive tendering, schedule, perceived risk. | VERIFICATO |
| C3-93 | Le fasi classiche si seguono comunque in sequenza | ecss-m-st-10c | §4.4.2, p. 21 | all space projects essentially follow the classical project phases in sequence | VERIFICATO |
| C3-94 | Revisioni specifiche del progetto ed esempi | ecss-m-st-10c | §4.4.4, p. 28 | additional reviews can be inserted into the project planning against agreed sub‐milestones/additional milestones to meet particular project needs. [...] Detailed design review (software specific review [...] First article configuration review (serial production specific review) [...] System design review | VERIFICATO |
| C3-95 | §5.4 a | ecss-m-st-10c | §5.4, p. 34 | The customer shall organize the project into sequential phases which include all project specific reviews and decision milestones. | VERIFICATO |
| C3-96 | §5.4 b | ecss-m-st-10c | §5.4, p. 34 | The customer shall prepare project review procedures for all project reviews. | VERIFICATO |
| C3-97 | §5.4 c | ecss-m-st-10c | §5.4, p. 34 | The customer shall ensure that the project reviews of his supplier(s) are in line with the top down / bottom up sequence of the overall project review planning. | VERIFICATO |
| C3-98 | §5.4 d | ecss-m-st-10c | §5.4, p. 34 | The customer shall take the decision to move from one phase to the next on the basis of the outcome of the associated “end of phase” review. | VERIFICATO |
| C3-99 | Foreword: «what shall be accomplished» | ecss-m-st-10c | Foreword, p. 2 | in terms of what shall be accomplished, rather than in terms of how to organize and perform the necessary work | VERIFICATO |
| C3-100 | Revisioni NASA Fase D (riquadro) | nasa-seh-2016 | §3.7, riquadro, pp. 30–31 | Test Readiness Reviews (TRRs) [...] System Acceptance Review (SAR) or pre-Ship Review [...] FRR | VERIFICATO |
| C3-101 | Revisioni NASA Fase E (riquadro) | nasa-seh-2016 | §3.8, riquadro, p. 32 | Post-Launch Assessment Review (PLAR) [...] Critical Event Readiness Review (CERR) [...] Post-Flight Assessment Review (PFAR) (human space flight only) | VERIFICATO |
| C3-102 | Revisione NASA Fase F: DRR | nasa-seh-2016 | §3.9, riquadro, p. 33 | Satisfy Phase F reviews’ entrance/success criteria from NPR 7123.1 [...] DRR | VERIFICATO |
| C3-103 | MCR NASA ≠ MCR ECSS; PRR NASA ≠ PRR ECSS; SRR e MDR in fasi diverse | nasa-seh-2016; ecss-m-st-10c | p. 161–162; pp. 22–27 | vedi C3-55, C3-60, C3-56, C3-78, C3-81, C3-75, C3-87 | VERIFICATO |
| C3-104 | NASA: fabbricazione in Fase C | nasa-seh-2016 | §3.6, p. 27 | fabricate or produce hardware, and code software in preparation for integration | VERIFICATO |
| C3-105 | NASA: lancio in Fase D | nasa-seh-2016 | §3.7, p. 29 | The purpose of Phase D is to assemble, integrate, verify, validate, and launch the system. | VERIFICATO |
| C3-106 | ECSS non usa «commit» nella Fase B | ecss-m-st-10c | p. 23 (e pp. 12–28) | (assenza) | VERIFICATO (conteggio per pagina: 0) |
| C3-107 | La tabella NASA-ECSS è costruita dagli autori; nessuna fonte la propone | — | — | analisi degli autori, dichiarata | VERIFICATO (dichiarata) |
| C3-108 | Nel §3.11 «requirements» = frasi «shall» delle direttive | nasa-seh-2016 | §3.11, p. 34 | the term requirements refers to the “shall” statements imposed from Agency directives | VERIFICATO |
| C3-109 | Definizione tailoring (glossario) | nasa-seh-2016 | App. B, p. 193 | Tailoring: A process used to adjust or seek relief from a prescribed requirement to accommodate the needs of a specific task or activity (e.g., program or project). The tailoring process results in the generation [...] of deviations and waivers depending on the timing [...] of the request. [...] The process used to seek relief from NPR 7123.1 [...] requirements consistent with program or project objectives, allowable risk, and constraints. | VERIFICATO (voce impaginata su due colonne: il .flow.txt la spezza; testo completo nel .txt layout, righe 10949 e 10910–10917, ritrovato anche dal controllo automatico per colonne) |
| C3-110 | Definizione customization (da NPR 7123.1, riportata dal SEH) | nasa-seh-2016 | §3.11.1, p. 34 | the modification of recommended SE practices that are used to accomplish the SE requirements | VERIFICATO |
| C3-111 | Customization senza deroghe; documentare nel SEMP | nasa-seh-2016 | §3.11.1, p. 34 | Customization does not require waivers or deviations, but significant customization should be documented in the SEMP. | VERIFICATO |
| C3-112 | Progetti piccoli: citazione | nasa-seh-2016 | §3.11.1, p. 34 | While the technical aspects of small projects are generally narrower and more focused, they can also be challenging when their objectives are to demonstrate advanced technologies or provide “one of a kind” capabilities. At the same time, their comparatively small budgets and restricted schedules dictate lean and innovative implementation approaches to project management and systems engineering. | VERIFICATO |
| C3-113 | Senza overhead; posizione di rischio concordata | nasa-seh-2016 | §3.11.1, p. 34 | while eliminating unnecessary overhead [...] an acceptable risk posture must be understood and agreed upon by the project, customer/stakeholder, Center management, and independent reviewers | VERIFICATO |
| C3-114 | Otto criteri di tailoring | nasa-seh-2016 | §3.11.2, pp. 34–35 | Type of mission. [...] Criticality of the mission in meeting the Agency Strategic Plan. [...] Acceptable risk level. [...] National significance. [...] Complexity. [...] Mission lifetime. [...] Cost of mission. [...] Launch constraints. | VERIFICATO |
| C3-115 | Tre modi di tailoring | nasa-seh-2016 | §3.11.4, p. 36 | Eliminating a requirement that does not apply to the specific program/project. [...] Eliminating a requirement that is overly burdensome (i.e., when the cost of implementing the requirement adds more risk to the project by diverting resources than the risk of not complying with the requirement). [...] Scaling the requirement in a manner that better balances the cost of implementation and the project risk. | VERIFICATO |
| C3-116 | Customization: 17 processi; formalità e tempi delle revisioni | nasa-seh-2016 | §3.11.3, p. 36 | Adjusting the way each of the 17 SE processes is implemented. [...] Adjusting the formality and timing of reviews. | VERIFICATO |
| C3-117 | Piani in pochi paragrafi, nel piano di progetto o SEMP | nasa-seh-2016 | §3.11.4.2, p. 37 | For small projects, many of the plans can be described in just a few paragraphs or pages. [...] the information can simply be written and included as part of the project plan or SEMP | VERIFICATO |
| C3-118 | Unire SRR e SDR/MDR | nasa-seh-2016 | §3.11.4.3, p. 37 | A small project may decide to combine the SRR and the SDR (or Mission Definition Review (MDR)) for example. As long as the intent for both reviews is accomplished | VERIFICATO |
| C3-119 | Revisione formale di settimane vs poche ore al tavolo | nasa-seh-2016 | §3.11.4.3, p. 37 | formal Review Item Discrepancy (RID)/Request for Action (RFA) process [...] over several weeks [...] in a few hours across a tabletop with a few stakeholders | VERIFICATO |
| C3-120 | Filosofia generale | nasa-seh-2016 | §3.11.5, p. 40 | The general philosophy is that the simpler, less complex projects should require much less documentation and fewer formal reviews. Project products should be sensibly scaled. | VERIFICATO |
| C3-121 | Sei tipi, da A molto complesso a F molto più semplice | nasa-seh-2016 | §3.11.5, p. 37 | ranging from a very complex type A to a much simpler type F | VERIFICATO |
| C3-122 | Tipo F: descrizione, priorità/rischio, complessità, costo, successo | nasa-seh-2016 | Tab. 3.11-1, p. 38 | Aircraft or Ground based technology demonstrations [...] Low to very low priority, high risk [...] Low to Very Low [...] less than $10–15M [...] Significant risk of not achieving mission success is permitted. | VERIFICATO |
| C3-123 | Tab. 3.11-2: Fully Compliant / Tailor / Not Applicable | nasa-seh-2016 | Tab. 3.11-2, pp. 39–40 | Fully Compliant [...] Tailor [...] Not Applicable | VERIFICATO |
| C3-124 | Classificazione come guida; più o meno tailoring per aspetti | nasa-seh-2016 | §3.11.5, p. 39 | should be viewed as guidance, not as rigid characterization. Many projects will have characteristics of multiple types, so the tailoring approach may permit more tailoring for those aspects of the project that are simpler and more open to risk and less tailoring for those aspects of the project where [...] complexity and/or risk aversion dominate | VERIFICATO |
| C3-125 | Nota degli autori sulle soglie NASA | — | — | analisi degli autori, dichiarata | VERIFICATO (dichiarata) |
| C3-126 | ECSS §5.1.2 d (tailoring, shall) | ecss-m-st-10c | §5.1.2 d, p. 29 | Each customer shall specify by tailoring the minimum requirements within the applicable standards necessary for his supplier(s) to achieve the project objectives. | VERIFICATO |
| C3-127 | ECSS §5.1.2 c | ecss-m-st-10c | §5.1.2 c, p. 29 | only those ECSS standards relevant to the type and phase(s) of the project addressed by the business agreement | VERIFICATO |
| C3-128 | La norma non definisce il tailoring; rinvia per i termini al glossario ECSS-S-ST-00-01 (non in cartella) | ecss-m-st-10c | §3.1, p. 10 | For the purpose of this Standard, the terms and definitions from ECSS‐S‐ST‐00‐01 apply. | VERIFICATO (→ \TBW sulla definizione ECSS di tailoring) |
| C3-129 | Sezione «Che cosa ne ricava chi pianifica»: quattro punti | — | — | analisi degli autori; ogni punto rimanda a C3-32/33, C3-74, C3-41, C3-98, C3-73, C3-117–119, C3-113 | VERIFICATO (dichiarata) |

## Aggiornamento 2 — nuove affermazioni (24/11/2026, sera)

Citazioni brevi (registro A2.2): al massimo una frase per riga, frammenti separati da ` [...] `.
`bennett-lemoine-2014`: pagine della bozza non corretta (pagina stampata = PDF − 1).
`pmbok-7`: pagina stampata = pagina PDF.

### Capitolo 2 — sec:compl-vuca e seguenti

| ID | Affermazione (nel testo) | Fonte | §/pagina | Citazione verbatim | Esito |
|---|---|---|---|---|---|
| C2-66 | Bennett e Lemoine: copia = bozza non corretta (uncorrected proof) | bennett-lemoine-2014 | p. 1 (modulo dell'editore, PDF p. 1) | (lettura) modulo «AUTHOR QUERY FORM» e intestazione «BUSHOR 1126»; campo note della voce bib | VERIFICATO |
| C2-67 | Rubrica Organizational Performance, Business Horizons | bennett-lemoine-2014 | p. 1 | In this installment of Organizational Performance | VERIFICATO |
| C2-68 | Distinzioni come proposte degli autori: «We contend» | bennett-lemoine-2014 | p. 2 | We contend that the term VUCA offers a | VERIFICATO (nella fonte «mélange» ha un accento combinante) |
| C2-69 | «we believe» (ambiguità → sperimentazione) | bennett-lemoine-2014 | p. 6 | we believe the key to success is experimentation | VERIFICATO |
| C2-70 | Forma estesa di VUCA | bennett-lemoine-2014 | p. 1 | volatility, uncertainty, complexity, and ambiguity | VERIFICATO |
| C2-71 | Origine: esercito/forze armate USA, nota 1, Whiteman 1998 (non in cartella) | bennett-lemoine-2014 | p. 1 | The acronym VUCA originated in the U.S. military (Whiteman, 1998). | VERIFICATO |
| C2-72 | Army War College | bennett-lemoine-2014 | p. 2 | the military has taken to teaching at the Army War College | VERIFICATO |
| C2-73 | Uso disinvolto: «cute, trendy», «unpredictable change»; sinonimi | bennett-lemoine-2014 | p. 2 | VUCA has become a cute, trendy way of saying [...] unpredictable change [...] they’re treated as synonyms | VERIFICATO |
| C2-74 | Etichetta sbagliata → cattiva allocazione delle risorse | bennett-lemoine-2014 | p. 2 | Failure to use the right label will lead to a misallocation of what could be considerable corporate resources. | VERIFICATO |
| C2-75 | Tabella 1: titolo e tre voci | bennett-lemoine-2014 | Tab. 1, p. 3 | Distinctions within the VUCA framework [...] How to effectively address it | VERIFICATO |
| C2-76 | Definizione di volatilità | bennett-lemoine-2014 | Tab. 1, p. 3 | Relatively unstable change; information is available and the situation is understandable, but change is frequent and sometimes unpredictable. | VERIFICATO |
| C2-77 | Definizione di incertezza (parziale + riassunto) | bennett-lemoine-2014 | Tab. 1, p. 3 | A lack of knowledge as to whether an event will have meaningful ramifications; cause and effect are understood [...] it is unknown if an event will create significant change | VERIFICATO |
| C2-78 | Definizione di complessità | bennett-lemoine-2014 | Tab. 1, p. 3 | Many interconnected parts forming an elaborate network of information and procedures; often multiform and convoluted, but not necessarily involving change. | VERIFICATO |
| C2-79 | Definizione di ambiguità (parziale + riassunto) | bennett-lemoine-2014 | Tab. 1, p. 3 | the basic rules of the game [...] cause and effect are not understood [...] there is no precedent for making predictions | VERIFICATO |
| C2-80 | Esempi della Tabella 1 | bennett-lemoine-2014 | Tab. 1, p. 3 | jet fuel costs [...] Anti-terrorism initiatives [...] Moving into foreign markets [...] transition from print to digital media | VERIFICATO |
| C2-81 | Complessa ≠ volatile o incerta | bennett-lemoine-2014 | p. 5 | is distinct from a volatile or an uncertain situation | VERIFICATO |
| C2-82 | Rimedio volatilità: agilità, slack, flessibilità | bennett-lemoine-2014 | Tab. 1, p. 3; p. 4 | Agility is key to coping with volatility. [...] building slack and creating the potential for future flexibility | VERIFICATO |
| C2-83 | Rimedio incertezza: informazione, oltre le fonti abituali; raccogliere, interpretare, condividere | bennett-lemoine-2014 | Tab. 1, p. 3; p. 4 | Information is critical to reducing uncertainty. [...] Firms should move beyond existing information sources [...] methods of collecting, interpreting, and sharing information | VERIFICATO |
| C2-84 | Rimedio complessità: ristrutturare | bennett-lemoine-2014 | Tab. 1, p. 3; p. 5 | Restructuring internal company operations to match the external complexity [...] restructure the relevant parts of their firms | VERIFICATO |
| C2-85 | Rimedio ambiguità: sperimentazione | bennett-lemoine-2014 | Tab. 1, p. 3 | Experimentation is necessary for reducing ambiguity. | VERIFICATO |
| C2-86 | Slack costoso nel breve periodo | bennett-lemoine-2014 | p. 4 | In the short term, this is often expensive and seemingly unneeded. | VERIFICATO |
| C2-87 | In ambiguità informazioni e scorte aiutano poco | bennett-lemoine-2014 | p. 6 | Gathering information is similarly unhelpful when a situation is ambiguous | VERIFICATO |
| C2-88 | Componenti spesso combinate; rimedi validi da soli e combinati | bennett-lemoine-2014 | p. 7 | the components of VUCA are often present in some combination [...] worthwhile, both on their own and in combination | VERIFICATO |
| C2-89 | «a phantom threat» | bennett-lemoine-2014 | p. 7 | misappropriated to address a phantom threat | VERIFICATO |
| C2-90 | PMBOK 7 non usa la sigla VUCA | pmbok-7 | intero testo | (assenza) grep -ci vuca su pmbok-7.txt = 0 | VERIFICATO |
| C2-91 | Otto performance domain | pmbok-7 | p. 85 | There are eight project performance domains in this guide. | VERIFICATO |
| C2-92 | Uncertainty Performance Domain, §2.8, pp. 185–190; sottoparagrafi 2.8.2–2.8.4 | pmbok-7 | p. 21 (indice); pp. 185–190 | 2.8 Uncertainty Performance Domain 2.8.1 General Uncertainty 2.8.2 Ambiguity 2.8.3 Complexity 2.8.4 Volatility | VERIFICATO (indice a p. 21; titolo a p. 185) |
| C2-93 | Glossario: Uncertainty Domain | pmbok-7 | Glossario, p. 327 | activities and functions associated with risk and uncertainty | VERIFICATO |
| C2-94 | Definizione PMBOK di uncertainty | pmbok-7 | §2.8, p. 186 | A lack of understanding and awareness of issues, events, paths to follow, or solutions to pursue. | VERIFICATO (glossario p. 327: «path to follow») |
| C2-95 | Definizione PMBOK di ambiguity | pmbok-7 | §2.8, p. 186 | A state of being unclear, having difficulty in identifying the cause of events, or having multiple options from which to choose. | VERIFICATO |
| C2-96 | Definizione PMBOK di complexity | pmbok-7 | §2.8, p. 186 | A characteristic of a program or project or its environment that is difficult to manage due to human behavior, system behavior, and ambiguity. | VERIFICATO (nel §2.8.3, p. 188, variante «or ambiguity») |
| C2-97 | Definizione PMBOK di volatility | pmbok-7 | §2.8, p. 186 | The possibility for rapid and unpredictable change. | VERIFICATO |
| C2-98 | Incertezza intrinseca; opportunità e minacce = rischi | pmbok-7 | §2.8.1, p. 187 | Uncertainty is inherent in all projects. [...] the set of opportunities and threats comprise the set of project risks | VERIFICATO |
| C2-99 | Quattro risposte all'incertezza (riassunte) | pmbok-7 | §2.8.1, pp. 187–188 | Gather information. [...] Prepare for multiple outcomes. [...] Set-based design. [...] Build in resilience. | VERIFICATO |
| C2-100 | Costo dell'informazione oltre il beneficio | pmbok-7 | §2.8.1, p. 187 | exceed the benefit of having the additional information | VERIFICATO |
| C2-101 | Ambiguità concettuale e situazionale | pmbok-7 | §2.8.2, p. 188 | There are two categories of ambiguity: conceptual ambiguity and situational ambiguity. | VERIFICATO |
| C2-102 | Soluzioni: progressive elaboration, esperimenti, prototipi; frase sugli esperimenti | pmbok-7 | §2.8.2, p. 188 | Solutions for exploration of ambiguity include progressive elaboration, experimentation, and the use of prototypes. [...] A well-designed series of experiments can help identify cause | VERIFICATO |
| C2-103 | Complessità: influenze interconnesse | pmbok-7 | §2.8.3, p. 188 | Complexity exists when there are many interconnected influences that behave and interact in diverse ways. | VERIFICATO |
| C2-104 | Tre famiglie e sette voci (nomi) | pmbok-7 | §2.8.3, pp. 189–190 | some of them are systems-based, some entail reframing, and others are based on process [...] Decoupling. [...] Simulation. [...] Diversity. [...] Balance. [...] Iterate. [...] Engage. [...] Fail safe. | VERIFICATO |
| C2-105 | Fail safe: ridondanza o degrado graduale per elementi critici | pmbok-7 | §2.8.3, p. 190 | For elements of a system that are critical, build in redundancy | VERIFICATO |
| C2-106 | Volatilità: competenze e materiali; costo e schedula; alternative e riserve | pmbok-7 | §2.8.4, p. 190 | fluctuations in available skill sets or materials. Volatility usually impacts cost and schedule. Alternatives analysis and use of cost or schedule reserve address volatility. | VERIFICATO |
| C2-107 | §2.8.5 Risk | pmbok-7 | §2.8.5, p. 190 | (lettura) titolo «2.8.5 RISK» a p. 190 | VERIFICATO |
| C2-108 | Principi: elenco 3.1–3.12, §3.9 e §3.11 | pmbok-7 | p. 50 | Navigate complexity (see Section 3.9). [...] Embrace adaptability and resiliency (see Section 3.11). | VERIFICATO |
| C2-109 | Navigate complexity: progetto come sistema | pmbok-7 | §3.9, p. 73 | A project is a system of elements that interact with each other. | VERIFICATO |
| C2-110 | Fonti di complessità | pmbok-7 | §3.9, pp. 73–74 | Human behavior. [...] System behavior. [...] Uncertainty and ambiguity. [...] Technological innovation. | VERIFICATO |
| C2-111 | Esempio dell'integrazione di sistemi tecnologici | pmbok-7 | §3.9, p. 74 | the integration of different technology systems may cause threats | VERIFICATO |
| C2-112 | Complessità emerge in ogni momento | pmbok-7 | §3.9, p. 74 | may emerge and impact the project in any area and at any point in the project life cycle | VERIFICATO |
| C2-113 | Adattabilità e resilienza | pmbok-7 | §3.11, p. 77 | Adaptability refers to the ability to respond to changing conditions. [...] the ability to absorb impacts and the ability to recover quickly | VERIFICATO |
| C2-114 | Controllo delle modifiche, scope creep | pmbok-7 | §3.11, p. 77 | such as a proper change control process, to avoid problems such as scope creep | VERIFICATO |
| C2-115 | Capacità (tre voci) | pmbok-7 | §3.11, p. 78 | Short feedback loops to adapt quickly [...] Small-scale prototypes and experiments [...] Deferring decision making to the last responsible moment | VERIFICATO |
| C2-116 | Tab. compl-vuca-pmbok e nota sull'«alta incertezza» | — | — | analisi degli autori, dichiarata; colonne da C2-76–79, C2-82–85, C2-94–106 | VERIFICATO (dichiarata) |
| C2-117 | CRS e Siemens non usano VUCA | crs-r46925 | intero testo | (assenza) grep -ci vuca su crs-r46925.txt e siemens-*.txt = 0 | VERIFICATO |
| C2-118 | Lettura DEW: Siemens ↔ complessità; CRS ↔ incertezza; DE M-SHORAD senza cause → \TBC | — | — | analisi degli autori, dichiarata; base: C2 Siemens, CRS App. A p. 21, CRS p. 10 (nessuna causa indicata, letto il contesto) | VERIFICATO (dichiarata; \TBC sulle cause) |

### Capitolo 3 — sec:ciclo-pmbok, sec:ciclo-tailoring-pmbok

| ID | Affermazione (nel testo) | Fonte | §/pagina | Citazione verbatim | Esito |
|---|---|---|---|---|---|
| C3-130 | Dominio Development Approach and Life Cycle, §2.3, pp. 110–126 | pmbok-7 | §2.3, p. 110 | This performance domain entails establishing the development approach, delivery cadence, and project life cycle needed to optimize project outcomes. | VERIFICATO (§2.4 inizia a p. 127) |
| C3-131 | Definizione di development approach | pmbok-7 | §2.3, p. 111 | A method used to create and evolve the product, service, or result during the project life cycle, such as a predictive, iterative, incremental, adaptive, or hybrid method. | VERIFICATO |
| C3-132 | Definizione di project life cycle | pmbok-7 | §2.3, p. 111 | The series of phases that a project passes through from its start to its completion. | VERIFICATO |
| C3-133 | Catena prodotto → approccio → cadenza → ciclo | pmbok-7 | §2.3.1, p. 111 | The type of project deliverable(s) determines how it can be developed. | VERIFICATO |
| C3-134 | Consegne singole, multiple, periodiche | pmbok-7 | §2.3.2, p. 111 | Projects can have a single delivery, multiple deliveries, or periodic deliveries. | VERIFICATO |
| C3-135 | Predittivo: requisiti all'inizio; investimento e rischio alti | pmbok-7 | §2.3.3, p. 113 | requirements can be defined, collected, and analyzed at the start of the project [...] significant investment involved and a high level of risk | VERIFICATO |
| C3-136 | Ibrido: combinazione; esempio adattivo + rilascio predittivo | pmbok-7 | §2.3.3, pp. 113–114 | A hybrid development approach is a combination of adaptive and predictive approaches. [...] the deployment of the product can be done using a predictive approach | VERIFICATO |
| C3-137 | Adattivo: incertezza e volatilità alte | pmbok-7 | §2.3.3, p. 116 | are subject to a high level of uncertainty and volatility | VERIFICATO |
| C3-138 | Iterativo e incrementale | pmbok-7 | §2.3.3, p. 114 | An iterative approach is useful for clarifying requirements and investigating various options. [...] Each iteration adds functionality | VERIFICATO |
| C3-139 | Tre categorie di fattori | pmbok-7 | §2.3.4, p. 116 | They can be divided into categories of the product, service, or result; the project; and the organization. | VERIFICATO |
| C3-140 | Fattori del prodotto: innovazione, rischio, sicurezza, regolamentazione | pmbok-7 | §2.3.4.1, pp. 117–118 | high degree of innovation [...] Products that are inherently high risk require analysis before choosing the development approach. [...] rigorous safety requirements often use a predictive approach [...] significant regulatory oversight may need to use a predictive approach | VERIFICATO |
| C3-141 | Finanziamenti incerti | pmbok-7 | §2.3.4.2, p. 118 | Projects that work in an environment of funding uncertainty can benefit from an adaptive or iterative approach. | VERIFICATO |
| C3-142 | Nota sui fattori opposti e sull'ibrido | — | — | analisi degli autori, dichiarata; base C3-136, C3-140 | VERIFICATO (dichiarata) |
| C3-143 | Fasi: dipendono da cadenza e approccio; esempi | pmbok-7 | §2.3.5, p. 119 | chief among them the delivery cadence and the development approach [...] Feasibility. [...] Close. | VERIFICATO |
| C3-144 | Phase gate review | pmbok-7 | §2.3.5, p. 119 | phase gate review (also known as stage gate) [...] exit criteria for the phase have been achieved | VERIFICATO |
| C3-145 | Tab. ciclo-gate | — | — | analisi degli autori, dichiarata; colonne da C3 KDP (p. 17, 184), ECSS §5.4 d, C3-144 | VERIFICATO (dichiarata) |
| C3-146 | Tailoring: principio §3.7 e sezione 3 della Guida | pmbok-7 | §3.7, p. 67; sez. 3, pp. 197–216 | 3.7 TAILOR BASED ON CONTEXT [...] 3 Tailoring 3.1 OVERVIEW | VERIFICATO (il registro A2.4 indica «sez. 4, da p. 217»: p. 217 è la sez. 4 Models, Methods, and Artifacts; vedi g1-richieste) |
| C3-147 | Definizione PMBOK di tailoring | pmbok-7 | sez. 3.1, p. 197 | Tailoring is the deliberate adaptation of the project management approach, governance, and processes to make them more suitable for the given environment and the work at hand. | VERIFICATO |
| C3-148 | Variante del principio senza «project management» | pmbok-7 | §3.7, p. 68 | Tailoring is the deliberate adaptation of approach, governance, and processes | VERIFICATO |
| C3-149 | Criticità e numero di stakeholder | pmbok-7 | sez. 3.2, p. 198 | including the criticality of the project and the number of stakeholders involved | VERIFICATO |
| C3-150 | Metodologia applicata alla lettera | pmbok-7 | sez. 3.1, p. 198 | Some inexperienced practitioners try to apply the methodology verbatim | VERIFICATO |
| C3-151 | Limiti: politica o contratto | pmbok-7 | sez. 3.1, p. 198 | when organizational policies mandate the use of a specific approach or a contract specifies a mandated approach | VERIFICATO |
| C3-152 | Che cosa adattare | pmbok-7 | sez. 3.3, p. 199 | Life cycle and development approach selection, Processes, Engagement, Tools, and Methods and artifacts | VERIFICATO |
| C3-153 | Quattro passi; confini dalle linee guida dell'organizzazione | pmbok-7 | sez. 3.7, p. 215 | The tailoring process involves four steps [...] the bounds and approach to tailoring are usually governed by organizational guidelines | VERIFICATO |
| C3-154 | Non una tantum | pmbok-7 | sez. 3.4.3.4, p. 207 | The process of tailoring is not a single, one-time exercise. | VERIFICATO |
| C3-155 | Squadre e stakeholder fanno il tailoring | pmbok-7 | §3.7, p. 68; sez. 3.7, p. 215 | Project teams tailor the appropriate framework [...] often undertaken by the project stakeholders | VERIFICATO |
| C3-156 | Tab. ciclo-tailoring-confronto e nota ECSS/PMBOK | — | — | analisi degli autori, dichiarata; colonne da C3-112–114 (NASA), C3-126–127 (ECSS), C3-147–155 | VERIFICATO (dichiarata) |
| C3-157 | Due punti aggiunti in sec:ciclo-lettura | — | — | analisi degli autori, dichiarata; base C3-140, C3-151, C3-126 | VERIFICATO (dichiarata) |

## Riepilogo

| Capitolo | Righe | VERIFICATO | PARZIALE | NON TROVATO |
|---|---|---|---|---|
| 2 | 118 | 118 | 0 | 0 |
| 3 | 157 | 157 | 0 | 0 |
| **Totale** | **275** | **275** | **0** | **0** |

Righe che sono analisi degli autori dichiarate nel testo (contate come VERIFICATO perché la base
documentale è verificata e la deduzione è marcata): C2-55, C3-49, C3-53, C3-107, C3-125, C3-129.
Righe di assenza verificata: C2-14, C2-31, C2-38, C3-72, C3-106.

## Controllo automatico

Vedi la sezione aggiunta da `build-tmp/g1/verifica.py` qui sotto.

### Esecuzione del 24/11/2026 (Aggiornamento 2)
`python3 -I build-tmp/g1/verifica.py` (offset aggiunti: `pmbok-7` 0, `bennett-lemoine-2014` 1):
**Problemi: 0**. Righe non automatiche (lettura, assenza, analisi degli autori): 27, controllate a mano.

## Correzioni dopo la verifica indipendente (24/11/2026)

| Rilievo | Esito | Controllo sulla fonte |
|---|---|---|
| cap. 3, customization «formality and timing of reviews» citata §3.11.4 | ACCOLTO: citazione portata a §3.11.3, p. 36 (riga C3-116) | nasa-seh-2016 p. 36 (PDF 46): l'elenco precede l'intestazione «3.11.4 Ways to Tailor a SE Requirement» |
| cap. 3, Tab. revisioni NASA, SIR «pronti per l'integrazione» | ACCOLTO: «nei tempi per l'integrazione nel sistema, e così strutture, personale e procedure di integrazione» (riga C3-61) | nasa-seh-2016 Tab. 6.7-1, p. 162: «on schedule to be integrated» |
| cap. 3, «la definizione ECSS di tailoring si trova nel glossario ECSS-S-ST-00-01» | ACCOLTO: riformulato «la norma non definisce il tailoring; per i termini rinvia al glossario ECSS-S-ST-00-01, non in cartella»; \TBW mantenuto (riga C3-128) | ecss-m-st-10c §3.1, p. 10. Nota: il rilievo dice che l'unico uso della parola è §5.1.2 d; in realtà «tailored» compare anche a p. 8 e p. 14, ma nessuno è una definizione, quindi la correzione resta valida |
