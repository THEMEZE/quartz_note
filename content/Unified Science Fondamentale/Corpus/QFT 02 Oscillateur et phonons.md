---
title: "QFT 02 : Oscillateur et phonons"
tags: [qft, oscillateur, fock, heisenberg, phonons, toeplitz, fourier, brillouin, quantification-canonique]
---

# Oscillateur harmonique quantique et phonons

> [!abstract] En bref
> Oscillateur : $a,a^\dagger$, spectre $\hbar\omega(n+\frac12)$, Fock, schéma de Heisenberg ($a_H(t)=e^{-i\omega t}a$).
> Chaîne d'atomes : matrice de Toeplitz tridiagonale diagonalisée par Fourier (infinie), sinus (semi-infinie, bornée), DFT (cyclique) ; $\omega(k)=2\omega_0|\sin(ka/2)|$.
> Quantification de la chaîne cyclique : $H=\frac{P_0^2}{2m}+\sum_{k\ne0}\hbar\omega_k(a_k^\dagger a_k+\frac12)$, un oscillateur par mode = les **phonons**.
> Préliminaires : [[QFT 01 Mecanique analytique et relativiste]] (Lagrange, Poisson). Suite : [[QFT 03 Ligne continue et champ scalaire]], [[QFT 04 Espace de Fock CCR CAR]]. Fourier/Hermite : [[Maths 05 Fourier et mecanique quantique]], [[Maths 03 Transformee de Fourier L1 L2]].

## 1. Oscillateur quantique

$\hat H=\frac{\hat P^2}{2m}+\frac k2\hat X^2$ sur $L^2(\mathbb R)$, $\hat P=-i\hbar\partial_x$, $\omega=\sqrt{k/m}$. Adimensionnement :
$$\tilde X=\sqrt{m\omega/\hbar}\,\hat X,\quad\tilde P=\hat P/\sqrt{m\hbar\omega},\quad[\tilde X,\tilde P]=i,\quad\hat H=\hbar\omega\tilde H,\ \tilde H=\tfrac12(\tilde P^2+\tilde X^2).$$
$$a=\tfrac1{\sqrt2}(\tilde X+i\tilde P),\ a^\dagger=\tfrac1{\sqrt2}(\tilde X-i\tilde P),\ N=a^\dagger a,\ \tilde H=N+\tfrac12,\ [a,a^\dagger]=1,\ [N,a^\dagger]=a^\dagger,\ [N,a]=-a.$$

> [!note] Théorème (spectre)
> (i) $\ker a=\mathbb C\varphi_0$, $\varphi_0=\pi^{-1/4}e^{-\tilde x^2/2}$. (ii) $\mathrm{Sp}(N)=\mathbb N$, simple, $\varphi_n=(a^\dagger)^n\varphi_0/\sqrt{n!}\propto H_n(x)e^{-x^2/2}$. (iii) $(\varphi_n)$ base hilbertienne de $L^2(\mathbb R)$.
> Donc $\hat H$ est autoadjoint, à spectre purement ponctuel $\varepsilon_n=\hbar\omega(n+\frac12)$.

*Schéma* : $a\varphi=0\iff\varphi'=-x\varphi$ ; $\|a^m\varphi\|^2=\lambda(\lambda-1)\cdots(\lambda-m+1)\|\varphi\|^2\ge0$ force $\lambda\in\mathbb N$ ; $\|a^\dagger\varphi_n\|^2=(n+1)\|\varphi_n\|^2$ ; complétude : $g\perp\varphi_n\ \forall n\Rightarrow G(z)=\int g\,e^{-x^2/2}e^{-izx}dx$ entière à dérivées toutes nulles en $0$, donc $g=0$ (injectivité de $\mathcal F$). Détails dans [[Maths 05 Fourier et mecanique quantique]].

**Fock à un mode** : $|n\rangle=(a^\dagger)^n|0\rangle/\sqrt{n!}$, $a|n\rangle=\sqrt n|n-1\rangle$, $a^\dagger|n\rangle=\sqrt{n+1}|n+1\rangle$ ; $\mathcal H\simeq\ell^2(\mathbb N)$. C'est le cas $\mathfrak h=\mathbb C$ de [[QFT 04 Espace de Fock CCR CAR]].

> [!success]- Positivité de $\varepsilon_0$ par l'incertitude
> $\langle\tilde H\rangle=\frac12(\Delta\tilde x^2+\Delta\tilde p^2+\langle\tilde x\rangle^2+\langle\tilde p\rangle^2)\ge\Delta\tilde x\,\Delta\tilde p\ge\frac12$ (AM-GM puis Heisenberg), donc $\varepsilon_0\ge\hbar\omega/2$ sans connaître le spectre ; égalité pour la gaussienne $\varphi_0$.

## 2. Schémas de Schrödinger et Heisenberg

$A_H(t)=e^{i\hat Ht/\hbar}A_Se^{-i\hat Ht/\hbar}$, $\langle m|A_H|n\rangle=\langle m,t|A_S|n,t\rangle$ avec $|n,t\rangle=e^{-i\varepsilon_nt/\hbar}|n\rangle$.
$$\frac{dA_H}{dt}=\frac i\hbar[\hat H,A_H]+\partial_tA_H\quad(\text{dériver le produit}).$$

> [!note] Oscillateur en Heisenberg
> $\dot X_H=P_H/m$, $\dot P_H=-kX_H$ (équations classiques exactes), $a_H(t)=e^{-i\omega t}a$, $a^\dagger_H(t)=e^{i\omega t}a^\dagger$, $X_H(t)=X\cos\omega t+\frac{P}{m\omega}\sin\omega t$.

*Preuve* : $[F(P),X]=[P,X]F'(P)$ si $[P,X]$ est central (récurrence sur les monômes) : $\dot X=\frac i\hbar\cdot(-i\hbar P/m)=P/m$ ; $\dot P=\frac i\hbar\frac k2[X^2,P]=\frac i\hbar\frac k2\,2i\hbar X=-kX$ ; $\dot a=i\omega[N,a]=-i\omega a$.

**Lien avec Fourier** : $e^{-i\hat Ht/\hbar}=e^{-i\omega t/2}e^{-i\omega tN}$ ; à $t=T/4=\pi/2\omega$ c'est $e^{-i\frac\pi2N}\cdot$phase $=\mathcal F$ : $\tilde X_H(\pi/2\omega)=\tilde P$.

**Quantification canonique.** Choisir $q_i$, $p_i=\partial L/\partial\dot q_i$ ; opérateurs de Heisenberg avec relations **à temps égal**
$$[\hat Q_i,\hat Q_j]=0=[\hat P_i,\hat P_j],\qquad[\hat Q_i,\hat P_j]=i\hbar\,\delta_{ij},\qquad\hat H=H(\hat Q,\hat P)\ (\text{à l'ordre près}).$$
Suffisant car l'évolution est unitaire (conjugaison par $e^{i\hat Ht/\hbar}$ préserve les relations).

> [!info]- Exercice corrigé : états propres depuis le vide
> Dans Heisenberg le vide $|0\rangle$ est fixe, et $a_H^\dagger(t)=e^{i\omega t}a^\dagger$ tourne : $|n\rangle=(a^\dagger_H(0))^n|0\rangle/\sqrt{n!}$ ; en Schrödinger $a^\dagger$ est indépendant du temps et la phase vient de $|n,t\rangle=e^{-i\varepsilon_nt/\hbar}|n\rangle$.

## 3. Phonons : la chaîne classique

Atomes de masse $m$ en $x_n=na$, ressorts $K$, élongations $\phi_n$ : $L=\sum\frac12m\dot\phi_n^2-\sum\frac12K(\phi_{n+1}-\phi_n)^2$. Euler–Lagrange ($\omega_0^2=K/m$) :
$$\ddot\phi_n=-\omega_0^2(2\phi_n-\phi_{n-1}-\phi_{n+1}),\qquad\ddot\Phi+M\Phi=0,\ M=\alpha\mathbf 1+\beta(T+T^{-1}),\ \alpha=2\omega_0^2,\ \beta=-\omega_0^2,$$
$(T\Phi)_n=\phi_{n+1}$ unitaire sur $\ell^2(\mathbb Z)$, $[M,T]=0$ (invariance par translation).

> [!note] Vecteurs propres de $T$ et dispersion
> $T\xi=\mu\xi$ : $\xi_n=\mu^n\xi_0$, borné sur $\mathbb Z$ ssi $|\mu|=1$, $\mu=e^{i\theta}$. Alors $M\xi=(\alpha+2\beta\cos\theta)\xi$. Avec $\theta=ka$ ($k$ = nombre d'onde, $\theta$ sans dimension) :
> $$\omega^2(k)=2\omega_0^2(1-\cos ka)=4\omega_0^2\sin^2\frac{ka}2,\qquad\omega(k)=2\omega_0\Big|\sin\frac{ka}2\Big|\simeq c_s|k|,\ c_s=\omega_0a\ (ka\ll1).$$

> [!note] Théorème (diagonalisation de Toeplitz tridiagonale, $\beta\ne0$)
> | Géométrie | Base | Spectre |
> |---|---|---|
> | (a) infinie $\mathbb Z$ | $v^{(k)}_j=e^{ikj}/\sqrt{2\pi}$, $k\in[-\pi,\pi]$ ; $\mathsf U:\ell^2(\mathbb Z)\to L^2(-\pi,\pi)$ unitaire | bande $[\alpha-2\lvert\beta\rvert,\alpha+2\lvert\beta\rvert]$, p.a.c., symbole $d(k)=\alpha+2\beta\cos k$ |
> | (b) semi-infinie $\mathbb N^*$ | $P_{ik}=\sqrt{2/\pi}\sin(ik)$, $k\in(0,\pi)$ | même symbole |
> | (c) bornée $N\times N$ ($v_0=v_{N+1}=0$) | $v^{(n)}_i=\sqrt{\tfrac2{N+1}}\sin\tfrac{in\pi}{N+1}$, $P=P^\top=P^{-1}$ | $d_n=\alpha+2\beta\cos\tfrac{n\pi}{N+1}$, simples |
> | (d) cyclique $\mathbb Z/N$ | $e^{ik_rj}/\sqrt N$, $k_r=2\pi r/N$ | $d(k_r)$, dégénérée $k_r\leftrightarrow-k_r$ |

*Schémas* : (a) Parseval sur $[-\pi,\pi]$, décalage $\Rightarrow\widetilde{Mv}=d(k)\tilde v$ ; (b) prolongement impair, $\sin(i-1)k+\sin(i+1)k=2\cos k\sin ik$ ; (c) $\sin(ik_n)$ nul en $0$ et $N+1$, $N$ valeurs propres distinctes ($\cos$ injectif sur $(0,\pi)$), $\sum_{i=1}^N\sin^2(ik_n)=\frac{N+1}2$ ; (d) matrice circulante.
**Vérifié numériquement** (`val/chk_chaine.py`, $N=7$, relancé) : spectre borné $=2-2\cos k_n$ à $10^{-15}$, $P^\top P=\mathbb 1$, $P^{-1}MP$ diagonale ; spectre cyclique $4\sin^2(\pi r/N)$ à $10^{-15}$. De plus la DFT $F_{kj}=e^{-ikj}/\sqrt N$ diagonalise la chaîne cyclique à $10^{-15}$ (mon propre test).

**Fourier spatial discret** : $\tilde\phi_k=\sum_n\phi_ne^{-ikna}$, $k\in[-\pi/a,\pi/a]$ (zone de Brillouin), $\phi_n=\frac a{2\pi}\int\tilde\phi_ke^{ikna}dk$, Parseval $\sum|\phi_n|^2=\frac a{2\pi}\int|\tilde\phi_k|^2dk$. Variante unitaire : facteur $1/\sqrt{2\pi}$ avec la variable $\theta=ka$. Découplage : $\ddot{\tilde\phi}_k+\omega^2(k)\tilde\phi_k=0$.

> [!example]- Dispersion : développement, vitesse de groupe
> $\omega=c_s|k|\,(1-\frac{(ka)^2}{24}+O((ka)^4))$ ; vitesse de groupe $\omega_0a\cos\frac{ka}2$, de $c_s$ à $0$ au bord $k=\pi/a$ ; $\omega_{\max}=2\omega_0$.

> [!warning]- Correction : « $\omega^2<0$ pour $\mu$ réel $\ne1$ » (source c04)
> **Source** : « pour $\mu$ réel $\neq1$ on a $\omega^2<0$ ; la stabilité équivaut à $|\mu|=1$, c'est-à-dire à $\omega^2(k)\ge0$ ».
> **Faux** pour $\mu<0$ : $\omega^2=-\omega_0^2(\mu+\mu^{-1}-2)$. Pour $\mu=-2$ : $\omega^2=4{,}5\,\omega_0^2>0$ avec $|\mu|\ne1$ (calculé). Pour $\mu>0$, $\mu\ne1$ : $\mu+1/\mu>2$ donc $\omega^2<0$ (instabilité exponentielle) ✓.
> **Correct** : $\mu+\mu^{-1}=2-\omega^2/\omega_0^2$. Les solutions sont sur le cercle $|\mu|=1$ ssi $0\le\omega^2\le4\omega_0^2$ (la **bande** permise) ; $\omega^2<0$ donne $\mu>0$ réel (croissance), $\omega^2>4\omega_0^2$ donne $\mu<0$ réel (onde évanescente alternée, hors bande). L'équivalence est donc « $|\mu|=1\iff0\le\omega^2\le4\omega_0^2$ ».

> [!question]- Piste : pourquoi $T$ et $M$ ensemble
> $M$ est un polynôme de Laurent en $T$ ; diagonaliser $T$ (unitaire, spectre le cercle) diagonalise tout opérateur invariant par translation. C'est le même mécanisme que « $\mathcal F$ diagonalise les convolutions » ([[Maths 03 Transformee de Fourier L1 L2]]).

> [!info]- Détails du manuscrit : formes $\ddot\Phi=M\Phi$ vs $\ddot\Phi+M\Phi=0$
> Le manuscrit écrit d'abord $\ddot\Phi=M\Phi$ avec $(\alpha,\beta)=(-2\omega_0^2,\omega_0^2)$, puis $\ddot\Phi+M\Phi=0$ avec $(2\omega_0^2,-\omega_0^2)$. Équivalents ($M\to-M$). On garde la seconde : $M\ge0$ et ses valeurs propres sont directement $\omega^2$.

> [!warning]- Correction : chaîne semi-infinie, bord $k=0$
> Le manuscrit écrit $k\in[0,\pi)$. $k=0$ donne $v_i=\sin(i\cdot0)=0$ : vecteur nul, pas un vecteur propre. Correct : $k\in(0,\pi)$ (et $k=\pi$ pareil). Sinon la transformée sinusoïdale ne serait pas unitaire sur $L^2(0,\pi)$ de façon bien posée.

## 4. Quantification de la chaîne cyclique

$N$ sites (impair), $u_j=\hat\phi_j$, $p_j=\hat P_j=m\dot u_j$ : $[u_j,p_l]=i\hbar\delta_{jl}$,
$\hat H=\sum_j\big(\frac{p_j^2}{2m}+\frac{m\omega_0^2}2(u_{j+1}-u_j)^2\big)$. Pour $k=\frac{2\pi r}{Na}$, $r=0,\pm1,\dots,\pm\frac{N-1}2$ :
$$Q_k=\tfrac1{\sqrt N}\sum_je^{-ikaj}u_j,\quad P_k=\tfrac1{\sqrt N}\sum_je^{-ikaj}p_j,\quad Q_k^\dagger=Q_{-k},\ P_k^\dagger=P_{-k}.$$

> [!note] Théorème (phonons)
> (i) $[Q_k,P_{k'}^\dagger]=i\hbar\delta_{kk'}$, $[Q_k,Q_{k'}]=0=[P_k,P_{k'}]$.
> (ii) $\hat H=\frac{P_0^2}{2m}+\sum_{k\ne0}\big(\frac{P_kP_{-k}}{2m}+\frac12m\omega_k^2Q_kQ_{-k}\big)$, $\omega_k=2\omega_0|\sin\frac{ka}2|$.
> (iii) Pour $k\ne0$, $a_k=(2\hbar m\omega_k)^{-1/2}(m\omega_kQ_k+iP_k)$ : $[a_k,a^\dagger_{k'}]=\delta_{kk'}$, $[a_k,a_{k'}]=0$,
> $$\hat H=\frac{P_0^2}{2m}+\sum_{k\ne0}\hbar\omega_k\Big(a_k^\dagger a_k+\frac12\Big),\qquad u_j=\frac{Q_0}{\sqrt N}+\sum_{k\ne0}\sqrt{\frac\hbar{2Nm\omega_k}}\big(a_ke^{ikaj}+a_k^\dagger e^{-ikaj}\big).$$
> (iv) $(Q_0,P_0)$ : particule libre (centre de masse). $a_k^\dagger|0\rangle$ : un phonon d'énergie $\hbar\omega_k$ et de quasi-impulsion $\hbar k$.

*Schéma* (i) somme géométrique $\frac1N\sum_je^{i(k'-k)aj}=\delta_{kk'}$ ; (ii) Parseval discret, $|e^{ika}-1|^2=4\sin^2\frac{ka}2$ ; (iii) $[a_k,a^\dagger_{k'}]\propto m\hbar\omega_k+m\hbar\omega_{k'}=2m\hbar\omega_k$ sur $\delta_{kk'}$ ; inversion $Q_k=\sqrt{\hbar/2m\omega_k}(a_k+a_{-k}^\dagger)$, $P_k=-i\sqrt{\hbar m\omega_k/2}(a_k-a_{-k}^\dagger)$ ; alors $\frac{P_kP_{-k}}{2m}+\frac12m\omega_k^2Q_kQ_{-k}=\frac{\hbar\omega_k}2(a_ka_k^\dagger+a_{-k}^\dagger a_{-k})$, et on somme en $k\leftrightarrow-k$.

> [!success]- Preuve de (iii), calculs explicites
> $a_{k'}^\dagger=(2\hbar m\omega_{k'})^{-1/2}(m\omega_{k'}Q_{-k'}-iP_{-k'})$. Avec $[Q_k,P_{-k'}]=i\hbar\delta_{kk'}$ et $[P_k,Q_{-k'}]=-i\hbar\delta_{kk'}$ :
> $$[m\omega Q_k+iP_k,\ m\omega'Q_{-k'}-iP_{-k'}]=\big(-im\omega\cdot i\hbar+im\omega'\cdot(-i\hbar)\big)\delta_{kk'}=m\hbar(\omega+\omega')\delta_{kk'}=2m\hbar\omega\,\delta_{kk'} .$$
> Pour $[a_k,a_{k'}]$ : $(-m\hbar\omega_k+m\hbar\omega_{k'})\delta_{k,-k'}=0$ car $\omega_{-k}=\omega_k$.
> Énergie : $\frac{P_kP_{-k}}{2m}=-\frac{\hbar\omega}4(a_k-a_{-k}^\dagger)(a_{-k}-a_k^\dagger)$, $\frac12m\omega^2Q_kQ_{-k}=\frac{\hbar\omega}4(a_k+a_{-k}^\dagger)(a_{-k}+a_k^\dagger)$ ; la somme vaut $\frac{\hbar\omega}4(2a_ka_k^\dagger+2a_{-k}^\dagger a_{-k})$.

**Vérifié** (calcul numérique, $N=7$, $\hbar=m=\omega_0=a=1$) : $F\,K\,F^\dagger=\mathrm{diag}(4\sin^2(ka/2))$ à $10^{-15}$ (diagonalisation de l'énergie potentielle, étape (ii)) ; l'identité $\frac1N\sum_{k\ne0}e^{ika(j-l)}=\delta_{jl}-\frac1N$ (ci-dessous).

> [!info]- Déplacements relatifs au centre de masse
> $u'_j=u_j-Q_0/\sqrt N$ : $[u'_j,p_l]=i\hbar(\delta_{jl}-\frac1N)$ (on retire le terme $k=0$ de $\frac1N\sum_ke^{ika(j-l)}=\delta_{jl}$). Les $N$ déplacements relatifs ne sont pas des variables canoniques indépendantes (somme nulle) ; l'écart $1/N$ disparaît quand $N\to\infty$. Numériquement ($N=7$, $j-l=-3$) : $-0{,}142857=-1/7$ ✓.

> [!warning]- Correction : « le facteur de masse de chaque mode est $Nm$ » (remarque « écueil historique »)
> **Source** (c04) : « le facteur de masse de chaque mode est la masse totale $Nm$ ».
> **Faux** : avec la normalisation unitaire de $Q_k,P_k$, chaque mode $k\ne0$ a la masse $m$ (voir $\frac{P_kP_{-k}}{2m}+\frac12m\omega_k^2Q_kQ_{-k}$) ; seul le mode $k=0$ porte la masse totale : $P_0=P_{\rm tot}/\sqrt N$, $\frac{P_0^2}{2m}=\frac{P_{\rm tot}^2}{2Nm}$. Le $N$ dans l'amplitude $\sqrt{\hbar/2Nm\omega_k}$ est un facteur de normalisation, pas une masse.
> Ce qui reste vrai : le phonon est une excitation collective de toute la chaîne et son énergie $\frac12\sum\hbar\omega_k$ de point zéro est non nulle ($\to$ Casimir dans [[QFT 03 Ligne continue et champ scalaire]]).

## Voir aussi

- [[QFT 01 Mecanique analytique et relativiste]] : EL, modes normaux $r<\infty$.
- [[QFT 03 Ligne continue et champ scalaire]] : $a\to0$, énergie du vide, Casimir.
- [[QFT 04 Espace de Fock CCR CAR]] : $\mathcal F_+(\mathfrak h)$ et $\hat H=d\Gamma(\omega)+E_0$.
- [[QFT 09 Ponts phonons Bogoliubov et Lieb-Liniger]] : phonons du gaz de Bose 1D.
- [[Maths 04 Distributions peigne et Poisson]] (sommes $\frac1N\sum e^{ik\cdot}$, peigne), [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]] (corde vibrante, modes), [[00 Index]].

> [!warning]- Erreurs corrigées dans les sources
> 1. **Signe de $M$** ($\ddot\Phi=M\Phi$ puis $+M\Phi=0$) : unifié (errata n°4).
> 2. **Normalisation de Fourier** $1/\sqrt{2\pi}$ vs $a/2\pi$ : les deux données (errata n°5).
> 3. **Chaîne semi-infinie** $k\in[0,\pi)\to(0,\pi)$ (errata n°6).
> 4. **Mode $k=0$ de la chaîne cyclique** : traité à part (errata n°10) ; $[u'_j,p_l]=i\hbar(\delta_{jl}-1/N)$.
> 5. **Positivité de $\varepsilon_0$** : preuve indépendante par Heisenberg (errata n°11).
> 6. **Non listée dans l'errata** : $\omega^2<0$ pour tout $\mu$ réel $\ne1$ est faux ($\mu<0$) ; équivalence correcte $|\mu|=1\iff0\le\omega^2\le4\omega_0^2$.
> 7. **Non listée** : « masse $Nm$ pour chaque mode » est faux (seul $k=0$).
> Vérifié numériquement : `val/chk_chaine.py` (relancé avec `python3 -I`), diagonalisation par DFT, $\mu=-2$. Les propriétés des fonctions d'Hermite sont renvoyées à [[Maths 05 Fourier et mecanique quantique]] (non revérifiées ici).
