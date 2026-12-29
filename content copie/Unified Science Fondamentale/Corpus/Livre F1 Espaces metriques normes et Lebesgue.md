---
title: "Livre F1 — Espaces métriques, normes, complétude, Lebesgue et L^p"
tags: [livre, fondations, analyse-fonctionnelle, mesure, Lebesgue, Banach, point-fixe, Baire]
---

# Livre F1 — Espaces métriques, normes, complétude, Lebesgue et $L^p$

> [!abstract] En bref
> Chapitres 1–2 du livre. On construit les **outils de base** de toute la suite : complétude (Banach), point fixe de Banach–Picard, théorème de Baire et ses trois corollaires (Banach–Steinhaus, application ouverte), compacité et dimension finie (Riesz), puis l'intégrale de Lebesgue (convergence monotone/dominée, Fubini–Tonelli), les espaces $L^p$ (Fischer–Riesz), convolution et régularisation.
> Fil conducteur : *résoudre = approcher + montrer que la limite existe (complétude)*; le choix de la norme dit ce que « converger » veut dire.
> Suite : [[Livre F2 Hilbert distributions et Sobolev]] (Hilbert, dualité, Fourier, Sobolev) puis [[Livre F3 Operateurs et theorie spectrale]]. Contexte et usage dans les problèmes du millénaire : [[Livre 00 Etat de l art et structures communes]].

Notation : $\mathbb K=\mathbb R$ ou $\mathbb C$. Algèbre linéaire sous-jacente : [[Maths 01 Algebre lineaire et Hilbert]].

---

## 1. Espaces métriques et normés

| Objet | Définition / énoncé clé |
|---|---|
| Distance | $d(x,y)=0\iff x=y$, symétrie, $d(x,z)\le d(x,y)+d(y,z)$ ; d'où $\lvert d(x,z)-d(y,z)\rvert\le d(x,y)$ |
| Fermé / adhérence | $x\in\overline A\iff\exists a_n\in A,\ a_n\to x$ ; $A$ fermé $\iff$ contient les limites de ses suites |
| Continuité | ($\varepsilon$-$\eta$) $\iff$ séquentielle $\iff$ images réciproques d'ouverts ouvertes |
| Norme | $\lVert\lambda x\rVert=\lvert\lambda\rvert\lVert x\rVert$, inégalité triangulaire ; $d=\lVert x-y\rVert$ |
| $\ell^p$ | $\lVert x\rVert_p=(\sum\lvert x_n\rvert^p)^{1/p}$, $\lVert x\rVert_\infty=\sup\lvert x_n\rvert$ ; $q$ conjugué : $1/p+1/q=1$ |

**Young** : $ab\le a^p/p+b^q/q$ (concavité de $\ln$).
**Hölder** : $\sum\lvert x_ny_n\rvert\le\lVert x\rVert_p\lVert y\rVert_q$ (normaliser, puis Young).
**Minkowski** : $\lVert x+y\rVert_p\le\lVert x\rVert_p+\lVert y\rVert_p$ pour $p\ge1$ (faux si $p<1$ : pour $p=\tfrac12$, $x=(1,0)$, $y=(0,1)$ : $\lVert x+y\rVert_{1/2}=4>2$).

> [!info]- Preuve de Minkowski (schéma)
> Pour $1<p<\infty$, $S_N=\sum_{n\le N}\lvert x_n+y_n\rvert^p\le\sum\lvert x_n\rvert\lvert x_n+y_n\rvert^{p-1}+\sum\lvert y_n\rvert\lvert x_n+y_n\rvert^{p-1}$. Comme $(p-1)q=p$, Hölder donne $\le(\lVert x\rVert_p+\lVert y\rVert_p)S_N^{1/q}$ ; on divise par $S_N^{1/q}$ puis $N\to\infty$.

## 2. Complétude

- $(x_n)$ de Cauchy : $d(x_n,x_m)\to0$. Convergente $\Rightarrow$ Cauchy ; Cauchy $\Rightarrow$ bornée ; Cauchy avec sous-suite convergente $\Rightarrow$ convergente.
- **Banach** = normé complet. $\mathbb K^n$, $\ell^p$ ($1\le p\le\infty$), $\mathcal B(X,E)$ et $C_b(X,E)$ (norme sup) sont complets.
- Fermé d'un complet = complet ; complet dans un métrique = fermé.
- **Critère des séries** : $E$ complet $\iff$ toute série $\sum u_n$ avec $\sum\lVert u_n\rVert<\infty$ converge.
- **Méthode en 3 temps** (récurrente) : limite candidate (coordonnée par coordonnée), appartenance à l'espace, convergence en norme. À $N$ fixé on fait d'abord $l\to\infty$, puis $N\to\infty$.
- Non-exemple : $(C([0,1]),\lVert\cdot\rVert_1)$ n'est pas complet (rampes $f_n$ de $0$ à $1$ autour de $\tfrac12$) ; sa complétion est $L^1$ (§7).
- **Complétion** : tout métrique est isométrique à une partie dense d'un complet (plongement $x\mapsto d(x,\cdot)-d(a,\cdot)$ dans $\mathcal B(X,\mathbb R)$).

> [!example]- Rampes dans $C([0,1])$ pour $\lVert\cdot\rVert_1$
> $f_n=0$ sur $[0,\tfrac12]$, $n(x-\tfrac12)$ sur $[\tfrac12,\tfrac12+\tfrac1n]$, puis $1$. $f_n-f_m$ est bornée par $1$ et nulle hors d'un intervalle de longueur $1/\min(n,m)$ : suite de Cauchy. Si $f_n\to f$ continue, $f=0$ sur $[0,\tfrac12]$ et $f=1$ sur $]\tfrac12,1]$ : contradiction avec la continuité en $\tfrac12$.

## 3. Applications linéaires continues

- Équivalent : continue en $0$ $\iff$ $\lVert ux\rVert\le C\lVert x\rVert$ $\iff$ lipschitzienne ; $\lVert u\rVert=\sup_{\lVert x\rVert\le1}\lVert ux\rVert$, $\lVert vu\rVert\le\lVert v\rVert\lVert u\rVert$.
- $F$ Banach $\Rightarrow\mathcal L(E,F)$ Banach ; en particulier le dual $E'$ est toujours complet.
- **Série de Neumann** : $\lVert u\rVert<1\Rightarrow\mathrm{Id}-u$ inversible, $(\mathrm{Id}-u)^{-1}=\sum u^n$, norme $\le(1-\lVert u\rVert)^{-1}$. Corollaire : les inversibles forment un ouvert.
- **Prolongement par densité** : $D$ dense, $F$ Banach, $u\in\mathcal L(D,F)$ $\Rightarrow$ prolongement unique $\tilde u$ avec $\lVert\tilde u\rVert=\lVert u\rVert$. (Sert à définir Fourier sur $L^2$, voir [[Livre F2 Hilbert distributions et Sobolev]] ; spectre d'un opérateur : [[Livre F3 Operateurs et theorie spectrale]].)

## 4. Compacité et dimension finie

Compact = toute suite a une sous-suite convergente (équivalent à Borel–Lebesgue en métrique, lemme du chap. 2).

| Théorème | Énoncé |
|---|---|
| Normes équivalentes | en dimension finie toutes les normes sont équivalentes (sphère $\lVert\cdot\rVert_1$ compacte, $N$ continue atteint un min $>0$) |
| Conséquences | dimension finie $\Rightarrow$ complet, sous-espaces fermés, applications linéaires continues |
| Lemme de Riesz | $F\subsetneq E$ fermé, $\theta<1$ : $\exists x$ unitaire, $d(x,F)\ge\theta$ |
| **Riesz** | boule unité fermée compacte $\iff\dim E<\infty$ |

Perte de compacité en dimension infinie = obstacle central des EDP ; remède : compacité faible ([[Livre F2 Hilbert distributions et Sobolev]]) + estimations (voir [[Livre NS2 Stokes Leray et solutions faibles]]).

## 5. Point fixe de Banach–Picard

> [!abstract] Théorème
> $(X,d)$ complet non vide, $d(fx,fy)\le k\,d(x,y)$, $k<1$. Alors $f$ a un unique point fixe $a$ et, pour tout $x_0$, $x_{n+1}=f(x_n)$ vérifie $d(x_n,a)\le\dfrac{k^n}{1-k}\,d(x_1,x_0)$.

**Cauchy–Lipschitz global** : $f$ continue, $L$-lipschitzienne en $x$ uniformément en $t$ $\Rightarrow$ solution $C^1$ unique de $x'=f(t,x)$ sur tout $[0,T]$. Preuve : norme de Bielecki $N(x)=\sup_t e^{-2Lt}\lvert x(t)\rvert$, $\Phi$ est $\tfrac12$-contractante.

Contre-exemples : sans Lipschitz, $x'=\sqrt{\lvert x\rvert}$, $x(0)=0$ admet $0$ et $t^2/4$ ; sans caractère global, $x'=x^2$, $x(0)=1$ explose en $t=1$ ($x=1/(1-t)$). Cette dichotomie existence locale/globale structure [[Livre NS3 Solutions fortes et explosion]].

> [!tip]- Variantes du point fixe (exercice corrigé)
> 1. Si $f^p$ est contractante : $a$ point fixe de $f^p$, alors $f^p(fa)=f(f^pa)=fa$, donc $fa=a$ par unicité ; les $p$ sous-suites $f^{mp+r}(x)=(f^p)^m(f^rx)$ tendent vers $a$.
> 2. $K$ compact, $d(fx,fy)<d(x,y)$ : $g(x)=d(x,fx)$ est continue, atteint son min en $a$ ; si $fa\ne a$, $g(fa)<g(a)$. Pour $x_n=f^n x$, $d(x_n,a)\downarrow\ell$ ; si $x_{n_k}\to b$, $d(fb,a)=\ell=d(b,a)$, donc $b=a$ et $\ell=0$.
> 3. La compacité ne peut être remplacée par la complétude : $f(x)=x+1/x$ sur $[1,\infty[$ vérifie $f(x)-f(y)=(x-y)(1-\tfrac1{xy})$ (facteur dans $[0,1[$), mais $f(x)>x$ : pas de point fixe.

> [!tip]- Lemme bilinéaire abstrait (moteur des solutions « douces »)
> $E$ Banach, $B$ bilinéaire avec $\lVert B(x,y)\rVert\le\eta\lVert x\rVert\lVert y\rVert$, $4\eta\lVert y\rVert<1$. Alors $x=y+B(x,x)$ a une solution avec $\lVert x\rVert\le2\lVert y\rVert$, unique dans la boule ouverte de rayon $1/(2\eta)$, et $y\mapsto x$ est localement lipschitzienne.
> *Preuve.* $r=2\lVert y\rVert$, $\Phi x=y+B(x,x)$ ; $\lVert\Phi x\rVert\le\lVert y\rVert(1+4\eta\lVert y\rVert)\le r$ et $B(x,x)-B(z,z)=B(x,x-z)+B(x-z,z)$ donne contraction de rapport $4\eta\lVert y\rVert<1$. La constante $4$ est optimale : pour $E=\mathbb R$, $x=y+\eta x^2$ a une racine réelle ssi $4\eta y\le1$.
> Application : équation de Duhamel de Navier–Stokes, voir [[Livre NS3 Solutions fortes et explosion]].

## 6. Baire et ses conséquences

> [!abstract] Baire
> $X$ complet : une intersection dénombrable d'ouverts denses est dense. Corollaire : si $X\ne\varnothing$ complet $=\bigcup F_n$ (fermés), un $F_n$ est d'intérieur non vide.

- **Banach–Steinhaus** : $E$ Banach, $\sup_i\lVert u_ix\rVert<\infty$ pour tout $x$ $\Rightarrow\sup_i\lVert u_i\rVert<\infty$. (Preuve : $F_n=\{x:\forall i,\lVert u_ix\rVert\le n\}$ fermés ; l'un contient $\overline B(a,r)$ ; $\lVert u_ih\rVert\le2n$ pour $\lVert h\rVert\le r$.) Corollaire : si $u_nx\to ux$ pour tout $x$, $u$ est linéaire continue, mais $\lVert u_n-u\rVert\to0$ est faux en général ($x\mapsto x_n$ sur $\ell^2$).
- **Application ouverte** : $E,F$ Banach, $u$ surjective continue $\Rightarrow$ $u$ ouverte ; si bijective, $u^{-1}$ continue. (La complétude de $F$ sert à Baire, celle de $E$ à sommer $\sum x_k$.)
- Un Banach de dimension infinie n'a pas de base algébrique dénombrable ($E=\bigcup\mathrm{Vect}(e_1..e_n)$, fermés d'intérieur vide).

> [!example]- Divergence d'une série de Fourier (Banach–Steinhaus)
> $E=C_{2\pi}$ (norme sup), $\ell_N(f)=S_Nf(0)=\frac1{2\pi}\int fD_N$, $D_N(t)=\dfrac{\sin((N+\frac12)t)}{\sin(t/2)}$.
> - $\lVert\ell_N\rVert=L_N=\frac1{2\pi}\int\lvert D_N\rvert$ (tester $f_\varepsilon=D_N/(\lvert D_N\rvert+\varepsilon)$).
> - $L_N\ge\frac2\pi\int_0^{(N+\frac12)\pi}\frac{\lvert\sin u\rvert}u\,du\ge\frac4{\pi^2}\sum_{k\le N}\frac1k\to\infty$ (utiliser $\sin(t/2)\le t/2$).
> - Donc il existe $f$ continue dont la série de Fourier diverge en $0$ ; l'ensemble de ces $f$ est même un $G_\delta$ dense. Preuve non constructive. Les moyennes de Fejér (noyau $\ge0$) convergent toujours, voir [[Livre F2 Hilbert distributions et Sobolev]] et [[Maths 03 Transformee de Fourier L1 L2]].

> [!example]- Fonction polynomiale point par point (Baire)
> $f\in C^\infty(\mathbb R)$ avec $\forall x\,\exists n,\ f^{(n)}(x)=0$ est un polynôme. $\Omega$ = points où $f$ est localement polynomiale, $F=\mathbb R\setminus\Omega$ (fermé). (1) $f$ est polynomiale sur tout intervalle de $\Omega$ (connexité). (2) $F$ sans point isolé (les polynômes à gauche/droite ont mêmes dérivées en $a$). (3) Si $F\ne\varnothing$ : $F=\bigcup_n F\cap\{f^{(n)}=0\}$, Baire dans $F$ complet fournit un intervalle $I$ avec $f^{(n)}=0$ sur $F\cap I$. (4) Alors $f^{(m)}=0$ sur $F\cap I$ pour $m\ge n$ ; sur une composante $J$ de $I\setminus F$, $f$ est polynôme de degré $d<n$ (sinon $f^{(d)}$ constante non nulle contredit la continuité à l'extrémité), donc $f^{(n)}=0$ sur $I$, d'où $I\subset\Omega$ : contradiction.

## 7. Mesures et intégrale de Lebesgue

**Tribu, mesure** : $\sigma$-additivité ; continuité par le bas toujours, par le haut si $\mu(A_1)<\infty$ (faux pour la mesure de comptage et $A_n=\{k\ge n\}$).
**Lemme de Dynkin** : un $\lambda$-système contenant un $\pi$-système $\mathcal C$ contient $\sigma(\mathcal C)$. $\Rightarrow$ **unicité des mesures** égales sur un $\pi$-système engendrant, avec $X_k\uparrow X$ de mesure finie dans $\mathcal C$.
**Carathéodory** : les parties $\mu^*$-mesurables forment une tribu et $\mu^*$ y est une mesure. Avec $\lambda^*(A)=\inf\sum\lvert P_k\rvert$ (pavés ouverts) : $\lambda^*(Q)=\lvert Q\rvert$ pour un pavé (Borel–Lebesgue + grille), boréliens mesurables, $\lambda$ unique, invariante par translation, $\lambda(cA)=\lvert c\rvert^d\lambda(A)$.
**Régularité** : $A$ mesurable, $\exists F\subset A\subset U$ ($F$ fermé, compact si $\lambda(A)<\infty$, $U$ ouvert) avec $\lambda(U\setminus F)<\varepsilon$.

**Intégrale** : $f\ge0$ : $\int f=\sup\{\int s:\ s\text{ étagée},\ 0\le s\le f\}$ ; $s_n=\min(n,2^{-n}\lfloor2^nf\rfloor)\uparrow f$.

| Théorème | Énoncé |
|---|---|
| Convergence monotone (Levi) | $0\le f_n\uparrow f\Rightarrow\int f_n\uparrow\int f$ ; $\int\sum f_n=\sum\int f_n$ |
| Fatou | $\int\liminf f_n\le\liminf\int f_n$ |
| Markov | $\mu(f\ge a)\le\frac1a\int f$ ; $\int f=0\iff f=0$ p.p. |
| Convergence dominée | $f_n\to f$ p.p., $\lvert f_n\rvert\le g\in L^1\Rightarrow\int\lvert f_n-f\rvert\to0$ |
| Dérivation sous $\int$ | $\lvert\partial_tf\rvert\le g\in L^1\Rightarrow F'=\int\partial_tf$ |
| Tonelli | $f\ge0$ sur le produit $\sigma$-fini : intégrales itérées égales dans tout ordre |
| Fubini | $f\in L^1(\pi)$ : idem, avec $f(x,\cdot)\in L^1$ p.p. ; **vérifier $\int\lvert f\rvert<\infty$ par Tonelli d'abord** |

Contre-exemple Fubini : comptage sur $\mathbb N^2$, $a_{n,n}=1$, $a_{n,n+1}=-1$ : sommes par lignes $=0$, par colonnes $=1$.

> [!tip]- Les trois fuites de masse
> $f_n=n\mathbf 1_{]0,1/n[}$ (concentration), $g_n=\mathbf 1_{[n,n+1]}$ (fuite à l'infini), $h_n=\frac1n\mathbf 1_{[0,n]}$ (étalement) tendent vers $0$ partout, $\int=1$. Aucune majorante intégrable : $\sup g_n=\mathbf 1_{[1,\infty[}$, $\sup h_n(x)\ge\frac1{x+1}$, $\int\sup f_m\ge\sum\frac1{n+1}=\infty$. Fatou strict : $0<1$.

> [!tip]- Intégrale de Dirichlet $\int_0^\infty\frac{\sin x}x dx=\frac\pi2$
> $F(t)=\int_0^\infty e^{-tx}\frac{\sin x}xdx$. $\frac{\sin x}x\notin L^1$ (sur $[k\pi,(k+1)\pi]$, $\int\ge\frac2{(k+1)\pi}$). Pour $t>0$, dérivation sous $\int$ (majorant $e^{-t_0x}$) : $F'=-\frac1{1+t^2}$, $F(\infty)=0$ donc $F=\frac\pi2-\arctan t$. Estimation uniforme (IPP, $g=e^{-tx}/x$ décroissante) : $\lvert\int_A^Be^{-tx}\frac{\sin x}x\rvert\le\frac2A$ ; faire $t\to0$ à $A$ fixé puis $A\to\infty$.

> [!tip]- Gaussienne et $\Gamma\zeta$
> $I^2=\int_0^\infty\!\!\int_0^\infty e^{-x^2(1+t^2)}x\,dt\,dx=\int_0^\infty\frac{dt}{2(1+t^2)}=\frac\pi4$ (Tonelli, $y=xt$), donc $\int_{\mathbb R}e^{-x^2/2}=\sqrt{2\pi}$ et $\mathcal F(e^{-x^2/2})=\sqrt{2\pi}e^{-\xi^2/2}$ (EDO $F'=-\xi F$). Pour $\operatorname{Re}s>1$ : $\Gamma(s)\zeta(s)=\int_0^\infty\frac{x^{s-1}}{e^x-1}dx$ (développer $\frac1{e^x-1}=\sum e^{-nx}$, Tonelli sur les modules puis Fubini). Voir [[Livre RH1 Dirichlet et equation fonctionnelle]].

## 8. Espaces $L^p$

- $\lVert f\rVert_p=(\int\lvert f\rvert^p)^{1/p}$ sur les classes p.p. ; $\lVert f\rVert_\infty=\operatorname{ess\,sup}$ (borne inf atteinte). Hölder, Minkowski comme en §1.
- **Fischer–Riesz** : $L^p(\mu)$ est un Banach, $1\le p\le\infty$. Preuve par critère des séries : $G=\sum\lvert f_n\rvert$, Minkowski + convergence monotone donnent $\lVert G\rVert_p\le\sum\lVert f_n\rVert_p$.
- **Sous-suite** : $f_n\to f$ dans $L^p$ ($p<\infty$) $\Rightarrow$ sous-suite p.p. et dominée par un élément de $L^p$. (La suite complète peut ne converger en aucun point : « bosse glissante » $f_n=\mathbf 1_{[j2^{-m},(j+1)2^{-m}[}$, $n=2^m+j$.)
- **Interpolation** : (a) $\mu(X)<\infty$, $p<q$ : $\lVert f\rVert_p\le\mu(X)^{1/p-1/q}\lVert f\rVert_q$ ; (b) $\frac1r=\frac\theta p+\frac{1-\theta}q$ : $\lVert f\rVert_r\le\lVert f\rVert_p^\theta\lVert f\rVert_q^{1-\theta}$. Sur $\mathbb R$ aucune inclusion entre $L^p$ et $L^q$ ($x^{-\alpha}\mathbf 1_{]0,1[}$ et $x^{-\beta}\mathbf 1_{]1,\infty[}$).
- Si $0<\mu(X)<\infty$ et $f\in L^\infty$ : $\lVert f\rVert_p\to\lVert f\rVert_\infty$.

## 9. Densité, convolution, régularisation

- Étagées à support de mesure finie denses dans $L^p$ ($p<\infty$) ; $C_c(\mathbb R^d)$ dense (régularité de $\lambda$ + fonction d'Urysohn $\frac{d(x,\Omega^c)}{d(x,\Omega^c)+d(x,K)}$).
- **Continuité des translations** : $\lVert\tau_hf-f\rVert_p\to0$ ($p<\infty$ ; faux dans $L^\infty$).
- **Young** : $\lVert f*g\rVert_p\le\lVert f\rVert_1\lVert g\rVert_p$ ; version générale $\frac1p+\frac1q=1+\frac1r\Rightarrow\lVert f*g\rVert_r\le\lVert f\rVert_p\lVert g\rVert_q$ (Hölder à trois facteurs).
- **Régularisation** : $\rho_\varepsilon(x)=\varepsilon^{-d}\rho(x/\varepsilon)$, $\rho=c\,e^{-1/(1-\lvert x\rvert^2)}\mathbf 1_{\lvert x\rvert<1}$ : $\rho_\varepsilon*f\in C^\infty$ et $\to f$ dans $L^p$ ; donc $C_c^\infty$ dense.
- **Lemme fondamental** : $f\in L^1_{loc}$, $\int f\varphi=0\ \forall\varphi\in C_c^\infty\Rightarrow f=0$ p.p. $\Rightarrow$ origine des distributions ([[Livre F2 Hilbert distributions et Sobolev]], [[Maths 04 Distributions peigne et Poisson]]).

> [!tip]- Inégalité de Hardy $\lVert Hf\rVert_p\le\frac p{p-1}\lVert f\rVert_p$, $Hf(x)=\frac1x\int_0^xf$
> Minkowski intégral : $G(x)=\int F(x,y)d\nu(y)$ $\Rightarrow\lVert G\rVert_p\le\int\lVert F(\cdot,y)\rVert_pd\nu$ (tronquer $G_n=\min(G,n)\mathbf 1_{X_n}$, $\int G_n^p\le\int G_n^{p-1}G$, Tonelli + Hölder). Avec $Hf(x)=\int_0^1f(tx)dt$ et $\lVert f(t\cdot)\rVert_p=t^{-1/p}\lVert f\rVert_p$ : constante $\int_0^1t^{-1/p}dt=\frac p{p-1}$. Optimalité : $f_A=x^{-1/p}\mathbf 1_{[1,A]}$, $Hf_A=q\,x^{-1/p}(1-x^{-1/q})$ ($q$ conjugué), rapport $\to q^p$ quand $A\to\infty$. Faux pour $p=1$ : $Hf\sim1/x$.

> [!tip]- Perte de compacité dans $L^p$ : trois mécanismes
> $a_n=\sin(nx)$ (oscillation), $b_n=n^{d/p}\varphi(nx)$ (concentration), $c_n=\varphi(\cdot-ne_1)$ (translation) sont bornées dans $L^p$ ($1<p<\infty$), tendent faiblement vers $0$ mais sans sous-suite convergente en norme. $\int a_n g=\frac1n\int\cos(nx)g'\to0$ ; $\lvert\int b_ng\rvert\le\lVert g\rVert_\infty n^{d/p-d}\lVert\varphi\rVert_1\to0$ ; et $\lVert b_n\rVert_s=n^{d(1/p-1/s)}\lVert\varphi\rVert_s\to0$ pour $s<p$. Surtout : $a_n\rightharpoonup0$ mais $a_n^2\rightharpoonup\frac12$ — la limite faible d'un produit n'est pas le produit des limites : c'est la difficulté du terme $(u\cdot\nabla)u$ ([[Livre NS2 Stokes Leray et solutions faibles]]).

> [!tip]- Lemme de Brézis–Lieb et de Scheffé
> *Scheffé* : $f_n\to f$ p.p., $\lVert f_n\rVert_1\to\lVert f\rVert_1\Rightarrow f_n\to f$ dans $L^1$ (Fatou sur $g_n=\lvert f_n\rvert+\lvert f\rvert-\lvert f_n-f\rvert\ge0$). *Brézis–Lieb* : $(f_n)$ bornée dans $L^p$, $f_n\to f$ p.p. $\Rightarrow\lVert f_n\rVert_p^p-\lVert f_n-f\rVert_p^p\to\lVert f\rVert_p^p$ ; en particulier si $\lVert f_n\rVert_p\to\lVert f\rVert_p$ alors $f_n\to f$ dans $L^p$. Preuve : $\big\lvert\lvert a+b\rvert^p-\lvert a\rvert^p\big\rvert\le\varepsilon\lvert a\rvert^p+C_\varepsilon\lvert b\rvert^p$, puis convergence dominée.

> [!tip]- Chaleur dans $L^p$ (esquisse)
> $G_t=(4\pi\nu t)^{-d/2}e^{-\lvert x\rvert^2/4\nu t}$, $u=G_t*f$ : $\partial_tu=\nu\Delta u$, $u(t)\to f$ dans $L^p$, $\lVert u(t)\rVert_q\le(4\pi\nu t)^{-\frac d2(\frac1p-\frac1q)}\lVert f\rVert_p$ (Young + $\lVert G_t\rVert_r\le(4\pi\nu t)^{-\frac d2(1-\frac1r)}$) et $\lVert\partial_iG_t\rVert_1=t^{-1/2}\lVert\partial_iG_1\rVert_1$ : le facteur $(t-s)^{-1/2}$ est intégrable, clé de l'existence locale ([[Livre NS3 Solutions fortes et explosion]]). Voir aussi la version numérique : [[Calcul 02 Equation de la chaleur et schemas]].

## 10. Vérification express et ordres de grandeur

> [!success]- Vérifications numériques effectuées (scripts hors vault)
> - Constante de Lebesgue : $L_{30}\approx2{,}656\ge\frac4{\pi^2}\sum_{k\le30}\frac1k\approx1{,}619$ : la minoration est vérifiée (et croît bien comme $\log N$).
> - $\int_0^\pi x(\pi-x)/\pi\,dx=\pi^2/6$ (réutilisé en F3) : vérifié.
> - Constante de Hardy, Young général, $\Gamma\zeta$ : vérifiés à la main (pas numériquement). Seuil $4\eta\lVert y\rVert<1$ du lemme bilinéaire : discriminant $1-4\eta y$, à la main.

---

## Voir aussi
- [[Livre F2 Hilbert distributions et Sobolev]] — Hilbert, Hahn–Banach, Fourier, Sobolev (la suite directe).
- [[Livre F3 Operateurs et theorie spectrale]] — spectre, compacts, théorème spectral.
- [[Livre F6 Probabilites et calcul]] — mesures produit, $L^p$ en probabilités.
- [[Livre F4 Analyse complexe et fonctions entieres]] — séries de Dirichlet, $\Gamma$.
- [[Livre NS1 Lois de conservation Euler Navier-Stokes]], [[Livre NS2 Stokes Leray et solutions faibles]], [[Livre NS3 Solutions fortes et explosion]] — usages de Hölder, point fixe, compacité faible.
- [[Maths 01 Algebre lineaire et Hilbert]], [[Maths 03 Transformee de Fourier L1 L2]], [[Livre 00 Etat de l art et structures communes]].

> [!warning]- Erreurs corrigées dans les sources
> Relecture complète des chapitres 1–2 (cours, complément, synthèse, exercices) : **aucune erreur mathématique** détectée dans les énoncés et preuves. Constantes et formules centrales recalculées (Hardy $p/(p-1)$, Dirichlet $\pi/2$, Gauss, Young général, $\zeta(2)$ via Parseval, $\Gamma\zeta$). Précisions/améliorations apportées dans la note :
> - **Hölder ≠ Jensen** (ch. 2, régularisation) : « Hölder pour la mesure de probabilité $\rho(z)dz$ » est en réalité l'inégalité de **Jensen** (convexité de $t\mapsto t^p$) ; le résultat $\lVert\rho_\varepsilon*f-f\rVert_p^p\le\int\rho\,\lVert\tau_{\varepsilon z}f-f\rVert_p^p$ est correct.
> - **Fubini** : la source applique correctement Tonelli à $\lvert f\rvert$ puis Fubini ; on a insisté sur ce **ordre obligatoire** (le contre-exemple $\mathbb N^2$ montre que sinon la conclusion est fausse).
> - **Ordre des quantificateurs** dans $\ell^p$ complet : d'abord $l\to\infty$ à $N$ fixé, puis $N\to\infty$ (la source le dit en remarque ; mis en évidence ici).
> - Le **théorème de Borel–Lebesgue** est « admis pour le chapitre 8 » dans l'énoncé de compacité ; en fait il est démontré dès le chapitre 2 (lemme des recouvrements finis) : référence corrigée.
