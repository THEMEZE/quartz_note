---
title: "TQC II-b — Le champ électromagnétique et Gupta–Bleuler"
tags: [tqc, maxwell, jauge, photon]
---
Retour : [[tqc-index|sommaire TQC]]. Précédent : [[tqc-2-klein-gordon]]. Suite : [[tqc-4-dirac]]. Voir aussi [[03-champ-electromagnetique]].

## Maxwell et invariance de jauge

$F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu$ contient $\nabla\cdot\mathbf B=0$ et Faraday ; les équations avec sources s'écrivent $\partial_\mu F^{\mu\nu}=J^\nu$. Invariance : $A_\mu\to A_\mu+\partial_\mu\theta$. En jauge de Lorenz $\partial\cdot A=0$ : $\Box A^\mu=J^\mu$.

### II-20 · Propagateur retardé et potentiels retardés

> [!success]- Démonstration
> $\Box G=\delta^4$ donne $-k^2G(k)=1$, soit $G(k)=-1/k^2$. La causalité ($G=0$ pour $t<0$) impose de placer **les deux** pôles sous l'axe : $k^0=\pm|\mathbf k|-i\varepsilon$. Pour $t>0$, les deux résidus donnent
> $$
> G(t,\mathbf k)=\int\frac{dk^0}{2\pi}\frac{-e^{-ik^0t}}{(k^0+i\varepsilon)^2-k^2}=\theta(t)\,\frac{\sin kt}{k}.
> $$
> Intégration angulaire ($k=|\mathbf k|$, $r=|\mathbf x|$) :
> $$
> \begin{aligned}G_{\rm ret}&=\int\frac{d^3k}{(2\pi)^3}e^{i\mathbf k\cdot\mathbf x}\frac{\sin kt}{k}\\&=\frac{1}{2\pi^2r}\int_0^\infty\sin kr\,\sin kt\,dk=\frac{\delta(r-t)-\delta(r+t)}{4\pi r}.\end{aligned}
> $$
> Pour $t>0$ il reste $G_{\rm ret}=\delta(r-t)/4\pi r$. L'intégration en $t'$ dans $A=\int G J$ donne les potentiels retardés (avec $c$) :
> $$
> A^\mu(\mathbf x,t)=\frac1{4\pi}\int d^3x'\,\frac{J^\mu(\mathbf x',\,t-r/c)}{r},\qquad r=|\mathbf x-\mathbf x'|.
> $$

**Onde plane** : $A^\mu=\epsilon^\mu e^{-ikx}$ avec $k^2=0$ et $k\cdot\epsilon=0$. Pour $\mathbf k=k\,\mathbf e_z$, la condition donne $\epsilon^0=\epsilon^3$, donc $\epsilon^\mu=\epsilon_\perp^\mu+\alpha k^\mu$ ; le second terme est une pure jauge. Restent **deux** polarisations physiques.

Base : $e(k,0)$ temporel, $e(k,1),e(k,2)$ transverses, $e(k,3)=\mathbf k/|\mathbf k|$ longitudinal.

### II-21 · Orthonormalité et fermeture

> [!success]- Démonstration
> Dans le repère où $\mathbf k\parallel z$, $e^\mu(\lambda)=\delta^\mu_\lambda$. Donc
> $$
> e(\lambda)\cdot e(\sigma)=\eta_{\mu\nu}\delta^\mu_\lambda\delta^\nu_\sigma=\eta_{\lambda\sigma}.
> $$
> Puis $\sum_\lambda e_\mu(\lambda)e_\nu(\lambda)/\eta_{\lambda\lambda}=\sum_\lambda\eta_{\mu\lambda}\eta_{\nu\lambda}\eta_{\lambda\lambda}=\eta_{\mu\nu}$. Les deux relations sont tensorielles (invariantes par rotation), donc vraies dans tout repère. De façon équivalente $\sum_{\lambda\sigma}\eta^{\lambda\sigma}e_\mu(\lambda)e_\nu(\sigma)=\eta_{\mu\nu}$.

## Lagrangien avec terme de fixation de jauge

$$
\mathcal L=-\tfrac14F_{\mu\nu}F^{\mu\nu}-\tfrac\lambda2(\partial\cdot A)^2-J\cdot A,\qquad\frac{\partial\mathcal L}{\partial\,\partial_\beta A_\alpha}=F^{\alpha\beta}-\lambda\,\eta^{\alpha\beta}\,\partial\cdot A .
$$

### II-22 · Équations du mouvement

> [!success]- Démonstration
> Euler–Lagrange : $\partial_\beta\big(F^{\alpha\beta}-\lambda\eta^{\alpha\beta}\partial\cdot A\big)=-J^\alpha$, avec $\partial_\beta F^{\alpha\beta}=\partial^\alpha(\partial\cdot A)-\Box A^\alpha$. D'où
> $$
> \Box A^\alpha+(\lambda-1)\,\partial^\alpha(\partial\cdot A)=J^\alpha .
> $$
> Les équations de Maxwell telles quelles correspondent à $\lambda=0$. Pour $\lambda=1$ (jauge de Feynman) on obtient $\Box A=J$, qui n'équivaut à Maxwell **que** si l'on impose en plus $\partial\cdot A=0$.

> [!warning] Coquille du polycopié
> Le polycopié écrit que Maxwell est retrouvé pour $\lambda=1$. Au sens strict c'est $\lambda=0$ ; $\lambda=1$ demande la condition subsidiaire.

### II-23 · Tenseur impulsion-énergie

Noether ($\lambda=0$, sans source) donne $T^{\mu\nu}=-F^{\mu\alpha}\partial^\nu A_\alpha+\tfrac14\eta^{\mu\nu}F^2$, conservé mais non invariant de jauge. On ajoute $F^{\mu\alpha}\partial_\alpha A^\nu=\partial_\alpha(F^{\mu\alpha}A^\nu)$, de divergence identiquement nulle :
$$
T^{\mu\nu}=-F^{\mu\alpha}F^\nu{}_\alpha+\tfrac14\eta^{\mu\nu}F^2 .
$$

> [!success]- Démonstration
> Avec $F^{0i}=-E^i$, $F^{ij}=-\epsilon_{ijk}B^k$, $F^2=2(\mathbf B^2-\mathbf E^2)$ :
> $$
> T^{00}=\mathbf E^2+\tfrac12(\mathbf B^2-\mathbf E^2)=\tfrac12(\mathbf E^2+\mathbf B^2).
> $$
> $$
> T^{0i}=-F^{0j}F^i{}_j=E^j\,\epsilon_{ijk}B^k=(\mathbf E\wedge\mathbf B)^i .
> $$
> En unités SI : $\tfrac{\varepsilon_0}2E^2+B^2/2\mu_0$ et le vecteur de Poynting $\mathbf E\wedge\mathbf B/\mu_0$.

## Quantification à la Gupta–Bleuler

Avec $-\frac14F^2$ seul, $\Pi^0=0$ : impossible d'imposer un commutateur à $A^0$. On quantifie donc $\lambda=1$, avec $\Pi^\alpha=F^{\alpha0}-\eta^{\alpha0}\partial\cdot A$ et

$$
[A^\mu(\mathbf x,t),\Pi^\nu(\mathbf y,t)]=i\,\eta^{\mu\nu}\delta^3(\mathbf x-\mathbf y).
$$

### II-24 · Commutateur avec la dérivée temporelle

> [!success]- Démonstration
> $\Pi^0=-\dot A^0-\nabla\cdot\mathbf A$ et $\Pi^i=-\dot A^i-\partial_iA^0$, c'est-à-dire $\Pi^\nu=-\dot A^\nu+{}$(dérivées spatiales des $A$). À temps égaux les $A$ commutent entre eux, donc aussi avec leurs dérivées spatiales :
> $$
> [A^\mu(\mathbf x,t),\dot A^\nu(\mathbf y,t)]=-i\,\eta^{\mu\nu}\delta^3(\mathbf x-\mathbf y).
> $$

$$
A_\mu(x)=\int\tilde{dk}\sum_{\lambda=0}^3\big[a(k,\lambda)\,e_\mu(k,\lambda)\,e^{-ikx}+\text{h.c.}\big],\qquad\omega_k=|\mathbf k|.
$$

### II-25 · Relations de commutation des modes

> [!success]- Démonstration
> Supposons $[a(k,\alpha),a^\dagger(p,\beta)]=-\eta_{\alpha\beta}(2\pi)^32\omega_k\delta^3(\mathbf k-\mathbf p)$. Alors, à temps égaux,
> $$
> [A_\mu(x),\dot A_\nu(y)]=-\int\tilde{dk}\,i\omega_k\sum_{\alpha\beta}\eta_{\alpha\beta}e_\mu(\alpha)e_\nu(\beta)\big(e^{i\mathbf k\cdot\mathbf r}+e^{-i\mathbf k\cdot\mathbf r}\big).
> $$
> La fermeture (II-21) remplace la somme par $\eta_{\mu\nu}$ et l'intégrale vaut $\delta^3(\mathbf r)$ :
> $$
> [A_\mu,\dot A_\nu]=-i\,\eta_{\mu\nu}\,\delta^3(\mathbf x-\mathbf y).
> $$

**Métrique indéfinie.** $\|a^\dagger(k,0)|0\rangle\|^2=-(2\pi)^32\omega_k\delta^3(0)<0$. On sélectionne les états physiques par $\partial\cdot A^{(+)}|\psi\rangle=0$, soit $[a(k,0)-a(k,3)]|\psi\rangle=0$ : les quanta temporels et longitudinaux se compensent (norme, énergie) et seules les polarisations transverses sont observables.

### II-26 · Propagateur du photon

> [!success]- Démonstration
> $\langle0|A_\mu(x)A_\nu(y)|0\rangle=-\int\tilde{dk}\sum\eta_{\alpha\beta}e_\mu(\alpha)e_\nu(\beta)e^{-ik(x-y)}=-\eta_{\mu\nu}\int\tilde{dk}\,e^{-ik(x-y)}$. Le même calcul que II-18 (avec $m=0$) donne $G_F=i\int\tilde{dk}[\theta\,e^{-ik(x-y)}+\theta\,e^{ik(x-y)}]$, d'où
> $$
> \langle0|T\{A_\mu(x)A_\nu(y)\}|0\rangle=i\,\eta_{\mu\nu}\,G_F(x-y)=\int\frac{d^4k}{(2\pi)^4}\frac{-i\,\eta_{\mu\nu}}{k^2+i\varepsilon}\,e^{-ik(x-y)}.
> $$

