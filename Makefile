# =============================================================================
#  Derisking Handbook -- Pianificare nell'incertezza
#  Build system (WSL / Linux, TeX Live + latexmk + biber)
# =============================================================================
#  make            -> compila il PDF e lo copia in dist/
#  make watch      -> ricompila automaticamente a ogni salvataggio
#  make check      -> compila e riporta i warning rilevanti
#  make preview    -> rasterizza le pagine in PNG (build/preview/)
#  make view       -> apre il PDF con il visualizzatore di Windows
#  make clean      -> rimuove i file ausiliari (mantiene il PDF)
#  make distclean  -> rimuove build/ e dist/
# =============================================================================

SHELL     := /bin/bash
MAIN      := main
DOCNAME   := Derisking_Handbook
BUILD     := build
DIST      := dist
LATEXMK   := latexmk
PDF       := $(BUILD)/$(MAIN).pdf
OUT       := $(DIST)/$(DOCNAME).pdf

SOURCES := $(MAIN).tex .latexmkrc \
           $(wildcard config/*.tex style/*.sty frontmatter/*.tex chapters/*.tex \
                      appendices/*.tex glossary/*.tex bib/*.bib figures/*)

.PHONY: all pdf watch check preview view clean distclean help

all: pdf

pdf: $(OUT)

$(OUT): $(SOURCES)
	@$(LATEXMK) $(MAIN).tex
	@mkdir -p $(DIST)
	@cp $(PDF) $(OUT)
	@echo ">> PDF generato: $(OUT)"

watch:
	$(LATEXMK) -pvc -view=none $(MAIN).tex

check: pdf
	@echo ">> Warning LaTeX rilevanti:"
	@grep -nE "Overfull|undefined|Undefined|multiply defined|Citation .* not found" $(BUILD)/$(MAIN).log || echo "   nessuno"
	@echo ">> Warning biber:"
	@grep -n "WARN" $(BUILD)/$(MAIN).blg || echo "   nessuno"

preview: pdf
	@rm -rf $(BUILD)/preview && mkdir -p $(BUILD)/preview
	@pdftoppm -r 70 -png $(OUT) $(BUILD)/preview/page
	@echo ">> Anteprime PNG in $(BUILD)/preview/"

view: pdf
	@if command -v wslview >/dev/null 2>&1; then wslview "$(OUT)"; \
	elif command -v explorer.exe >/dev/null 2>&1; then explorer.exe "$$(wslpath -w "$(OUT)")" || true; \
	else xdg-open "$(OUT)"; fi

clean:
	@$(LATEXMK) -c $(MAIN).tex
	@rm -rf $(BUILD)/preview

distclean:
	@rm -rf $(BUILD) $(DIST)

help:
	@sed -n '2,13p' Makefile
