# Dispense di Calcolo delle probabilità e statistica

Una dispensa per ogni capitolo di P. Baldi, *Calcolo delle probabilità
e statistica*, McGraw-Hill, 2ª ed. 1993 (il PDF è nella cartella
superiore). Ogni dispensa è una versione ristretta ma completa del
capitolo: definizioni, teoremi con dimostrazioni, tutti gli esempi,
esercizi di fine capitolo con soluzione.

- `introduzione.tex`: documento comune a tutti i capitoli (rimandi al
  libro, legenda dei riquadri, notazioni, contenuto di ogni capitolo).
- `capNN-*.tex`: un documento autonomo per capitolo; `capNN-*.pdf` il
  risultato compilato (A4).
- `preambolo.tex`: stili e riquadri comuni (gli stessi della dispensa di
  Matematica finanziaria).

Rimandi al libro: i numeri di definizioni, teoremi, esempi, formule ed
esercizi sono quelli del libro; nel margine c'è la pagina del libro
(numerazione stampata: nel PDF del libro è la pagina + 6 fino a p. 146,
la pagina + 5 da p. 147 in poi, perché nella scansione manca la p. 146,
bianca).

Riquadri: blu formule fondamentali, grigio esempi del libro, verde
approfondimenti (non nel libro), arancio correzioni di errori del libro,
viola parti facoltative (paragrafi con asterisco o in corpo piccolo).
Le soluzioni degli esercizi sono marcate come "del libro" (sviluppate)
o "non presente nel libro".

Per compilare: `make` (tutti i capitoli) oppure
`latexmk -pdf cap01-spazi-di-probabilita.tex`. Quando un capitolo è
fatto, aggiornarne la scheda in `introduzione.tex`.

Figure: i file TikZ in `figure/` sono generati da script Python
(`figure/figureN.py` per il capitolo N, dal 2 in poi: `python3
figureN.py` dentro `figure/`); vanno rigenerati solo se si cambia lo
script. Gli istogrammi del capitolo 4 sono simulazioni nuove con seme
fisso, non quelle del libro. Nel capitolo 5 `figure5.py` genera i
grafi delle catene, il diagramma di flusso e la passeggiata a caso. Nel capitolo 6
`figure6.py` genera le densità, i grafici dei residui (quelli delle
Figure 6.6-6.8, senza dati nel libro, sono simulati con seme fisso) e
la retta di regressione; le regressioni sono ricalcolate dai dati
stampati.

Tavole numeriche (`tavole-numeriche.tex`, pp. 275-278 del libro):
righe delle tavole e figure (`figure/tav-*.tex`) sono generate da
`figure/tavole.R` (`Rscript tavole.R` dentro `figure/`), che ricalcola
i valori con `pnorm`, `qt`, `qchisq` e colora le caselle in cui il libro
stampa un valore diverso (elencate nello script).

| Capitolo | File | Stato |
|---|---|---|
| 1 Spazi di probabilità (pp. 1-20) | `cap01-spazi-di-probabilita.tex` | fatto |
| 2 Variabili aleatorie discrete (pp. 21-72) | `cap02-variabili-aleatorie-discrete.tex` | fatto |
| 3 Variabili aleatorie continue (pp. 73-130) | `cap03-variabili-aleatorie-continue.tex` | fatto |
| 4 Convergenza e approssimazione (pp. 131-146) | `cap04-convergenza-e-approssimazione.tex` | fatto |
| 5 Catene di Markov (pp. 147-188) | `cap05-catene-di-markov.tex` | fatto |
| 6 Statistica matematica (pp. 189-262) | `cap06-statistica-matematica.tex` | fatto |
| Tavole numeriche (pp. 275-278) | `tavole-numeriche.tex` | fatto |
