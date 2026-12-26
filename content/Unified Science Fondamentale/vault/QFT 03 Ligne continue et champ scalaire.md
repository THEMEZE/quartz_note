---
title: "QFT 03 : Ligne continue et champ scalaire"
tags: [qft, champ-scalaire, klein-gordon, casimir, noether, propagateur, causalité, quantification]
---

# De la chaîne à la ligne continue, puis au champ scalaire

> [!abstract] En bref
> Limite $a\to0$ de la chaîne : $\mathcal L=\frac12\mu\dot\phi^2-\frac12\alpha\phi'^2$, équation de d'Alembert avec erreur $O(a^2)$, CCR de champ $[\phi(x),\Pi(y)]=i\hbar\delta(x-y)$, modes $a_k$ sur le cercle.
> Énergie du vide divergente ; sa dépendance en $L_0$ est finie : Casimir $-\pi\hbar c_s/6L_0$ (calculé de trois façons).
> Puis $3+1$ dimensions : Klein–Gordon, mesure $d^3k/2\omega$ invariante, Noether, champ chargé (particule/antiparticule), propagateur de Feynman et microcausalité.
> Amont : [[QFT 02 Oscillateur et phonons]]. Aval : [[QFT 04 Espace de Fock CCR CAR]], [[QFT 05 Electromagnetisme et photons]], [[QFT 06 Champ de Dirac]], [[QFT 07 Matrice S et diffusion]].

## 1. Limite continue classique

$N$ atomes, $L_0=Na$, conditions de Born–von Kármán $\phi_{N+1}=\phi_1$ (chaîne $1..N$ fermée). Séries de Fourier : $f=\sum f_ne^{ik_nx}$, $k_n=2\pi n/L_0$. **Kronecker $\to$ Dirac** : $\sum_ja\,\frac{\delta_{ij}}a g(x_j)=g(x_i)$ est une somme de Riemann, donc $\delta_{ij}/a\to\delta(x-y)$ et $\sum_ja\to\int dy$.

> [!note] Lagrangien de la ligne
> $\mu=m/a$, $\alpha=Ka$ (module d'Young), $\phi_n=\phi(na,t)$, $\phi\in C^2$, $a\to0$ à $\mu,\alpha$ fixés :
> $$\mathcal L=\tfrac12\mu\dot\phi^2-\tfrac12\alpha\phi'^2,\quad\Pi=\mu\dot\phi\ (P_n=a\Pi),\quad\mathcal H=\frac{\Pi^2}{2\mu}+\frac\alpha2\phi'^2 .$$

*Preuve* : $T=\sum a\,\frac12\mu\dot\phi^2\to\int\frac12\mu\dot\phi^2$ ; $V=\sum a\,\frac12\frac Ka a^2\big(\frac{\phi(x+a)-\phi(x)}a\big)^2=\sum a\,\frac12\alpha(\phi'+O(a))^2$.

> [!note] d'Alembert avec erreur
> $\phi\in C^4$, $\|\phi''''\|_\infty\le C$ : $\ \frac{\phi(x+a)+\phi(x-a)-2\phi(x)}{a^2}=\phi''+r_a$, $|r_a|\le Ca^2/12$. Donc $\ddot\phi-c_s^2\phi''=O(a^2)$, $c_s^2=\omega_0^2a^2=Ka^2/m=\alpha/\mu$.

*Preuve* : Taylor–Lagrange à l'ordre 4 ; les termes impairs s'annulent, reste $\frac{a^4}{24}(\phi''''(\xi_+)+\phi''''(\xi_-))$. Dispersion : $\omega(k)=c_s|k|(1-\frac{(ka)^2}{24}+\dots)$ ([[QFT 02 Oscillateur et phonons]]).

> [!note] Euler–Lagrange pour un champ
> $S=\int dt\int_0^{L_0}dx\,\mathcal L(\dot\phi,\phi')$, $\delta\phi$ nulle en $t_{1,2}$, $L_0$-périodique :
> $$\delta S=-\iint\Big[\partial_t\frac{\partial\mathcal L}{\partial\dot\phi}+\partial_x\frac{\partial\mathcal L}{\partial\phi'}\Big]\delta\phi\,dx\,dt .$$
> Avec $x^0=c_st$ : $\partial_\mu\frac{\partial\mathcal L}{\partial(\partial_\mu\phi)}=0$ ; ici $\mu\ddot\phi-\alpha\phi''=0$.

**Hamilton pour les champs.** $\{F,G\}=\int dx\big(\frac{\delta F}{\delta\phi}\frac{\delta G}{\delta\Pi}-\frac{\delta F}{\delta\Pi}\frac{\delta G}{\delta\phi}\big)$, $\{\phi(x),\Pi(y)\}=\delta(x-y)$ ; $\dot\phi=\delta H/\delta\Pi=\Pi/\mu$, $\dot\Pi=-\delta H/\delta\phi=\alpha\phi''$ (IPP périodique). Quantification ([[QFT 02 Oscillateur et phonons]]) :
$$[\hat\phi(x),\hat\phi(y)]=0=[\hat\Pi(x),\hat\Pi(y)],\qquad[\hat\phi(x),\hat\Pi(y)]=i\hbar\,\delta_{L_0}(x-y),\ \ \delta_{L_0}=\tfrac1{L_0}\sum_ne^{ik_nx}\ \text{(peigne, cf. [[Maths 04 Distributions peigne et Poisson]])}.$$

> [!warning]- Correction : condition périodique du manuscrit
> Le manuscrit (p.2 §2.1) écrit $\phi_{N+1}=\phi_0$ pour la chaîne périodique à $N$ atomes (et $\phi_{N+1}=\phi_0$ s'appliquerait à $N+1$ sites $0..N$). Pour une bague de $N$ sites indexés $1..N$ la condition est $\phi_{N+1}=\phi_1$ ; indexés $0..N-1$, $\phi_N=\phi_0$. Cohérent avec $L_0=Na$ et $k_n=2\pi n/L_0$.

## 2. Modes et quantification sur le cercle

$\hat\phi=L_0^{-1/2}\sum_kq_k(t)e^{ikx}$, $\hat\Pi=L_0^{-1/2}\sum_k\pi_ke^{ikx}$, $q_k^\dagger=q_{-k}$ : les CCR équivalent à $[q_k,\pi_{k'}^\dagger]=i\hbar\delta_{kk'}$ : mêmes relations que pour les phonons avec $m\to\mu$, $\omega_k=c_s|k|$.

> [!note] Théorème (champ scalaire sur le cercle, $k\in\frac{2\pi}{L_0}\mathbb Z\setminus\{0\}$)
> (i) $\displaystyle\hat\phi(x,t)=\hat q+\frac{\hat p\,t}{\mu L_0}+\sum_{k\ne0}\sqrt{\frac\hbar{2\mu L_0\omega_k}}\big(a_ke^{-i\omega_kt}+a_{-k}^\dagger e^{i\omega_kt}\big)e^{ikx}$, $[\hat q,\hat p]=i\hbar$, $[a_k,a_{k'}^\dagger]=\delta_{kk'}$.
> (ii) $\hat H=\frac{\hat p^2}{2\mu L_0}+\sum_{k\ne0}\hbar\omega_k(a_k^\dagger a_k+\frac12)$.
> (iii) $\hat P=-\int\hat\Pi\,\partial_x\hat\phi\,dx=\sum_{k\ne0}\hbar k\,a_k^\dagger a_k$, $[\hat P,\hat\phi(y)]=i\hbar\partial_y\hat\phi(y)$.
> (iv) $(\partial_t^2-c_s^2\partial_x^2)\hat\phi=0$ (identité d'opérateurs).

*Schéma* : $k\ne0$ comme le théorème des phonons ; $k=0$ : $q_0=\hat q\sqrt{L_0}$, $\pi_0=\hat p/\sqrt{L_0}$, particule libre. (iii) : $\int\hat\Pi\hat\phi'=\sum_kik\,\pi_{-k}q_k$ ; les termes $a_{-k}a_k$, $a^\dagger a^\dagger$ s'annulent par antisymétrie $k\to-k$, $\sum k=0$, d'où $\hat P=\hbar\sum k\,a_k^\dagger a_k$ (j'ai refait le calcul). Limite $L_0\to\infty$ : $\frac1{L_0}\sum_k\to\int\frac{dk}{2\pi}$.

> [!info]- Limites de la construction
> (1) $\hat\phi(x)$ n'est pas un opérateur : $\langle0|\hat\phi(x)^2|0\rangle=\frac\hbar{2\pi\mu c_s}\sum_{n\ge1}\frac1n$ diverge (log) ; seuls $\hat\phi(f)=\int f\hat\phi$, $f$ régulière, en sont. (2) Stone–von Neumann (unicité de la représentation) vaut pour un nombre fini de degrés de liberté, pas pour une infinité (Haag : [[QFT 07 Matrice S et diffusion]]). (3) Le mode zéro est une particule libre, à spectre continu, pas un oscillateur : à exclure des phonons (supersélection chez Piron).

## 3. Énergie du vide et Casimir

$E_0=\frac12\sum_{k\ne0}\hbar\omega_k$ diverge. (a) **Ordre normal** : $:\!\hat H\!:=\hat H-E_0$ ne change pas la dynamique. (b) **Dépendance en $L_0$** : observable (force de Casimir) et finie.

> [!note] Énergie du vide de la chaîne cyclique
> $E_0(N)=\frac12\sum_{r=0}^{N-1}\hbar\omega_{k_r}=\hbar\omega_0\cot\frac\pi{2N}$ et
> $$E_0(N)=\hbar\omega_0\Big(\frac{2N}\pi-\frac\pi{6N}-\frac{\pi^3}{360N^3}+\dots\Big)=\frac{2\hbar c_sL_0}{\pi a^2}-\frac{\pi\hbar c_s}{6L_0}+O(L_0^{-3}).$$

*Preuve* : $\frac12\hbar\omega_{k_r}=\hbar\omega_0\sin\frac{\pi r}N$, $\sum_{r=0}^{N-1}\sin\frac{\pi r}N=\mathrm{Im}\frac{2}{1-e^{i\pi/N}}=\cot\frac\pi{2N}$, puis $\cot x=\frac1x-\frac x3-\frac{x^3}{45}-\dots$, $x=\pi/2N$.

> [!note] Casimir du champ continu
> $E_0(\varepsilon)=\frac12\sum_{k\ne0}\hbar c_s|k|e^{-\varepsilon|k|}=\frac{\hbar c_sL_0}{2\pi\varepsilon^2}-\frac{\pi\hbar c_s}{6L_0}+O(\varepsilon^2)$.
> Le terme fini coïncide avec la régularisation $\zeta$ ($\sum_{n\in\mathbb Z}|n|\to2\zeta(-1)=-\frac16$) et avec celui de la chaîne. Il vaut $-\frac{2\pi}{L_0}\frac{c}{12}\hbar c_s$ avec $c=1$ (boson libre).

*Preuve* : $s=2\pi\varepsilon/L_0$, $\sum_{k\ne0}|k|e^{-\varepsilon|k|}=\frac{4\pi}{L_0}\frac{e^{-s}}{(1-e^{-s})^2}=\frac\pi{L_0\sinh^2(s/2)}$, et $\frac1{\sinh^2x}=\frac1{x^2}-\frac13+\frac{x^2}{15}-\dots$.
**Vérifié numériquement** ($c_s=\hbar=1$, $L_0=2\pi$) : $\cot$ vs somme à $10^{-15}$ ; $E_0(\varepsilon)-[\frac{L_0}{2\pi\varepsilon^2}-\frac\pi{6L_0}]=4{,}2\cdot10^{-5}$ pour $\varepsilon=0{,}1$ et $1{,}04\cdot10^{-5}$ pour $0{,}05$ : rapport $4$, donc bien $O(\varepsilon^2)$.

> [!info]- Lien CFT et Lieb–Liniger
> $E_0=-\frac{\pi\hbar c_s}{6L_0}c$ est l'énergie du fondamental d'une CFT de charge centrale $c$ sur un cercle ; correction de taille finie du gaz de Lieb–Liniger ($c=1$) : [[QFT 09 Ponts phonons Bogoliubov et Lieb-Liniger]], [[GHD 01 Quantification et champ moyen]]. Le terme extensif $2\hbar\omega_0N/\pi$ est non universel.

## 4. Champ scalaire réel ($3+1$)

$\mathcal L=\frac12\partial_\mu\phi\partial^\mu\phi-\frac12m^2\phi^2$, $(\Box+m^2)\phi=0$, $\pi=\dot\phi$, $\mathcal H=\frac12\pi^2+\frac12(\nabla\phi)^2+\frac12m^2\phi^2\ge0$.

> [!note] Mesure invariante
> Sur $k^2=m^2$, $k^0>0$ : $d^3k/(2\omega_k)$ est invariante par Lorentz orthochrone.
> *Preuve* : $\int d^4k\,\delta(k^2-m^2)\theta(k^0)f=\int\frac{d^3k}{2\omega_k}f(\omega_k,\vec k)$, le membre de gauche est invariant.

> [!note] Quantification du champ réel
> $[\hat\phi(t,\vec x),\hat\pi(t,\vec y)]=i\delta^3(\vec x-\vec y)$ (temps égaux, $\hbar=1$) $\iff$
> $$\hat\phi(x)=\int\frac{d^3k}{(2\pi)^3\sqrt{2\omega_k}}\big(a_{\vec k}e^{-ik\cdot x}+a_{\vec k}^\dagger e^{ik\cdot x}\big),\ [a_{\vec k},a^\dagger_{\vec p}]=(2\pi)^3\delta^3(\vec k-\vec p),$$
> $\hat H=\int\frac{d^3k}{(2\pi)^3}\omega_k\big(a^\dagger a+\frac12(2\pi)^3\delta^3(0)\big)$, $\hat{\vec P}=\int\frac{d^3k}{(2\pi)^3}\vec k\,a^\dagger a$.

*Schéma* : même preuve que sur le cercle avec $k\in\frac{2\pi}L\mathbb Z^3$, $L\to\infty$ ($L^3\delta_{kp}\to(2\pi)^3\delta^3$). $a^\dagger_{\vec k}|0\rangle$ : énergie $\omega_k=\sqrt{\vec k^2+m^2}$, impulsion $\vec k$ ; $n$ particules : $\frac1{\sqrt{n!}}a^\dagger\cdots a^\dagger|0\rangle$ (Bose, [[QFT 04 Espace de Fock CCR CAR]]).

## 5. Noether et champ chargé

> [!note] Théorème de Noether
> $\phi_a\to\phi_a+\varepsilon\delta\phi_a$ avec $\delta\mathcal L=\varepsilon\partial_\mu K^\mu$. Sur les solutions d'EL, $j^\mu=\sum_a\frac{\partial\mathcal L}{\partial(\partial_\mu\phi_a)}\delta\phi_a-K^\mu$ vérifie $\partial_\mu j^\mu=0$ ; $Q=\int d^3x\,j^0$ est conservée (décroissance suffisante).
> *Preuve* : sur les solutions, $\delta\mathcal L=\partial_\mu(\frac{\partial\mathcal L}{\partial(\partial_\mu\phi_a)}\delta\phi_a)$ ; égaler à $\partial_\mu K^\mu$ ; $\dot Q=-\int\nabla\!\cdot\vec j=0$.

**Tenseur énergie-impulsion** (translations) : $T^\mu{}_\nu=\frac{\partial\mathcal L}{\partial(\partial_\mu\phi)}\partial_\nu\phi-\delta^\mu_\nu\mathcal L$, $\partial_\mu T^\mu{}_\nu=0$ (car $\partial_\mu(\frac{\partial\mathcal L}{\partial(\partial_\mu\phi)}\partial_\nu\phi)=\partial_\nu\mathcal L$), $P_\nu=\int T^0{}_\nu d^3x$ ; $T^{00}=\mathcal H$, $T^0{}_i=\dot\phi\,\partial_i\phi$, donc $P^i=-\int\dot\phi\,\partial_i\phi$ (même signe que $\hat P=-\int\Pi\phi'$ en 1D).

> [!note] Champ scalaire chargé
> $\mathcal L=\partial_\mu\phi^*\partial^\mu\phi-m^2\phi^*\phi$, invariant par $\phi\to e^{-i\alpha}\phi$ ; $j^\mu=i(\phi^*\partial^\mu\phi-\phi\,\partial^\mu\phi^*)$ ;
> $$\hat\phi=\int\frac{d^3k}{(2\pi)^3\sqrt{2\omega_k}}\big(a_{\vec k}e^{-ik\cdot x}+b^\dagger_{\vec k}e^{ik\cdot x}\big),\qquad\hat Q=\int\frac{d^3k}{(2\pi)^3}(a^\dagger a-b^\dagger b)$$
> (à l'ordre normal près) : particule et antiparticule de même masse, charges opposées ; $a,b$ commutent.

Couplage à $A_\mu$ : $D_\mu=\partial_\mu+iqA_\mu$ ([[QFT 01 Mecanique analytique et relativiste]]) donne $\mathcal L\supset-qA_\mu j^\mu+q^2A^2\phi^*\phi$ (calcul : $(\partial\phi^*-iqA\phi^*)(\partial\phi+iqA\phi)$) ; voir [[QFT 05 Electromagnetisme et photons]].

> [!warning]- Correction : changement de base $a,b\leftrightarrow a_1,a_2$ (preuve du champ chargé)
> **Source** : $\phi=(\phi_1+i\phi_2)/\sqrt2$ avec « $a=(a_1-ia_2)/\sqrt2$, $b=(a_1+ia_2)/\sqrt2$ ».
> **Faux (échangés)**. Le coefficient de $e^{-ik\cdot x}$ dans $\phi$ est $(a_1+ia_2)/\sqrt2=:a$ ; celui de $e^{+ik\cdot x}$ est $(a_1^\dagger+ia_2^\dagger)/\sqrt2=:b^\dagger$, d'où $b=(a_1-ia_2)/\sqrt2$.
> **Correct** : $a=(a_1+ia_2)/\sqrt2$, $b=(a_1-ia_2)/\sqrt2$. Vérifié : $[a,b]=0$ et $[a,b^\dagger]=\frac12([a_1,a_1^\dagger]+i^2[a_2,a_2^\dagger])=0$ ; $[a,a^\dagger]=1$. (Les relations de commutation de la source restent justes ; seule l'identification est inversée.) Calcul de $j^0$ : $\phi\supset ae^{-i\omega t}\Rightarrow+a^\dagger a$ ; $\phi\supset b^\dagger e^{i\omega t}\Rightarrow-bb^\dagger=-b^\dagger b-$const.

## 6. Propagateurs et causalité

$D(x-y)=\langle0|\hat\phi(x)\hat\phi(y)|0\rangle=\int\frac{d^3k}{(2\pi)^32\omega_k}e^{-ik\cdot(x-y)}$.

> [!note] Théorème
> (i) $[\hat\phi(x),\hat\phi(y)]=D(x-y)-D(y-x)=0$ si $(x-y)^2<0$ (microcausalité).
> (ii) $D_F(x-y)=\langle0|T\hat\phi(x)\hat\phi(y)|0\rangle=\theta(x^0-y^0)D(x-y)+\theta(y^0-x^0)D(y-x)=\int\frac{d^4k}{(2\pi)^4}\frac{i\,e^{-ik\cdot(x-y)}}{k^2-m^2+i\varepsilon}$.
> (iii) $(\Box_x+m^2)D_F(x-y)=-i\delta^4(x-y)$.

*Preuve* : (i) le commutateur est un scalaire de Lorentz (mesure invariante) ; pour un intervalle de genre espace, on se ramène à $x^0=y^0$ où $e^{i\vec k\cdot\vec r}-e^{-i\vec k\cdot\vec r}$ est impair en $\vec k$. (ii) $t>0$ : fermer $k^0$ en bas, pôle $\omega-i\varepsilon$, résidu de $\frac{ie^{-ik^0t}}{k_0^2-\omega^2}$ égal à $\frac{ie^{-i\omega t}}{2\omega}$, contour horaire : $-i\cdot\frac{ie^{-i\omega t}}{2\omega}=\frac{e^{-i\omega t}}{2\omega}$ ; $t<0$ : en haut, puis $\vec k\to-\vec k$. (iii) $(\Box+m^2)e^{-ikx}=(m^2-k^2)e^{-ikx}$, d'où $\frac{i(m^2-k^2)}{k^2-m^2}=-i$.
$+i\varepsilon$ équivaut à $m^2\to m^2-i\varepsilon$ (rotation de Wick).

> [!example]- Divergence de $\langle\phi^2\rangle$ en $1+1$ (logarithmique)
> $\frac\hbar{2\mu L_0}\sum_{k\ne0}\frac1{c_s|k|}=\frac\hbar{2\pi\mu c_s}\sum_{n\ge1}\frac1n\sim\frac\hbar{2\pi\mu c_s}\ln n_{\max}$ : coupure UV $n_{\max}\sim L_0/a$ pour la chaîne ; pour le champ massif en $3+1$ la divergence est quadratique (non traitée ici).

## Voir aussi

- [[QFT 02 Oscillateur et phonons]] : chaîne discrète et phonons.
- [[QFT 04 Espace de Fock CCR CAR]] : $\hat H=d\Gamma(\omega)$ avec $\mathfrak h=L^2(\mathbb R^3)$.
- [[QFT 06 Champ de Dirac]] : même schéma avec CAR.
- [[QFT 07 Matrice S et diffusion]] : $D_F$ dans les diagrammes.
- [[Maths 07 Relativite et geometrie]] (mesure invariante), [[Maths 04 Distributions peigne et Poisson]], [[00 Index]].

> [!warning]- Erreurs corrigées dans les sources
> 1. **Identification $a,b\leftrightarrow a_1,a_2$** du champ complexe (c06) : échangés, corrigés (non listé dans l'errata ; vérifié par calcul symbolique).
> 2. **Condition périodique** $\phi_{N+1}=\phi_0$ (manuscrit) $\to\phi_{N+1}=\phi_1$.
> 3. **Équation de d'Alembert** sans estimation du reste dans le manuscrit : $O(a^2)$ ajouté (errata n°7).
> 4. Convention $c=1$ unifiée (errata n°3) ; signe du crochet : [[QFT 01 Mecanique analytique et relativiste]].
> 5. Le corollaire « $T^{0i}=\dot\phi\partial_i\phi$ » est donné « au signe de métrique près » dans la source : précisé ici ($T^0{}_i=\dot\phi\partial_i\phi$, $P^i=-\int\dot\phi\partial_i\phi$).
> Vérifié numériquement : somme $\sum\sin(\pi r/N)=\cot\frac\pi{2N}$ ($N=5,8,31$), développement de Casimir régularisé ($O(\varepsilon^2)$), $\frac1{\sinh^2x}$ (sympy), identification $a,b$ (sympy). Hypothèse non vérifiée : décroissance des courants pour la conservation de $Q$ (supposée).
