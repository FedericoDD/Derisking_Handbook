# latexmk configuration -- Derisking Handbook
$pdf_mode   = 1;                     # pdflatex -> PDF
$out_dir    = 'build';
$aux_dir    = 'build';
$bibtex_use = 2;                     # esegue biber quando serve
$max_repeat = 6;
$pdflatex   = 'pdflatex -interaction=nonstopmode -halt-on-error -file-line-error -synctex=1 %O %S';

# I pacchetti di stile locali stanno in ./style
ensure_path('TEXINPUTS', './style//');

$clean_ext = 'bbl run.xml synctex.gz glo gls glg ist acn acr alg xdy loa lol';
