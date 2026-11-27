# Verifica indipendente — cap. 11 «Casi di studio» (gruppo g5)

Proprietario: verificatore indipendente g5. File verificato: `chapters/11-casi-di-studio.tex`.
Data: 24/11/2026. Log dell'autore confrontato: `notes/g5-verifica.md`.

## Metodo

- Citazioni verbatim: tutte (73 frasi in inglese + 2 riquadri definizione) confrontate con il testo
  appiattito della fonte citata (`.flow.txt` o `.txt`, spazi e apici normalizzati) e, per le
  posizioni, con `trova.py`. Boehm 1986 non è citato nel capitolo: nessuna verifica a vista necessaria.
- Altre affermazioni: campionate circa 90 (oltre il 30%), con priorità a numeri, date, potenze,
  costi, pagine, note a piè di pagina e attribuzioni (chi parla).
- Regole 3, 4, 5, 7, 8, 9, 10, 11 controllate sull'intero file.

## Esito

- Citazioni verbatim: tutte presenti nella fonte citata. L'unica differenza è tipografica
  («--» per «–» in GOV.UK 2025). Note CRS R41526 (1, 20, 23, 24, 71) e pagine stampate GAO/CRS corrette.
- Nessun contenuto aziendale interno; nessuna citazione da PMBOK, Goldratt o ICSM (regola 11 non
  violata); VUCA, Siemens e Ultralytics non usati se non come rimando.
- SWaP: GAO «space» e CRS «size» tenuti separati (regola 3 rispettata).

## Rilievi

| # | Riga | Tipo | Rilievo | Evidenza | Correzione proposta |
|---|---|---|---|---|---|
| R1 | 440–446 | secondaria/registro | «Acquistare informazione» rimanda all'intervista InfoQ (secondaria); il registro A2.4 chiede di preferire l'estratto ICSM, che usa l'espressione. Manca il richiamo a sistemi *software-intensive* (insidia 0.4.6). | `boehm-2014-icsm`, p. 87: «as a way of buying information to reduce the risks» | Rimandare all'estratto `\cite[p.~87]{boehm-2014-icsm}` (o tramite cap. 6) e aggiungere che il trasferimento a un programma hardware è analisi degli autori. |
| R2 | 435, 441–442 | affermazione non sostenuta | «dichiara esplicitamente lo scopo delle prove» e «non come un prodotto da consegnare»: il comunicato dice solo come saranno usati risultati e analisi; la contrapposizione al «prodotto» non è nella fonte. | `rheinmetall-2023`: «The test results and subsequent analysis will be used for minimizing risks in a possible next phase» | «dichiara come saranno usati i risultati»; togliere «non come un prodotto da consegnare» o marcarlo come analisi degli autori. |
| R3 | 828–841 | altro (date) | Nella cronologia «28 gen 2021» (contratto) e «22 set 2023» (conclusione) sono date di pubblicazione, non dell'evento; per DragonFire il testo lo dichiara («pubblicazione:»), per Rheinmetall–MBDA no. | `navalnews-2021`: articolo datato 28/01/2021, data dell'assegnazione non riportata; `rheinmetall-2023`: «22/09/2023 \| Press release», «the trials ... have successfully been completed» senza data | Scrivere «pubblicazione: …» in quelle due righe ed estendere il riquadro «che cosa la tabella non dice». |
| R4 | 133–136 | altro (terminologia) | «considerati affidabili» traduce «robust»: robustezza non è affidabilità (*reliability*), termine che il capitolo usa altrove in senso proprio (Ponce). | CRS R41526, sez. «Fiber SSLs»: «Consequently, they are considered to be a very robust technology.» | «perché questi laser erano considerati robusti». |
| R5 | 311–313 | altro (precisione) | «nessun progetto esistente di nave combattente di superficie» generalizza: la fonte parla delle navi della Navy. | CRS R41526, sez. «Implications for Ship Design and Acquisition»: «No existing Navy surface combatant designs have enough electrical power or cooling capacity…» | «nessun progetto esistente di nave combattente di superficie della Navy». |
