---
title: "1. La corde quantique"
tags: [qed, corde, quantification]
---

La corde est le plus simple des champs : une infinité d'oscillateurs. Tout ce qui suit la généralise.

## 1.1 De la chaîne à la corde
$N$ masses $m$ espacées de $a$, ressorts $K$, déplacements $\phi_n$ :

$$
L=\sum_n\left[\tfrac m2\dot\phi_n^2-\tfrac K2(\phi_{n+1}-\phi_n)^2\right].
$$

Limite $a\to0$ avec $\mu=m/a$ et $T=Ka$ fixés : $\sum_n a\to\int dx$ et $(\phi_{n+1}-\phi_n)/a\to\partial_x\phi$, d'où

$$
S[\phi]=\int dt\int_0^\ell dx\,\mathcal L,\qquad \mathcal L=\frac\mu2(\partial_t\phi)^2-\frac T2(\partial_x\phi)^2 .
$$

## 1.2 Équation du mouvement
On impose $\delta S=0$ avec $\delta\phi=0$ aux bords temporels et $\phi(0)=\phi(\ell)=0$ :

$$
\delta S=\int dt\,dx\,[\mu\,\partial_t\phi\,\partial_t\delta\phi-T\,\partial_x\phi\,\partial_x\delta\phi]=-\int dt\,dx\,[\mu\,\partial_t^2\phi-T\,\partial_x^2\phi]\,\delta\phi .
$$

$\delta\phi$ étant arbitraire :

$$
\boxed{\partial_t^2\phi=v^2\partial_x^2\phi},\qquad v=\sqrt{T/\mu}.
$$

## 1.3 Modes normaux
$u_n(x)=\sqrt{2/\ell}\,\sin k_nx$, $k_n=n\pi/\ell$, base orthonormée. On pose $\phi=\sum_{n\ge1}q_n(t)u_n(x)$. L'orthonormalité (et une intégration par parties pour le terme en $\partial_x$) donne

$$
L=\sum_n\left[\frac\mu2\dot q_n^2-\frac\mu2\omega_n^2q_n^2\right],\qquad\omega_n=vk_n .
$$

Les modes sont **découplés**.

## 1.4 Quantification canonique
$p_n=\mu\dot q_n$, $[\hat q_n,\hat p_m]=i\hbar\delta_{nm}$. On définit

$$
\hat a_n=\sqrt{\frac{\mu\omega_n}{2\hbar}}\left(\hat q_n+\frac{i\hat p_n}{\mu\omega_n}\right).
$$

Alors $[\hat a_n,\hat a_m^\dagger]=\frac{-i}{2\hbar}[\hat q_n,\hat p_m]+\frac{i}{2\hbar}[\hat p_n,\hat q_m]=\delta_{nm}$, et en développant $\hat a_n^\dagger\hat a_n$ :

$$
\boxed{\hat H=\sum_{n\ge1}\hbar\omega_n\left(\hat a_n^\dagger\hat a_n+\tfrac12\right)}
$$

**Spectre.** $\hat N=\hat a^\dagger\hat a$ est positif car $\langle\psi|\hat N|\psi\rangle=\|\hat a\psi\|^2$. Comme $[\hat N,\hat a]=-\hat a$, $\hat a$ abaisse $N$ de 1. La suite doit s'arrêter, donc il existe $\hat a|0\rangle=0$ et $N\in\mathbb N$. Un quantum du mode $n$ est un **phonon**.

Le champ devient un opérateur :

$$
\hat\phi(x,t)=\sum_n\sqrt{\frac{\hbar}{2\mu\omega_n}}\,u_n(x)\left(\hat a_ne^{-i\omega_nt}+\hat a_n^\dagger e^{i\omega_nt}\right).
$$

Avec $\hat\pi=\mu\,\partial_t\hat\phi$, la relation de complétude $\sum_nu_n(x)u_n(y)=\delta(x-y)$ donne

$$
[\hat\phi(x,t),\hat\pi(y,t)]=i\hbar\,\delta(x-y).
$$

## 1.5 Énergie du vide et force de Casimir (1D)
$E_0=\sum_n\hbar\omega_n/2$ diverge. Seules les **différences** sont observables. On régularise par $e^{-\epsilon\omega_n}$ :

$$
E_0(\ell,\epsilon)=\frac\hbar2\sum_n\omega_ne^{-\epsilon\omega_n}=-\frac\hbar2\frac{d}{d\epsilon}\frac{1}{e^{\epsilon\pi v/\ell}-1}.
$$

Avec $1/(e^z-1)=1/z-1/2+z/12+O(z^3)$ :

$$
E_0=\underbrace{\frac{\hbar\ell}{2\pi v\epsilon^2}}_{\propto\,\text{longueur}}-\frac{\hbar\pi v}{24\,\ell}+O(\epsilon^2).
$$

Pour une corde de longueur totale fixée $\Lambda$ coupée en $\ell$ et $\Lambda-\ell$, le terme divergent est constant. Quand $\Lambda\to\infty$ :

$$
\boxed{F=-\frac{dE}{d\ell}=-\frac{\pi\hbar v}{24\,\ell^2}}\quad\text{(attractive)}.
$$

C'est le résultat $\zeta(-1)=-1/12$, obtenu sans prolongement analytique.

> [!info] Ne pas confondre
> La « théorie des cordes » quantifie une corde relativiste dont les coordonnées sont les champs $X^\mu(\sigma,\tau)$. Ici la corde est non relativiste et sert de prototype de champ.

![[modes_corde.gif]]

**Suite** : [[02-lagrangiens-noether]] · **Labo** : [[laboratoires]]
