---
title: "ECQ 3 — Formalisme lagrangien"
tags: [ecq, lagrangien, noether, tenseur]
---
[[ecq-index|Sommaire]] · Précédent : [[ecq-2-rayonnement]] · Suivant : [[ecq-4-quantification]] · Exercices : [[td-6-tenseur]], [[td-5-proca]] · Voir [[02-lagrangiens-noether]]

$$
S=-\sum_am_ac\int ds_a-\frac1c\int J^\mu A_\mu\,d^4X-\frac1{4\mu_0c}\int F_{\mu\nu}F^{\mu\nu}\,d^4X .
$$

## Équations du mouvement

> [!success]- La particule : force de Lorentz
> $\delta S=-\int(p_\mu\,d\delta X^\mu+qA_\mu\,d\delta X^\mu+q\,\partial_\nu A_\mu\,\delta X^\nu dX^\mu)$. Par parties, extrémités fixes :
> $$
> \frac{dp_\mu}{d\tau}=qF_{\mu\nu}U^\nu .
> $$

> [!success]- Le champ : Maxwell
> $\delta(F^2)=4F^{\mu\nu}\partial_\mu\delta A_\nu$. Par parties, $\delta S=\dfrac1c\int\left(-J^\nu+\partial_\mu F^{\mu\nu}/\mu_0\right)\delta A_\nu\,d^4X=0$. Le terme ${}^\star FF$ est une divergence totale $\partial_\mu(2\epsilon^{\mu\nu\lambda\sigma}A_\nu\partial_\lambda A_\sigma)$ : sans effet classique (mais c'est le terme $\theta$ de la théorie quantique). La jauge $A\to A-\partial G$ ajoute à $\mathcal L$ la divergence $\partial_\mu(GJ^\mu)$ : invariance **si et seulement si** $J$ est conservé.

## Impulsion-énergie

$$
T^{\mu\nu}=\frac1{\mu_0}\left[F^{\mu\alpha}F_\alpha{}^\nu+\frac14g^{\mu\nu}F_{\alpha\beta}F^{\alpha\beta}\right],\qquad\partial_\mu T^{\mu\nu}=-F^{\nu\alpha}J_\alpha .
$$

> [!success]- Symétrisation du tenseur canonique
> Noether (translations) : $\Theta^{\mu\nu}=-F^{\mu\alpha}\partial^\nu A_\alpha/\mu_0-g^{\mu\nu}\mathcal L$, ni symétrique ni invariant de jauge. Dans le vide on ajoute $\partial_\alpha(F^{\mu\alpha}A^\nu)/\mu_0=F^{\mu\alpha}\partial_\alpha A^\nu/\mu_0$, de divergence identiquement nulle ($F^{\mu\alpha}$ antisymétrique) et de charges inchangées : on obtient $T^{\mu\nu}$.

> [!success]- Conservation
> $$
> \mu_0\,\partial_\mu T^{\mu\nu}=(\partial_\mu F^{\mu\alpha})F_\alpha{}^\nu+\tfrac12F_{\mu\alpha}\left(\partial^\mu F^{\alpha\nu}+\partial^\alpha F^{\nu\mu}+\partial^\nu F^{\mu\alpha}\right).
> $$
> La parenthèse est nulle (équations homogènes), le premier terme vaut $-\mu_0F^{\nu\alpha}J_\alpha$. Pour les particules, $T^{\mu\nu}_{\rm part}=\sum m\int d\tau\,U^\mu U^\nu\delta^4$ vérifie $\partial_\mu T^{\mu\nu}_{\rm part}=+F^{\nu\alpha}J_\alpha$ : le **total** est conservé.

> [!success]- Composantes
> $$
> T^{00}=u=\frac{\varepsilon_0}{2}(E^2+c^2B^2),\qquad cT^{0i}=S_i=\frac{(\vec E\wedge\vec B)_i}{\mu_0},\qquad T^{ij}=-T^{(M)}_{ij}.
> $$
> La composante $\nu=0$ est le théorème de Poynting $\partial_tu+\nabla\cdot\vec S=-\vec J\cdot\vec E$. La trace $T^\mu{}_\mu=0$ : invariance conforme, photon sans masse.

