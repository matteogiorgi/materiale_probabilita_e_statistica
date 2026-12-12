# genera le tavole numeriche (libro pp. 276-278) e le loro figure
# (eseguire dentro dispensa/figure: Rscript tavole.R)
# I valori sono ricalcolati con pnorm, qt, qchisq e arrotondati alle cifre
# del libro; le caselle in cui il libro stampa un valore diverso sono
# elencate in `diversi_*` e vengono colorate (\corr{...}).

virgola <- function(s) sub(".", ",", s, fixed = TRUE)

scrivi <- function(nome, commento, righe) {
  writeLines(c(paste0("%% generato da tavole.R: ", commento), righe), nome)
}

# --- caselle diverse dal libro (valore stampato nel libro) -------------
diversi_phi <- c("0.17" = ".56750", "0.73" = ".76731", "1.03" = ".84850",
                 "1.46" = ".92786", "1.73" = ".95819", "1.77" = ".9616",
                 "2.04" = ".97933", "2.80" = ".99745")
diversi_t <- c("1_0.99" = "31.8206", "1_0.995" = "63.6570",
               "4_0.95" = "2.13187", "4_0.99" = "3.7470",
               "5_0.995" = "4.0322", "6_0.995" = "3.7075",
               "7_0.95" = "1.89459", "9_0.995" = "3.2499",
               "11_0.95" = "1.79589", "12_0.995" = "3.0546",
               "14_0.995" = "2.9769", "15_0.975" = "2.1315",
               "16_0.95" = "1.74589", "18_0.95" = "1.73407",
               "19_0.95" = "1.72914", "19_0.995" = "2.8610",
               "20_0.95" = "1.72473", "21_0.95" = "1.72075",
               "22_0.95" = "1.71715", "23_0.95" = "1.71388",
               "24_0.95" = "1.71089", "27_0.95" = "1.70331",
               "29_0.95" = "1.69914", "60_0.99" = "2.3902",
               "60_0.995" = "2.6604", "80_0.95" = "1.66413")
diversi_chi <- c("7_0.05" = "2.1674", "19_0.95" = "30.143",
                 "22_0.99" = "40.290", "25_0.95" = "37.653",
                 "25_0.975" = "40.647")

cella <- function(s, chiave, diversi) {
  s <- virgola(s)
  if (chiave %in% names(diversi)) paste0("\\corr{", s, "}") else s
}

# --- tavola della f.r. Phi di N(0,1) ------------------------------------
righe <- c()
for (r in 0:29) {
  x <- r / 10
  celle <- sapply(0:9, function(c) {
    v <- pnorm(x + c / 100)
    cella(sprintf("%.5f", v), sprintf("%.2f", x + c / 100), diversi_phi)
  })
  sep <- if (r %% 10 == 9 && r < 29) " \\\\[0.5ex]" else " \\\\"
  righe <- c(righe, paste0(virgola(sprintf("%.1f", x)), " & ",
                           paste(celle, collapse = " & "), sep))
}
scrivi("tav-phi.tex", "valori di Phi(x), x = 0,00 ... 2,99", righe)

# --- quantili t_alpha(n) di Student -------------------------------------
alfa_t <- c(0.95, 0.975, 0.99, 0.995)
cifre_t <- c(5, 4, 4, 4)
n_t <- c(1:30, 40, 60, 80, 120)
righe <- c()
for (n in n_t) {
  celle <- mapply(function(a, d) {
    cella(sprintf(paste0("%.", d, "f"), qt(a, n)), paste0(n, "_", a), diversi_t)
  }, alfa_t, cifre_t)
  sep <- if (n %in% c(10, 20, 30)) " \\\\[0.5ex]" else " \\\\"
  righe <- c(righe, paste0(n, " & ", paste(celle, collapse = " & "), sep))
}
scrivi("tav-t.tex", "quantili t_alpha(n)", righe)

# --- quantili chi^2_alpha(n) --------------------------------------------
alfa_c <- c(0.01, 0.025, 0.05, 0.95, 0.975, 0.99)
cifre_c <- c(4, 4, 4, 3, 3, 3)
righe <- c()
for (n in 1:30) {
  celle <- mapply(function(a, d) {
    cella(sprintf(paste0("%.", d, "f"), qchisq(a, n)), paste0(n, "_", a),
          diversi_chi)
  }, alfa_c, cifre_c)
  sep <- if (n %in% c(10, 20)) " \\\\[0.5ex]" else " \\\\"
  righe <- c(righe, paste0(n, " & ", paste(celle, collapse = " & "), sep))
}
scrivi("tav-chi2.tex", "quantili chi^2_alpha(n)", righe)

# --- figure: densita' con l'area a sinistra del quantile ----------------
figura <- function(nome, commento, f, a, b, q, etichetta, sy) {
  xs <- seq(a, b, length.out = 151)
  curva <- paste(sprintf("(%.4f,%.4f)", xs, f(xs)), collapse = " -- ")
  xa <- seq(a, q, length.out = 101)
  area <- paste(sprintf("(%.4f,%.4f)", xa, f(xa)), collapse = " -- ")
  righe <- c(
    sprintf("\\begin{tikzpicture}[x=0.55cm,y=%.2fcm]", sy),
    sprintf("\\fill[blu!18] (%.4f,0) -- %s -- (%.4f,0) -- cycle;", a, area, q),
    sprintf("\\draw[grigio] (%.4f,0) -- (%.4f,0);", a, b),
    sprintf("\\draw[blu,thick] %s;", curva),
    sprintf("\\draw[inchiostro] (%.4f,0) -- (%.4f,%.4f);", q, q, f(q)),
    sprintf("\\node[below,font=\\scriptsize] at (%.4f,0) {%s};", q, etichetta),
    "\\end{tikzpicture}")
  scrivi(nome, commento, righe)
}
figura("tav-fig-normale.tex", "densita' N(0,1), area fino a x",
       dnorm, -3.5, 3.5, 0.7, "$x$", 2.6)
figura("tav-fig-t.tex", "densita' t(5), area fino al quantile",
       function(x) dt(x, 5), -3.5, 3.5, qt(0.8, 5), "$t_\\alpha(n)$", 2.6)
figura("tav-fig-chi2.tex", "densita' chi^2(5), area fino al quantile",
       function(x) dchisq(x, 5), 0, 14, qchisq(0.4, 5), "$\\chi^2_\\alpha(n)$",
       4)
