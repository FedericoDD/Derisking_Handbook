# Verifica indipendente — gruppo g4 (cap. 08, 09, 10)

Proprietario: verificatore indipendente g4. Data: 24/11/2026.
Metodo: script di confronto normalizzato (ogni `\foreignquote{english}` e `\testooriginale`
cercato nel `.flow.txt` della chiave citata, pagina PDF convertita in pagina stampata con lo
scarto del registro), più `trova.py`/`grep` mirati per le affermazioni campionate.
Citazioni di PMBOK e Goldratt in questo log: solo frammenti brevi.

## Esito sintetico
- Citazioni verbatim controllate: circa 165 (cap. 08: ~70; cap. 09: ~50; cap. 10: ~45).
  Tutte trovate nella fonte citata, alla pagina dichiarata. I «NON TROVATO» dello script erano
  dovuti a colonne mescolate del glossario NASA (pp. 182, 196) o a chiavi assegnate male dallo
  script; verificati a mano con `trova.py`: OK.
- Affermazioni campionate: circa 110 (numeri, pagine, sezioni, figure, tabelle).
- Boehm 1986: non citato nei tre capitoli.
- Regole 3, 4, 5, 7, 8, 9, 10: rispettate nel complesso (VUCA assente dal PMBOK: 0 occorrenze;
  «buffer» assente dal PMBOK: 0; «long-lead» assente dal PMBOK: 0; nessun contenuto interno).

## Rilievi
| # | File:riga | Tipo | Rilievo | Evidenza | Correzione proposta |
|---|---|---|---|---|---|
| 1 | 08:860 | unsupported_claim | Dipendenza *Internal* «forse» modificabile: il PMBOK non lo dice | PMBOK p. 136: la voce Internal dà solo la definizione, senza frase sulla modificabilità | «la guida non lo indica» |
| 2 | 08:379 | unsupported_claim | Prodotti abilitanti «senza farne parte» contraddice il SEH | NASA SEH p. 73: «they are viewed as a system» | togliere «senza farne parte»; citare p. 73 |
| 3 | 08:409 | unsupported_claim | Definizione di long-lead item senza fonte | NASA p. 114 cita i long-lead items solo come vincoli; ECSS p. 23 solo come compito | dichiararla glossa degli autori o toglierla |
| 4 | 08:487 (e tutte le citazioni Leach) | wrong_citation_location | Pagine Leach = pagine PDF; il numero stampato è PDF − 1 (PDF 2 → «1», PDF 13 → «12»). Registro §0.2 dà scarto 0 | intestazioni del preprint | orchestratore: scarto 1 e spostare tutte le pagine Leach di −1, o dichiarare la convenzione in bibliografia; chiudere il \TBC |
| 5 | 08:882 | other (regola 2) | Definizione di management reserve dal glossario senza riquadro | PMBOK p. 315 | riquadro definizione con testo e traduzione |
| 6 | 10:37–49, 252 | other (regola 2) | MOE, MOP, EVM definiti in linea senza riquadro | NASA SEH pp. 52, 61, 180 | riquadri definizione |
| 7 | 08:940 | quote_too_long (limite) | Definizione rolling wave: una frase, ma 31 parole (> ~25) | PMBOK p. 323 | accettabile come frase unica; altrimenti accorciare |
| 8 | 09:576 | unsupported_claim (minore) | NASA «riporto in formato coerente a tutti i livelli» generalizzato a rapporti di squadra | NASA p. 159: riguarda le «technical measures» | «misure tecniche in formato coerente» |
| 9 | 09:113 | wrong_statement_type (minore) | «deve» per una clausola descrittiva (§4.2.2) | ECSS p. 15: «It is essential that…» | «è essenziale che» |
