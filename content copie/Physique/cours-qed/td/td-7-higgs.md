---
title: "TD 7 — Brisure spontanée de symétrie et mécanisme de Higgs"
tags: [td, higgs, goldstone, noether]
---
[[td-index|Sommaire des TD]] · Précédent : [[td-6-tenseur]] · Suivant : [[td-8-corde-casimir]] · Voir [[12-yang-mills-higgs]], [[tqc-8-jauge-higgs]]

$\varphi=\varphi_1+i\varphi_2$, $\mathcal L=\tfrac12\partial_\mu\varphi\,\partial^\mu\varphi^*-V(|\varphi|^2)$. (Unités SI, $x^0=ct$.)

![[mexicain.png]]

## A · Champ libre, $V=k^2|\varphi|^2/2$

> [!success]- Solution
> **1.** $\mathcal L=\sum_i\tfrac12(\partial\varphi_i)^2-\tfrac12k^2\varphi_i^2$, d'où $(\Box+k^2)\varphi_i=0$.
>
> **2.** En variant $\varphi^*$ indépendamment : $\partial_\mu(\tfrac12\partial^\mu\varphi)=-\tfrac12k^2\varphi$, soit $(\Box+k^2)\varphi=0$ : les deux équations réelles réunies.
>
> **3.** $\pi_i=\partial_t\varphi_i/c^2$ et
> $$
> \mathcal H=\sum_{i=1,2}\left[\frac{c^2\pi_i^2}{2}+\frac{(\nabla\varphi_i)^2}{2}+\frac{k^2\varphi_i^2}{2}\right]\ge0 .
> $$
> **4.** Minimum unique $\varphi=0$, non dégénéré.
>
> **5.** $E^2=p^2c^2+\hbar^2k^2c^2$, donc $m=\hbar k/c$.

## B · Le chapeau mexicain, $V=\tfrac12(-K^2|\varphi|^2+\lambda|\varphi|^4)$

> [!success]- Solution 1–3
> **1.** Sans $\lambda$, $V\to-\infty$ : énergie non bornée, pas d'état fondamental.
>
> **2.** $\Box\varphi-K^2\varphi+2\lambda|\varphi|^2\varphi=0$.
>
> **3.** Mêmes moments ; $\mathcal H=\sum_i\tfrac12\left[c^2\pi_i^2+(\nabla\varphi_i)^2\right]+V$.

> [!success]- Solution 4 : vide dégénéré
> Les termes cinétiques et de gradient sont positifs, on minimise $V$ à champ constant : $dV/d|\varphi|^2=0$ donne $|\varphi|^2=a^2=K^2/2\lambda$. Les vides $ae^{i\theta}$ forment un **cercle**, orbite de la symétrie $U(1)$ de $\mathcal L$. Chaque vide la brise : symétrie *spontanément* brisée.

> [!success]- Solution 5 : spectre
> Avec $\varphi=a+\psi_1+i\psi_2$ et $K^2=2\lambda a^2$, $V=\tfrac\lambda2\left[(|\varphi|^2-a^2)^2-a^4\right]$, donc
> $$
> \mathcal L=\tfrac12(\partial\psi_1)^2+\tfrac12(\partial\psi_2)^2-\frac\lambda2\left(2a\psi_1+\psi_1^2+\psi_2^2\right)^2+\frac{\lambda a^4}{2}.
> $$
> Partie quadratique : $-2\lambda a^2\psi_1^2$. Ainsi
> $$
> m_1=\frac{\hbar}{c}\,2a\sqrt\lambda=\frac{\hbar\sqrt2\,K}{c},\qquad m_2=0 .
> $$
> $\psi_2$, excitation le long de la vallée, est le **boson de Goldstone**.

## C · Couplage électromagnétique, $D_\mu=\partial_\mu+i\gamma A_\mu$

> [!success]- Solution 1 : analyse dimensionnelle
> $[\gamma A]=$ m⁻¹, $[K]=$ m⁻¹, $[\varphi]^2=$ J/m, $[\lambda]=$ (J·m)⁻¹. D'où une charge $q=\hbar\gamma$ (on a $D=\partial+iqA/\hbar$) et une masse $\hbar K/c$, à une fonction près des nombres sans dimension $\lambda\hbar c$ et $\mu_0c\,q^2/\hbar$.

> [!success]- Solution 2 : invariance de jauge
> $\varphi'=e^{i\gamma\Lambda}\varphi$, $A'=A-\partial\Lambda$ :
> $$
> D'_\mu\varphi'=e^{i\gamma\Lambda}\left(\partial_\mu+i\gamma\,\partial_\mu\Lambda+i\gamma A_\mu-i\gamma\,\partial_\mu\Lambda\right)\varphi=e^{i\gamma\Lambda}D_\mu\varphi .
> $$
> $|D\varphi|^2$, $|\varphi|$ et $F$ sont invariants.

> [!success]- Solution 3, 4 : équations et courant
> En variant $\varphi^*$ : $D_\mu D^\mu\varphi-K^2\varphi+2\lambda|\varphi|^2\varphi=0$. En variant $A_\nu$ : $-\partial_\mu F^{\mu\nu}/\mu_0=\tfrac{i\gamma}{2}\left[\varphi(D^\nu\varphi)^*-\varphi^*D^\nu\varphi\right]=-j^\nu$, soit
> $$
> \partial_\mu F^{\mu\nu}=\mu_0j^\nu,\qquad j^\nu=\gamma\,\frac{\varphi(D^\nu\varphi)^*-\varphi^*D^\nu\varphi}{2i}.
> $$
> $j$ est le courant électrique. L'antisymétrie de $F$ donne $\partial_\nu j^\nu=0$, d'où la charge conservée $Q=\int j^0\,d^3x/c$.

> [!success]- Solution 5 : jauge unitaire
> Là où $\varphi=\rho e^{i\theta}\neq0$, on prend $\Lambda=-\theta/\gamma$ : $\varphi=\rho\ge0$. Alors
> $$
> D_\mu D^\mu\rho=\Box\rho-\gamma^2A^2\rho+i\gamma\left[\partial_\mu(A^\mu\rho)+A^\mu\partial_\mu\rho\right].
> $$
> Partie réelle : $\Box\rho-\gamma^2A^2\rho-K^2\rho+2\lambda\rho^3=0$. Partie imaginaire, multipliée par $\rho$ : $\partial_\mu(\gamma\rho^2A^\mu)=0$. Enfin $j^\nu=-\gamma^2\rho^2A^\nu$, donc
> $$
> \Box A^\nu-\partial^\nu\partial_\mu A^\mu+\mu_0\gamma^2\rho^2A^\nu=0 .
> $$

> [!success]- Solution 6 : le photon devient massif
> $\rho=a$, $A=0$ résout le système. En gelant $\rho=a$ : $\partial\cdot A=0$ et $(\Box+\mu_0\gamma^2a^2)A^\nu=0$, soit Proca ([[td-5-proca]]) avec
> $$
> \Lambda^{-2}=\mu_0\gamma^2a^2,\qquad m_p=\frac{\hbar}{c}\sqrt{\mu_0}\,|\gamma|\,a .
> $$
> **Comptage.** Avant : $2$ (scalaire complexe) $+\,2$ (photon sans masse). Après : $3$ (vecteur massif) $+\,1$ (Higgs). Le Goldstone est devenu la polarisation longitudinale. C'est la supraconductivité (Meissner, longueur de London $\Lambda$) et, en $SU(2)\times U(1)$, la masse des $W$ et $Z$.

## D · Théorème de Noether

> [!success]- Solution
> **1a.** $\partial_\mu\dfrac{\partial\mathcal L}{\partial(\partial_\mu\varphi)}=\dfrac{\partial\mathcal L}{\partial\varphi}$ et sa conjuguée.
>
> **1b.** $\delta\mathcal L=\dfrac{\partial\mathcal L}{\partial\varphi}\delta\varphi+\dfrac{\partial\mathcal L}{\partial(\partial_\mu\varphi)}\partial_\mu\delta\varphi+\text{c.c.}$ ; on remplace le premier coefficient par la divergence (équation du mouvement) :
> $$
> \delta\mathcal L=\partial_\mu\left[\frac{\partial\mathcal L}{\partial(\partial_\mu\varphi)}\delta\varphi+\frac{\partial\mathcal L}{\partial(\partial_\mu\varphi^*)}\delta\varphi^*\right].
> $$
> **1c.** $\delta\varphi=i\epsilon\varphi$ et $\delta\mathcal L=0$ donnent $\partial_\mu J^\mu=0$, $J^\mu=i\left[\dfrac{\partial\mathcal L}{\partial(\partial_\mu\varphi)}\varphi-\dfrac{\partial\mathcal L}{\partial(\partial_\mu\varphi^*)}\varphi^*\right]$.
>
> **2.** Les trois lagrangiens ne contiennent que $|\varphi|^2$ et $(D\varphi)^*(D\varphi)$, avec $D\varphi\to e^{i\epsilon}D\varphi$ à $A$ fixé. Pour les deux premiers, $J^\mu=\tfrac i2(\varphi\,\partial^\mu\varphi^*-\varphi^*\partial^\mu\varphi)$ ; pour le troisième, $\partial\to D$, et $J^\mu=-j^\mu/\gamma$.
>
> Titre de la partie : **à toute symétrie continue correspond un courant conservé** ; l'invariance de phase donne la charge.

