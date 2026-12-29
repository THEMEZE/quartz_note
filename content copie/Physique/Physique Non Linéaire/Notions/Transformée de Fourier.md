---
tags: [definition]
---
# Fourier
$$\hat f(\omega)=\frac1{\sqrt{2\pi}}\int f(t)e^{-i\omega t}dt\quad(f\in L^1)$$
Sur $L^2$ : prolongement isométrique (Plancherel).

## Séries
$c_k=\frac1T\int_0^Tf(t)e^{-2i\pi kt/T}dt$ ; Parseval : $\frac1T\int_0^T|f|^2=\sum|c_k|^2$.

Créneau : $\frac4\pi\sum_{n \text{ impair}}\frac{\sin nt}{n}$, d'où $\sum_{n \text{ impair}}\frac1{n^2}=\frac{\pi^2}{8}$.

## Lire un spectre
Période $T$ → raies $k\Omega$ ; période $2T$ → raies $k\Omega/2$ ; chaos → fond continu.

![[spectres.png]]
