---
title: "Cordes, dualités, holographie"
tags: [Science, cordes, holographie]
---

# 1. Corde bosonique

En jauge conforme, $\partial_+\partial_-X^\mu=0$ avec contraintes $T_{\pm\pm}=0$. Les modes $L_n$ forment l’algèbre de Virasoro :
$$[L_m,L_n]=(m-n)L_{m+n}+\frac c{12}m(m^2-1)\delta_{m+n,0}.$$
Corde fermée, $D=26$ : $\alpha'M^2=4(N-1)$, $N=\tilde N$. $N=0$ : tachyon. $N=1$ : $g_{\mu\nu}$, $B_{\mu\nu}$, $\Phi$.

Les supercordes ($D=10$, projection GSO) n’ont pas de tachyon.

> [!info]- D-branes
> Lieux où les cordes ouvertes aboutissent (conditions de Dirichlet). $N$ branes coïncidentes portent une théorie de jauge $U(N)$.

# 2. Dualités

> [!success] Définition
> Deux descriptions différentes du **même** système quantique.

| dualité | échange |
|---|---|
| électrique–magnétique, $eg=2\pi n$ | couplage faible $\leftrightarrow$ fort |
| Montonen–Olive ($\mathcal N=4$), $SL(2,\mathbb Z)$ | $\tau=\frac\theta{2\pi}+\frac{4\pi i}{g^2}$ (et groupe de Langlands dual) |
| Seiberg ($\mathcal N=1$) | deux théories de jauge, même physique infrarouge |
| T | $R\leftrightarrow\alpha'/R$, moment $\leftrightarrow$ enroulement |
| S | $g_s\leftrightarrow1/g_s$ |
| miroir | deux Calabi–Yau |

> [!info]- T-dualité sur le spectre (corde bosonique fermée)
> $$M^2=\frac{n^2}{R^2}+\frac{w^2R^2}{\alpha'^2}+\frac2{\alpha'}(N+\tilde N-2),\qquad N-\tilde N+nw=0,$$
> invariant par $R\to\alpha'/R$, $n\leftrightarrow w$.

Réseau complet : [[06-theorie-M]] §4.

# 3. Holographie

La borne $S\le A/4G$ suggère que la gravité dans un volume est codée sur son bord.

> [!success] Dictionnaire AdS/CFT (GKPW)
> $$Z_{\text{grav}}\big[\phi\to\phi_0\big]=\Big\langle e^{\int\phi_0\,\mathcal O}\Big\rangle_{CFT}.$$

| volume AdS$_{d+1}$ | bord CFT$_d$ |
|---|---|
| champ $\phi$ de masse $m$ | opérateur de dimension $\Delta$, $\Delta(\Delta-d)=m^2L^2$ |
| champ de jauge | courant conservé |
| graviton | tenseur $T_{\mu\nu}$ |
| trou noir | état thermique |
| coordonnée radiale | échelle d’énergie ([[16-rg-flow]]) |

> [!info]- AdS$_5\times S^5$
> $g_{YM}^2=4\pi g_s$, $\lambda=g_{YM}^2N=L^4/\alpha'^2$. Gravité classique valable pour $N\gg1$ **et** $\lambda\gg1$. Symétries : $PSU(2,2|4)$, un [[02-supergroupes|supergroupe]].

> [!info]- AdS$_3$
> Brown–Henneaux : $c=\dfrac{3L}{2G}$.

> [!warning] AdS n’est pas notre univers
> Notre expansion s’approche de de Sitter ; l’holographie pour $\Lambda>0$ est ouverte.
