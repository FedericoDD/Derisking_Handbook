# g5 — Audit indipendente delle citazioni: chapters/11-casi-di-studio.tex

Revisore indipendente (non autore del file). Data: 25/11/2026. Regole applicate: 1–12 del compito,
in particolare la regola 12 (citazioni complete e valide, traduzione italiana, \cite con § o pagina,
bibliografia completa). Strumenti: `notes/tools/trova.py`, `notes/tools/verifica_citazioni.py`,
`grep`/`sed` mirati sui file `notes/sources/*.txt` (pagine GAO/CRS di pubblico dominio lette per
intero; opere protette lette solo con ricerche mirate).

## 1. Numeri

| Voce | Valore |
|---|---|
| Citazioni verbatim nel file (\enquote inglesi, \testooriginale, termini fra virgolette) | 79 |
| Citazioni verificate sulla fonte | 79 (78 trovate alla lettera; 1 trovata ma con posizione sbagliata: ICSM) |
| Citazioni complete (frase intera) | 14 |
| Termini o forme verbali citati come tali (non affermazioni) | 11 |
| Frammenti (violazione regola 12) | 54 |
| \cite totali (escluso il commento in testa al file) | 156 |
| \cite senza localizzatore | 78 (di cui ~20 identificano solo la fonte in tabelle/intro e sono accettabili) |
| Affermazioni puntuali controllate sulla fonte alla posizione citata | ~120 su ~140 (>80%) |

## 2. Esito per citazione verbatim

Legenda: OK = frase completa, trovata, posizione giusta. FRAMM = frammento (regola 12). TERM = termine
citato come tale. Tutte le citazioni nel testo (tranne le due definizioni) **non hanno traduzione
italiana** (rilievo sistemico R-01).

| Riga | Chiave, posizione | Esito |
|---|---|---|
| 38 | crs-r41526 «Scope, Sources, and Terminology» | trovata; FRAMM |
| 83 | crs-r41526 nota 71 | OK |
| 86 | crs-r41526 «LaWS Installed…» («30-kilowat») | trovata; TERM/FRAMM (refuso) |
| 89 | crs-r46925 p. 13 | trovata; FRAMM |
| 112 | crs-r41526 «Appendix C» | OK |
| 121 | crs-r41526 «Appendix C» | trovata; FRAMM (frase prosegue dopo il trattino) |
| 135 | crs-r41526 «Fiber SSLs» | OK |
| 142 | crs-r41526 «Relative Merits of Laser Types» | trovata; FRAMM |
| 161 | crs-r41526 «Fiber SSLs» (threat-representative) | TERM (definito alla r. 173) |
| 174 | crs-r41526 nota 20 (definizione) | OK; traduzione fedele |
| 187, 190, 192 | crs-r41526 «Fiber SSLs» | trovate; FRAMM ×3 |
| 198 | crs-r41526 nota 23 | OK (manca solo il punto finale) |
| 206 | crs-r41526 nota 1 (definizione) | OK; traduzione fedele |
| 217 | crs-r41526 nota 1 | trovata; FRAMM troncato a metà frase |
| 229, 239, 244 | crs-r41526 «LaWS Installed…» | trovate; FRAMM ×3 |
| 250 | crs-r46925 Summary | trovata; FRAMM |
| 254 | crs-r41526 «LaWS Installed…» | OK |
| 262 | crs-r41526 «Summary» | trovata; FRAMM |
| 265 | crs-r41526 «Navy Anticipates…» | trovata; FRAMM |
| 296 | crs-r41526 «Remaining Technical Challenges» | trovata; FRAMM (voce di elenco) |
| 304 | crs-r41526 «Remaining Technical Challenges» | OK |
| 331, 334, 352, 355 | navalnews-2021 (senza localizzatore) | trovate; FRAMM ×4 |
| 376 | navalnews-2021 (tabella) | trovata; FRAMM |
| 389 | rheinmetall-2022 (tabella, nessun \cite proprio) | trovata; FRAMM |
| 407 | rheinmetall-2022 | trovata; FRAMM |
| 413, 417 | rheinmetall-2023 | trovate; FRAMM ×2 |
| 424 | rheinmetall-2022 | OK |
| 426 | rheinmetall-2022 | trovata; FRAMM |
| 429 | rheinmetall-2022 | OK; ma parafrasi della frase seguente errata (R-05) |
| 435 | rheinmetall-2023 | OK |
| 444 | boehm-2014-icsm p. 87 | trovata; FRAMM; la frase inizia a p. 86 (R-03) |
| 464 | govuk-2024-dragonfire | trovata; FRAMM |
| 472, 480 | govuk-2022-dragonfire | trovate; FRAMM ×2 |
| 483 | govuk-2022-dragonfire «Notes to editors» | OK |
| 486 | govuk-2022-dragonfire | OK |
| 491 | govuk-2022-dragonfire | trovata; 2ª frase troncata senza [\ldots] |
| 508 | govuk-2024-dragonfire | trovata; FRAMM |
| 511 | govuk-2024-dragonfire («line-of-sight») | TERM |
| 514, 517, 519, 522, 526 | govuk-2024-dragonfire | trovate; FRAMM ×5 |
| 536, 540, 544 | govuk-2025-dragonfire | trovate; FRAMM ×3 |
| 547 | govuk-2025-dragonfire («Minimum Deployable Capability») | TERM |
| 555, 556 | govuk-2025-dragonfire (due formulazioni) | TERM (confronto di formulazioni) |
| 568 | gao-23-105868 p. 20 | trovata; FRAMM |
| 596 | gao-23-105868-hl | trovata; FRAMM |
| 604 | gao-23-105868 p. 9 | trovata; FRAMM |
| 631 | gao-23-105868 (tabella, p. 20) | trovata; FRAMM |
| 648, 650 | gao p. 19; crs-r46925 p. 17 | TERM |
| 659 | gao-23-105868-hl | trovata; FRAMM |
| 669 | gao-23-105868 p. 10 | trovata; FRAMM |
| 671 | gao-23-105868 p. 24, nota 26 | trovata; inizio della frase tagliato senza [\ldots] |
| 676 | gao-23-105868 p. 24 | trovata; FRAMM |
| 684 | gao-23-105868 p. 24 («octagon») | TERM |
| 692 | gao-23-105868 p. 26 | OK |
| 697, 715, 721 | gao-23-105868 pp. 27, 30, 30 | trovate; FRAMM ×3 |
| 728 | gao-23-105868 p. 31, nota 29 | trovata; FRAMM |
| 754, 846 | crs-r46925 p. 10 («shoot-off») | TERM |
| 762 | crs-r46925 p. 10 | trovata; FRAMM |
| 801, 802 | crs-r41526 (tabella cronologica) | trovate; FRAMM ×2, senza \foreignlanguage |

## 3. Rilievi principali (dettaglio nell'esito strutturato)

- **R-01 (sistemico) Traduzione mancante.** Regola 12: «Testo originale nella lingua della fonte,
  seguito dalla traduzione italiana». Nessuna delle 77 citazioni nel testo ha la traduzione; solo le
  due definizioni (rr. 173, 205) la hanno.
- **R-02 (sistemico) Frammenti.** 54 citazioni sono frammenti inseriti in frasi italiane. Per ognuna
  l'esito strutturato riporta la frase completa della fonte da usare. Per i termini (11 casi) si
  suggerisce `\eng{}`/`\textit{}` invece di `\enquote`, così non sono citazioni.
- **R-03 ICSM, r. 444.** La frase («It would decide that it would be good to use prototyping as a way
  of buying information to reduce the risks, and would determine …») comincia a p. 86 e finisce a
  p. 87 (§3.2). Citare `[§3.2, pp.~86--87]` e la frase intera (una frase, entro il limite di due
  frasi per opere protette) oppure parafrasare.
- **R-04 ICSM e software, rr. 445–448.** «L'ICSM discende dal modello a spirale» è senza fonte
  propria; il Preface (p. xvi) dice che l'ICSM «addresses not only software projects but also
  cyber–physical–human systems». La frase del capitolo fa credere che l'ICSM sia solo per software.
- **R-05 Gruber, rr. 430–432.** La fonte dice «could be directly incorporated or implemented»
  (possibilità); il capitolo scrive «sono state così incorporate o attuate» (fatto).
- **R-06 Navy, rr. 718–722.** La mancata documentazione del riscontro è detta dal GAO per la Navy in
  generale; il capitolo la lega al sistema con otto prototipi, per il quale il GAO dice invece che il
  riscontro è stato incorporato.
- **R-07 Cronologia, r. 807.** «ago 2014 — mare: Golfo Persico»: la stampa riportata dal CRS dice che
  la nave «later departed for the Persian Gulf» dopo l'installazione; il luogo dell'installazione non
  è certo.
- **R-08 WTD 91, r. 391.** La fonte scrive «Bundeswehr Technical Centre 91 in Meppen»; la sigla
  «WTD 91» non è nella fonte.
- **R-09 Localizzatori mancanti.** 78 \cite senza § o pagina; per le affermazioni puntuali vanno
  aggiunti: navalnews (sez. «Rheinmetall press release» / «Naval News comments»), rheinmetall-2023
  («Key facts» / testo), govuk-2022 (testo / «Notes to editors»), govuk-2025 (testo / sezioni dei
  dichiaranti, es. «Mark Stead, …»), gao-23-105868-hl (riquadri «What GAO Found», «Why GAO Did This
  Study», «What GAO Recommends»). rheinmetall-2022 e govuk-2024 non hanno titoli di sezione: serve
  una convenzione dell'orchestratore (es. «testo, par. N»).
- **R-10 Bibliografia.** Voci complete. Unica osservazione: gao-23-105868 ha `date = {2023-04}`,
  mentre la lettera (p. 1) è datata «April 17, 2023» e il capitolo scrive «17 aprile 2023».

## 4. Affermazioni controllate senza rilievi (campione >40%)

CRS R41526: rr. 81–82, 91–94, 104–105, 115–117, 125–130, 133–134, 139–144, 157–170, 186–194,
216–219, 226–246, 253–258, 264–268, 291–303, 308–314. CRS R46925: rr. 249–251, 271–286, 748–762.
Naval News: rr. 329–357, 376, 383, 816–818. Rheinmetall: rr. 378–392, 405–418, 420–427, 435–442,
831–844, 860–866. GOV.UK: rr. 455–548, 567–572, 814–829. GAO-23-105868 e Highlights: rr. 47–48,
567–570, 580–742 (tutte le pagine 9–10, 15, 19–32 lette per intero), tabella `tab:casi-gao-barriere`.
ICSM e Boehm 2000: rr. 444–446 (vedi R-03, R-04).
