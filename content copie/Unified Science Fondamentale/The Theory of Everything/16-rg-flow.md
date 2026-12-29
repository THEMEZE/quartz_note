---
title: "Groupe de renormalisation"
tags: [Science, QFT, RG]
---

# 1. Idée de Wilson

Séparer $\phi=\phi_<+\phi_>$ avec une coupure $\Lambda$, intégrer les modes rapides :
$$e^{-S_{\Lambda'}[\phi_<]}=\int\mathcal D\phi_>\,e^{-S_\Lambda[\phi_<+\phi_>]},$$
puis redimensionner. On obtient un **flot** dans l’espace des théories.

$$\mu\frac{dg_i}{d\mu}=\beta_i(g),\qquad\beta(g^*)=0\ \text{: point fixe (invariance d’échelle)}.$$

| perturbation d’un point fixe | dimension $\Delta$ | vers l’infrarouge |
|---|---|---|
| pertinente | $\Delta<d$ | grandit |
| marginale | $\Delta=d$ | dépend des boucles |
| non pertinente | $\Delta>d$ | disparaît |

# 2. Fonctions bêta à une boucle

> [!example]- Résultats
> - $\phi^4$ ($\mathcal L\supset-\frac\lambda{4!}\phi^4$) : $\beta_\lambda=\dfrac{3\lambda^2}{16\pi^2}$.
> - QED (un fermion de Dirac) : $\beta_e=\dfrac{e^3}{12\pi^2}$.
> - QCD : $\beta_g=-\dfrac{g^3}{16\pi^2}\Big(11-\dfrac23n_f\Big)$ : **liberté asymptotique** si $n_f\le16$ (Gross, Wilczek, Politzer, 1973).
> - Wilson–Fisher en $d=4-\epsilon$ : $\beta=-\epsilon\lambda+\dfrac{3\lambda^2}{16\pi^2}$, $\lambda^*=\dfrac{16\pi^2\epsilon}3$.

# 3. Callan–Symanzik

$$\Big(\mu\partial_\mu+\beta\,\partial_g+n\,\gamma\Big)G^{(n)}=0.$$

> [!success] Irréversibilité
> $c$-théorème de Zamolodchikov ($d=2$) : $c_{UV}\ge c_{IR}$ pour un flot unitaire. $a$-théorème en $d=4$ (Komargodski–Schwimmer, 2011).

> [!info]- Liens
> La non-renormalisabilité de la gravité ([[05-gravitation-quantique]]) : $G$ a une dimension négative. La sûreté asymptotique cherche $g^*\neq0$. En [[17-cordes-dualites-holographie|holographie]], l’échelle devient la coordonnée radiale.
