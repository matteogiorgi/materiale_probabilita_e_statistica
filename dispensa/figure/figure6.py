# genera le figure TikZ del capitolo 6 (eseguire dentro dispensa/figure)
# Densita' (Figure 6.1-6.3), frequenze del par. 6.8 (Figura 6.4), retta di
# regressione (Figura 6.5) e grafici dei residui. I residui delle
# Figure 6.9-6.16 sono ricalcolati dai dati del libro; le Figure 6.6-6.8
# (andamenti tipici, senza dati nel libro) sono simulazioni con seme fisso.
import random
from math import exp, sqrt, pi, gamma, log


def punti(f, a, b, n=150):
    return " -- ".join("(%.4f,%.4f)" % (a + (b - a) * i / n, f(a + (b - a) * i / n))
                       for i in range(n + 1))


def scrivi(nome, commento, righe):
    s = ["%% generato da figure6.py: " + commento] + righe
    open(nome, "w").write("\n".join(s) + "\n")


def risolvi(A, b):
    """eliminazione di Gauss con pivot parziale"""
    n = len(A)
    M = [list(r) + [y] for r, y in zip(A, b)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c:
                f = M[r][c] / M[c][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


def minimi_quadrati(righe, y):
    """b = (X*X)^{-1} X*y; restituisce b, valori stimati, residui"""
    k = len(righe[0])
    A = [[sum(r[i] * r[j] for r in righe) for j in range(k)] for i in range(k)]
    c = [sum(r[i] * v for r, v in zip(righe, y)) for i in range(k)]
    b = risolvi(A, c)
    yh = [sum(bi * ri for bi, ri in zip(b, r)) for r in righe]
    return b, yh, [v - w for v, w in zip(y, yh)]


def residui(nome, commento, yh, r, larg=7.0, alt=2.6):
    """grafico dei punti (y stimato, residuo), con la retta r = 0 punteggiata"""
    a, b = min(yh), max(yh)
    m = max(abs(v) for v in r)
    sx, sy = larg / (b - a), alt / (2 * m)
    t = [r"\begin{tikzpicture}"]
    t.append(r"\draw[grigio,densely dotted] (-0.3,0) -- (%.3f,0);" % (larg + 0.3))
    t.append(r"\node[left,font=\small] at (-0.3,0) {$r_i$};")
    t.append(r"\node[below,font=\small] at (%.3f,%.3f) {$\hat y_i$};" % (larg / 2, -alt / 2 - 0.15))
    for u, v in zip(yh, r):
        t.append(r"\fill[blu] (%.3f,%.3f) circle (1.4pt);" % ((u - a) * sx, v * sy))
    t.append(r"\end{tikzpicture}")
    scrivi(nome, commento, t)


# ---------------------------------------------------------------------
# Figura 6.1: legge a priori beta(2,2) e a posteriori beta(6,3)
pri = lambda t: 6 * t * (1 - t)
post = lambda t: 168 * t ** 5 * (1 - t) ** 2
t = [r"\begin{tikzpicture}[x=7cm,y=1.1cm]"]
t.append(r"\draw[grigio] (0,0) -- (1,0);")
for x, s in ((0, "0"), (2 / 3, r"\tilde\theta"), (0.8, r"\bar x"), (1, "1")):
    t.append(r"\draw[grigio] (%.4f,0) -- (%.4f,-0.08) node[below,black,font=\small] {$%s$};" % (x, x, s))
t.append(r"\draw[arancio,thick,densely dashed] " + punti(pri, 0, 1) + ";")
t.append(r"\draw[blu,thick] " + punti(post, 0, 1) + ";")
t.append(r"\end{tikzpicture}")
scrivi("cap6-bayes.tex", "densita' beta(2,2) e beta(6,3)", t)


# Figure 6.2 e 6.3: densita' N(0,1) e t(n)
def student(n):
    c = gamma((n + 1) / 2) / (sqrt(n * pi) * gamma(n / 2))
    return lambda x: c * (1 + x * x / n) ** (-(n + 1) / 2)


normale = lambda x: exp(-x * x / 2) / sqrt(2 * pi)
for nome, n in (("cap6-student-1.tex", 1), ("cap6-student-9.tex", 9)):
    t = [r"\begin{tikzpicture}[x=1.0cm,y=5cm]"]
    t.append(r"\draw[grigio] (-3,0) -- (3,0);")
    for x in range(-3, 4):
        t.append(r"\draw[grigio] (%d,0) -- (%d,-0.02) node[below,black,font=\scriptsize] {$%d$};" % (x, x, x))
    t.append(r"\draw[arancio,thick,densely dashed] " + punti(normale, -3, 3) + ";")
    t.append(r"\draw[blu,thick] " + punti(student(n), -3, 3) + ";")
    t.append(r"\end{tikzpicture}")
    scrivi(nome, "densita' N(0,1) e t(%d)" % n, t)

# Figura 6.4: probabilita' teoriche B(4,1/2) e frequenze empiriche
teo = [1 / 16, 4 / 16, 6 / 16, 4 / 16, 1 / 16]
emp = [26 / 200, 49 / 200, 54 / 200, 45 / 200, 26 / 200]
t = [r"\begin{tikzpicture}[x=1.3cm,y=6cm]"]
t.append(r"\draw[grigio] (-0.5,0) -- (4.5,0);")
for i, (p, q) in enumerate(zip(teo, emp)):
    t.append(r"\fill[blu] (%.2f,0) rectangle (%.2f,%.4f);" % (i - 0.16, i - 0.02, p))
    t.append(r"\draw[arancio,thick] (%.2f,0) rectangle (%.2f,%.4f);" % (i + 0.02, i + 0.16, q))
    t.append(r"\node[below,font=\small] at (%d,0) {$%d$};" % (i, i))
t.append(r"\end{tikzpicture}")
scrivi("cap6-binomiale.tex", "B(4,1/2) e frequenze empiriche del par. 6.8", t)

# Figura 6.5: dati di p. 227 e retta di regressione
x = [6.9081, 7.8457, 8.9108, 10.4873, 10.1862, 11.5097, 13.2755, 14.5349,
     14.9512, 16.7334, 16.5496, 18.4442, 19.1214, 20.6789, 21.0701, 21.6860]
y = [6.9836, 4.6727, 7.3232, 8.4019, 12.3931, 9.3290, 10.0553, 16.0239,
     14.2328, 19.5923, 17.3762, 12.1657, 20.0553, 16.1889, 19.0677, 11.8632]
b, _, _ = minimi_quadrati([[1, u] for u in x], y)
t = [r"\begin{tikzpicture}[x=0.42cm,y=0.2cm]"]
t.append(r"\draw[grigio,->] (5,0) -- (23,0) node[below,black,font=\small] {$x$};")
t.append(r"\draw[grigio,->] (5,0) -- (5,22) node[left,black,font=\small] {$y$};")
for v in (5, 10, 15, 20):
    t.append(r"\draw[grigio] (%d,0) -- (%d,-0.4) node[below,black,font=\scriptsize] {$%d$};" % (v, v, v))
    t.append(r"\draw[grigio] (5,%d) -- (4.8,%d) node[left,black,font=\scriptsize] {$%d$};" % (v, v, v))
t.append(r"\draw[arancio,thick] (6,%.3f) -- (22.5,%.3f);" % (b[0] + 6 * b[1], b[0] + 22.5 * b[1]))
for u, v in zip(x, y):
    t.append(r"\fill[blu] (%.4f,%.4f) circle (2.2pt);" % (u, v))
t.append(r"\end{tikzpicture}")
scrivi("cap6-retta.tex", "dati di p. 227 e retta di regressione", t)

# Figure 6.6-6.8: andamenti tipici dei residui (simulati)
random.seed(6)
u = sorted(random.uniform(0, 10) for _ in range(16))
residui("cap6-residui-buoni.tex", "residui senza struttura (simulati)",
        u, [random.gauss(0, 1) for _ in u])
residui("cap6-residui-curva.tex", "residui lungo una curva (simulati)",
        u, [-0.12 * (v - 5) ** 2 + 1.2 + random.gauss(0, 0.25) for v in u])
residui("cap6-residui-varianza.tex", "residui con varianza crescente (simulati)",
        u, [random.gauss(0, 0.15 + 0.2 * v) for v in u])

# Esempio 6.34: Figure 6.9 (modello lineare) e 6.10 (con x^2)
x = [0.3184, 0.9591, 0.9602, 2.8274, 3.3197, 3.7972, 3.9353, 4.6157, 5.9065,
     6.5169, 6.6506, 6.8316, 7.5106, 8.9595, 9.5587, 11.4281, 11.8845, 12.0237]
y = [1.5955, 1.2329, 0.4848, 5.3041, 0.3174, 0.0610, 11.4514, 8.0251, 9.9127,
     15.2764, 16.4691, 14.9625, 18.1863, 16.2520, 21.8228, 32.5456, 37.2964, 33.1905]
_, yh, r = minimi_quadrati([[1, v] for v in x], y)
residui("cap6-es634-lineare.tex", "Esempio 6.34, y = b0 + b1 x", yh, r)
_, yh, r = minimi_quadrati([[1, v, v * v] for v in x], y)
residui("cap6-es634-quadratico.tex", "Esempio 6.34, y = b0 + b1 x + b2 x^2", yh, r)

# Esempio 6.35: Figure 6.11-6.14 (quattro modelli)
x = list(range(1, 17))
y = [0.37588, 1.00450, 0.83363, 1.14230, 0.69800, 1.85084, 0.96593, 1.01001,
     1.81403, 1.55026, 1.29721, 1.62657, 1.37217, 1.78812, 1.79291, 1.68171]
ly = [log(v) for v in y]
for nome, righe, dip, comm in (
        ("cap6-es635-m1.tex", [[1, v] for v in x], y, "y = b0 + b1 x"),
        ("cap6-es635-m2.tex", [[1, v, v * v] for v in x], y, "y = b0 + b1 x + b2 x^2"),
        ("cap6-es635-m3.tex", [[1, v] for v in x], ly, "log y = b0 + b1 x"),
        ("cap6-es635-m4.tex", [[1, log(v)] for v in x], ly, "log y = b0 + b1 log x")):
    _, yh, r = minimi_quadrati(righe, dip)
    residui(nome, "Esempio 6.35, " + comm, yh, r)

# Esempio 6.36: Figure 6.15 (non pesata) e 6.16 (pesata)
x = [8.8420, 5.2488, 16.0995, 12.4424, 15.3011, 12.6330, 19.1191, 9.8846,
     15.5755, 6.9411, 7.6355, 14.4380, 4.7545, 14.3149, 9.3577, 9.7184,
     14.7956, 9.4455, 0.6850, 5.6277, 3.4656, 13.1946, 9.3232, 5.4009,
     15.1128, 9.1028, 17.8537, 11.7157, 4.4564, 17.0554, 11.9259, 10.7331]
y = [10.6333, 6.6556, 17.7677, 14.2605, 19.1616, 17.4337, 21.0635, 12.3057,
     24.2271, 7.2943, 10.4654, 14.2452, 5.2435, 20.0394, 13.6098, 11.8791,
     18.2909, 11.5201, 1.6579, 5.6534, 4.6781, 17.9145, 11.0113, 7.1646,
     22.1857, 12.6174, 23.4526, 14.0966, 7.2006, 19.7391, 18.6410, 12.2473]
_, yh, r = minimi_quadrati([[1, v] for v in x], y)
residui("cap6-es636-nonpesata.tex", "Esempio 6.36, regressione non pesata", yh, r)
_, yh, r = minimi_quadrati([[1 / sqrt(v), sqrt(v)] for v in x],
                           [w / sqrt(v) for v, w in zip(x, y)])
residui("cap6-es636-pesata.tex", "Esempio 6.36, regressione pesata", yh, r)
