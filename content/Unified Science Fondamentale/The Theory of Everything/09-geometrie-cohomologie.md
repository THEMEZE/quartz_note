---
title: "Formes, connexions, courbure, cohomologie"
tags: [Science, géométrie]
---

# 1. Formes différentielles

$\Omega^p(M)$ : champs de formes $p$-linéaires alternées. $\alpha\wedge\beta=(-1)^{pq}\beta\wedge\alpha$.
$$d(\alpha\wedge\beta)=d\alpha\wedge\beta+(-1)^p\alpha\wedge d\beta,\qquad d^2=0,\qquad\mathcal L_X=d\iota_X+\iota_Xd.$$
$$d\alpha(X,Y)=X\alpha(Y)-Y\alpha(X)-\alpha([X,Y]).$$

> [!info]- $d^2=0$
> $d^2f=\partial_\mu\partial_\nu f\,dx^\mu\wedge dx^\nu=0$ : symétrique contracté avec antisymétrique.

> [!info]- Stokes et pullback
> $\int_Md\alpha=\int_{\partial M}\alpha$, $\;f^*(\alpha\wedge\beta)=f^*\alpha\wedge f^*\beta$, $\;f^*d=df^*$.

# 2. Trois dérivées

| objet | agit sur | définition |
|---|---|---|
| $d$ | formes | ne demande aucune structure |
| $\nabla$ | sections, tenseurs | demande une connexion |
| $D=d+A$ | formes à valeurs dans un fibré | extérieure **et** covariante |

# 3. Connexion et courbure

Fibré principal $G\to P\to M$. Localement $A\in\Omega^1(U,\mathfrak g)$ et, pour un changement de jauge $g:U\to G$,
$$A'=gAg^{-1}-dg\,g^{-1},\qquad F=dA+A\wedge A,\qquad F'=gFg^{-1},\qquad DF=0.$$

> [!success] Sens géométrique
> La courbure mesure la non-intégrabilité de la distribution horizontale, donc l’holonomie infinitésimale. $F=0$ $\Rightarrow$ localement $A$ est pure jauge.

> [!info]- Sur le fibré tangent
> $T(X,Y)=\nabla_XY-\nabla_YX-[X,Y]$, $R(X,Y)=[\nabla_X,\nabla_Y]-\nabla_{[X,Y]}$. En repère mobile :
> $$T^a=de^a+\omega^a{}_b\wedge e^b,\qquad R^a{}_b=d\omega^a{}_b+\omega^a{}_c\wedge\omega^c{}_b,$$
> $$DT^a=R^a{}_b\wedge e^b,\qquad DR^a{}_b=0.$$

# 4. Cohomologie

> [!success] De Rham
> $$H^p_{dR}(M)=\frac{\ker d:\Omega^p\to\Omega^{p+1}}{\mathrm{Im}\,d:\Omega^{p-1}\to\Omega^p}.$$
> Lemme de Poincaré : sur un ouvert étoilé, fermé $\Rightarrow$ exact ($p\ge1$). Théorème de de Rham : $H^p_{dR}(M)\simeq H^p(M;\mathbb R)$.

> [!example]- Le cercle
> $d\theta$ est fermée, non exacte ($\oint d\theta=2\pi$) : $H^1(S^1)=\mathbb R$.

> [!info]- Physique
> - **Aharonov–Bohm** : $F=0$ hors du solénoïde, mais $\oint A\neq0$. L’observable est l’holonomie $e^{iq\oint A/\hbar}$.
> - **Monopôle de Dirac** : $c_1=\frac1{2\pi}\int_{S^2}F\in\mathbb Z$ (ici $F$ inclut la charge), d’où la quantification $qg\in 2\pi\hbar\,\mathbb Z$ en unités de Heaviside–Lorentz.
> - **Chern–Weil** : $\mathrm{tr}(F^k)$ est fermée et sa classe ne dépend pas de la connexion.
> - **Chern–Simons** : $\mathrm{tr}(F\wedge F)=d\,\mathrm{tr}\big(A\,dA+\tfrac23A^3\big)$.

> [!info]- Autres cohomologies
> Algèbres de Lie (Chevalley–Eilenberg : extensions centrales en $H^2$), BRST (les observables physiques sont en degré fantôme $0$, voir [[12-theorie-champs]]), 4-cocycle de la [[06-theorie-M|théorie M]].

# 5. Tableau des théories de jauge

| | Maxwell | Yang–Mills | Gravité |
|---|---|---|---|
| groupe | $U(1)$ | $SU(N)$ | $SO(1,3)$ local, difféomorphismes |
| potentiel | $A$ | $A^aT_a$ | $\Gamma$ ou $(e,\omega)$ |
| champ | $F=dA$ | $dA+A^2$ | $R$ |
| Bianchi | $dF=0$ | $DF=0$ | $\nabla_{[\lambda}R_{\mu\nu]\rho\sigma}=0$ |
| dynamique | $d{\star}F={\star}J$ | $D{\star}F={\star}J$ | $G_{\mu\nu}=8\pi G\,T_{\mu\nu}$ |
| quantum | photon, $h=\pm1$ | gluons $N^2-1$, $h=\pm1$ | graviton (non détecté), $h=\pm2$ |
| auto-interaction | non (classiquement) | oui | oui |
| portée | infinie | **confinement** pour QCD | infinie |

> [!warning] L’analogie a des limites
> L’action d’Einstein est **linéaire** en la courbure, celle de Yang–Mills **quadratique**.
