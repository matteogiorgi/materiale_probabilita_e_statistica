# genera le figure TikZ del capitolo 2 (eseguire dentro dispensa/figure)
from math import comb
def barre(nome,n,p):
    v=[comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)]
    s=["%% generato da figure2.py: densita' B(%d, %s)"%(n,p),
       r"\begin{tikzpicture}[x=0.9cm,y=10cm]",
       r"\draw[grigio,->] (-0.5,0) -- (%g,0);"%(n+0.6),
       r"\draw[grigio] (-0.5,0) -- (-0.5,0.32);"]
    for y in (0.1,0.2,0.3):
        s.append(r"\draw[grigio] (-0.55,%g) -- (-0.45,%g); \node[left,font=\scriptsize] at (-0.55,%g) {$%s$};"%(y,y,y,str(y).replace('.','{,}')))
    for k,x in enumerate(v):
        s.append(r"\fill[blu] (%g,0) rectangle (%g,%.5f);"%(k-0.12,k+0.12,x))
        s.append(r"\node[below,font=\scriptsize] at (%d,0) {$%d$};"%(k,k))
    s.append(r"\end{tikzpicture}")
    open(nome,'w').write("\n".join(s)+"\n")
def ripart(nome,probs,commento):
    xmax=len(probs)-1
    s=["%% generato da figure2.py: "+commento,
       r"\begin{tikzpicture}[x=0.85cm,y=3cm]",
       r"\draw[grigio,->] (-1,0) -- (%g,0);"%(xmax+1),
       r"\draw[grigio,->] (0,-0.05) -- (0,1.15);",
       r"\draw[grigio] (-0.06,1) -- (0.06,1); \node[left,font=\scriptsize] at (-0.06,1) {$1$};",
       r"\draw[blu,thick] (-1,0) -- (0,0);"]
    F=0
    for x,p in enumerate(probs):
        F+=p
        nx=x+1 if x<xmax else xmax+0.8
        s.append(r"\draw[blu,thick] (%d,%.5f) -- (%g,%.5f);"%(x,F,nx,F))
        s.append(r"\draw[blu,fill=white] (%d,%.5f) circle (1.5pt);"%(x,F-p))
        s.append(r"\fill[blu] (%d,%.5f) circle (1.5pt);"%(x,F))
        s.append(r"\node[below,font=\scriptsize] at (%d,0) {$%d$};"%(x,x))
    s.append(r"\end{tikzpicture}")
    open(nome,'w').write("\n".join(s)+"\n")
def griglia(nome,diag,striscia=False):
    s=["% generato da figure2.py: valori di (X1, X2) o (Y1, Y2)",
       r"\begin{tikzpicture}[scale=0.55]",
       r"\draw[grigio,->] (0,0) -- (7,0); \draw[grigio,->] (0,0) -- (0,7);"]
    for i in range(1,7):
        s.append(r"\node[below,font=\scriptsize] at (%d,0) {$%d$}; \node[left,font=\scriptsize] at (0,%d) {$%d$};"%(i,i,i,i))
    for i in range(1,7):
        for j in range(1,7):
            if diag and i==j: continue
            col='arancio' if striscia and abs(i-j)<=2 else 'blu'
            s.append(r"\fill[%s] (%d,%d) circle (3.2pt);"%(col,i,j))
    if striscia:
        s.append(r"\draw[grigio,dashed] (0.5,2.5) -- (4.7,6.7); \draw[grigio,dashed] (2.5,0.5) -- (6.7,4.7);")
        s.append(r"\node[font=\scriptsize,grigio,above] at (4.7,6.7) {$x_1 = x_2 - 2$};")
        s.append(r"\node[font=\scriptsize,grigio,right] at (6.7,4.7) {$x_1 = x_2 + 2$};")
    s.append(r"\end{tikzpicture}")
    open(nome,'w').write("\n".join(s)+"\n")
barre('cap2-binom-8-05.tex',8,0.5)
barre('cap2-binom-8-02.tex',8,0.2)
barre('cap2-binom-8-065.tex',8,0.65)
ripart('cap2-fr-uniforme.tex',[1/7]*7,"f.r. della uniforme su {0,...,6}")
ripart('cap2-fr-binom-6.tex',[comb(6,k)/64 for k in range(7)],"f.r. di B(6, 0.5)")
griglia('cap2-griglia-con.tex',False)
griglia('cap2-griglia-senza.tex',True)
griglia('cap2-griglia-striscia.tex',True,True)
