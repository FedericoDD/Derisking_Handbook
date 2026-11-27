# Verifica indipendente — gruppo g1 (cap. 02 e 03)

Verificatore indipendente, 24/11/2026. File controllati: `chapters/02-complessita-incertezza.tex`,
`chapters/03-ciclo-di-vita-fasi.tex`. Log dello scrittore consultato: `notes/g1-verifica.md`.

## Metodo
- Tutte le citazioni verbatim (`\enquote{}`, `\testooriginale{}`, `quote`) estratte con uno script
  e cercate, a testo normalizzato (spazi, punteggiatura, trattini), nei `.flow.txt`/`.txt` della
  chiave citata; le non trovate ricontrollate a mano con `trova.py` (casi a due colonne del glossario
  NASA, trattini U+2010 dell'ECSS, citazione prima del `\cite`).
- Pagine: confronto fra pagina stampata citata e pagina restituita da `trova.py` (scarti del registro).
- Campione delle altre affermazioni (oltre il 30%), con priorità a numeri, date, sigle di fasi e revisioni.
- Regole 3, 4, 5, 7, 8, 9, 10, 11.
- Boehm 1986, Goldratt e ICSM non sono usati in questi due capitoli.

## Esito
- Citazioni verbatim: circa 150 controllate; tutte trovate nella fonte citata, alla pagina citata.
- Affermazioni campionate: circa 95 (date e luoghi DE M-SHORAD, autore App. A CRS, 15%/75%, soglia
  250 M$, Tab. 3.11-1 tipo F, revisioni Tab. 6.7-1, revisioni ECSS per fase, §5.4, sezioni PMBOK 2.3,
  2.8, 3.x, tailoring PMBOK sez. 3). Corrette salvo i rilievi sotto.
- Regole 3, 4, 5, 7, 8, 10, 11: rispettate. Corrispondenze sempre in tabelle «corrispondenza
  indicativa» con fonte per colonna; Bennett & Lemoine dichiarata bozza; nessun «VUCA» attribuito
  a PMBOK, CRS o Siemens (grep: 0 occorrenze); Siemens senza complessità-criticità; nessun
  riferimento interno; citazioni PMBOK di una frase (massimo circa 27 parole). Regola 9 non pertinente.

## Rilievi
1. cap. 03, §ciclo-tailoring-criteri: «La customization può invece regolare ... 17 processi ... the
   formality and timing of reviews» citato `§3.11.4, p. 36`. Nel NASA SEH il passo è prima del titolo
   3.11.4, quindi in §3.11.3 (p. 36). Correggere in `§3.11.3, p.~36`.
2. cap. 03, tab:ciclo-revisioni-nasa, riga SIR: «Verifica che segmenti, componenti e sottosistemi
   siano pronti per l'integrazione». La fonte (Tab. 6.7-1, p. 162) dice «on schedule to be integrated
   into the system»: controllo dei tempi, non della prontezza. Proposta: «siano nei tempi per
   l'integrazione nel sistema; anche strutture, personale e procedure di integrazione».
3. cap. 03, §ciclo-tailoring-ecss: «La definizione ECSS di tailoring si trova nel glossario
   ECSS-S-ST-00-01». La norma (§3.1, p. 10) dice solo che si applicano i termini di ECSS-S-ST-00-01;
   non dice che lì ci sia la voce «tailoring», e la norma non la definisce. Riformulare: «La norma non
   definisce il tailoring; per i termini rinvia al glossario ECSS-S-ST-00-01 (§3.1, p. 10), che non è
   nella cartella».

Nota per l'orchestratore (non è un errore dei capitoli): il registro A2.4 indica il tailoring PMBOK in
«sez. 4, da p. 217»; nella fonte la sezione Tailoring è la 3 (pp. 197–216) e la 4 è «Models, Methods,
and Artifacts». Il cap. 03 usa correttamente la sez. 3; già segnalato in `notes/g1-verifica.md` (C3-146).
