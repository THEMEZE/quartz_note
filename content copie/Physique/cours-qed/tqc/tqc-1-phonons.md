---
title: "TQC I — Des phonons aux pions : le champ scalaire"
tags: [tqc, phonons, quantification]
---
Retour : [[tqc-index|sommaire TQC]]. Précédent : [[tqc-0-mecanique]]. Suite : [[tqc-2-klein-gordon]]. Voir aussi [[01-corde-quantique]].

## La chaîne d'atomes

Atomes de masse $m$ aux sites $x_n=na$, ressorts de raideur $K$, élongations longitudinales $\varphi_n$, $\omega_0^2=K/m$.

### I-1 · Lagrangien, équations, relation de dispersion

> [!success]- Démonstration
> Le ressort $(n,n+1)$ est allongé de $\varphi_{n+1}-\varphi_n$ :
> $$
> L=\sum_n\tfrac12m\dot\varphi_n^2-\sum_n\tfrac12K(\varphi_{n+1}-\varphi_n)^2 .
> $$
> $\varphi_n$ figure dans deux ressorts, d'où $\partial L/\partial\varphi_n=-K(2\varphi_n-\varphi_{n-1}-\varphi_{n+1})$ et
> $$
> \ddot\varphi_n=-\omega_0^2\,(2\varphi_n-\varphi_{n-1}-\varphi_{n+1}).
> $$
> L'ansatz $\varphi_n=\varphi_k(t)e^{ikna}$ donne $2-e^{ika}-e^{-ika}=4\sin^2(ka/2)$, donc
> $$
> \ddot\varphi_k+4\omega_0^2\sin^2\frac{ka}{2}\,\varphi_k=0,\qquad\omega(k)=2\omega_0\left|\sin\frac{ka}{2}\right|,\quad k\in\left]-\frac\pi a,\frac\pi a\right].
> $$

Quantification en schéma de Heisenberg : $[\varphi_i(t),P_j(t)]=i\delta_{ij}$, $P_j=m\dot\varphi_j$.

## La ligne continue

Longueur $L_0=Na$ fixe, $a\to0$, ligne refermée sur elle-même. Modes $k_n=nk_0$, $k_0=2\pi/L_0$.

### I-2 · Coefficients de Fourier

> [!success]- Démonstration
> Pour $n,m$ entiers,
> $$
> \frac1{L_0}\int_0^{L_0}e^{i(k_m-k_n)x}dx=\delta_{mn}
> $$
> (pour $m\ne n$ l'exponentielle parcourt $m-n$ périodes). En multipliant $f=\sum_mf_me^{ik_mx}$ par $e^{-ik_nx}$ et en intégrant terme à terme (convergence uniforme pour $f$ régulière) :
> $$
> f_n=\frac1{L_0}\int_0^{L_0}e^{-ik_nx}f(x)\,dx .
> $$

### I-3 · Du symbole de Kronecker à la distribution de Dirac

> [!success]- Démonstration
> Pour toute fonction continue $f$, avec $x=ia$, $y=ja$ :
> $$
> \sum_ja\,\frac{\delta_{ij}}a\,f(ja)=f(ia)=f(x).
> $$
> La somme de Riemann $\sum_ja$ tend vers $\int dy$ ; la limite de $\delta_{ij}/a$ vérifie donc $\int dy\,(\cdot)\,f(y)=f(x)$ : c'est $\delta(x-y)$.

Avec $\mu=m/a$ (masse linéique) et $\alpha=Ka$ (module d'Young) :

$$
L=\int_0^{L_0}dx\,\mathcal L,\quad\mathcal L=\tfrac12\mu\dot\varphi^2-\tfrac12\alpha\varphi'^2,\qquad H=\int_0^{L_0}dx\left(\tfrac12\mu\dot\varphi^2+\tfrac12\alpha\varphi'^2\right),
$$

le moment conjugué étant $\Pi=\mu\dot\varphi$.

### I-4 · Équation de d'Alembert, deux fois

> [!success]- Limite de la chaîne
> On écrit $\ddot\varphi_n=(K/m)(\varphi_{n+1}-2\varphi_n+\varphi_{n-1})$. Taylor : la parenthèse vaut $a^2\varphi''+O(a^4)$, et $Ka^2/m=\alpha/\mu$. D'où
> $$
> \mu\ddot\varphi-\alpha\varphi''=0,\qquad c_s=\sqrt{\alpha/\mu}=\omega_0a .
> $$
> C'est la pente à l'origine de $2\omega_0|\sin(ka/2)|$.

> [!success]- Principe variationnel
> Au premier ordre, en intégrant par parties en $t$ et en $x$ :
> $$
> \delta S=\int dt\,dx\left[\frac{\partial\mathcal L}{\partial\dot\varphi}\delta\dot\varphi+\frac{\partial\mathcal L}{\partial\varphi'}\delta\varphi'\right]=-\int dt\,dx\left[\partial_t\frac{\partial\mathcal L}{\partial\dot\varphi}+\partial_x\frac{\partial\mathcal L}{\partial\varphi'}\right]\delta\varphi .
> $$
> Les termes de bord s'annulent : $\delta\varphi(t_1)=\delta\varphi(t_2)=0$ et périodicité en $x$. D'où $\partial_\mu\big(\partial\mathcal L/\partial(\partial_\mu\varphi)\big)=0$.

## Modes de Fourier

$\varphi=\sum_n\varphi_n(t)e^{ik_nx}$ avec $\ddot\varphi_n+\omega_n^2\varphi_n=0$, $\omega_n=c_s|k_n|$. La réalité de $\varphi$ impose

$$
\varphi(x,t)=\frac1{\sqrt{L_0}}\sum_k\left[A_ke^{-i(\omega_kt-kx)}+A_k^*e^{i(\omega_kt-kx)}\right].
$$

### I-5 · Inversion du développement

> [!success]- Démonstration
> En $t=0$, en renommant $k\to-k$ dans le second terme :
> $$
> \varphi=\frac1{\sqrt{L_0}}\sum_k(A_k+A^*_{-k})e^{ikx},\qquad\Pi=\frac{-i}{\sqrt{L_0}}\sum_k\mu\omega_k(A_k-A^*_{-k})e^{ikx}.
> $$
> Les coefficients de Fourier (I-2) donnent $A_k\pm A^*_{-k}$ ; la demi-somme fournit
> $$
> A_k=\frac1{2\sqrt{L_0}}\int_0^{L_0}dx\,e^{-ikx}\left[\varphi(x,0)+\frac{i\,\Pi(x,0)}{\mu\omega_k}\right].
> $$
> Le mode $k=0$ ($\omega=0$) est à part : c'est une translation globale, une particule libre et non un oscillateur.

## Quantification

### I-6 · Commutateurs canoniques

> [!success]- Démonstration
> La densité de moment est la limite de $P_j/a$ :
> $$
> [\varphi(x,t),\Pi(y,t)]=\lim_{a\to0}\frac{[\varphi_i,P_j]}{a}=\lim i\,\frac{\delta_{ij}}a=i\,\delta(x-y).
> $$
> De même $[\varphi,\varphi]=[\Pi,\Pi]=0$. Les temps sont égaux parce que ces relations viennent de la quantification canonique à un instant donné ; à temps différents, le commutateur dépend de la dynamique (il faudrait résoudre l'évolution).

> [!success]- Commutateurs des modes
> À partir de I-5, seuls les termes croisés survivent :
> $$
> [A_k,A_p^\dagger]=\frac1{4L_0}\int dx\,dy\,e^{-ikx+ipy}\left(\frac{-i}{\mu\omega_p}[\varphi_x,\Pi_y]+\frac{i}{\mu\omega_k}[\Pi_x,\varphi_y]\right)=\frac{\delta_{kp}}{2\mu\omega_k}.
> $$
> On obtient de même $[A_k,A_p]=0$. Avec $a_k=\sqrt{2\mu\omega_k}\,A_k$ :
> $$
> [a_k,a_p^\dagger]=\delta_{kp},\qquad a_k=\frac1{\sqrt{L_0}}\int dx\,\frac{e^{-ikx}}{\sqrt2}\left(\sqrt{\mu\omega_k}\,\varphi+\frac{i\,\Pi}{\sqrt{\mu\omega_k}}\right).
> $$

$$
\varphi(x,t)=\frac1{\sqrt{L_0}}\sum_k\frac{1}{\sqrt{2\mu\omega_k}}\left[a_ke^{-i(\omega_kt-kx)}+a_k^\dagger e^{i(\omega_kt-kx)}\right].
$$

### I-7 · Théorème de Parseval

> [!success]- Démonstration
> $$
> \frac1{L_0}\int_0^{L_0}g^*f\,dx=\sum_{k,p}g_k^*f_p\,\frac1{L_0}\int e^{i(p-k)x}dx=\sum_kg_k^*f_k
> $$
> par l'orthogonalité de I-2.

### I-8 · Hamiltonien en opérateurs de création et d'annihilation

> [!success]- Démonstration
> En regroupant les exponentielles $e^{ikx}$ :
> $$
> \begin{gathered}\varphi_k=\frac{a_ke^{-i\omega t}+a^\dagger_{-k}e^{i\omega t}}{\sqrt{2\mu L_0\omega_k}},\\[4pt]\dot\varphi_k=-i\sqrt{\frac{\omega_k}{2\mu L_0}}\left(a_ke^{-i\omega t}-a^\dagger_{-k}e^{i\omega t}\right),\\[4pt](\varphi')_k=ik\,\varphi_k .\end{gathered}
> $$
> Parseval, avec $\alpha k^2=\mu\omega_k^2$ :
> $$
> H=L_0\sum_k\frac\mu2\left(\dot\varphi_k^\dagger\dot\varphi_k+\omega_k^2\,\varphi_k^\dagger\varphi_k\right)=\sum_k\frac{\omega_k}{2}\left(a_k^\dagger a_k+a_{-k}a_{-k}^\dagger\right),
> $$
> les termes en $aa$ et $a^\dagger a^\dagger$ se compensant. En changeant $-k\to k$ :
> $$
> H=\sum_k\frac{\omega_k}2\left(a_k^\dagger a_k+a_ka_k^\dagger\right)=\sum_k\hbar\omega_k\left(a_k^\dagger a_k+\tfrac12\right).
> $$

## Espace de Fock et ordre normal

Le vide vérifie $a_k|0\rangle=0$ ; les états sont

$$
|n_1\dots n_p\rangle=\prod_{i=1}^p\frac{(a_{k_i}^\dagger)^{n_i}}{\sqrt{n_i!}}|0\rangle .
$$

L'énergie de point zéro $E_0=\sum_k\tfrac12\hbar\omega_k$ diverge. Seules les différences comptant ici, on remplace $H$ par son **produit normal** ($:a_ka_k^\dagger:\,=a_k^\dagger a_k$) : $H=\sum_k\hbar\omega_k\,a_k^\dagger a_k$.

Quand les conditions aux limites changent, la variation de $E_0$ redevient observable : c'est l'effet Casimir, calculé dans [[td-8-corde-casimir|TD 8]].
