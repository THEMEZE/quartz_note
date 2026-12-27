---
title: "2. Lagrangiens, symétries, Noether"
tags: [qed, lagrangien, noether]
---

## 2.1 Euler-Lagrange pour les champs
$S=\int d^4x\,\mathcal L(\phi_a,\partial_\mu\phi_a)$. Pour une variation nulle au bord,

$$
\delta S=\int d^4x\left[\frac{\partial\mathcal L}{\partial\phi_a}-\partial_\mu\frac{\partial\mathcal L}{\partial(\partial_\mu\phi_a)}\right]\delta\phi_a=0
\;\Rightarrow\;\boxed{\partial_\mu\frac{\partial\mathcal L}{\partial(\partial_\mu\phi_a)}=\frac{\partial\mathcal L}{\partial\phi_a}}
$$

Ajouter $\partial_\mu K^\mu$ à $\mathcal L$ ne change pas les équations.

## 2.2 Théorème de Noether
**Théorème.** Si sous $\phi_a\to\phi_a+\epsilon\,\Delta\phi_a$ on a $\delta\mathcal L=\epsilon\,\partial_\mu K^\mu$, alors

$$
j^\mu=\frac{\partial\mathcal L}{\partial(\partial_\mu\phi_a)}\Delta\phi_a-K^\mu\quad\text{vérifie}\quad\partial_\mu j^\mu=0\ \text{sur les solutions.}
$$

**Preuve.**

$$
\delta\mathcal L=\epsilon\left[\frac{\partial\mathcal L}{\partial\phi_a}\Delta\phi_a+\frac{\partial\mathcal L}{\partial(\partial_\mu\phi_a)}\partial_\mu\Delta\phi_a\right]=\epsilon\,\partial_\mu\left[\frac{\partial\mathcal L}{\partial(\partial_\mu\phi_a)}\Delta\phi_a\right]
$$

par les équations du mouvement. On égale à $\epsilon\,\partial_\mu K^\mu$. $\blacksquare$

Charge conservée : $Q=\int d^3x\,j^0$, car $\dot Q=-\oint\mathbf j\cdot d\mathbf S\to0$.

**Translations.** $\Delta\phi=\partial_\nu\phi$, $K^\mu=\delta^\mu_\nu\mathcal L$ :

$$
T^\mu{}_\nu=\frac{\partial\mathcal L}{\partial(\partial_\mu\phi_a)}\partial_\nu\phi_a-\delta^\mu_\nu\mathcal L,\qquad\partial_\mu T^\mu{}_\nu=0.
$$

$T^{00}$ est la densité d'énergie, $T^{0i}$ la densité d'impulsion. C'est elle qui pousse la [[10-voile-solaire|voile]].

## 2.3 Champ scalaire réel
$\mathcal L=\tfrac12\partial_\mu\phi\,\partial^\mu\phi-\tfrac12m^2\phi^2$ donne $(\Box+m^2)\phi=0$ (Klein-Gordon). Avec $E_p=\sqrt{\mathbf p^2+m^2}$ :

$$
\hat\phi(x)=\int\frac{d^3p}{(2\pi)^3\sqrt{2E_p}}\left(a_{\mathbf p}e^{-ip\cdot x}+a^\dagger_{\mathbf p}e^{ip\cdot x}\right),\quad[a_{\mathbf p},a^\dagger_{\mathbf q}]=(2\pi)^3\delta^3(\mathbf p-\mathbf q).
$$

En reportant dans $H=\int d^3x\,T^{00}$, les termes $aa$ et $a^\dagger a^\dagger$ ont un coefficient $-E_p^2+\mathbf p^2+m^2=0$ :

$$
H=\int\frac{d^3p}{(2\pi)^3}E_p\,a^\dagger_{\mathbf p}a_{\mathbf p}+\text{énergie du vide}.
$$

**Causalité.** $[\phi(x),\phi(y)]=D(x-y)-D(y-x)$ avec $D(x)=\int\frac{d^3p}{(2\pi)^32E_p}e^{-ip\cdot x}$. Pour $x-y$ de genre espace, une transformation de Lorentz propre envoie $x-y$ sur $-(x-y)$ ; $D$ étant invariant, le commutateur s'annule.

## 2.4 Champ complexe et charge
$\mathcal L=\partial_\mu\varphi^*\partial^\mu\varphi-m^2|\varphi|^2$, symétrie $\varphi\to e^{i\alpha}\varphi$ :

$$
j^\mu=i(\varphi^*\partial^\mu\varphi-\varphi\,\partial^\mu\varphi^*)\quad(\text{au signe près}).
$$

Après quantification, $Q=N_{\text{particules}}-N_{\text{antiparticules}}$.

## 2.5 Propagateur de Feynman

$$
D_F(x-y)=\langle0|T\phi(x)\phi(y)|0\rangle=\int\frac{d^4p}{(2\pi)^4}\frac{i\,e^{-ip\cdot(x-y)}}{p^2-m^2+i\epsilon}.
$$

**Preuve.** Les pôles sont en $p^0=\pm(E_p-i\epsilon)$. Pour $x^0>y^0$, on ferme le contour en bas et l'on prend le pôle $+E_p$ : on obtient $D(x-y)$. Pour $x^0<y^0$, on ferme en haut : $D(y-x)$. $\blacksquare$

C'est la fonction de Green : $(\Box+m^2)D_F=-i\,\delta^4$.

**Suite** : [[03-champ-electromagnetique]]
