---
title: "ECQ 1 — Relativité et électromagnétisme covariant"
tags: [ecq, relativite, maxwell]
---
[[ecq-index|Sommaire]] · Suivant : [[ecq-2-rayonnement]] · Exercices : [[td-1-relativite]]

## Les transformations de Lorentz sont affines

On demande seulement que $ds^2=g_{\mu\nu}dX^\mu dX^\nu$ soit conservé : $g_{\alpha\beta}\,\partial_\mu X'^\alpha\,\partial_\nu X'^\beta=g_{\mu\nu}$.

> [!success]- Démonstration de la linéarité
> Posons $T_{\delta\mu\nu}=g_{\alpha\beta}\,\partial_\delta\partial_\mu X'^\alpha\,\partial_\nu X'^\beta$. Il est symétrique en $\delta\mu$ ; en dérivant la condition par $X^\delta$ on voit qu'il est antisymétrique en $\mu\nu$. Alors, en alternant les deux propriétés,
> $$
> T_{\delta\mu\nu}=-T_{\delta\nu\mu}=-T_{\nu\delta\mu}=T_{\nu\mu\delta}=T_{\mu\nu\delta}=-T_{\mu\delta\nu}=-T_{\delta\mu\nu},
> $$
> donc $T=0$. La jacobienne étant inversible ($\det=\pm1$), $\partial_\delta\partial_\mu X'^\alpha=0$ : $X'=\Lambda X+a$, avec $\Lambda^Tg\Lambda=g$.

**Boost selon $x$** : $ct'=\gamma(ct-\beta x)$, $x'=\gamma(x-\beta ct)$. Quadrivecteurs : $U^\mu=\gamma(c,\vec v)$, $k^\mu=(\omega/c,\vec k)$, $J^\mu=(c\rho,\vec J)$, $A^\mu=(\phi/c,\vec A)$.

## La charge est un scalaire

$$
J^\mu(X)=\sum_aq_a\int d\tau\;U_a^\mu\;\delta^4(X-X_a(\tau)),\qquad\partial_\mu J^\mu=0 .
$$

> [!success]- Démonstration
> $\delta^4$ est invariante ($|\det\Lambda|=1$) : $J^\mu$ est un quadrivecteur. L'intégrale sur $\tau$ avec $dX^0=U^0d\tau$ redonne $\rho=\sum q_a\delta^3$, $\vec J=\sum q_a\vec v_a\delta^3$. Puis $\partial_\mu J^\mu=-\sum q_a\int d\tau\,\tfrac{d}{d\tau}\delta^4(X-X_a)=0$.

> [!success]- La charge totale est conservée et indépendante de l'observateur
> $Q=\int J^0d^3r/c$ est le flux de $J$ à travers l'hyperplan $t=$ cte. Entre deux hyperplans, qu'ils soient de même temps (conservation) ou de temps propres à deux observateurs différents (invariance), le théorème de Gauss quadridimensionnel $\int\partial_\mu J^\mu d^4X=\oint J^\mu d^3S_\mu=0$ donne l'égalité des flux, les bords à l'infini spatial ne contribuant pas. De même $\partial_\mu T^{\mu\nu}=0$ implique que $P^\nu=\int T^{0\nu}d^3r/c$ est un quadrivecteur conservé (appliquer le résultat à $T^{\mu\nu}f_\nu$, $f$ constant).

## Maxwell covariant

$F^{\mu\nu}=\partial^\mu A^\nu-\partial^\nu A^\mu$, $F^{i0}=E_i/c$, $F^{ij}=-\epsilon_{ijk}B_k$.
$$
\partial_\mu F^{\mu\nu}=\mu_0J^\nu,\qquad\partial_\mu{}^\star F^{\mu\nu}=0 .
$$

> [!success]- Vérification
> $\nu=0$ : $\partial_iF^{i0}=\nabla\cdot\vec E/c=\mu_0c\rho$, soit $\nabla\cdot\vec E=\rho/\varepsilon_0$. $\nu=i$ : $\partial_0F^{0i}+\partial_jF^{ji}=-\partial_tE_i/c^2+(\nabla\wedge\vec B)_i=\mu_0J_i$. Les équations homogènes sont les identités de $F=dA$. La compatibilité $\partial_\nu\partial_\mu F^{\mu\nu}=0$ **impose** la conservation de la charge. Invariance de jauge : $A\to A-\partial G$ laisse $F$ inchangé.

Invariants : $F_{\mu\nu}F^{\mu\nu}=2(B^2-E^2/c^2)$ et ${}^\star F_{\mu\nu}F^{\mu\nu}=-4\vec E\cdot\vec B/c$ ([[td-1-relativite|preuve]]). Langage des formes : $F=dA$, $dF=0$, $d\star F=\mu_0\star J$ (au signe d'orientation près) ; la jauge est $d^2=0$.
