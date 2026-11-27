# Derisking Handbook — Pianificare nell'incertezza

Handbook LaTeX in italiano sul derisking del ciclo di vita e della gestione di progetti
critici dell'aerospazio e della difesa in contesto VUCA (tempi stretti, alta incertezza
iniziale), dal punto di vista di NASA, ECSS, GAO, CRS, PMBOK 7 e delle pratiche documentate
nelle fonti pubbliche. Lettori: system engineer e Project Engineering Manager che affrontano
la curva di apprendimento del derisking. Filo applicativo: armi laser a energia diretta,
trattate solo con fonti pubbliche. Non è materiale aziendale.

Documento PM-HB-0001 (TBC), Ed. 0 Rev. 0, Bozza, 24/11/2026. Autore: Federico De Donatis.
Struttura e stile derivati da `~/Latex/Dymension` (non modificato).

## Compilazione

```bash
make            # compila e copia il PDF in dist/Derisking_Handbook.pdf
make check      # compila e mostra i warning rilevanti (overfull, riferimenti, citazioni)
make preview    # rasterizza le pagine in build/preview/
make clean      # rimuove i file ausiliari
make distclean  # rimuove build/ e dist/
```

Solo l'orchestratore esegue `make` sul progetto (la cartella `build/` è condivisa).
Gli scrittori compilano in privato, dalla radice del progetto, con un driver proprio
(modello in `notes/tools/driver-template.tex`):

```bash
mkdir -p build-tmp/<gruppo> && cp notes/tools/driver-template.tex build-tmp/<gruppo>/driver.tex
latexmk -pdf -outdir=build-tmp/<gruppo> -auxdir=build-tmp/<gruppo> build-tmp/<gruppo>/driver.tex
```

## Struttura

| Percorso | Contenuto | Proprietario |
|---|---|---|
| `main.tex` | documento master | orchestratore |
| `config/metadata.tex` | titolo, codice, edizione, stato, opzioni di stampa | orchestratore |
| `style/pmdoc.sty` | stile (copia di `dymdoc.sty`, più `\testooriginale` e `\traduzione`) | orchestratore |
| `frontmatter/` | frontespizio, controllo del documento, guida alla lettura | orchestratore |
| `chapters/01-…12-*.tex` | capitoli (un proprietario per file, vedi `notes/registro.md`) | per capitolo |
| `appendices/A-…D-*.tex` | matrice delle fonti, corrispondenza terminologica, fonti mancanti, registro dei punti aperti (D generata) | orchestratore |
| `glossary/` | acronimi (`acronyms.tex`) e definizioni con fonte (`definitions.tex`) | orchestratore |
| `bib/references.bib` | una voce per fonte; `note` = nome del file nella cartella delle fonti | orchestratore |
| `notes/registro.md` | concetti, fonti con pagina, label per capitolo; insidie note | orchestratore |
| `notes/gaps.md` | lacune note (G-nn) | orchestratore |
| `notes/sources/` | testo estratto delle fonti (`.txt`, `.flow.txt`), copia del README delle fonti | orchestratore |
| `notes/tools/trova.py` | ricerca di un passaggio con pagina PDF e pagina stampata | orchestratore |
| `notes/tools/appendici.py` | genera le appendici A (matrice fonti × capitoli dai `\cite`) e C (lacune e marcatori) | orchestratore |
| `notes/tools/registro_aperti.py` | genera l'appendice D (registro dei punti aperti), `notes/aperti.md` e `notes/aperti.csv` (stato e note dell'utente conservati per ID) | orchestratore |
| `notes/tools/verifica_citazioni.py` | verifica automatica delle citazioni verbatim di un `.tex` sulla fonte citata | orchestratore |
| `notes/int-verifica.md` | log di verifica delle affermazioni dell'orchestratore (cap. 1, 12, appendici, file condivisi) | orchestratore |

## Fonti

Uniche fonti ammesse: `/home/dedo/ISPsym/docs/1 - System Level/pdf/Project Management`
(vedi `notes/sources/README-fonti.md`) e, solo per esempi di budget di puntamento,
l'ESA Pointing Error Engineering Handbook nella cartella superiore. I PDF non sono copiati
nel progetto.

Testo estratto in `notes/sources/<chiave-bib>.txt` (PDF con `pdftotext -layout`, HTML
ripulito con `python3 -I`) e, per i PDF, `<chiave-bib>.flow.txt` in ordine di lettura.
Ricerca:

```bash
python3 -I notes/tools/trova.py nasa-seh-2016 "Trade studies should precede"
# [nasa-seh-2016 pdf 35 | p. 25] ...(Trade studies should precede—rather than follow—system design decisions.)...
```

## Regole di fedeltà (sintesi)

1. Nessuna affermazione senza `\cite[§ o pagina]{chiave}`; se manca la fonte, un marcatore
   `\TBW[ID | descrizione | materiale | dove cercarlo]` e, se serve, una voce in `notes/gaps.md`.
2. Definizioni nel riquadro `definizione{Termine}{Fonte, §/pagina}` con
   `\testooriginale{verbatim}` seguito da `\traduzione …`.
3. Terminologia di ogni istituzione senza fonderle; corrispondenze in tabelle marcate
   «corrispondenza indicativa», con fonte per colonna.
4. Tipo di enunciato sempre dichiarato: requisito (*shall*), raccomandazione (*should*),
   pratica osservata (GAO, CRS), affermazione aziendale.
5. Fonti secondarie dichiarate (Leach → Goldratt; InfoQ → libro ICSM).
6. Numeri, date e citazioni controllati con grep su `notes/sources/*.txt`.
7. Citazioni complete e valide (regola 12, 25/11/2026): ogni citazione verbatim è una frase
   completa, verificata sulla fonte e con `\cite[§ e pagina stampata]`; opere protette al
   massimo due frasi, fonti del governo USA anche più frasi; voci di bibliografia complete,
   con i dati assenti dichiarati nel campo `note`.

Dopo ogni modifica dei capitoli, di `notes/gaps.md` o della bibliografia:

```bash
python3 -I notes/tools/appendici.py     # rigenera le appendici A e C
python3 -I notes/tools/registro_aperti.py   # rigenera l'appendice D e notes/aperti.*
make check
```

## Riquadri e macro

`definizione{Termine}{Fonte}` con `\testooriginale[lingua]{…}` e `\traduzione`,
`perchinizia[titolo]`, `esempio[titolo]`, `attenzione[titolo]`, `concettochiave{nome}`,
`insintesi`, `\richiamo{label}{testo}`, `\eng{term}`, `guida` (visibile con
`\ShowGuidancetrue`). Marcatori: `\TBD`, `\TBC`, `\TBW` nel formato
`\TBC[ID | descrizione | materiale necessario | dove cercarlo]` (ID e blocchi di numerazione:
`notes/registro.md`, «Aggiornamento B»). Stili TikZ comuni per i diagrammi di processo:
`pm attivita`, `pm decisione`, `pm gate`, … (legenda in `figures/FR-legenda.tex`).
# Derisking_Handbook
