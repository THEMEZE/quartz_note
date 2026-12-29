---
title: "3. Le champ électromagnétique quantifié"
tags: [qed, maxwell, jauge, photon]
---

## 3.1 Lagrangien de Maxwell
$F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu$, $\ \mathcal L=-\frac14F_{\mu\nu}F^{\mu\nu}-J_\mu A^\mu$.

Comme $\partial\mathcal L/\partial(\partial_\mu A_\nu)=-F^{\mu\nu}$, Euler-Lagrange donne $\boxed{\partial_\mu F^{\mu\nu}=J^\nu}$. Les deux autres équations sont l'identité $\partial_{[\lambda}F_{\mu\nu]}=0$. L'antisymétrie impose $\partial_\nu J^\nu=0$.

**Invariance de jauge** : $A_\mu\to A_\mu+\partial_\mu\chi$ laisse $F$ invariant ; le terme source change d'une divergence si le courant est conservé.

## 3.2 Tenseur énergie-impulsion
Le tenseur canonique n'est ni symétrique ni invariant de jauge. En lui ajoutant $\partial_\lambda(F^{\mu\lambda}A^\nu)$, de divergence identiquement nulle :

$$
\Theta^{\mu\nu}=F^{\mu\lambda}F_\lambda{}^{\nu}+\tfrac14\eta^{\mu\nu}F^2,\qquad\Theta^\mu{}_\mu=0,
$$

$$
u=\Theta^{00}=\frac{E^2+B^2}2,\qquad\mathbf S=\mathbf E\times\mathbf B,\qquad\partial_\mu\Theta^{\mu\nu}=-F^{\nu\lambda}J_\lambda.
$$

La trace nulle donne pour un rayonnement isotrope $P=u/3$.

## 3.3 Quantification en jauge de Coulomb
$\nabla\cdot\mathbf A=0$, sans sources $A^0=0$. Il reste **deux** degrés de liberté :

$$
\mathbf A(x)=\int\frac{d^3k}{(2\pi)^3\sqrt{2\omega_k}}\sum_{\lambda=1,2}\left(\boldsymbol\varepsilon_{\mathbf k\lambda}a_{\mathbf k\lambda}e^{-ik\cdot x}+\text{h.c.}\right),\quad\mathbf k\cdot\boldsymbol\varepsilon=0.
$$

$$
\sum_\lambda\varepsilon^i_\lambda\varepsilon^{j*}_\lambda=\delta^{ij}-\hat k^i\hat k^j,\qquad[A^i(\mathbf x),-E^j(\mathbf y)]=i\,\delta^{ij}_\perp(\mathbf x-\mathbf y).
$$

Le commutateur est **transverse** : un $\delta^{ij}\delta^3$ serait incompatible avec la contrainte.

$$
H=\sum\int\omega_k\,a^\dagger a,\qquad\mathbf P=\sum\int\mathbf k\,a^\dagger a.
$$

Un photon porte donc $E=\hbar\omega$ et $\mathbf p=\hbar\mathbf k$, de masse nulle.

## 3.4 Quantification covariante (Gupta-Bleuler)
En jauge de Feynman, $\mathcal L=-\frac12\partial_\mu A_\nu\partial^\mu A^\nu$ (à une divergence près), et $[a_\mu,a^\dagger_\nu]=-\eta_{\mu\nu}(2\pi)^3\delta^3$. Le mode temporel a une norme négative. On sélectionne les états physiques par

$$
\partial_\mu A^{\mu(+)}|\psi\rangle=0\;\Longleftrightarrow\;k^\mu a_\mu|\psi\rangle=0.
$$

Pour $k=\omega(1,0,0,1)$ : $(a_0-a_3)|\psi\rangle=0$ (indices en haut). Les excitations temporelles et longitudinales n'apparaissent que dans des combinaisons de norme nulle : normes positives ou nulles, et les observables ne voient que les deux polarisations transverses.

**Propagateur** :

$$
\boxed{D_F^{\mu\nu}(k)=\frac{-i}{k^2+i\epsilon}\left[\eta^{\mu\nu}-(1-\xi)\frac{k^\mu k^\nu}{k^2}\right]}
$$

**Preuve.** Avec le terme $-\frac1{2\xi}(\partial\cdot A)^2$, l'action s'écrit $\frac12\int A_\mu(-k^2\eta^{\mu\nu}+(1-1/\xi)k^\mu k^\nu)A_\nu$. On inverse sur l'ansatz $a\,\eta_{\nu\rho}+b\,k_\nu k_\rho$ : $a=-1/k^2$, $b=(1-\xi)/k^4$. $\blacksquare$

## 3.5 Casimir entre deux plaques
Deux plaques conductrices distantes de $d$ : deux polarisations par mode, une seule pour $n=0$. La régularisation dimensionnelle de $\frac12\sum\omega$ donne

$$
\frac{E}{A}=-\frac{\pi^2\hbar c}{720\,d^3},\qquad\boxed{\frac FA=-\frac{\pi^2\hbar c}{240\,d^4}}
$$

**Étapes.** $\int\frac{d^2k}{(2\pi)^2}\sqrt{k^2+m_n^2}=-\frac{m_n^3}{6\pi}$ avec $m_n=n\pi/d$, puis $\sum_{n\ge1}n^3\to\zeta(-3)=1/120$. $\blacksquare$

**Suite** : [[04-dirac-qed]]
