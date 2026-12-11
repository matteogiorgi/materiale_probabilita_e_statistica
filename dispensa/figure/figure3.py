# genera le figure TikZ del capitolo 3 (eseguire dentro dispensa/figure)
from math import exp, sqrt, pi, erf, gamma, log


def punti(f, a, b, n=120):
    return " -- ".join("(%.4f,%.4f)" % (a + (b - a) * i / n, f(a + (b - a) * i / n))
                       for i in range(n + 1))


def scrivi(nome, commento, righe):
    s = ["%% generato da figure3.py: " + commento] + righe
    open(nome, "w").write("\n".join(s) + "\n")


def assi_x(xmin, xmax, ticks, y=0):
    r = [r"\draw[grigio,->] (%g,%g) -- (%g,%g);" % (xmin, y, xmax, y)]
    for t in ticks:
        r.append(r"\draw[grigio] (%g,-0.04) -- (%g,0.04); \node[below,font=\scriptsize] at (%g,-0.04) {$%s$};"
                 % (t, t, t, ("%g" % t).replace("-", "-")))
    return r


# Figura 3.1: f.r. esponenziale (lambda = 1)
r = [r"\begin{tikzpicture}[x=1.6cm,y=2.4cm]"]
r += assi_x(-0.6, 2.6, [0, 1, 2])
r += [r"\draw[grigio,->] (0,-0.05) -- (0,1.15);",
      r"\draw[grigio,dotted] (0,1) -- (2.5,1); \node[left,font=\scriptsize] at (0,1) {$1$};",
      r"\draw[blu,thick] (-0.6,0) -- (0,0) -- " + punti(lambda t: 1 - exp(-1.2 * t), 0, 2.5) + ";",
      r"\end{tikzpicture}"]
scrivi("cap3-fr-esponenziale.tex", "f.r. esponenziale", r)

# Figura 3.2: f.r. uniforme su [0,1]
r = [r"\begin{tikzpicture}[x=1.6cm,y=2.4cm]"]
r += assi_x(-0.6, 2.0, [0, 1])
r += [r"\draw[grigio,->] (0,-0.05) -- (0,1.15);",
      r"\draw[grigio,dotted] (0,1) -- (1,1); \node[left,font=\scriptsize] at (0,1) {$1$};",
      r"\draw[blu,thick] (-0.6,0) -- (0,0) -- (1,1) -- (1.9,1);",
      r"\end{tikzpicture}"]
scrivi("cap3-fr-uniforme.tex", "f.r. uniforme su [0,1]", r)

# Figura 3.3: P{a <= X <= b} come area sotto la densita'
f = lambda x: 2.2 * x * exp(-1.3 * x)
a, b = 0.55, 1.45
r = [r"\begin{tikzpicture}[x=1.2cm,y=3.2cm]",
     r"\fill[blu!18] (%g,0) -- %s -- (%g,0) -- cycle;" % (a, punti(f, a, b, 40), b),
     r"\draw[grigio,->] (-0.2,0) -- (5.2,0);",
     r"\draw[blu,thick] " + punti(f, 0, 5) + ";",
     r"\draw[grigio] (%g,0) -- (%g,%.4f); \draw[grigio] (%g,0) -- (%g,%.4f);" % (a, a, f(a), b, b, f(b)),
     r"\node[below,font=\scriptsize] at (%g,0) {$a$}; \node[below,font=\scriptsize] at (%g,0) {$b$};" % (a, b),
     r"\end{tikzpicture}"]
scrivi("cap3-area-densita.tex", "P{a <= X <= b} come area", r)

# Figura 3.4: l'insieme A_{x,y}
r = [r"\begin{tikzpicture}[scale=0.8]",
     r"\fill[blu!15] (-2.4,-1.6) rectangle (1.2,0.9);",
     r"\draw[grigio,->] (-2.6,0) -- (2.6,0); \draw[grigio,->] (0,-1.8) -- (0,2.0);",
     r"\draw[blu,thick] (-2.4,0.9) -- (1.2,0.9) -- (1.2,-1.6);",
     r"\fill[blu] (1.2,0.9) circle (1.6pt); \node[above right,font=\scriptsize] at (1.2,0.9) {$(x, y)$};",
     r"\node[font=\scriptsize] at (-1.4,-0.9) {$A_{x,y}$};",
     r"\end{tikzpicture}"]
scrivi("cap3-quadrante.tex", "insieme A_{x,y}", r)

# Figura 3.5: A = {0 < x, cx < y}
r = [r"\begin{tikzpicture}[scale=0.8]",
     r"\fill[blu!15] (0,0) -- (3.2,1.6) -- (3.2,2.6) -- (0,2.6) -- cycle;",
     r"\draw[grigio,->] (-0.6,0) -- (3.6,0); \draw[grigio,->] (0,-0.6) -- (0,2.9);",
     r"\draw[blu,thick] (0,0) -- (3.2,1.6) node[right,font=\scriptsize] {$y = cx$};",
     r"\node[font=\scriptsize] at (1.1,1.8) {$A$};",
     r"\end{tikzpicture}"]
scrivi("cap3-regione-cx.tex", "insieme {0 < x, cx < y}", r)

# Figura 3.6: semipiano x + y <= t
r = [r"\begin{tikzpicture}[scale=0.8]",
     r"\fill[blu!15] (-2.5,-1.5) -- (-2.5,2.2) -- (-0.7,2.2) -- (3.0,-1.5) -- cycle;",
     r"\draw[grigio,->] (-2.7,0) -- (3.2,0); \draw[grigio,->] (0,-1.7) -- (0,2.4);",
     r"\draw[blu,thick] (-0.7,2.2) -- (3.0,-1.5) node[right,font=\scriptsize] {$x + y = t$};",
     r"\node[font=\scriptsize] at (-1.4,0.8) {$A$};",
     r"\end{tikzpicture}"]
scrivi("cap3-semipiano.tex", "semipiano x + y <= t", r)


def normale(s2):
    return lambda x: exp(-x * x / (2 * s2)) / sqrt(2 * pi * s2)


def assi_normale():
    return assi_x(-3.3, 3.4, [-3, -2, -1, 0, 1, 2, 3])


# Figura 3.7: densita' N(0,1)
r = [r"\begin{tikzpicture}[x=0.8cm,y=5cm]"] + assi_normale()
r += [r"\draw[blu,thick] " + punti(normale(1), -3.2, 3.2) + ";", r"\end{tikzpicture}"]
scrivi("cap3-normale.tex", "densita' N(0,1)", r)

# Figura 3.8: N(0, 0.5) e N(0, 2)
r = [r"\begin{tikzpicture}[x=0.8cm,y=5cm]"] + assi_normale()
r += [r"\draw[blu,thick] " + punti(normale(0.5), -3.2, 3.2) + ";",
      r"\draw[arancio,thick] " + punti(normale(2), -3.2, 3.2) + ";",
      r"\node[right,font=\scriptsize,blu] at (0.55,0.5) {$\sigma^2 = 0{,}5$};",
      r"\node[right,font=\scriptsize,arancio] at (1.5,0.25) {$\sigma^2 = 2$};",
      r"\end{tikzpicture}"]
scrivi("cap3-normali-sigma.tex", "densita' N(0, 0.5) e N(0, 2)", r)

# Figura 3.9: Phi
Phi = lambda x: 0.5 * (1 + erf(x / sqrt(2)))
r = [r"\begin{tikzpicture}[x=0.8cm,y=2.4cm]"] + assi_normale()
r += [r"\draw[grigio,->] (0,-0.05) -- (0,1.15);",
      r"\draw[grigio,dotted] (0,1) -- (3.3,1); \node[left,font=\scriptsize] at (0,1) {$1$};",
      r"\draw[blu,thick] " + punti(Phi, -3.2, 3.2) + ";", r"\end{tikzpicture}"]
scrivi("cap3-Phi.tex", "f.r. Phi della N(0,1)", r)


# Figura 3.10: densita' gamma con lambda = 2
def gam(al, la=2.0):
    return lambda x: la ** al / gamma(al) * x ** (al - 1) * exp(-la * x)


r = [r"\begin{tikzpicture}[x=2cm,y=1.6cm]"] + assi_x(-0.1, 3.2, [0, 1, 2, 3])
r += [r"\draw[grigio,->] (0,-0.05) -- (0,2.3);",
      r"\draw[blu,thick] " + punti(gam(0.5), 0.09, 3, 200) + ";",
      r"\draw[arancio,thick] " + punti(gam(1), 0, 3) + ";",
      r"\draw[acqua!70!black,thick] " + punti(gam(3), 0, 3) + ";",
      r"\node[right,font=\scriptsize,blu] at (0.08,2.0) {$\alpha = \frac12$};",
      r"\node[right,font=\scriptsize,arancio] at (0.35,1.05) {$\alpha = 1$};",
      r"\node[above,font=\scriptsize,acqua!70!black] at (1.3,0.62) {$\alpha = 3$};",
      r"\end{tikzpicture}"]
scrivi("cap3-gamma.tex", "densita' gamma, lambda = 2", r)

# Figura S.1: P{X + Y <= t} per 1 <= t <= 2 (t = 1,4)
t = 1.4
r = [r"\begin{tikzpicture}[scale=2.2]",
     r"\fill[blu!15] (0,0) -- (1,0) -- (1,%g) -- (%g,1) -- (0,1) -- cycle;" % (t - 1, t - 1),
     r"\draw[grigio,->] (-0.15,0) -- (1.7,0); \draw[grigio,->] (0,-0.15) -- (0,1.5);",
     r"\draw[grigio] (0,0) rectangle (1,1);",
     r"\draw[blu,thick] (%g,1.3) -- (1.55,%g) node[right,font=\scriptsize] {$x + y = t$};" % (t - 1.3, t - 1.55),
     r"\node[below,font=\scriptsize] at (1,0) {$1$}; \node[left,font=\scriptsize] at (0,1) {$1$};",
     r"\node[below,font=\scriptsize] at (%g,0) {$t$};" % t,
     r"\fill[blu] (1,%g) circle (0.6pt); \node[right,font=\scriptsize] at (1,%g) {$(1, t - 1)$};" % (t - 1, t - 1),
     r"\end{tikzpicture}"]
scrivi("cap3-sol-somma-uniformi.tex", "P{X + Y <= t}, 1 <= t <= 2", r)

# Figura S.2: densita' "a casetta"
r = [r"\begin{tikzpicture}[x=1.6cm,y=1.6cm]"] + assi_x(-0.2, 2.4, [0, 1, 2])
r += [r"\draw[grigio,->] (0,-0.05) -- (0,1.25); \node[left,font=\scriptsize] at (0,1) {$1$};",
      r"\draw[grigio] (-0.04,1) -- (0.04,1);",
      r"\draw[blu,thick] (-0.2,0) -- (0,0) -- (1,1) -- (2,0) -- (2.3,0);",
      r"\end{tikzpicture}"]
scrivi("cap3-sol-casetta.tex", "densita' della somma di due uniformi", r)

# Figura S.3: |x - y| > 1/2 nel quadrato
r = [r"\begin{tikzpicture}[scale=2.2]",
     r"\fill[blu!15] (0,0.5) -- (0,1) -- (0.5,1) -- cycle; \fill[blu!15] (0.5,0) -- (1,0) -- (1,0.5) -- cycle;",
     r"\draw[grigio,->] (-0.15,0) -- (1.3,0); \draw[grigio,->] (0,-0.15) -- (0,1.3);",
     r"\draw[grigio] (0,0) rectangle (1,1);",
     r"\draw[blu] (-0.1,0.4) -- (0.7,1.2); \draw[blu] (0.4,-0.1) -- (1.2,0.7);",
     r"\node[below,font=\scriptsize] at (0.5,0) {$\frac12$}; \node[left,font=\scriptsize] at (0,0.5) {$\frac12$};",
     r"\node[below,font=\scriptsize] at (1,0) {$1$}; \node[left,font=\scriptsize] at (0,1) {$1$};",
     r"\end{tikzpicture}"]
scrivi("cap3-sol-differenza.tex", "|x - y| > 1/2 nel quadrato", r)
