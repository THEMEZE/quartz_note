---
title: "Livre F2 — Hilbert, Hahn–Banach, convergence faible, distributions, Fourier et Sobolev"
tags: [livre, fondations, Hilbert, dualite, distributions, Fourier, Sobolev, Rellich]
---

# Livre F2 — Hilbert, dualité, distributions, Fourier, Sobolev

> [!abstract] En bref
> Chapitres 3–4 du livre. **Ch. 3** : géométrie hilbertienne (projection sur un convexe fermé, Riesz–Fréchet, Lax–Milgram, bases hilbertiennes, Fourier dans $L^2$), Hahn–Banach, convergence faible (Mazur, compacité faible), Radon–Nikodym et dualité de $L^p$.
> **Ch. 4** : distributions, transformée de Fourier ($\mathcal S$, Plancherel, $\mathcal S'$, Poisson), espaces de Sobolev, inégalités de Sobolev–Ladyzhenskaya, Poincaré et Rellich.
> Rôle : donner le cadre des **solutions faibles** (énergie dans un Hilbert, extraction faible, passage à la limite) utilisé en [[Livre NS2 Stokes Leray et solutions faibles]] et la définition précise des opérateurs de [[Livre F3 Operateurs et theorie spectrale]]. Prérequis : [[Livre F1 Espaces metriques normes et Lebesgue]].

Convention (physiciens) : $\langle\cdot,\cdot\rangle$ **antilinéaire à gauche**, linéaire à droite. Le crochet de dualité des distributions $\langle T,\varphi\rangle$ est, lui, **bilinéaire**.

---

## 1. Géométrie hilbertienne

- Cauchy–Schwarz $\lvert\langle x,y\rangle\rvert\le\lVert x\rVert\lVert y\rVert$ ; parallélogramme $\lVert x+y\rVert^2+\lVert x-y\rVert^2=2\lVert x\rVert^2+2\lVert y\rVert^2$. Un Banach dont la norme ne vérifie pas le parallélogramme n'est pas hilbertien (ex. $C([0,1])$, norme sup, $f=1$, $g=x$ : $5\ne4$).
- Exemple fondamental : $L^2(\mu)$, $\langle f,g\rangle=\int\bar fg$.

> [!abstract] Projection sur un convexe fermé
> $C$ convexe fermé non vide d'un Hilbert, $x\in H$ : il existe un unique $p=P_Cx\in C$ minimisant $d(x,C)$ ; c'est l'unique $p\in C$ avec $\operatorname{Re}\langle x-p,c-p\rangle\le0$ $\forall c\in C$ ; $P_C$ est $1$-lipschitzienne.
> Si $F$ sous-espace fermé : $H=F\oplus F^\perp$, $P_F$ linéaire de norme $\le1$ ; $G$ dense $\iff G^\perp=\{0\}$.

*Schéma.* Suite minimisante, parallélogramme : $\lVert c_n-c_m\rVert^2\le2\lVert x-c_n\rVert^2+2\lVert x-c_m\rVert^2-4\delta^2\to0$ (convexité : $\frac{c_n+c_m}2\in C$). Caractérisation par $t\to0$ dans $\lVert x-p-t(c-p)\rVert^2\ge\lVert x-p\rVert^2$.

> [!tip]- Trois projections
> (a) Boule unité fermée : $p=x/\max(1,\lVert x\rVert)$. (b) Cône $\{g\ge0\}\subset L^2$ : $Pf=f_+$ (car $\langle -f_-,g-f_+\rangle=-\int f_-g\le0$). (c) Constantes dans $L^2(0,1)$ : $m=\int_0^1f$ — cas le plus simple d'espérance conditionnelle ([[Livre F6 Probabilites et calcul]]).

> [!tip]- Meilleure approximation quadratique (Legendre) — vérifié
> $\min_{a,b,c}\int_{-1}^1(x^3-ax^2-bx-c)^2dx$ : $x^3-P\perp1,x,x^2$ ; parité $\Rightarrow a=c=0$, $\int(x^3-bx)x=\frac25-\frac{2b}3=0$, $b=\frac35$. Pythagore : minimum $=\frac27-\frac9{25}\cdot\frac23=\frac8{175}$ (vérifié numériquement : $0{,}0457142857$).

## 2. Riesz–Fréchet et Lax–Milgram

- **Riesz–Fréchet** : $\varphi\in H'\Rightarrow\exists!a$ avec $\varphi=\langle a,\cdot\rangle$, $\lVert a\rVert=\lVert\varphi\rVert$. (Preuve : $e\in(\ker\varphi)^\perp$ unitaire, $a=\overline{\varphi(e)}\,e$.) L'application $a\mapsto\varphi$ est **antilinéaire** (bras/kets).
- **Lax–Milgram** : $a$ sesquilinéaire continue ($\lvert a(u,v)\rvert\le M\lVert u\rVert\lVert v\rVert$) et coercive ($\operatorname{Re}a(u,u)\ge\alpha\lVert u\rVert^2$) $\Rightarrow$ $\forall\ell\in H'$, $\exists!u$, $a(u,v)=\ell(v)$ $\forall v$, $\lVert u\rVert\le\lVert\ell\rVert/\alpha$. (Preuve : $A$ avec $\lVert Au\rVert\ge\alpha\lVert u\rVert$, image fermée et orthogonal nul.)
- **Stampacchia** (inéquation variationnelle sur un convexe fermé $K$) : $u=P_K(u-\rho(Au-f))$ est contractante pour $\rho=\alpha/M^2$ (facteur $1-\alpha^2/M^2$) ; si $a$ est symétrique, $u$ minimise $J=\frac12a(v,v)-L(v)$ sur $K$.

> [!example]- Du faible au classique : $-u''+qu=f$, $u(0)=u(1)=0$
> $H=\{u=\int_0^xg:\ g\in L^2,\int g=0\}$, $\langle u,v\rangle=\int u'v'$ ; Hilbert (isométrique à $\{1\}^\perp\subset L^2$), et $\sup\lvert u\rvert\le\lVert u\rVert$. $a(u,v)=\int u'v'+\int quv$ est coercive : Lax–Milgram donne $u$ faible unique. Régularité par un argument **distinct** : avec $F=\int_0^x(qu-f)$, Fubini donne $\int(u'-F)v'=0$ ; choisir $v'=u'-F-m$ ($m=\int(u'-F)$) force $u'=F+m$ p.p. Si $q,f$ continues, $u\in C^2$.
> Schéma de toute la théorie moderne des EDP : espace d'énergie → existence faible (théorème abstrait) → régularité. Pour Navier–Stokes 3D la première étape est connue (Leray), la seconde est le problème ([[Livre NS3 Solutions fortes et explosion]]).

## 3. Bases hilbertiennes

- Suite orthonormée $(e_n)$, $F=\overline{\operatorname{span}}$ : $\sum\lvert\langle e_n,x\rangle\rvert^2\le\lVert x\rVert^2$ (Bessel), $P_Fx=\sum\langle e_n,x\rangle e_n$ ; $\sum c_ne_n$ converge ssi $c\in\ell^2$.
- **Base** $\iff$ Parseval $\lVert x\rVert^2=\sum\lvert\langle e_n,x\rangle\rvert^2$ $\iff$ $F^\perp=0$. Tout Hilbert séparable de dim. infinie $\cong\ell^2$.
- **Base de Fourier** : $e_n=e^{inx}/\sqrt{2\pi}$ base de $L^2(0,2\pi)$. Preuve : noyau de Fejér $K_N=\frac1N\sum_{n<N}D_n=\frac1N\frac{\sin^2(Nt/2)}{\sin^2(t/2)}\ge0$, $\frac1{2\pi}\int K_N=1$, $K_N\le\frac1{N\sin^2(\delta/2)}$ pour $\lvert t\rvert\ge\delta$ : $\sigma_Nf\to f$ uniformément pour $f$ continue périodique, puis densité de $C_c$ dans $L^2$. Voir [[Maths 03 Transformee de Fourier L1 L2]] et la physique de la corde : [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]].
- Contraste avec [[Livre F1 Espaces metriques normes et Lebesgue]] : les sommes de Fourier $S_Nf$ peuvent diverger (Banach–Steinhaus), les moyennes de Fejér jamais : la **positivité** du noyau fait la différence.

> [!tip]- $\zeta(2)$ par Parseval, Wirtinger, isopérimétrique
> $f(x)=x$ sur $]-\pi,\pi[$ : $c_0=0$, $c_n=\frac1{2\pi}\int xe^{-inx}dx=i(-1)^n/n$ ; Parseval $\sum\lvert c_n\rvert^2=\frac1{2\pi}\int x^2=\frac{\pi^2}3$, donc $2\zeta(2)=\frac{\pi^2}3$, $\zeta(2)=\frac{\pi^2}6$.
> **Wirtinger** : $f$ $C^1$, $2\pi$-périodique, moyenne nulle : $\int f^2\le\int f'^2$ (car $c_k(f')=ik\,c_k$), égalité ssi $f=a\cos t+b\sin t$. **Isopérimétrique** : courbe plane fermée simple de longueur $\ell$, aire $\mathsf a$ : paramétrer à vitesse $\ell/2\pi$, $x$ centré, $2xy'=x^2+y'^2-(x-y')^2$ donne $4\pi\mathsf a\le\ell^2$.

> [!tip]- Théorème ergodique de von Neumann
> $\lVert U\rVert\le1$, $M_N=\frac1N\sum_{n<N}U^n$ : $M_Nx\to Px$, projecteur sur $\ker(\mathrm{Id}-U)$. Clé : $Ux=x\Rightarrow U^*x=x$ ($\lVert U^*x-x\rVert^2\le0$), donc $H=\ker(\mathrm{Id}-U)\oplus\overline{\operatorname{Im}(\mathrm{Id}-U)}$ ; sur $x=y-Uy$, $M_Nx=(y-U^Ny)/N\to0$. (Version élémentaire du déphasage en physique quantique.)

## 4. Hahn–Banach et séparation

> [!abstract] Hahn–Banach
> **Analytique** : $p$ sous-linéaire, $g\le p$ sur $G$ $\Rightarrow$ prolongement linéaire $f\le p$ sur $E$ (un pas : $\alpha$ entre $\sup(f(x)-p(x-x_0))$ et $\inf(p(y+x_0)-f(y))$ ; Zorn **[admis]**). **Normé** : $g\in G'$ se prolonge en $f\in E'$ avec $\lVert f\rVert=\lVert g\rVert$ (complexe : $f(x)=U(x)-iU(ix)$).
> Corollaires : $\forall x\ne0\ \exists f$, $\lVert f\rVert=1$, $f(x)=\lVert x\rVert$ ; $\lVert x\rVert=\max_{\lVert f\rVert\le1}\lvert f(x)\rvert$ ; $x_0\notin\overline F\Rightarrow\exists f$ nulle sur $F$, $f(x_0)\ne0$. L'injection canonique $J:E\to E''$ est isométrique ; $E$ **réflexif** si $J$ surjective.
> **Séparation** (jauge d'un ouvert convexe) : $A$ ouvert convexe, $B$ convexe, disjoints : $f(a)<\gamma\le f(b)$ ; si $C$ convexe fermé, $x_0\notin C$ : séparation stricte.

Limite de Banach : sur $\ell^\infty$ il existe $L$ invariante par décalage avec $\liminf x\le L(x)\le\limsup x$ ($p(x)=\limsup\frac1n\sum_{k<n}x_k$) ; elle ne vient pas d'un élément de $\ell^1$ ($L(e_n)=0$ mais $L(1,1,\dots)=1$) : $(\ell^\infty)'\ne\ell^1$.

## 5. Convergence faible

- $x_n\rightharpoonup x$ ssi $f(x_n)\to f(x)$ $\forall f\in E'$ ; faible-$*$ dans $E'$ : $f_n(x)\to f(x)$ $\forall x$. Limite unique, suite faiblement convergente bornée (Banach–Steinhaus), $\lVert x\rVert\le\liminf\lVert x_n\rVert$.
- **Mazur** : un convexe fermé contient les limites faibles de ses suites ; donc des combinaisons convexes de $x_n$ convergent **fortement** vers $x$.
- **Compacité faible** (Hilbert) : toute suite bornée a une sous-suite faiblement convergente (procédé diagonal sur une suite dense de $V=\overline{\operatorname{span}}(x_n)$, puis Riesz). **Banach–Alaoglu séquentiel** : $E$ séparable, suite bornée de $E'$ $\Rightarrow$ sous-suite faible-$*$.
- Dans un Hilbert : $x_n\rightharpoonup x$ et $\lVert x_n\rVert\to\lVert x\rVert\Rightarrow x_n\to x$ ; $x_n\rightharpoonup x$, $y_n\to y$ $\Rightarrow\langle x_n,y_n\rangle\to\langle x,y\rangle$ (faux si les deux sont seulement faibles : $e_n$, $\langle e_n,e_n\rangle=1$) ; une suite orthonormée tend faiblement vers $0$.

> [!tip]- Méthode directe du calcul des variations
> $J$ continue, **convexe**, coercive sur un Hilbert : suite minimisante bornée, limite faible $x$ ; $\{J\le\lambda\}$ est convexe fermé donc contient $x$ (Mazur) : $J(x)=\inf J$. Sans convexité, faux : $J(x)=(\lVert x\rVert^2-1)^2+\sum x_n^2/n$ sur $\ell^2$ a $\inf=0$ non atteint ($J(e_n)=1/n$, $e_n\rightharpoonup0$, $J(0)=1$). La convexité (semi-continuité faible) est l'hypothèse qui sauve la compacité faible.

> [!tip]- Adjoint et Hellinger–Toeplitz
> $A\in\mathcal L(H)$ : $A^*$ unique avec $\langle A^*x,y\rangle=\langle x,Ay\rangle$, $\lVert A^*\rVert=\lVert A\rVert$, $\lVert A^*A\rVert=\lVert A\rVert^2$, $\ker A^*=(\operatorname{Im}A)^\perp$. **Hellinger–Toeplitz** : $A$ linéaire définie partout et symétrique est bornée (Banach–Steinhaus sur $\varphi_x=\langle Ax,\cdot\rangle$). Donc un symétrique **non borné** (position, hamiltonien) ne peut être défini sur tout $H$ : le domaine fait partie de la définition ; voir [[Livre F3 Operateurs et theorie spectrale]].

## 6. Radon–Nikodym et dualité de $L^p$

- **Radon–Nikodym** (von Neumann, $\mu,\nu$ finies, $\nu\ll\mu$) : $\nu=w\,\mu$, $w\in L^1(\mu)$. Preuve : $\rho=\mu+\nu$, Riesz dans $L^2(\rho)$ donne $\int f\,d\nu=\int fh\,d\rho$, $0\le h\le1$ ; $\int f(1-h)d\nu=\int fh\,d\mu$ ; $\mu(h=1)=0$ donc $\nu(h=1)=0$ ; $f=g(1+h+\dots+h^n)$ et convergence monotone : $w=h/(1-h)$.
- **Dual de $L^p$** ($\mu$ $\sigma$-finie, $1\le p<\infty$) : $(L^p)'=L^q$, $\varphi(f)=\int gf$, $\lVert g\rVert_q=\lVert\varphi\rVert$. Schéma : décomposition $\varphi=\varphi^+-(\varphi^+-\varphi)$ en formes positives, mesure $\nu(A)=\psi(\mathbf 1_A)\ll\mu$, Radon–Nikodym, estimation $\lVert g\rVert_q\le\lVert\varphi\rVert$ par test $\lvert g_n\rvert^{q-1}\overline{\operatorname{sg}}g_n$ (cas $p=1$ : ensemble $\{\lvert g\rvert>\lVert\varphi\rVert+\varepsilon\}$).
- **Réflexivité** de $L^p$, $1<p<\infty$ ; sur $\mathbb R^d$, toute suite bornée de $L^p$ a une sous-suite faiblement convergente. Dans $L^1$ et $L^\infty$ non réflexifs.

Application-clef (plan de Leray) : bornes d'énergie dans un Hilbert $\to$ extraction faible $\to$ passage à la limite dans le terme quadratique, qui exige un **supplément de compacité** (Rellich, §10 ; Aubin–Lions) : [[Livre NS2 Stokes Leray et solutions faibles]].

---

## 7. Distributions

> [!abstract] Définition
> $\mathcal D(\Omega)=C_c^\infty(\Omega)$. Une **distribution** est une forme linéaire $T$ sur $\mathcal D$ telle que, pour tout compact $K$, $\lvert\langle T,\varphi\rangle\rvert\le C\max_{\lvert\alpha\rvert\le m}\sup\lvert\partial^\alpha\varphi\rvert$ ($\operatorname{supp}\varphi\subset K$). Convergence $T_n\to T$ : faible ($\langle T_n,\varphi\rangle\to\langle T,\varphi\rangle$).
> Dérivation : $\langle\partial^\alpha T,\varphi\rangle=(-1)^{\lvert\alpha\rvert}\langle T,\partial^\alpha\varphi\rangle$ ; $\partial^\alpha$ est **continue** sur $\mathcal D'$ (on peut toujours dériver une limite). Multiplication par $a\in C^\infty$.

Exemples : $f\in L^1_{loc}$ ($f\mapsto T_f$ injective par le lemme fondamental, [[Livre F1 Espaces metriques normes et Lebesgue]]) ; $\delta$ (pas une fonction : $\varphi_n=\chi(nx)$ et convergence dominée) ; $\operatorname{vp}\frac1x=\lim\int_{\lvert x\rvert>\varepsilon}\frac\varphi x=\int_0^\infty\frac{\varphi(x)-\varphi(-x)}xdx$ (majorée par $2R\sup\lvert\varphi'\rvert$).

| Identité (sur $\mathbb R$) | Raison |
|---|---|
| $H'=\delta$ | $-\int_0^\infty\varphi'=\varphi(0)$ |
| $(\ln\lvert x\rvert)'=\operatorname{vp}\frac1x$ | IPP sur $\lvert x\rvert>\varepsilon$, terme de bord $O(\varepsilon\ln\varepsilon)$ |
| $f'=\{f'\}+[f]_0\delta$ | formule des sauts ; $\lvert x\rvert'=\operatorname{sg}x$, $\lvert x\rvert''=2\delta$ |
| $T'=0\Rightarrow T=$ cste | $\varphi-(\int\varphi)\chi=\psi'$, $\psi\in\mathcal D$ |
| $x\delta=0$, $x\operatorname{vp}\frac1x=1$, $x\delta^{(k)}=-k\delta^{(k-1)}$ | direct |
| $-\Delta\frac1{4\pi\lvert x\rvert}=\delta$ dans $\mathbb R^3$ | Green sur $\lvert x\rvert>\varepsilon$, $\partial_nG=\frac1{4\pi\varepsilon^2}$ |
| $-E''+E=\delta$, $E=\frac12e^{-\lvert x\rvert}$, $\hat E=\frac1{1+\xi^2}$ | saut de $E'$ égal à $-1$ ; propagateur massif 1D |

La pression de Navier–Stokes vérifie $-\Delta p=\sum\partial_i\partial_j(u_iu_j)$ : elle est **non locale**, via le noyau newtonien ([[Livre NS1 Lois de conservation Euler Navier-Stokes]]). Voir aussi [[Maths 04 Distributions peigne et Poisson]].

> [!tip]- Distributions portées par un point
> $T$ nulle sur les tests nuls près de $0$, d'ordre $m$ sur $[-1,1]$ : si $\varphi^{(k)}(0)=0$ ($k\le m$), alors $T\varphi=T(\chi_\varepsilon\varphi)=O(\varepsilon^{m+1-k})\to0$ (Leibniz + Taylor), d'où $T=\sum_{k\le m}c_k\delta^{(k)}$. Conséquences : $xT=0\Rightarrow T=c\delta$ ; $xT=1\Rightarrow T=\operatorname{vp}\frac1x+c\delta$.

## 8. Transformée de Fourier

Convention : $\hat f(\xi)=\int f(x)e^{-ix\cdot\xi}dx$.

- $\mathcal F(\partial_jf)=i\xi_j\hat f$, $\partial_j\hat f=\mathcal F(-ix_jf)$, $\mathcal F(\mathcal S)\subset\mathcal S$, $\mathcal F(f*g)=\hat f\hat g$.
- **Inversion/Plancherel** sur $\mathcal S$ : $f(x)=(2\pi)^{-d}\int\hat fe^{ix\xi}d\xi$, $\int\lvert\hat f\rvert^2=(2\pi)^d\int\lvert f\rvert^2$ ; $(2\pi)^{-d/2}\mathcal F$ se prolonge en **unitaire** de $L^2$. Riemann–Lebesgue : $\hat f\in C_0$ pour $f\in L^1$.
- *Preuve d'inversion* : facteur $e^{-\varepsilon^2\lvert\xi\rvert^2/2}$, Fubini, gaussienne : $=(2\pi)^d(g_\varepsilon*f)\to(2\pi)^df$.
- **Tempérées** $\mathcal S'$ : $\langle\hat T,\varphi\rangle=\langle T,\hat\varphi\rangle$ ; $\hat\delta=1$, $\hat1=(2\pi)^d\delta$ (onde plane = fréquence pure).
- **Poisson** : $f\in\mathcal S(\mathbb R)$, $\sum_nf(n)=\sum_k\hat f(2\pi k)$ (coefficients de Fourier de la périodisée $F(x)=\sum f(x+n)$). Voir [[Maths 04 Distributions peigne et Poisson]] pour le peigne de Dirac.

> [!example]- Équation fonctionnelle de $\zeta$ (Riemann 1859) — preuve complète, vérifiée
> $\theta(t)=\sum_{n\in\mathbb Z}e^{-\pi n^2t}$, $\omega=(\theta-1)/2$. Pour $f=e^{-\pi tx^2}$ : $\hat f(\xi)=t^{-1/2}e^{-\xi^2/4\pi t}$, $\hat f(2\pi k)=t^{-1/2}e^{-\pi k^2/t}$, donc Poisson donne $\theta(t)=t^{-1/2}\theta(1/t)$ (vérifié numériquement à $t=0{,}37$).
> Pour $s>1$ : $\Lambda(s)=\pi^{-s/2}\Gamma(\frac s2)\zeta(s)=\int_0^\infty t^{s/2}\omega(t)\frac{dt}t$ (Tonelli). Avec $\omega(1/u)=\sqrt u\,\omega(u)+\frac{\sqrt u-1}2$ :
> $$\Lambda(s)=\frac1{s(s-1)}+\int_1^\infty\big(t^{s/2}+t^{(1-s)/2}\big)\omega(t)\frac{dt}t.$$
> L'intégrale est entière en $s$ ($\omega(t)\le Ce^{-\pi t}$), le membre de droite est invariant par $s\mapsto1-s$ : prolongement méromorphe (pôles simples en $0,1$) et $\Lambda(s)=\Lambda(1-s)$. Suite : [[Livre RH1 Dirichlet et equation fonctionnelle]].

## 9. Espaces de Sobolev

- $W^{m,p}(\Omega)=\{u\in L^p:\partial^\alpha u\in L^p,\ \lvert\alpha\rvert\le m\}$ (dérivées dans $\mathcal D'$), Banach ; $H^m=W^{m,2}$ ; $H^1_0=\overline{\mathcal D}^{H^1}$.
- Sur $\mathbb R^d$ : $\lVert u\rVert_{H^s}^2=(2\pi)^{-d}\int(1+\lvert\xi\rvert^2)^s\lvert\hat u\rvert^2$, $s\ge0$ réel ; coïncide avec $W^{s,2}$ pour $s$ entier.
- **Densité** : $C_c^\infty$ dense dans $W^{1,p}(\mathbb R^d)$, $p<\infty$ ($\partial_j(\rho_\varepsilon*u)=\rho_\varepsilon*\partial_ju$, puis troncature $\chi(x/R)$).

> [!abstract] Inégalités de Sobolev
> - **$s>d/2$** : $H^s(\mathbb R^d)\hookrightarrow C_0$, $\lVert u\rVert_\infty\le C\lVert u\rVert_{H^s}$ (Cauchy–Schwarz : $\hat u\in L^1$).
> - **Gagliardo–Nirenberg–Sobolev** ($d\ge2$, $1\le p<d$) : $\lVert u\rVert_{p^*}\le C\lVert\nabla u\rVert_p$, $p^*=\frac{dp}{d-p}$. Cas $p=1$ : $\lvert u(x)\rvert\le\int\lvert\partial_iu\rvert dx_i$ puis Hölder itéré (Loomis–Whitney) $\Rightarrow\lVert u\rVert_{d/(d-1)}\le\lVert\nabla u\rVert_1$ ; $p>1$ : appliquer à $\lvert u\rvert^\gamma$, $\gamma=\frac{p(d-1)}{d-p}$.
> - **L'exposant est imposé** par l'invariance d'échelle : $u(\lambda\cdot)$ force $q=p^*$.
> - **Ladyzhenskaya** : $d=2$, $\lVert u\rVert_4^2\le C\lVert u\rVert_2\lVert\nabla u\rVert_2$ ; $d=3$, $\lVert u\rVert_6\le C\lVert\nabla u\rVert_2$ et $\lVert u\rVert_4\le C\lVert u\rVert_2^{1/4}\lVert\nabla u\rVert_2^{3/4}$ (interpolation $\frac14=\frac{1/4}2+\frac{3/4}6$).

Le « quart supplémentaire » ($\frac34$ contre $\frac12$) est l'origine analytique de la différence 2D/3D pour Navier–Stokes.

> [!question]- Piste : pourquoi l'estimation $H^1$ ne se ferme pas en 3D
> Pour Navier–Stokes sans force, $y=\lVert\nabla u\rVert_2^2$ : $y'+2\nu\lVert\Delta u\rVert_2^2=2\int(u\cdot\nabla)u\cdot\Delta u$ (la pression disparaît car $\operatorname{div}u=0$). Hölder $(\frac16,\frac13,\frac12)$ + Sobolev + interpolation $\lVert\nabla u\rVert_3\le\lVert\nabla u\rVert_2^{1/2}\lVert\nabla u\rVert_6^{1/2}$ + $\lVert\nabla u\rVert_6\le C\lVert\Delta u\rVert_2$ donnent le majorant $Cy^{3/4}\lVert\Delta u\rVert_2^{3/2}$, puis par Young (exposants $\frac43,4$) :
> $$y'+\nu\lVert\Delta u\rVert_2^2\le C'\nu^{-3}y^3.$$
> Temps court garanti : $y(t)\le y(0)/\sqrt{1-2Ky(0)^2t}$, $t<\frac{\nu^3}{2C'y(0)^2}$. Mais l'énergie ne donne que $\int_0^Ty<\infty$, pas $\int y^2$ : $y=c(T-t)^{-1/2}$ est intégrable, compatible avec $y'\le Ky^3$ dès que $c^2\ge\frac1{2K}$ et explose. C'est une **limite d'une méthode**, pas une preuve d'explosion. Comparer avec [[Livre NS3 Solutions fortes et explosion]].

> [!example]- Hardy et stabilité de l'atome
> $u\in H^1(\mathbb R^3)$ : $\int\frac{u^2}{\lvert x\rvert^2}\le4\int\lvert\nabla u\rvert^2$ (car $\operatorname{div}(x/\lvert x\rvert^2)=1/\lvert x\rvert^2$ en 3D, IPP, Cauchy–Schwarz). Alors $\mathcal E(u)=\frac12\int\lvert\nabla u\rvert^2-\int\frac{u^2}{\lvert x\rvert}\ge\frac12a^2-2a\ge-2$ sur $\lVert u\rVert_2=1$, $a=\lVert\nabla u\rVert_2$ : stabilité sans résoudre. Borne non optimale (énergie exacte $-\frac12$).

> [!example]- Le puits delta (vérifié numériquement) et sa limite en 3D
> $q(u)=\lVert u'\rVert^2-\lambda\lvert u(0)\rvert^2$ sur $H^1(\mathbb R)$ : $\lvert u(0)\rvert^2\le\lVert u\rVert\lVert u'\rVert$ donne un sens à $u(0)$ et $q\ge k^2-\lambda k\ge-\frac{\lambda^2}4$ ; atteint en $u=\sqrt{\lambda/2}\,e^{-\lambda\lvert x\rvert/2}$ ($\lVert u'\rVert^2=\lambda^2/4$, $\lvert u(0)\rvert^2=\lambda/2$). Différences finies ($\lambda=2$) : $-0{,}99998$ vs $-1$. En 3D la valeur en un point n'a plus de sens ($H^1\not\subset L^\infty$ ; $\varepsilon^{-3}$ contre $\varepsilon^{-2}$) : renormalisation du couplage.

> [!example]- Singularités admissibles dans $H^1$, $d\ge3$
> $u=\chi\lvert x\rvert^{-\alpha}$, $0<\alpha<\frac{d-2}2$ : $u,\nabla u\in L^2$ ($2\alpha+2<d$), terme de bord $\le C\varepsilon^{-\alpha}\varepsilon^{d-1}\to0$ : $u\in H^1$ non bornée ; $H^1\not\hookrightarrow L^\infty$ pour $d\ge3$ (il faut $s>d/2$).

## 10. Poincaré, Rellich, projecteur de Leray

- **Poincaré** : $\Omega\subset\{\lvert x_1\rvert<R\}$, $u\in H^1_0(\Omega)$ : $\lVert u\rVert_2\le2R\lVert\partial_1u\rVert_2$.
- **Rellich–Kondrachov ($L^2$)** : $(u_n)$ bornée dans $H^1(\mathbb R^d)$, supports dans un compact fixe $\Rightarrow$ sous-suite convergente dans $L^2$. Schéma : $u_n\rightharpoonup u$ ; $\lVert\rho_\varepsilon*w-w\rVert_2\le\varepsilon\lVert\nabla w\rVert_2$ (Plancherel, $\lvert e^{-ih\xi}-1\rvert\le\lvert h\xi\rvert$) uniformément en $n$ ; à $\varepsilon$ fixé, $\rho_\varepsilon*u_n\to\rho_\varepsilon*u$. Hypothèses nécessaires : translatées (support), $\varphi\sin(nx_1)$ (borne sur le gradient), concentration à l'exposant critique ($n^{d/p-1}\varphi(nx)$ constante dans $W^{1,p}$ et dans $L^{p^*}$).
- Version Fourier sur le cercle : $H^1=\{\sum(1+n^2)\lvert c_n\rvert^2<\infty\}$, queue $\le\frac{(2M)^2}{1+N^2}$ ; ainsi $u_n\to u$ dans $L^2$ et $\int u_n^2w\to\int u^2w$ ; faux sans borne $H^1$ ($\sin nx\rightharpoonup0$, $\int\sin^2nx=\pi$).

> [!example]- Projecteur de Leray sur $\mathbb R^d$
> $\widehat{\mathbb Pv}=\hat v-\frac{\xi(\xi\cdot\hat v)}{\lvert\xi\rvert^2}$ : multiplicateur par le projecteur orthogonal $M(\xi)=\mathrm{Id}-\xi\xi^T/\lvert\xi\rvert^2$ de $\mathbb C^d$ sur $\xi^\perp$ ; $\mathbb P$ est un projecteur orthogonal sur $L^2_\sigma=\{\operatorname{div}v=0\}$, commute avec les dérivations, norme $\le1$ sur $H^s$ ; $v-\mathbb Pv=\nabla p$ (champ sans rotationnel, $p$ éventuellement hors de $L^2$ : basses fréquences). Appliqué à Navier–Stokes : $\partial_tu=\nu\Delta u-\mathbb P\operatorname{div}(u\otimes u)$ ([[Livre NS2 Stokes Leray et solutions faibles]]).

> [!example]- Identité d'énergie de la chaleur
> $\hat u(t,\xi)=e^{-\nu\lvert\xi\rvert^2t}\hat u_0$ : par Tonelli et Plancherel, $\lVert u(t)\rVert_2^2+2\nu\int_0^t\lVert\nabla u\rVert_2^2=\lVert u_0\rVert_2^2$. Les solutions de Leray–Hopf n'ont que $\le$.

---

## Voir aussi
- [[Livre F1 Espaces metriques normes et Lebesgue]] — complétude, $L^p$, convolution (prérequis).
- [[Livre F3 Operateurs et theorie spectrale]] — compacts, spectre, domaines (usage de Riesz, Lax–Milgram, Rellich).
- [[Livre F4 Analyse complexe et fonctions entieres]], [[Livre RH1 Dirichlet et equation fonctionnelle]] — suite de l'équation fonctionnelle.
- [[Livre NS1 Lois de conservation Euler Navier-Stokes]], [[Livre NS2 Stokes Leray et solutions faibles]], [[Livre NS3 Solutions fortes et explosion]] — Sobolev, Leray, énergie.
- [[Maths 01 Algebre lineaire et Hilbert]], [[Maths 03 Transformee de Fourier L1 L2]], [[Maths 04 Distributions peigne et Poisson]], [[Maths 05 Fourier et mecanique quantique]].
- [[Livre YM2 Axiomes reseau et ecart de masse]] — usage de la dualité et du propagateur massif.

> [!warning]- Erreurs corrigées dans les sources
> Relecture complète des chapitres 3–4 (cours, compléments, exercices, tests) ; toutes les preuves et formules centrales ont été revérifiées (Lax–Milgram, Fejér, Hahn–Banach complexe, Radon–Nikodym, dual de $L^p$, GNS, Ladyzhenskaya, Rellich, équation fonctionnelle, estimation $H^1$ en 3D) ; calculs numériques : Legendre $8/175$, relation $\theta(t)=t^{-1/2}\theta(1/t)$, puits delta, $\zeta(2)$. **Aucune erreur mathématique** ; imprécisions mineures signalées :
> - **Jauge (séparation des convexes)** : la source écrit $p(x)\le2\lVert x\rVert/r$ si $B(0,r)\subset\Omega$ ; la bonne borne est $p(x)\le\lVert x\rVert/r$ (la source reste vraie, constante non optimale).
> - **Lax–Milgram** : la source écrit $a(u,v)=\langle Au,v\rangle$ ; avec la convention « antilinéaire à gauche », $A$ est bien **linéaire** (l'antilinéarité de $a$ en $u$ est absorbée par celle du produit scalaire). Précisé.
> - **Régularisation (ch. 2, utilisée en Rellich)** : « Hölder pour la mesure de probabilité $\rho\,dz$ » est l'inégalité de **Jensen**.
> - **Estimation en 3D** (niveau R) : la source parle d'« annonces d'explosion de 2026 » : affirmation extérieure **non vérifiée** ici, non reprise comme fait.
> - **Puits delta, 3D** : l'argument $\varepsilon^{-3}$ contre $\varepsilon^{-2}$ est heuristique (le terme ponctuel n'est pas défini sur $H^1(\mathbb R^3)$) ; présenté comme tel.
