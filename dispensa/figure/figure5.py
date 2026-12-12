# genera le figure TikZ del capitolo 5 (eseguire dentro dispensa/figure)
# Sono grafi e diagrammi: le coordinate sono scritte a mano.


def scrivi(nome, commento, righe):
    s = ["%% generato da figure5.py: " + commento] + righe
    open(nome, "w").write("\n".join(s) + "\n")


STILE = (r"[vertice/.style={circle,fill=blu,inner sep=1.6pt},"
         r"etichetta/.style={font=\scriptsize}]")


def grafo(nome, commento, pos, archi, posetichette):
    r = [r"\begin{tikzpicture}" + STILE]
    for v, (x, y) in pos.items():
        r.append(r"\node[vertice] (v%d) at (%g,%g) {};" % (v, x, y))
    for a, b in archi:
        r.append(r"\draw[grigio,thick] (v%d) -- (v%d);" % (a, b))
    for v, ancora in posetichette.items():
        r.append(r"\node[etichetta,%s] at (v%d) {$%d$};" % (ancora, v, v))
    r.append(r"\end{tikzpicture}")
    scrivi(nome, commento, r)


# Figura 5.1: quadrato con le diagonali, vertice 5 al centro
grafo("cap5-grafo-diagonali.tex", "grafo della Figura 5.1",
      {4: (0, 2.4), 1: (2.4, 2.4), 3: (0, 0), 2: (2.4, 0), 5: (1.2, 1.2)},
      [(4, 1), (1, 2), (2, 3), (3, 4), (1, 5), (5, 3), (4, 5), (5, 2)],
      {4: "above left", 1: "above right", 3: "below left", 2: "below right",
       5: "right=2pt"})

# Figura 5.2: due quadrati affiancati
grafo("cap5-grafo-rettangoli.tex", "grafo della Figura 5.2",
      {4: (0, 2), 5: (2.4, 2), 6: (4.8, 2), 1: (0, 0), 2: (2.4, 0), 3: (4.8, 0)},
      [(4, 5), (5, 6), (6, 3), (3, 2), (2, 1), (1, 4), (5, 2)],
      {4: "above", 5: "above", 6: "above", 1: "below", 2: "below", 3: "below"})

# Figura 5.3: diagramma di flusso dell'Esercizio 5.12
r = [r"\begin{tikzpicture}[stato/.style={draw=grigio,thick,minimum width=1.3cm,"
     r"minimum height=0.8cm},freccia/.style={-{Stealth[length=2mm]},grigio},"
     r"prob/.style={font=\scriptsize}]",
     r"\node[stato] (s1) at (0,2.6) {$1$};",
     r"\node[stato] (s2) at (3.2,2.6) {$2$};",
     r"\node[stato] (e1) at (6.4,2.6) {end};",
     r"\node[stato] (s3) at (0,0) {$3$};",
     r"\node[stato] (s4) at (3.2,0) {$4$};",
     r"\node[stato] (e2) at (6.4,0) {end};",
     r"\draw[freccia] ([yshift=4pt]s1.east) -- node[prob,above] {$1/2$} ([yshift=4pt]s2.west);",
     r"\draw[freccia] ([yshift=-4pt]s2.west) -- node[prob,below] {$1/2$} ([yshift=-4pt]s1.east);",
     r"\draw[freccia] (s2.east) -- node[prob,above] {$1/4$} (e1.west);",
     r"\draw[freccia] ([xshift=-4pt]s1.south) -- node[prob,left] {$1/2$} ([xshift=-4pt]s3.north);",
     r"\draw[freccia] ([xshift=4pt]s3.north) -- node[prob,right] {$3/4$} ([xshift=4pt]s1.south);",
     r"\draw[freccia] (s2.south) -- node[prob,right] {$1/4$} (s4.north);",
     r"\draw[freccia] ([yshift=4pt]s3.east) -- node[prob,above] {$1/4$} ([yshift=4pt]s4.west);",
     r"\draw[freccia] ([yshift=-4pt]s4.west) -- node[prob,below] {$1/2$} ([yshift=-4pt]s3.east);",
     r"\draw[freccia] (s4.east) -- node[prob,above] {$1/2$} (e2.west);",
     r"\end{tikzpicture}"]
scrivi("cap5-diagramma-flusso.tex", "diagramma di flusso della Figura 5.3", r)

# Figura 5.4: passeggiata a caso semplice
r = [r"\begin{tikzpicture}[x=1.6cm,freccia/.style={-{Stealth[length=2mm]},blu,thick}]",
     r"\draw[grigio,dashed] (-2.6,0) -- (-2.2,0); \draw[grigio,dashed] (1.2,0) -- (1.6,0);",
     r"\draw[grigio] (-2.2,0) -- (1.2,0);"]
for x, et in [(-2, "i-2"), (-1, "i-1"), (0, "i"), (1, "i+1")]:
    r.append(r"\draw[grigio] (%d,-0.08) -- (%d,0.08); \node[below,font=\scriptsize] at (%d,-0.08) {$%s$};"
             % (x, x, x, et))
r += [r"\draw[freccia] (0,0.12) to[bend left=50] node[above,font=\scriptsize] {$p$} (1,0.12);",
      r"\draw[freccia] (0,0.12) to[bend right=50] node[above,font=\scriptsize] {$1-p$} (-1,0.12);",
      r"\end{tikzpicture}"]
scrivi("cap5-passeggiata.tex", "passeggiata a caso della Figura 5.4", r)
