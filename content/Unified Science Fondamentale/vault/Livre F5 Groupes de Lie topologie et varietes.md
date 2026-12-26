---
title: "Livre F5 — Groupes de Lie, topologie, variétés, formes et cohomologie"
tags: [livre, fondations, groupes-de-lie, representations, peter-weyl, pi1, revetements, varietes, de-rham, stokes, instantons]
---

# Livre F5 — Groupes de Lie, topologie et variétés

> [!abstract] En bref
> Chapitres 7, 8, 9 du livre, trois blocs.
> **(A)** Algèbre multilinéaire, exponentielle matricielle, groupes de Lie linéaires et $\mathfrak g$, mesure de Haar (von Neumann), Schur, **Peter–Weyl**, $\mathfrak{sl}_2$, $SU(2)$ (Weyl, dual), forme de Killing : tout ce qu'il faut pour « groupe de jauge compact simple » ([[Livre YM1 Champs de jauge et instantons]]).
> **(B)** Topologie, $\pi_1$, relèvements, revêtements, van Kampen, énoncé de Poincaré ([[Livre PC1 Varietes de dimension 3 et geometrisation]]).
> **(C)** Variétés, formes, Stokes, de Rham, degré, $H^1\simeq\mathrm{Hom}(\pi_1,\mathbb R)$, nombre d'instantons.
> Version physique : [[Maths 08 Groupes et algebres de Lie]], [[Maths 07 Relativite et geometrie]].

---

# A. Groupes, représentations, groupes de Lie (ch. 7)

## A.1 Actions et algèbre multilinéaire

Action de $G$ sur $X$ : $e\cdot x=x$, $g\cdot(h\cdot x)=(gh)\cdot x$. **Orbite–stabilisateur** : $gG_x\mapsto g\cdot x$ est une bijection $G/G_x\to G\cdot x$ ($g\cdot x=h\cdot x\iff h^{-1}g\in G_x$). Une symétrie de jauge est une action laissant les observables invariantes : les objets physiques vivent sur l'espace des orbites.

$V\otimes W$ = formes bilinéaires sur $V^*\times W^*$ ; $(e_i\otimes f_j)$ base ; propriété universelle (toute bilinéaire $V\times W\to Z$ se factorise). $\Lambda^kV$ = formes $k$-linéaires alternées sur $V^*$, $(v_1\wedge\dots\wedge v_k)(\phi_1,\dots)=\det(\phi_i(v_j))$, base $e_I$ ($i_1<\dots<i_k$), $\dim=\binom nk$, $\alpha\wedge\beta=(-1)^{pq}\beta\wedge\alpha$, $\Lambda^nA=\det A$. Ces objets portent les formes de la partie C.

## A.2 Exponentielle, groupes de Lie linéaires

$e^X=\sum X^k/k!$, $\frac d{dt}e^{tX}=Xe^{tX}$, $\det e^X=e^{\operatorname{Tr}X}$, $e^{X+Y}=e^Xe^Y$ si $[X,Y]=0$. **Lie–Trotter** : $e^{X+Y}=\lim(e^{X/m}e^{Y/m})^m$ (car $\operatorname{Log}(e^{X/m}e^{Y/m})=\frac{X+Y}m+O(m^{-2})$).

**Inversion locale** (via point fixe contractant, $\lVert dR\rVert\le\frac12$ avec $R=F-\mathrm{Id}$) : $F$ de classe $C^1$, $dF(0)$ inversible $\Rightarrow$ difféomorphisme local ; voir [[Livre F1 Espaces metriques normes et Lebesgue]].

> [!abstract] Groupe de Lie linéaire et algèbre de Lie
> $G\subset GL_n(\mathbb C)$ sous-groupe **fermé** ; $\mathfrak g=\{X:e^{tX}\in G\ \forall t\in\mathbb R\}$.
> (i) $\mathfrak g$ est un espace vectoriel **réel**, stable par $\mathrm{Ad}_g:X\mapsto gXg^{-1}$ et par $[X,Y]$ (somme : Trotter + $G$ fermé ; crochet : $t\mapsto e^{tX}Ye^{-tX}\in\mathfrak g$, dérivée en $0$).
> (ii) **Cartan–von Neumann** : $\exp$ est un homéomorphisme d'un voisinage de $0$ de $\mathfrak g$ sur un voisinage de $\mathrm{Id}$ de $G$ ; $G$ est une sous-variété de dimension $\dim_{\mathbb R}\mathfrak g$.
> (iii) $G$ connexe $\Rightarrow$ engendré par $\exp(\mathfrak g)$.
> (iv) Morphisme continu $\mathbb R\to GL_n$ : $t\mapsto e^{tX}$ ; $\varphi:G\to H$ continu induit $d\varphi:\mathfrak g\to\mathfrak h$ linéaire, $\varphi(e^X)=e^{d\varphi X}$, qui préserve le crochet.

> [!success]- Preuve de Cartan–von Neumann
> $\mathfrak m$ supplémentaire réel de $\mathfrak g$ dans $M_n(\mathbb C)$ ; $\Phi(X,Z)=e^Xe^Z$ sur $\mathfrak g\times\mathfrak m$ a pour différentielle $(X,Z)\mapsto X+Z$ en $0$. **Étape clé** : $e^Z\notin G$ pour $Z\in\mathfrak m\setminus\{0\}$ petit. Sinon $Z_k\to0$, $e^{Z_k}\in G$, $Z_k/\lVert Z_k\rVert\to Z$ unitaire ; pour $m_k=\lfloor t/\lVert Z_k\rVert\rfloor$, $(e^{Z_k})^{m_k}\to e^{tZ}\in G$ ($G$ fermé), donc $Z\in\mathfrak g\cap\mathfrak m=0$ : absurde. Inversion locale : $\Phi$ difféo de $U\times U'$ sur $V\ni\mathrm{Id}$ ; si $g=e^Xe^Z\in G\cap V$, alors $e^Z=e^{-X}g\in G$ donc $Z=0$ : $G\cap V=\exp(U)$.

| Groupe | $\mathfrak g$ | $\dim_{\mathbb R}$ | Remarques |
|---|---|---|---|
| $SL_n(\mathbb R)$ | $\{\operatorname{Tr}X=0\}$ réelles | $n^2-1$ | $\exp$ non surjective (ex. 1) |
| $O(n)$, $SO(n)$ | antisymétriques | $\frac{n(n-1)}2$ | $O(n)$ non connexe : $\exp\subset SO(n)$ |
| $U(n)$ | $X^*=-X$ | $n^2$ | compact |
| $SU(n)$ | $X^*=-X$, $\operatorname{Tr}X=0$ | $n^2-1$ | compact, **connexe** ($\theta_j$ avec $\sum\theta_j=0$) |

## A.3 Mesure de Haar et représentations

> [!abstract] Haar (compact métrisable)
> Il existe une **unique** probabilité borélienne invariante à gauche ; elle est invariante à droite et par $x\mapsto x^{-1}$, et charge tout ouvert non vide.

Schéma (von Neumann) : pour $f\in C(G)$, $\mathcal K(f)$ = adhérence uniforme des enveloppes convexes des translatées à gauche, compact (Ascoli). Un élément d'oscillation minimale est constant (sinon une moyenne finie $\frac1N\sum L_{a_i}h$ réduit strictement l'oscillation) ; moyennes à gauche et à droite commutent, donc les constantes limites coïncident, $=:M(f)$ ; $M$ linéaire positive, $M(1)=1$ ; Riesz–Markov ([[Livre F1 Espaces metriques normes et Lebesgue]]) donne $\mu$.

**Représentation** : morphisme continu $\pi:G\to GL(V)$, $V$ complexe de dimension finie. Moyenner un produit scalaire : $\langle u,v\rangle_\pi=\int\langle\pi(x)u,\pi(x)v\rangle dx$ est invariant, d'où somme directe d'irréductibles.

> [!abstract] Schur, orthogonalité, Peter–Weyl
> $\pi,\rho$ irréductibles unitaires.
> (a) Un entrelacement est nul ou bijectif ; un auto-entrelacement est scalaire.
> (b) $\displaystyle\int\overline{\rho_{lk}(x)}\,\pi_{ji}(x)\,dx=\begin{cases}0&\pi\not\simeq\rho\\ \delta_{lj}\delta_{ki}/d_\pi&\rho=\pi\end{cases}$
> (c) Les caractères sont orthonormés ; multiplicité de $\rho$ dans $\pi$ $=\langle\chi_\rho,\chi_\pi\rangle$ ; $\pi$ irréductible $\iff\int\lvert\chi_\pi\rvert^2=1$.
> **Peter–Weyl** : $\{\sqrt{d_\pi}\,\pi_{ij}\}$ est une base hilbertienne de $L^2(G)$ ; les $\chi_\pi$ forment une base hilbertienne des fonctions centrales.

Preuve de (b) : $\tilde B=\int\rho(x)^{-1}B\pi(x)dx$ entrelace ; $=\frac{\operatorname{Tr}B}{d}\mathrm{Id}$ si $\rho=\pi$ ; prendre $B$ élémentaire. (Constantes recalculées à la main et vérifiées sur $\mathfrak S_3$ et $SU(2)$.)

> [!success]- Preuve de Peter–Weyl (via opérateur compact)
> $\mathcal M$ = adhérence des coefficients matriciels ; il suffit que $\mathcal M^\perp=0$. $k\ge0$ continue, $k(z^{-1})=k(z)$, $\int k=1$, support près de $e$ ; $Tf(x)=\int k(x^{-1}y)f(y)dy=\int k(z)f(xz)dz$ est auto-adjoint, **compact** (image de la boule : bornée, équicontinue, Ascoli), préserve $\mathcal M^\perp$, commute avec les translations à gauche $\lambda_a$, et $Tf\to f$ quand $\operatorname{supp}k\to\{e\}$. Si $\mathcal M^\perp\ne0$, Hilbert–Schmidt ([[Livre F3 Operateurs et theorie spectrale]]) donne un espace propre $E\subset\mathcal M^\perp$ de dimension finie, $\lambda\ne0$, stable par $\lambda_a$ : représentation unitaire ; en évaluant $\lambda_{x^{-1}}f=\sum\langle\epsilon_j,\lambda_{x^{-1}}f\rangle\epsilon_j$ en $e$ : $f(x)=\sum_j\overline{\langle f,\lambda_x\epsilon_j\rangle}\epsilon_j(e)$, combinaison de coefficients matriciels (conjugués) : $f\in\mathcal M$, donc $f=0$. Contradiction. Cas de $U(1)$ : retrouve Fourier ([[Maths 03 Transformee de Fourier L1 L2]]).

## A.4 $\mathfrak{sl}_2$ et $SU(2)$

> [!abstract] $\mathfrak{sl}_2(\mathbb C)$ irréductible
> $[H,E]=2E$, $[H,F]=-2F$, $[E,F]=H$ sur $V$ irréductible de dimension finie : base $v_0,\dots,v_n$, $Hv_k=(n-2k)v_k$, $Fv_k=v_{k+1}$, $Ev_k=k(n-k+1)v_{k-1}$. Casimir $C=\frac12H^2+EF+FE=\frac{n(n+2)}2=2j(j+1)$, $j=n/2$.

Preuve : $Hv=\mu v\Rightarrow HEv=(\mu+2)Ev$, donc $v_0$ de poids maximal $\lambda$, $v_k=F^kv_0$, $Ev_k=k(\lambda-k+1)v_{k-1}$ ; $Ev_{n+1}=0$ force $\lambda=n$. (Relations et Casimir vérifiés numériquement pour $n=1,2,5$.)

> [!abstract] $SU(2)$
> **Weyl** : $f$ centrale continue, $\int_{SU(2)}f\,dg=\frac2\pi\int_0^\pi f(\theta)\sin^2\theta\,d\theta$ (Haar = mesure uniforme de $S^3$ ; coordonnées polaires 4D, densité $r^3\sin^2\theta$).
> **Dual** : irréductibles $\pi_n$ ($V_n$ = polynômes homogènes de degré $n$ en 2 variables, $(\pi_nP)(z)=P(g^{-1}z)$), de dimension $n+1$, caractère $\chi_n(\theta)=\frac{\sin(n+1)\theta}{\sin\theta}$ ; ce sont **toutes** les irréductibles (spin $j=n/2$). Preuve : $\int\lvert\chi_n\rvert^2=1$ ; un caractère $\chi$ orthogonal à tous donnerait $\chi\sin\theta\perp\{\sin m\theta\}$, base de $L^2(0,\pi)$, donc $\chi=0$.
> **Clebsch–Gordan** : $\pi_m\otimes\pi_n\simeq\bigoplus_{j=0}^n\pi_{m+n-2j}$ ($n\le m$).
> **Revêtement** : $\mathrm{Ad}:SU(2)\to SO(3)$ surjectif de noyau $\{\pm\mathrm{Id}\}$ ; $SO(3)\simeq\mathbb{RP}^3$ ; $\pi_n$ descend à $SO(3)$ ssi $n$ pair.

Test numérique (quadrature) : $\int_{SU(2)}(\operatorname{Tr}g)^4dg=2$, $\langle\chi_2,\chi_3\rangle=0$, $\lVert\chi_3\rVert=1$, identité de Clebsch–Gordan exacte à $10^{-16}$.

## A.5 Algèbres de Lie compactes, Killing

$B(X,Y)=\operatorname{Tr}(\mathrm{ad}_X\mathrm{ad}_Y)$. Si $G$ compact, $\mathfrak g$ porte un produit scalaire $\mathrm{Ad}$-invariant (moyenne de Haar) : $\mathrm{ad}_X$ antisymétrique, donc $B\le0$, avec $B(X,X)=0\iff X$ central. Sur $\mathfrak{su}(2)$, $T_a=-i\sigma_a/2$ : $[T_a,T_b]=\sum\epsilon_{abc}T_c$ ($\mathfrak{su}(2)\simeq(\mathbb R^3,\times)$), $B(T_a,T_b)=-2\delta_{ab}$, **simple**. Sur $\mathfrak{sl}_2(\mathbb R)$, $\mathrm{ad}_H$ a pour valeurs propres $0,\pm2$ : aucun produit scalaire invariant, donc pas d'énergie de Yang–Mills positive invariante.

Lien Yang–Mills : l'action $\int\lvert F\rvert^2$ utilise ce produit scalaire invariant ; $U(1)$ est abélien donc exclu du problème du Clay ([[Livre YM1 Champs de jauge et instantons]], [[Livre YM2 Axiomes reseau et ecart de masse]]).

## A.6 Exercices corrigés (bloc A)

> [!example]- Ex. A1. $\exp:\mathfrak{sl}_2(\mathbb R)\to SL_2(\mathbb R)$ n'est pas surjective
> $g=\begin{pmatrix}-1&1\\0&-1\end{pmatrix}$. $X$ réelle de trace nulle : valeurs propres $\pm\lambda$, $\lambda^2\in\mathbb R$. Si $\lambda$ réel (y compris nilpotent), $\operatorname{Tr}e^X=2\cosh\lambda\ge2$. Si $\lambda=i\theta\ne0$, $X$ est diagonalisable sur $\mathbb C$, donc $e^X$ aussi. Or $\operatorname{Tr}g=-2<2$ et $g$ n'est pas diagonalisable : $g\notin\exp(\mathfrak{sl}_2(\mathbb R))$.

> [!example]- Ex. A2. Clebsch–Gordan et décomposition de $\pi_1\otimes\pi_1$
> $\chi_n=\sum_{j=0}^ne^{i(n-2j)\theta}$ et $\chi_m=\frac{e^{i(m+1)\theta}-e^{-i(m+1)\theta}}{2i\sin\theta}$. Alors
> $$\chi_m\chi_n=\sum_{j=0}^n\frac{e^{i(m+n+1-2j)\theta}-e^{-i(m+1-n+2j)\theta}}{2i\sin\theta}.$$
> En réindexant $j\mapsto n-j$ dans le second terme, on obtient $\sum_{j=0}^n\chi_{m+n-2j}$ ; le caractère détermine la représentation. Cas $m=n=1$ : $\pi_2\oplus\pi_0$ (triplet + singulet). Conséquence : $\int_{SU(2)}\chi_1^4=\lVert\chi_2+\chi_0\rVert^2=2$.

> [!example]- Ex. A3. Marche aléatoire sur un groupe fini (Fourier non commutatif)
> $\mu$ probabilité sur $G$ fini, $\operatorname{supp}\mu\ni e$ engendrant $G$, $\hat\mu(\pi)=\sum\mu(g)\pi(g)$. (1) $\widehat{\mu*\nu}=\hat\mu\hat\nu$ (poser $g=hk$). (2) Pour $\pi$ irréductible non triviale, valeurs propres de $\hat\mu(\pi)$ de module $<1$ : $\lvert\lambda\rvert=\lVert\sum\mu(g)\pi(g)v\rVert\le1$ ; égalité $\Rightarrow$ tous les $\pi(g)v$, $g\in\operatorname{supp}\mu$, égaux à $\pi(e)v=v$, donc $v$ invariant (le support engendre) : contradiction. (3) $\mu(g)=\frac1{\lvert G\rvert}\sum_\pi d_\pi\operatorname{Tr}(\pi(g)^{-1}\hat\mu(\pi))$ (Peter–Weyl, $\sum_\pi d_\pi\chi_\pi(g^{-1}h)=\lvert G\rvert\mathbf 1_{g=h}$). (4) $\mu^{*n}(g)\to1/\lvert G\rvert$ : puissances de rayon spectral $<1$ ; seule la représentation triviale subsiste ; vitesse = gap spectral.

> [!example]- Ex. A4. Loi d'aire en dimension 2 (théorie de jauge sur réseau)
> Rectangle de $\mathbb Z^2$, $G$ compact, poids $\prod w(P_{ij})$ avec $w>0$ centrale, $w(g^{-1})=w(g)$, $\int w=1$. Fixation de jauge (arbre = arêtes verticales + ligne du bas) : $v_{ij}=e$, $h_{i0}=e$, plaquettes $P_{ij}=h_{ij}h_{i,j+1}^{-1}$ **indépendantes** de loi $w\,dg$ (changement de variables $h_{i,j+1}\mapsto P_{ij}$ préserve Haar). Pour $\pi$ irréductible non triviale : $\mathbb E\pi(P)=\lambda\mathrm{Id}$, $\lambda=\frac1d\int w\chi_\pi\in\mathbb R$, $\lvert\lambda\rvert<1$ (égalité forcerait $\langle v,\pi(g)v\rangle\equiv1$). Boucle $a\times b$ : $W=u_1\cdots u_{a-1}Q_au_{a-1}^{-1}Q_{a-1}\cdots u_1^{-1}Q_1$ avec $Q_i=P_{i,j_0}\cdots P_{i,j_0+b-1}$ indépendants ($\mathbb E\pi(Q_i)=\lambda^b$) ; les $\pi(u_i)$ se simplifient :
> $$\Big\langle\frac{\chi_\pi(W)}d\Big\rangle=\lambda^{ab}=e^{-\sigma ab},\quad\sigma=-\ln\lambda.$$
> $SU(2)$, $\pi_1$, $w\propto e^{\beta\chi_1}$ : $\lambda=\frac{\int_0^\pi e^{2\beta\cos\theta}\cos\theta\sin^2\theta\,d\theta}{\int_0^\pi e^{2\beta\cos\theta}\sin^2\theta\,d\theta}=\frac{I_2(2\beta)}{I_1(2\beta)}\in]0,1[$ (vérifié numériquement : $\beta=0{,}3;1;3\mapsto0{,}148;0{,}433;0{,}763$). C'est la loi d'aire (critère de Wilson) en $d=2$ ; en $d=4$ les identités de Bianchi couplent les plaquettes et la preuve échoue : [[Livre YM2 Axiomes reseau et ecart de masse]].

---

# B. Topologie, groupe fondamental, revêtements (ch. 8)

## B.1 Rappels

Topologie, continuité, compacité (séparé + Borel–Lebesgue), connexité. Fermé d'un compact compact ; compact d'un séparé fermé ; **bijection continue compact $\to$ séparé = homéomorphisme** ; produit de compacts compact. Variété topologique : séparée, base dénombrable, localement $\simeq\mathbb R^n$ ; l'invariance de la dimension est **admise**. Quotient : $\mathbb R/\mathbb Z\simeq S^1$ par le critère compact/séparé.

## B.2 $\pi_1$ et invariance homotopique

Classes d'homotopie (rel. extrémités) de lacets en $x_0$, concaténation $\Rightarrow$ groupe $\pi_1(X,x_0)$ (reparamétrage $\gamma\circ\phi\simeq\gamma$ via $\gamma((1-t)\phi(s)+ts)$ ; inverse $\bar\gamma$). Fonctorialité $f_*$ ; changement de base $\beta_h$. **Invariance homotopique** : si $H$ relie $f$ à $g$ et $h(t)=H(x_0,t)$ alors $f_*=\beta_h\circ g_*$ ; une équivalence d'homotopie induit un isomorphisme des $\pi_1$ ($(gf)_*$ iso $\Rightarrow g_*$ surjectif, $(fg)_*$ iso $\Rightarrow g_*$ injectif). $\pi_1(X\times Y)=\pi_1(X)\times\pi_1(Y)$.

## B.3 Revêtements

$p:E\to B$ surjective, ouverts bien recouverts. **Unicité** des relèvements (ensemble de coïncidence ouvert-fermé), **existence** pour $I^k$, $k=1,2$ (Lebesgue + cubes en ordre lexicographique), donc relèvement des homotopies et **$p_*$ injectif**. Action totalement discontinue ($gU$ deux à deux disjoints) : $E\to E/G$ revêtement, et si $E$ simplement connexe, $\pi_1(E/G)\simeq G$. Action libre d'un groupe fini sur un séparé : totalement discontinue, quotient séparé ; variété fermée $\to$ variété fermée.

| Résultat | Énoncé | Preuve en une ligne |
|---|---|---|
| $\pi_1(S^1)=\mathbb Z$ | $\mathbb Z$ agit sur $\mathbb R$ contractile ; degré $=\tilde\gamma(1)$ | théorème sur les quotients |
| Critère de relèvement | $Y$ connexe, loc. connexe par arcs : $f$ se relève ssi $f_*\pi_1(Y)\subset p_*\pi_1(E)$ | relever $f\alpha$ ; classe dans l'image $\Rightarrow$ bien défini |
| **Revêtement universel** | $B$ conn. par arcs, loc. conn. par arcs, localement simplement connexe $\Rightarrow$ $\exists\,\tilde B\to B$ simplement connexe, unique | $\tilde B$ = classes de chemins issus de $b_0$ ; ouverts $U_{[\gamma]}$ |
| **Seifert–van Kampen** | $X=U\cup V$ ouverts, $U,V,U\cap V$ conn. par arcs : morphismes $f_U,f_V$ d'accord sur $\pi_1(U\cap V)$ s'étendent **uniquement** à $\pi_1(X)$ | Lebesgue, quadrillage, télescopage |
| Sphères | $U,V$ simplement connexes $\Rightarrow X$ aussi ; $\pi_1(S^n)=1$, $n\ge2$ | complémentaires de 2 pôles $\simeq\mathbb R^n$ |

> [!abstract] Énoncé de Poincaré
> **Perelman (2002–2003, admis)** : toute variété topologique fermée connexe simplement connexe de dimension $3$ est homéomorphe à $S^3$. Preuve par flot de Ricci avec chirurgie ([[Livre PC2 Flot de Ricci et Perelman]]) ; en dimension 3 toute variété topologique est lisable de façon unique (Moise, admis). En dimension $n\ge4$, $S^2\times S^2$ est simplement connexe sans être une sphère : on suppose l'équivalence d'homotopie avec $S^n$ (Smale $n\ge5$, Freedman $n=4$ ; la question lisse en dimension 4 reste ouverte).

## B.4 Exercices corrigés (bloc B)

> [!example]- Ex. B1. Brouwer en dimension 2, d'Alembert–Gauss
> Pas de rétraction $r:D\to S^1$ : $r\circ i=\mathrm{Id}$ donnerait $\mathrm{Id}_{\mathbb Z}=r_*i_*$ à travers $\pi_1(D)=1$. Si $f:D\to D$ n'a pas de point fixe, $r(x)=x+t(x)u(x)$, $u=\frac{x-f(x)}{\lvert x-f(x)\rvert}$, $t=-x\cdot u+\sqrt{(x\cdot u)^2+1-\lvert x\rvert^2}$ est une rétraction continue ($t=0$ si $\lvert x\rvert=1$ car $x\cdot u\ge0$). D'Alembert–Gauss : si $P$ unitaire sans racine, $\gamma_r(s)=\frac{P(re^{2i\pi s})/P(r)}{\lvert\cdot\rvert}$ est de degré $0$ (pour $r=0$ constant) ; pour $r$ grand l'homotopie $z^n+t(P-z^n)$ relie $\gamma_r$ à $e^{2i\pi ns}$ de degré $n\ge1$ : contradiction. Indice $\leftrightarrow$ degré : le revêtement $z\mapsto a+e^z$ relève $\gamma$ en $L(t)=L(0)+\int_0^t\frac{\gamma'}{\gamma-a}$ ; classe $=\mathrm{Ind}_\gamma(a)$ ([[Livre F4 Analyse complexe et fonctions entieres]]).

> [!example]- Ex. B2. Sommes connexes et espaces lenticulaires
> $M,N$ connexes de dimension $n\ge3$ : $\pi_1(M\setminus\{p\})\simeq\pi_1(M)$ (van Kampen avec $U=M\setminus\{p\}$, $V$ boule de carte, $U\cap V\simeq S^{n-1}$ simplement connexe) ; $\pi_1(M\#N)=\pi_1(M)*\pi_1(N)$ (produit libre, par la propriété universelle). Si $M\#N$ est simplement connexe, $M$ l'est (morphisme surjectif $\pi_1(M\#N)\to\pi_1(M)$) : Poincaré se ramène aux facteurs premiers (Kneser–Milnor). $L(p,q)=S^3/\mathbb Z_p$, $k\cdot(z_1,z_2)=(\zeta^kz_1,\zeta^{kq}z_2)$, $\gcd(p,q)=1$ : action libre, $\pi_1=\mathbb Z/p$, donc **infinité** de 3-variétés fermées deux à deux non homéomorphes. ($L(5,1)\not\simeq L(5,2)$ homotopiquement : admis.)

> [!example]- Ex. B3. Sphère d'homologie de Poincaré
> $\mathcal I\simeq\mathfrak A_5\subset SO(3)$ (admis), $\mathcal I^*=\mathrm{Ad}^{-1}(\mathcal I)\subset SU(2)$ d'ordre $120$, $\Sigma=SU(2)/\mathcal I^*$ variété fermée avec $\lvert\pi_1(\Sigma)\rvert=120$. $\mathfrak A_5$ simple : classes de conjugaison de tailles $1,12,12,15,20$ (vérifié avec sympy) ; aucune somme contenant $1$, autre que $1$ et $60$, ne divise $60$. $\mathcal I^*$ égal à son dérivé $K$ : l'image de $K$ est $\mathfrak A_5$ ; si $K\ne\mathcal I^*$, $K\simeq\mathfrak A_5$ d'indice 2 contient un élément d'ordre 2, or le seul élément d'ordre 2 de $SU(2)$ est $-\mathrm{Id}\notin K$. Donc $H_1(\Sigma)=\pi_1^{ab}=0$ alors que $\pi_1\ne1$ : l'homologie ne reconnaît pas $S^3$, d'où la formulation de 1904 avec $\pi_1$.

> [!example]- Ex. B4. Ceinture de Dirac et Borsuk–Ulam
> $\pi_1(\mathbb{RP}^n)=\mathbb Z/2$ ($n\ge2$) ; $SO(3)\simeq\mathbb{RP}^3$ ($\mathrm{Ad}$ induit une bijection continue du compact $SU(2)/\pm\mathrm{Id}$ sur $SO(3)$). Le lacet des rotations d'axe fixe et d'angle $0\to2\pi$ se relève en $t\mapsto e^{2\pi tT_3}$ qui finit en $-\mathrm{Id}$ : non contractile, mais son carré l'est (spin $\frac12$ change de signe sous une rotation de $2\pi$). Borsuk–Ulam ($d=2$) : pas de $f:S^2\to S^1$ impaire (le demi-grand cercle $\gamma$ de $x$ à $-x$ est un lacet de $\mathbb{RP}^2$ ; $\bar f\circ\gamma$ serait homotope à un lacet constant car $\pi_1(S^1/\pm)=\mathbb Z$ n'a pas de torsion, donc se relèverait en un lacet fermé, mais son relevé $f\circ\gamma$ va de $f(x)$ à $-f(x)$).

---

# C. Variétés, formes différentielles, cohomologie (ch. 9)

## C.1 Variétés lisses

Atlas lisse maximal ; vecteurs tangents (règle $v_\psi=d(\psi\circ\varphi^{-1})v_\varphi$), $dF_x$, chaîne. **Valeurs régulières** : $F:\mathbb R^{n+k}\to\mathbb R^k$, $y$ régulière $\Rightarrow F^{-1}(y)$ variété lisse de dimension $n$, $T_xM=\ker dF_x$ (ex. $S^n$, $T_xS^n=x^\perp$). Champ de vecteurs, crochet $[X,Y]f=X(Yf)-Y(Xf)$, $[X,Y]^i=X^j\partial_jY^i-Y^j\partial_jX^i$.

## C.2 Formes, Stokes

$\Omega^k(M)$ : sections de $\Lambda^kT^*M$ ; tiré en arrière $F^*$. **Différentielle extérieure** $d$ : $d^2=0$, $d(\alpha\wedge\beta)=d\alpha\wedge\beta+(-1)^{\deg\alpha}\alpha\wedge d\beta$, $F^*d=dF^*$. Dictionnaire sur $\mathbb R^3$ : $d$ = grad, rot, div ; $d^2=0$ = $\operatorname{rot}\nabla=0$, $\operatorname{div}\operatorname{rot}=0$.

Partitions de l'unité (plateaux $e^{-1/t}$). Intégrale par cartes positives. **Stokes** : $M$ orientée à bord, $\omega\in\Omega^{n-1}$ à support compact : $\int_Md\omega=\int_{\partial M}\omega$. Preuve : partition de l'unité, carte du demi-espace $\{x^1\le0\}$, $\omega=\sum(-1)^{i-1}f_i\,dx^1\wedge\cdots\widehat{dx^i}\cdots\wedge dx^n$, $d\omega=\sum\partial_if_i\,dx^1\wedge\cdots\wedge dx^n$ ; $i\ge2$ nul (intégrale d'une dérivée à support compact), $i=1$ donne $\int f_1(0,x')dx'$. Bord orienté par $(x^2,\dots,x^n)$ (normale sortante d'abord).

## C.3 Cohomologie de de Rham

$H^k=\{d\omega=0\}/\{d\eta\}$ ; $H^0$ = fonctions localement constantes.

> [!abstract] Résultats principaux
> - **Invariance homotopique / lemme de Poincaré** : $F_0\simeq F_1$ lisses $\Rightarrow F_0^*=F_1^*$ sur $H^*$ ; $H^k(\text{étoilé})=0$, $k\ge1$. Preuve : $K\Theta=\int_0^1\beta_t\,dt$ pour $\Theta=\alpha_t+dt\wedge\beta_t$, $Kd+dK=\alpha_1-\alpha_0$.
> - **Mayer–Vietoris** ($M=U\cup V$, compacte) : $\cdots\to H^{k-1}(U\cap V)\xrightarrow{\delta}H^k(M)\to H^k(U)\oplus H^k(V)\to H^k(U\cap V)\to\cdots$ exacte ($\delta$ par partition de l'unité).
> - **Sphères** : $H^k(S^n)=\mathbb R$ si $k\in\{0,n\}$, $0$ sinon.
> - **Classe top.** : $M$ fermée connexe orientée, $\int_M:H^n(M)\xrightarrow{\ \sim\ }\mathbb R$ (lemme : $f\in C_c^\infty$ d'intégrale nulle $=\sum\partial_ih_i$).
> - **Degré** : $\int F^*\omega=\deg F\int\omega$ ; $\deg F=\sum_{x\in F^{-1}(y)}\operatorname{sgn}\det dF_x$ ($y$ valeur régulière, Sard admis) $\in\mathbb Z$, invariant d'homotopie.
> - **$H^1(M)\simeq\mathrm{Hom}(\pi_1(M),\mathbb R)$** ($M$ fermée connexe) : intégration sur les lacets via revêtement $M\times\mathbb R\to M$ ; surjectivité par le revêtement universel et une partition de l'unité ($f(gy)=f(y)+h(g)$). Donc $\pi_1$ fini $\Rightarrow H^1=0$ (vrai pour $S^3$ et pour $\Sigma$).
> - **Admis** : Hurewicz ($H_1(M;\mathbb Z)=\pi_1^{ab}$), de Rham ($H^k\simeq\mathrm{Hom}(H_k(M;\mathbb Z),\mathbb R)$). La cohomologie réelle perd la torsion : $H^1(\mathbb{RP}^3)=0$ mais $H_1=\mathbb Z/2$.

## C.4 Exercices corrigés (bloc C)

> [!example]- Ex. C1. Boule chevelue, Brouwer en toute dimension
> $\sigma=\sum(-1)^{i-1}x^i\,dx^1\wedge\cdots\widehat{dx^i}\cdots\wedge dx^{n+1}$, $d\sigma=(n+1)\,dx^1\wedge\cdots\wedge dx^{n+1}$ ; $\int_{S^n}\sigma=(n+1)\operatorname{vol}(B^{n+1})>0$, donc $[\sigma\rvert_{S^n}]\ne0$ ($=\operatorname{vol}S^n$). **Antipodie** : $a^*\sigma=(-1)^{n+1}\sigma$, $\deg a=(-1)^{n+1}$. Si $n$ pair et $v$ champ tangent sans zéro (normalisé), $H(x,t)=\cos(\pi t)x+\sin(\pi t)v(x)\in S^n$ relie $\mathrm{Id}$ à $a$ : $1=(-1)^{n+1}=-1$, absurde. Pour $n=2m-1$ impair, $v(z)=iz$ sur $S^{2m-1}\subset\mathbb C^m$. **Brouwer** : une rétraction lisse $r:B\to S^{n-1}$ donnerait $\int_{S^{n-1}}\sigma=\int_Bd(r^*\sigma)=\int_Br^*(d_S\sigma)=0$ (forme de degré $n$ sur $S^{n-1}$ nulle), contredisant $>0$ ; le cas continu par approximation polynomiale ($g=p/(1+\varepsilon)$).

> [!example]- Ex. C2. Monopôle de Dirac
> $F=g\frac{\sigma}{r^3}=g\sin\theta\,d\theta\wedge d\varphi$ sur $\mathbb R^3\setminus\{0\}$ : fermée, flux $4\pi g\ne0$ à travers $S^2$, donc **pas de potentiel global** ($F=dA$ donnerait flux nul par Stokes). Potentiels locaux : $A_N=g(1-\cos\theta)d\varphi$ (régulier hors du demi-axe $\theta=\pi$), $A_S=-g(1+\cos\theta)d\varphi$ (hors $\theta=0$), $dA_N=dA_S=F$, et $A_N-A_S=2g\,d\varphi$ fermée non exacte. Univaluation de $e^{2ieg\varphi}$ $\Rightarrow2eg\in\mathbb Z$ (quantification de Dirac) ; cadre : fibré en droites + connexion ([[Livre YM1 Champs de jauge et instantons]]).

> [!example]- Ex. C3. Formule de Cartan et incompressibilité
> $\mathcal L_X\omega=\frac d{dt}\varphi_t^*\omega\rvert_0=d\,i_X\omega+i_Xd\omega$ (les deux membres sont des dérivations de même parité, qui commutent avec $d$ et coïncident sur $f$ et $dx^i$). Sur $\mathbb R^n$ : $i_X\mathrm{vol}=\sum(-1)^{i-1}X^idx^1\wedge\cdots\widehat{dx^i}\cdots$, donc $\mathcal L_X\mathrm{vol}=(\operatorname{div}X)\mathrm{vol}$ : le flot conserve le volume ssi $\operatorname{div}X=0$ (incompressibilité d'Euler/Navier–Stokes : [[Livre NS1 Lois de conservation Euler Navier-Stokes]]).

> [!example]- Ex. C4. Nombre d'instantons (Chern–Simons, degré, borne BPS)
> $A$ 1-forme $\mathfrak{su}(2)$ sur $\mathbb R^4$, $F=dA+A\wedge A$. (1) $\operatorname{Tr}(\alpha\wedge\beta)=(-1)^{pq}\operatorname{Tr}(\beta\wedge\alpha)$. (2) $\operatorname{Tr}A^4=-\operatorname{Tr}A^4=0$, donc $\operatorname{Tr}F^2=\operatorname{Tr}(dA\,dA)+2\operatorname{Tr}(dA\,A^2)$ ; $d\operatorname{Tr}(A\,dA)=\operatorname{Tr}(dA\,dA)$, $d\operatorname{Tr}A^3=3\operatorname{Tr}(dA\,A^2)$ :
> $$\operatorname{Tr}(F\wedge F)=d\operatorname{Tr}\Big(A\wedge dA+\tfrac23A\wedge A\wedge A\Big).$$
> (3) Si $A=g^{-1}dg$ à l'infini : $dA=-A^2$, $F=0$, la forme de CS vaut $-\frac13\operatorname{Tr}A^3$ et $Q=\frac1{8\pi^2}\int\operatorname{Tr}F^2=-\frac1{24\pi^2}\int_{S^3_R}\operatorname{Tr}((g^{-1}dg)^3)$. (4) Sur $SU(2)$, $\operatorname{Tr}(T_aT_bT_c)=-\frac14\epsilon_{abc}$ (vérifié numériquement), $\operatorname{Tr}\vartheta^3=-\frac32\vartheta^{123}$, les $T_a$ étant de longueur $\frac12$ dans $S^3$ : $\vartheta^{123}=8\,\mathrm{vol}_{S^3}$, $\operatorname{vol}(S^3)=2\pi^2$, d'où $\int_{SU(2)}\operatorname{Tr}\vartheta^3=\mp24\pi^2$ et $Q=\pm\deg(g\rvert_{S^3_R})\in\mathbb Z$. (5) Avec $\star$ de Hodge sur les 2-formes et $\lvert X\rvert^2=-\operatorname{Tr}X^2$ : $\mathcal S=-\int\operatorname{Tr}(F\wedge\star F)=\lVert F_+\rVert^2+\lVert F_-\rVert^2\ge\lvert\lVert F_+\rVert^2-\lVert F_-\rVert^2\rvert=8\pi^2\lvert Q\rvert$, égalité ssi $\star F=\pm F$ (instantons). Calcul **classique mais pour champs lisses** : la théorie quantique intègre sur des champs irréguliers ([[Livre YM1 Champs de jauge et instantons]]).

> [!tip]- Autres exercices du bloc (résultats)
> $\deg F_A=\det A$ pour $F_A:T^2\to T^2$ ($\lvert\det A\rvert$ antécédents) ; aire de l'ellipse $=\int x\,dy=\pi ab$ par Stokes ; forme angle $\alpha=\frac{x\,dy-y\,dx}{x^2+y^2}$ fermée non exacte ($\int_{S^1}\alpha=2\pi$) engendre $H^1(\mathbb R^2\setminus0)$ ; $H^k(T^n)$ : $d\theta^i$ base de $H^1$, $\bigwedge d\theta^i$ engendre $H^n$ ; Cauchy par Stokes : $d(f\,dz)=(i\partial_xf-\partial_yf)dx\wedge dy$, fermée ssi Cauchy–Riemann ; $SU(2)\to SO(3)$ revêtement double, $SO(4)\simeq(SU(2)\times SU(2))/\pm$ donc $\mathfrak{so}(4)\simeq\mathfrak{su}(2)^{\oplus2}$ (scission auto-duale/anti-auto-duale) ; table de $\mathfrak S_3$ : $\chi_\pi=(2,0,-1)$, $\pi\otimes\pi=1\oplus\mathrm{sgn}\oplus\pi$ (vérifié) ; $\int_{SU(2)}\chi_r(axbx^{-1})dx=\frac{\chi_r(a)\chi_r(b)}{d_r}$.

---

## Voir aussi

- Amont : [[Livre F1 Espaces metriques normes et Lebesgue]] (Riesz–Markov, Ascoli, Neumann), [[Livre F3 Operateurs et theorie spectrale]] (Hilbert–Schmidt), [[Livre F4 Analyse complexe et fonctions entieres]] (Cauchy/indice).
- Suite : [[Livre F6 Probabilites et calcul]], [[Livre PC1 Varietes de dimension 3 et geometrisation]], [[Livre PC2 Flot de Ricci et Perelman]], [[Livre YM1 Champs de jauge et instantons]], [[Livre YM2 Axiomes reseau et ecart de masse]], [[Livre NS1 Lois de conservation Euler Navier-Stokes]], [[Livre 00 Etat de l art et structures communes]].
- Physique : [[Maths 08 Groupes et algebres de Lie]], [[Maths 07 Relativite et geometrie]], [[QFT 05 Electromagnetisme et photons]], [[QFT 08 Jauge Higgs et Weinberg-Salam]].

> [!warning]- Erreurs corrigées dans les sources
> Relecture intégrale des chapitres 7, 8, 9 (cours, exercices, compléments, tests) ; vérification numérique/symbolique (`/home/claude/vchk/f4f5f6/chk.py`) de : relations de $\mathfrak{su}(2)$, $\operatorname{Tr}(T_aT_bT_c)$, intégrale de Weyl et orthogonalité des $\chi_n$, Clebsch–Gordan, représentations et Casimir de $\mathfrak{sl}_2$, table de $\mathfrak S_3$, classes de $\mathfrak A_5$, constante $\lambda=I_2(2\beta)/I_1(2\beta)$ de la loi d'aire. **Aucune erreur mathématique détectée** dans ces trois chapitres. Précisions :
> - Normalisations non uniformes du produit scalaire sur $\mathfrak{su}(2)$ : $-\operatorname{Tr}(XY)$ (exemple du cours, $T_a$ de norme$^2$ $\frac12$) contre $-2\operatorname{Tr}(XY)$ (exercice $SU(2)\to SO(3)$, $T_a$ orthonormés). Les deux sont invariants ; seul le second donne $\mathrm{Ad}_g\in SO(3)$ sans rescaling explicite.
> - Borsuk–Ulam : la source écrit « relèvement d'un lacet contractile est fermé » ; il s'agit de $\bar f\circ\gamma$, contractile car $f_*=0$ sur $\pi_1(\mathbb{RP}^2)=\mathbb Z/2\to\mathbb Z$. Rédaction rendue explicite ci-dessus.
> - La preuve de van Kampen suppose implicitement que les arêtes d'un quadrillage partagées par deux carrés tombent dans $U\cap V$ (c'est le cas) pour appliquer (1) ; ajouté.
> - Constantes de l'exercice « nombre d'instantons » : signe $\pm$ de $Q=\pm\deg g$ dépend de l'orientation de $S^3_R$ (la source ne le fixe pas) ; cohérent.
> - Renvois aux chapitres 11, 23, 24, 28–32 non vérifiés ici ; les constantes de la question 4 de l'exercice des instantons ont été contrôlées à la main et partiellement numériquement ($\operatorname{Tr}T_aT_bT_c$, $\operatorname{vol}S^3=2\pi^2$), pas par intégration complète sur $SU(2)$.
