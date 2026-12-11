# genera le figure TikZ del capitolo 4 (eseguire dentro dispensa/figure)
# Gli istogrammi sono di simulazioni nuove (seme fisso), non quelle del libro.
import random
from math import exp, sqrt, pi


def punti(f, a, b, n=120):
    return " -- ".join("(%.4f,%.4f)" % (a + (b - a) * i / n, f(a + (b - a) * i / n))
                       for i in range(n + 1))


def scrivi(nome, commento, righe):
    s = ["%% generato da figure4.py: " + commento] + righe
    open(nome, "w").write("\n".join(s) + "\n")


def istogramma(nome, commento, dati, bordi, densita, xs, scala):
    """rettangoli di area = proporzione delle osservazioni in ciascun intervallo"""
    n = len(dati)
    r = [r"\begin{tikzpicture}[x=%gcm,y=%gcm]" % scala]
    for a, b in zip(bordi, bordi[1:]):
        k = sum(1 for d in dati if a <= d < b)
        if k:
            r.append(r"\draw[blu,fill=blu!12] (%g,0) rectangle (%g,%.4f);" % (a, b, k / n / (b - a)))
    r.append(r"\draw[grigio,->] (%g,0) -- (%g,0);" % (bordi[0] - 0.3, bordi[-1] + 0.4))
    for t in xs:
        r.append(r"\draw[grigio] (%g,-0.01) -- (%g,0.01); \node[below,font=\scriptsize] at (%g,-0.01) {$%g$};"
                 % (t, t, t, t))
    r.append(r"\draw[arancio,thick] " + punti(densita, bordi[0], bordi[-1]) + ";")
    r.append(r"\end{tikzpicture}")
    scrivi(nome, commento, r)


random.seed(4)

# Figura 4.1: 200 osservazioni Gamma(3, 1), intervalli di ampiezza 1
dati = [random.gammavariate(3, 1) for _ in range(200)]
istogramma("cap4-istogramma-gamma.tex", "200 osservazioni Gamma(3,1)", dati,
           list(range(0, 10)), lambda x: x * x * exp(-x) / 2, range(0, 10), (1.0, 12))

normale = lambda x: exp(-x * x / 2) / sqrt(2 * pi)
bordi = [-3.5 + i for i in range(8)]


def snstar(n, p):
    s = sum(1 for _ in range(n) if random.random() < p)
    return (s - n * p) / sqrt(n * p * (1 - p))


# Figure 4.2-4.4: 200 simulazioni di S_n^* per leggi di Bernoulli
for nome, n, p in (("cap4-tlc-50-05.tex", 50, 0.5),
                   ("cap4-tlc-50-095.tex", 50, 0.95),
                   ("cap4-tlc-500-095.tex", 500, 0.95)):
    dati = [snstar(n, p) for _ in range(200)]
    istogramma(nome, "200 simulazioni di S_n^*, n = %d, p = %g" % (n, p), dati,
               bordi, normale, range(-3, 4), (0.55, 5))
