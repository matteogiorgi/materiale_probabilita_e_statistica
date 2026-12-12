# Compila introduzione e dispense dei capitoli: un PDF per ogni .tex
SORGENTI := introduzione.tex $(wildcard cap[0-9][0-9]-*.tex) tavole-numeriche.tex
PDF := $(SORGENTI:.tex=.pdf)

all: $(PDF)

%.pdf: %.tex preambolo.tex
	latexmk -pdf -interaction=nonstopmode -halt-on-error $<

pulisci:
	latexmk -c $(SORGENTI)

.PHONY: all pulisci
