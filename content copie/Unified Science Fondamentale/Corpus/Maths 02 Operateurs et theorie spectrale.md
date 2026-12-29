---
title: "Maths 02 : Opérateurs et théorie spectrale"
tags: [maths, opérateurs, théorie-spectrale, autoadjoint, compacts, ingham, commutateurs]
---

# Opérateurs et théorie spectrale

> [!abstract] En bref
> On passe des matrices (théorème spectral en dimension finie) aux opérateurs sur un Hilbert : bornés, compacts (Hilbert–Schmidt), puis **non bornés**, où le *domaine fait partie de l'opérateur* et où « symétrique $\ne$ autoadjoint ».
> Exemple pivot : $A=-d^2/dx^2$ sur $L^2(0,L)$ avec Dirichlet, autoadjoint car $D(A^*)=D(A)$ (preuve complète), à résolvante compacte, spectre $\{(n\pi/L)^2\}$.
> Puis : théorème spectral général (mesure spectrale, Stone), inégalité d'Ingham, commutation forte et diagonalisation simultanée, formules de commutateurs et BCH central.
> Prérequis : [[Maths 01 Algebre lineaire et Hilbert]]. Applications : [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]], [[Maths 05 Fourier et mecanique quantique]].

## 1. Dimension finie

| Résultat | Énoncé | Remarque |
|---|---|---|
| $1\le m_g\le m_a$ | multiplicité géométrique $\le$ algébrique ; sous-espaces propres en somme directe | base de $E_\lambda$ complétée : matrice $\begin{pmatrix}\lambda I&C\\0&B\end{pmatrix}$ |
| Diagonalisable | $\iff E=\bigoplus E_\lambda\iff\chi_A$ scindé et $m_g=m_a\iff$ annulé par un polynôme scindé à racines simples | lemme des noyaux |
| Cayley–Hamilton | $\chi_A(A)=0$ | via Schur : $\prod(T-t_i)$ envoie $F_n\to F_{n-1}\to\dots\to0$ |
| Jordan (admis) | blocs $\lambda I+N$ ; diagonalisable $\iff$ polynôme minimal à racines simples | un hermitien n'a jamais de bloc non trivial ; un hamiltonien non hermitien (points exceptionnels) peut en avoir |
| **Schur** | $A=UTU^*$, $U$ unitaire, $T$ triangulaire supérieure ($\mathbb C$) | récurrence sur une valeur propre (d'Alembert–Gauss) |
| **Spectral réel** | $A=A^{\mathsf T}\Rightarrow A=QDQ^{\mathsf T}$, $Q\in O(n)$, $D$ réelle | maximum de Rayleigh sur la sphère |
| **Spectral hermitien** | $A=A^*\Rightarrow A=UDU^*$, $D$ **réelle** | Schur : triangulaire + hermitienne = diagonale réelle |
| **Spectral normal** | $A$ normale ($AA^*=A^*A$) $\iff A=UDU^*$ | triangulaire normale = diagonale (ligne par ligne) |
| Courant–Fischer | $\lambda_k=\min_{\dim V=k}\max_{x\in V\setminus0}\frac{\langle x,Ax\rangle}{\|x\|^2}$ | vérifié numériquement ($n=6$) |

Conséquences : $A=\sum_\lambda\lambda P_\lambda$ ($P_\lambda$ projecteurs orthogonaux, $\sum P_\lambda=\mathrm{Id}$, $P_\lambda P_\mu=\delta_{\lambda\mu}P_\lambda$), $f(A)=\sum f(\lambda)P_\lambda$, $e^{-itH}$ unitaire pour $H=H^*$. Sur $\mathbb R$ le théorème spectral ne vaut que pour les symétriques (rotations : pas de valeur propre réelle). Les diagonalisables en base orthonormée sont exactement les **normales** ; unitaires $\leftrightarrow|d_i|=1$, antihermitiennes $\leftrightarrow d_i\in i\mathbb R$.

> [!info]- Preuve du théorème spectral réel (Rayleigh)
> Sur la sphère unité (compacte), $f(x)=\langle x,Ax\rangle$ atteint son maximum en $u_1$. Pour $h\perp u_1$, $g(t)=f\!\big(\frac{u_1+th}{\|u_1+th\|}\big)=\frac{f(u_1)+2t\langle h,Au_1\rangle+t^2f(h)}{1+t^2\|h\|^2}$ est maximale en $0$, donc $\langle h,Au_1\rangle=0$ : $Au_1\in\mathbb Ru_1$. L'hyperplan $u_1^\perp$ est stable (symétrie) ; on récurre.
> La compacité de la sphère est exactement ce qui manque en dimension infinie, d'où l'hypothèse « compact » en §5.

> [!tip]- Pourquoi $\mathbb R$ ne suffit pas, et pourquoi « normal »
> $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ est normale (orthogonale) mais sans valeur propre réelle : sur $\mathbb R$, les normales sont diagonales par blocs $2\times2$ de rotation-dilatation. En physique : observables $\leftrightarrow$ hermitiennes, évolution $\leftrightarrow$ unitaires, tous deux normaux.

## 2. Opérateurs bornés

- $T\in\mathcal B(\mathcal H)$ ; $\|T\|=\sup_{\|x\|\le1}\|Tx\|$, $\|ST\|\le\|S\|\|T\|$.
- **Adjoint** (Riesz) : unique $T^*\in\mathcal B$ avec $\langle T^*x,y\rangle=\langle x,Ty\rangle$ ; $\|T^*\|=\|T\|$, $\|T^*T\|=\|T\|^2$, $(ST)^*=T^*S^*$.
- Si $K=K^*$ borné : $\|K\|=\sup_{\|x\|=1}|\langle x,Kx\rangle|$ (polarisation + parallélogramme : $4\operatorname{Re}\langle x,Ky\rangle=\langle x+y,K(x+y)\rangle-\langle x-y,K(x-y)\rangle$ ; vérifié sur matrices : norme spectrale = max $|\text{vp}|$).

> [!success] Hellinger–Toeplitz
> Un opérateur symétrique défini sur **tout** $\mathcal H$ est borné. Donc $X$, $P$, $-d^2/dx^2$ ne sont jamais définis partout : le domaine fait partie de la donnée.
> *Preuve* : le graphe est fermé (si $x_n\to x$, $Ax_n\to y$, alors $\langle y,z\rangle=\lim\langle x_n,Az\rangle=\langle Ax,z\rangle$) ; graphe fermé (Banach) $\Rightarrow$ borné.

## 3. Opérateurs non bornés

$(A,D(A))$, $D(A)$ dense. Égalité $A=B$ $\iff$ même domaine **et** même action. Extension $A\subset B$.

$$D(A^*)=\{y:\exists z,\ \langle y,Ax\rangle=\langle z,x\rangle\ \forall x\in D(A)\},\qquad A^*y=z .$$

| Notion | Définition | Conséquence |
|---|---|---|
| symétrique | $A\subset A^*$ ($\langle Ax,y\rangle=\langle x,Ay\rangle$ sur $D(A)$) | $A$ fermable, valeurs propres réelles |
| autoadjoint | $A=A^*$ (donc $D(A)=D(A^*)$) | spectre réel $\subset\mathbb R$, théorème spectral, $e^{-itA}$ |
| essentiellement autoadjoint | $\bar A=A^{**}$ autoadjoint | une seule extension autoadjointe |
| $A\subset B$ $\Rightarrow$ $B^*\subset A^*$ | | on **agrandit** le domaine de $A$ pour **réduire** celui de $A^*$ |

> [!success] Critère d'autoadjonction (Von Neumann)
> Pour $A$ symétrique **fermé** équivalent : (i) $A=A^*$ ; (ii) $\ker(A^*\pm i)=\{0\}$ ; (iii) $\operatorname{Im}(A\pm i)=\mathcal H$. Un autoadjoint a un spectre réel.
> Pour $A$ symétrique fermé général, $(\operatorname{Im}(A\mp i))^\perp=\ker(A^*\pm i)$ ; les dimensions $n_\pm=\dim\ker(A^*\mp i)$ (indices de déficience) décident : $n_+=n_-=0$ autoadjoint ; $n_+=n_-=n$ : extensions autoadjointes paramétrées par $\mathrm U(n)$ (admis, [[Livre F3 Operateurs et theorie spectrale]]) ; $n_+\ne n_-$ : aucune.

> [!info]- Preuve du critère
> *Spectre réel* : $\lambda\|x\|^2=\langle x,Ax\rangle=\overline{\lambda}\|x\|^2$ pour une valeur propre ; pour $\operatorname{Im}\lambda\neq0$, $\|(A-\lambda)x\|\ge|\operatorname{Im}\lambda|\|x\|$ (injectif, image fermée) et $\operatorname{Im}(A-\lambda)^\perp=\ker(A-\bar\lambda)=0$ : $A-\lambda$ bijectif d'inverse borné.
> (ii)$\iff$(iii) : formule d'orthogonalité ci-dessus et $\operatorname{Im}(A\mp i)$ fermé ($\|(A\mp i)x\|^2=\|Ax\|^2+\|x\|^2$, $A$ fermé).
> (iii)$\Rightarrow$(i) : pour $y\in D(A^*)$ on trouve $x\in D(A)$ avec $(A-i)x=(A^*-i)y$ ; comme $A\subset A^*$, $y-x\in\ker(A^*-i)=0$.

## 4. Exemple fondamental : l'opérateur de Dirichlet

Sur $\mathcal H=L^2(0,L)$, $\tau=-d^2/dx^2$, $H^2(0,L)=\{u:u'\ \text{abs. continue},\ u''\in L^2\}$.

**Formule de Green** (signe corrigé) pour $u,v\in H^2$ :
$$\langle\tau u,v\rangle-\langle u,\tau v\rangle=\big[-\bar u'v+\bar uv'\big]_0^L .$$

| Opérateur | Domaine ($\subset H^2$) | Spectre | Vecteurs propres |
|---|---|---|---|
| $A_D$ (corde fixée) | $u(0)=u(L)=0$ | $\{(n\pi/L)^2,n\ge1\}$ simples | $\sqrt{2/L}\sin(n\pi x/L)$ |
| $A_N$ (bouts libres) | $u'(0)=u'(L)=0$ | $\{(n\pi/L)^2,n\ge0\}$ simples | $\sqrt{1/L}$, $\sqrt{2/L}\cos(n\pi x/L)$ |
| $A_{\rm per}$ | $u(0)=u(L)$, $u'(0)=u'(L)$ | $\{(2\pi n/L)^2,n\in\mathbb Z\}$, double si $n\ne0$ | $e^{2i\pi nx/L}/\sqrt L$ |
| Robin | $u'(0)=\alpha u(0)$, $u'(L)=-\beta u(L)$, $\alpha,\beta\in\mathbb R$ | discret, réel | (termes de bord annulés) |

> [!success] Théorème : $A_D$ est autoadjoint, i.e. $D(A_D^*)=D(A_D)$
> $A_D$ est symétrique ($D(A_D)\subset D(A_D^*)$, termes de bord nuls), positif ($\langle A_Du,u\rangle=\|u'\|^2$), à résolvante compacte. Il reste à prouver **$D(A_D^*)\subset D(A_D)$**.

> [!success]- Preuve directe (adjoint par la formule de Green)
> 1. $A_{\min}$ := $\tau$ sur $C_c^\infty(0,L)$. Alors $A_{\min}\subset A_D$, donc $A_D^*\subset A_{\min}^*$.
> 2. $D(A_{\min}^*)=H^2$ et $A_{\min}^*=\tau$ : si $\langle y,\tau\varphi\rangle=\langle z,\varphi\rangle$ pour tout $\varphi\in C_c^\infty$, alors $-y''=z$ au sens des distributions, avec $z\in L^2$, donc $y'$ est absolument continue et $y\in H^2$.
> 3. Soit $y\in D(A_D^*)\subset H^2$. Pour $x\in D(A_D)$, Green avec $x(0)=x(L)=0$ donne
> $$\langle y,\tau x\rangle-\langle\tau y,x\rangle=\big[\bar y'x-\bar yx'\big]_0^L=-\overline{y(L)}x'(L)+\overline{y(0)}x'(0).$$
> 4. Or $A_D^*y=\tau y$ (étape 1) : le membre de gauche est nul pour tout $x\in D(A_D)$. Les valeurs $x'(0),x'(L)$ sont **arbitraires** (prendre $x(t)=t(L-t)(a+bt)$ : $x'(0)=aL$, $x'(L)=-L(a+bL)$). D'où $y(0)=y(L)=0$, soit $y\in D(A_D)$. $\blacksquare$
>
> *Même méthode* : $D(A_N^*)=D(A_N)$ (les conditions sur $y'$ sortent des valeurs libres de $x(0),x(L)$) ; pour $A_{\min}$ lui-même, $D(A_{\min}^*)=H^2\supsetneq D(\bar A_{\min})=H^2_0$ : symétrique, **pas** autoadjoint.

> [!success]- Preuve alternative (résolvante) : $A$ bijectif d'inverse borné symétrique $\Rightarrow$ autoadjoint
> Le noyau de Green $G(x,y)=\dfrac{x_<(L-x_>)}{L}$ est réel symétrique et de carré intégrable : $G$ est borné, autoadjoint, compact, et $A_DG=\mathrm{Id}$, $GA_D=\mathrm{Id}_{D(A_D)}$.
> Soit $y\in D(A_D^*)$, $z=A_D^*y$. Pour $f\in L^2$, $x=Gf\in D(A_D)$ :
> $$\langle y,f\rangle=\langle y,A_DGf\rangle=\langle z,Gf\rangle=\langle Gz,f\rangle,$$
> donc $y=Gz\in\operatorname{Im}G=D(A_D)$. $\blacksquare$ (Principe général : $A^*=(G^*)^{-1}$.)

> [!info]- Preuve de la source : $A_D=A_D'$ par la base propre
> On sait (séries de Fourier en sinus, [[Maths 03 Transformee de Fourier L1 L2]]) que $\varphi_n=\sqrt{2/L}\sin(n\pi x/L)$ est une base hilbertienne. Soit $A'$ « multiplicateur » : $D(A')=\{u:\sum n^4|c_n|^2<\infty\}$, $A'u=\sum\lambda_nc_n\varphi_n$ ($c_n=\langle\varphi_n,u\rangle$, $\lambda_n=(n\pi/L)^2$). Il est autoadjoint (coefficient par coefficient, $|\lambda_n\pm i|^{-1}\le1$).
> - $A_D\subset A'$ : $\langle\varphi_n,A_Du\rangle=\lambda_nc_n$ (Green, termes de bord nuls) et Parseval $\Rightarrow\sum\lambda_n^2|c_n|^2=\|A_Du\|^2<\infty$.
> - $A'\subset A_D$ : $\sum|c_n|n\le(\sum n^{-2})^{1/2}(\sum n^4|c_n|^2)^{1/2}$, donc $\sum c_n\varphi_n$ et $\sum c_n\varphi_n'$ convergent uniformément : $u\in C^1$, $u(0)=u(L)=0$, $u'$ absolument continue de dérivée $-\sum\lambda_nc_n\varphi_n\in L^2$.
>
> Remarque : cette preuve **suppose** la totalité des $\varphi_n$, que les deux preuves ci-dessus **déduisent** (via Hilbert–Schmidt, §5).

> [!warning] Le domaine décide tout
> Sur $D=C_c^\infty(0,L)$ : $-d^2/dx^2$ est symétrique, $\ker(A^*\pm i)$ est de dimension $2$ (solutions $H^2$ de $-u''=\mp iu$), indices $(2,2)$ : il existe une famille d'extensions autoadjointes (paramétrée par $\mathrm U(2)$, admis) : Dirichlet, Neumann, Robin, périodique, quasi-périodique, couplages $u(0)\leftrightarrow u(L)$… Chacune est un choix physique de condition aux bords : l'équation seule ne définit pas la dynamique. Sur $\mathbb R$ (pas de bord) $-d^2/dx^2$ sur $H^2(\mathbb R)$ est autoadjoint (Fourier : multiplication par $k^2$), spectre continu $[0,\infty)$ sans valeur propre.

## 5. Opérateurs compacts

$K\in\mathcal B(\mathcal H)$ est **compact** si $K(\text{boule unité})$ est relativement compact. Les limites en norme de rangs finis sont compactes ; $K$ compact $\Rightarrow K^*$ compact ; $K$ compact et $x_n\rightharpoonup x$ $\Rightarrow Kx_n\to Kx$ ; $\mathrm{Id}$ de $\ell^2$ n'est pas compact (admis pour ces trois derniers points).

> [!success] Théorème de Hilbert–Schmidt
> $K$ compact autoadjoint sur un Hilbert **séparable** $\mathcal H$. Alors $\mathcal H$ a une base hilbertienne de vecteurs propres ; les valeurs propres non nulles sont réelles, de multiplicité finie, ne s'accumulent qu'en $0$ ; $K=\sum\mu_n|u_n\rangle\langle u_n|$ en norme d'opérateur.
> (Sans séparabilité : l'énoncé reste vrai avec les $\mu_n\neq0$ en famille dénombrable, mais $\ker K$ peut être non séparable.)

> [!info]- Preuve en 4 étapes
> 1. **$\pm\|K\|$ est valeur propre** (si $K\ne0$) : $\|K\|=\sup|\langle x,Kx\rangle|$, donc $x_n$ unitaires avec $\langle x_n,Kx_n\rangle\to\mu=\pm\|K\|$, et $\|Kx_n-\mu x_n\|^2\le2\mu^2-2\mu\langle x_n,Kx_n\rangle\to0$. Compacité : $Kx_{n_j}\to y$, donc $\mu x_{n_j}\to y$, $\|y\|=|\mu|$ et $Ky=\mu y$.
> 2. **Récurrence** : $u_1^\perp$ stable, $K|_{u_1^\perp}$ compact autoadjoint ; on itère (le processus s'arrête si $K|_{F_n}=0$ : cas de rang fini).
> 3. **$\mu_n\to0$** : sinon $|\mu_n|\ge\varepsilon$ et $\|Ku_n-Ku_m\|^2=\mu_n^2+\mu_m^2\ge2\varepsilon^2$, pas de sous-suite convergente. Mêmes arguments pour les multiplicités finies.
> 4. **Complétude** : $F=\overline{\operatorname{Vect}(u_n)}^\perp$ est stable et $\|K|_F\|\le|\mu_n|\to0$, donc $K|_F=0$ ; on complète par une base de $F=\ker K\cap F$. Enfin $\|K-\sum_{n\le N}\mu_n|u_n\rangle\langle u_n|\|\le|\mu_{N+1}|$.

> [!example]- Application : modes d'une corde sans calcul
> $A_D^{-1}=G$ (noyau de Green ci-dessus) est Hilbert–Schmidt donc compact, autoadjoint, injectif. D'où une base propre $G\varphi_n=\mu_n\varphi_n$, $\mu_n\to0$ et $A_D\varphi_n=\mu_n^{-1}\varphi_n$ : spectre discret, valeurs propres $\to\infty$. Vérification numérique (discrétisation, $L=2$, $N=1500$) : $\mu_n\approx L^2/(n\pi)^2$ à $10^{-6}$ près et $G(-u'')=u$ pour $u=\sin(\pi x/L)$. Les modes **existent** et sont complets avant tout calcul explicite : c'est le cœur de [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]].

## 6. Théorème spectral général

> [!success] Théorème spectral (admis, [[Livre F3 Operateurs et theorie spectrale]])
> Pour $A=A^*$ il existe une unique **mesure spectrale** $E_A$ (projecteurs orthogonaux, $E(\mathbb R)=\mathrm{Id}$, $E(B\cap B')=E(B)E(B')$, $\sigma$-additive fortement) portée par $\operatorname{spec}A$ telle que $A=\int\lambda\,dE_A(\lambda)$, avec
> $$D(A)=\Big\{x:\int\lambda^2d\mu_x<\infty\Big\},\quad\mu_x(B)=\|E(B)x\|^2,\quad\langle x,Ax\rangle=\int\lambda\,d\mu_x .$$
> Calcul fonctionnel $f(A)=\int f\,dE_A$, $\|f(A)\|\le\sup|f|$ ; $U_t=e^{-itA}$ groupe unitaire fortement continu, et réciproquement (**Stone**) tout tel groupe a un générateur autoadjoint.
> *Idée* : $(A-z)^{-1}$ est normal ; transformée de Cayley $(A-i)(A+i)^{-1}$ unitaire ; théorème spectral pour les unitaires.

**Parties du spectre** : ponctuel (valeurs propres), continu ($E(\{\lambda\})=0$), essentiel, résiduel ($A-\lambda$ injectif d'image non dense : **vide pour un autoadjoint** car $\overline{\operatorname{Im}(A-\lambda)}^\perp=\ker(A-\bar\lambda)$ ; le décalage à droite de $\ell^2$ a $\operatorname{spec}_r=\{|\lambda|<1\}$).

> [!example] Opérateur de multiplication $X$ et impulsion $P$
> Sur $L^2(\mathbb R)$, $(Xf)(x)=xf(x)$, $D=\{xf\in L^2\}$, est autoadjoint, $E_X(B)=\mathbf 1_B$, $\operatorname{spec}=\mathbb R$ **sans valeur propre** ($(x-x_0)f=0$ p.p. $\Rightarrow f=0$) ; $\delta_{x_0}\notin L^2$ : base généralisée ([[Maths 04 Distributions peigne et Poisson]]). $P=\mathcal F^{-1}X\mathcal F$ (à $\hbar$ près) a le même spectre. Contraste avec $A_D$ : spectre purement ponctuel. Suite : [[Maths 05 Fourier et mecanique quantique]].

> [!warning] Pièges (dimension infinie)
> 1. Le spectre d'un symétrique non autoadjoint peut être $\mathbb C$ entier ; un opérateur fermé non symétrique peut avoir un spectre **vide**. Exemple $T=-i\,d/dx$ sur $[0,1]$, $D(T)\subset H^1$ :
>
> | Condition | Nature | Spectre |
> |---|---|---|
> | $u(0)=0$ seule | fermé, non symétrique | $\emptyset$ |
> | $u(0)=u(1)=0$ | symétrique fermé, non autoadjoint | $\mathbb C$ |
> | $u(0)=e^{i\theta}u(1)$ | autoadjoint | $\{2\pi n-\theta,\ n\in\mathbb Z\}$ |
>
> (vérifié : $e^{i\lambda x}$ satisfait la condition $\iff e^{i\theta}e^{i\lambda}=1$.)
> 2. Les valeurs propres d'un autoadjoint peuvent être denses dans $\mathbb R$ ; le spectre peut être continu sans vecteur propre.
> 3. « $e^{itA}=\sum(itA)^n/n!$ » est faux pour $A$ non borné : utiliser le calcul fonctionnel.

## 7. Inégalité d'Ingham

Exponentielles $e^{i\lambda_kt}$ sur $(-T,T)$ : orthogonales ssi $\lambda_k-\lambda_l\in\frac\pi T\mathbb Z^*$. Dans le cas général (valeurs propres d'une corde non uniforme, contrôle des ondes) il reste une **quasi-orthogonalité**, sous condition de séparation spectrale. Rien à voir avec Bessel (famille orthonormée) ni Parseval (base).

> [!success] Ingham (minoration, démontrée ; majoration)
> Soit $(\lambda_k)\subset\mathbb R$, $\lambda_{k+1}-\lambda_k\ge\gamma>0$. Pour $T>\pi/\gamma$ et toute suite finie $(a_k)$ :
> $$\frac{2\pi}\gamma\cot\!\Big(\frac{\pi^2}{2\gamma T}\Big)\sum|a_k|^2\le\int_{-T}^{T}\Big|\sum a_ke^{i\lambda_kt}\Big|^2dt .$$
> La constante est $>0\iff T>\pi/\gamma$, et vaut $\frac{4T}\pi-\frac{\pi^3}{3\gamma^2T}+O(T^{-3})$ ; elle est $\sim4T/\pi$.
> **Majoration** (dérivée ici, valable pour $T>\pi/(4\gamma)$) avec $s'=\pi/(4\gamma T)$ :
> $$\int_{-T}^{T}\Big|\sum a_ke^{i\lambda_kt}\Big|^2dt\le\sqrt2\Big(\frac{4}{\gamma s'}-\frac{2\pi}\gamma\cot\pi s'\Big)\sum|a_k|^2 .$$

> [!info]- Preuve de la minoration (poids cosinus)
> Soit $s=\pi/(2\gamma T)<\frac12$ et $w(t)=\cos\frac{\pi t}{2T}\in[0,1]$ sur $[-T,T]$. Alors
> $$\int_{-T}^T\Big|\sum a_ke^{i\lambda_kt}\Big|^2\ge\int_{-T}^Tw\Big|\sum\Big|^2=\sum_{k,l}a_k\bar a_l\hat w(\lambda_k-\lambda_l),\quad\hat w(\omega)=\int_{-T}^Tw\,e^{i\omega t}dt=\frac{4\pi T\cos\omega T}{\pi^2-4\omega^2T^2}.$$
> - Diagonale : $\hat w(0)=4T/\pi=\frac2{\gamma s}$.
> - Hors diagonale : $|\lambda_k-\lambda_l|\ge\gamma|k-l|$ et $|\hat w(\omega)|\le\frac{4\pi T}{4\omega^2T^2-\pi^2}$, décroissante en $|\omega|$ ; avec $|a_k\bar a_l|\le\frac12(|a_k|^2+|a_l|^2)$ la somme est $\le\sum|a_k|^2\cdot\frac{2\pi}{\gamma^2T}\sum_{m\ge1}\frac1{m^2-s^2}$.
> - $\sum_{m\ge1}\frac1{m^2-s^2}=\frac{1-\pi s\cot\pi s}{2s^2}$ (décomposition de $\pi\cot\pi s$) ; avec $T=\frac\pi{2\gamma s}$ le terme vaut $\frac2{\gamma s}-\frac{2\pi}\gamma\cot\pi s$.
>
> Bilan : $\frac2{\gamma s}-\big(\frac2{\gamma s}-\frac{2\pi}\gamma\cot\pi s\big)=\frac{2\pi}\gamma\cot\pi s$. $\blacksquare$
> *Majoration* : sur $[-T,T]$, $\cos\frac{\pi t}{4T}\ge\frac1{\sqrt2}$ ; on remplace donc $\mathbf 1_{[-T,T]}$ par $\sqrt2\cos\frac{\pi t}{4T}\mathbf 1_{[-2T,2T]}$ (poids $\ge0$) et on refait le même calcul en $2T$ avec $+$ au lieu de $-$ sur la partie hors diagonale.

> [!example]- Vérification numérique et optimalité
> Valeurs propres de la matrice de Gram $\big(\int_{-T}^Te^{i(\lambda_k-\lambda_l)t}dt\big)_{kl}$ ($N=80$ fréquences, séparations $\ge\gamma$ aléatoires, $\gamma\in\{1,\tfrac12\}$, $T\gamma/\pi\in\{1{,}05;1{,}3;2;5\}$) : la plus petite est toujours $\ge$ la constante de minoration (marge importante), la plus grande $\le$ la majoration (testée aussi pour $T\gamma/\pi\in[0{,}26;0{,}8]$).
> Seuil : pour le réseau $\lambda_k=\gamma k$ et $T<\pi/\gamma$, la plus petite valeur propre tend vers $0$ quand $N\to\infty$ (observé : $\sim10^{-14}$ à $T=0{,}9\pi/\gamma$, $7\cdot10^{-3}$ à $0{,}99\pi/\gamma$) : la minoration est fausse pour $T<\pi/\gamma$. À $T=\pi/\gamma$ exactement le réseau est orthogonal (valeur propre $2\pi/\gamma$) alors que la constante ci-dessus s'annule : elle n'est pas optimale en $T$ ; le cas limite $T=\pi/\gamma$ pour des suites séparées quelconques n'est pas traité ici (non vérifié).

> [!tip]- Application : observabilité de la corde
> Corde fixée : $\lambda_n=n\pi c/L$, $\gamma=\pi c/L$. Pour $y=\sum a_n\sin(n\pi x/L)e^{i\lambda_nt}$, $y_x(0,t)=\sum a_n\frac{n\pi}{L}e^{i\lambda_nt}$ (pente, pas vitesse) ; pour une solution réelle on utilise les fréquences $\pm\lambda_n$, toujours séparées d'au moins $\gamma$. Ingham donne, pour $T>L/c$ :
> $$C_1\sum n^2|a_n|^2\le\int_{-T}^T|y_x(0,t)|^2dt\le C_2\sum n^2|a_n|^2,$$
> donc l'énergie se lit sur un bout pendant le temps $2T>2L/c$ (aller-retour d'une onde). Voir [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]].

## 8. Opérateurs qui commutent

**Matrices.** Si $AB=BA$ et $Av=\lambda v$, alors $B$ stabilise $E_\lambda(A)$ (et tout $\ker f(A)$, $\operatorname{Im}f(A)$).

> [!success] Diagonalisation simultanée (dim finie)
> $A,B$ hermitiennes (ou normales) avec $[A,B]=0$ : base orthonormée de vecteurs propres **communs** ; réciproquement, diagonalisables dans une même base $\Rightarrow$ commutent. Idem pour une famille quelconque de hermitiennes commutant deux à deux. Sans hypothèse de diagonalisabilité : deux matrices complexes qui commutent ont un vecteur propre commun (triangularisation simultanée) mais pas forcément une base commune ($A=B=\begin{pmatrix}0&1\\0&0\end{pmatrix}$).

> [!info]- Preuve et rôle de la dégénérescence
> $\mathbb C^n=\bigoplus_\alpha E_\alpha(A)$ orthogonalement ; $B|_{E_\alpha}$ est hermitien (restriction à un sous-espace stable) donc diagonalisable en base orthonormée, dont les vecteurs sont propres pour $A$. Pour des normales : $B^*=q(B)$ (interpolation de Lagrange sur $\operatorname{spec}B$) commute avec $A$, donc $B|_{E_\alpha}$ est normal.
> Si $A$ a un spectre simple, $B=f(A)$ (polynôme d'interpolation) et tout vecteur propre de $A$ l'est de $B$. Si $A$ est dégénérée, il faut **choisir** la base dans $E_\alpha(A)$ : $A=\mathrm{Id}_2$, $B=\sigma_x$. Vérifié numériquement : $A$ de spectre $\{1,1,2,2\}$, $B$ commutante ; la base de $A+0{,}1B$ diagonalise les deux.

**Dimension infinie.**
- $AB$ et $BA$ n'ont pas même domaine ; « $[A,B]=0$ » formel ne suffit pas : exemple de Nelson ($\sqrt z$, Riemann), deux essentiellement autoadjoints commutant sur un domaine dense invariant commun mais avec $e^{isA}e^{itB}\ne e^{itB}e^{isA}$ (cité : Reed–Simon I, §VIII.5 ; non vérifié).
- **Commutation forte** : $E_A(S)E_B(S')=E_B(S')E_A(S)$ pour tous boréliens.

> [!success] Équivalences (admis)
> Pour $A,B$ autoadjoints : (i) commutation forte $\iff$ (ii) $e^{isA}e^{itB}=e^{itB}e^{isA}$ $\forall s,t$ $\iff$ (iii) $(A-z)^{-1}$ commute avec $(B-w)^{-1}$ pour $\operatorname{Im}z,\operatorname{Im}w\neq0$ $\iff$ (iv) $f(A)g(B)=g(B)f(A)$ (boréliens bornés). Alors il existe une mesure spectrale conjointe $E$ sur $\mathbb R^2$, $E(S\times S')=E_A(S)E_B(S')$, et $A,B$ sont deux multiplications par des fonctions réelles sur un même $L^2(\Omega,\mu)$.
> **Cas ponctuel** : si $A$ est à résolvante compacte et $B$ commute fortement avec $A$, il existe une base hilbertienne de vecteurs propres communs.

> [!info]- Preuve du cas à résolvante compacte
> $R_A=(A-i)^{-1}$ est compact normal, ses sous-espaces propres $E_\alpha$ (valeur propre non nulle) sont de dimension finie et leur réunion est totale. Par (iii), $R_B=(B-i)^{-1}$ **et** $R_B^*=(B+i)^{-1}$ commutent avec $R_A$ : $E_\alpha$ est *réducteur* pour $R_B$, donc $R_B|_{E_\alpha}$ est normal (dim. finie) et se diagonalise en base orthonormée. Ses vecteurs propres sont propres pour $B=i+R_B^{-1}$. (La source ne mentionnait que $R_B$ : la commutation avec $R_B^*$ est nécessaire pour la normalité de la restriction ; l'hypothèse « $B$ à résolvante compacte » est superflue.)

**Physique** ([[Maths 05 Fourier et mecanique quantique]], [[Maths 08 Groupes et algebres de Lie]]).

| Situation | Conséquence |
|---|---|
| $[A,B]=0$ fortement | état propre commun ; l'ordre des mesures n'importe pas |
| **ECOC** | ensemble d'observables commutant dont les valeurs propres jointes déterminent l'état à phase près (sous-espaces joints de dimension 1) |
| $[H,S]=0$ | chaque $E_E(H)$ est stable par $S$ et porte une représentation ; si l'algèbre de symétrie est non abélienne (ex. $\mathfrak{su}(2)$) la dégénérescence est en général $>1$ et vaut la dimension des irréductibles qui apparaissent |
| Moment cinétique | $[L_x,L_y]=i\hbar L_z$ mais $[L^2,L_z]=0$ : $(L^2,L_z)$, $\hbar^2\ell(\ell+1)$, $\hbar m$, $2\ell+1$ états |
| $H=\frac{P^2}{2m}+V(r)$ | ECOC $(H,L^2,L_z)$, dégénérescence $2\ell+1$ ; Coulomb : Runge–Lenz, $\mathrm{SO}(4)$, dégénérescence $n^2$ (admis) |
| oscillateur 3D isotrope | $H=H_x+H_y+H_z$, dégénérescence $\frac{(n+1)(n+2)}2$ |
| boîte $[0,L_x]\times[0,L_y]$ | $H=H_x+H_y$ (Dirichlet), $\sin\frac{n_x\pi x}{L_x}\sin\frac{n_y\pi y}{L_y}$ : séparation des variables ; dégénéré si $L_x=L_y$, $n_x\ne n_y$ |

## 9. Commutateurs et exponentielles

**Règles** : $[A,B]=-[B,A]$ ; bilinéarité ; $[A,BC]=[A,B]C+B[A,C]$ ; Jacobi $[A,[B,C]]+[B,[C,A]]+[C,[A,B]]=0$ ; $[A,B]^*=[B^*,A^*]$ ; $A,B$ hermitiens $\Rightarrow i[A,B]$ hermitien ; $AB$ hermitien $\iff[A,B]=0$ (A, B hermitiens). En dimension finie $[A,B]=i\mathrm{Id}$ est impossible (trace) : $[X,P]=i\hbar$ force la dimension infinie ; $[x,-i\,d/dx]=i$ donne $[x,P^n]=i\,nP^{n-1}$.

> [!success] Commutateur central (algèbre de Heisenberg)
> Si $C=[A,B]$ commute avec $A$ et $B$ : $[A,B^n]=nB^{n-1}C$, $[A,f(B)]=f'(B)C$ et
> $$e^Ae^B=e^{A+B+\frac12[A,B]},\qquad e^Be^A=e^Ae^Be^{-[A,B]},\qquad e^{A+B}=e^Ae^Be^{-\frac12[A,B]} .$$
> Vérifié numériquement sur des matrices de Heisenberg $3\times3$ (erreurs $\le10^{-16}$), ainsi que $[A,e^B]=e^BC$.
> **Relation de Weyl** ($[X,P]=i\hbar$) : $e^{isX}e^{itP}=e^{itP}e^{isX}e^{-i\hbar st}$.

> [!info]- Preuve
> Récurrence : $[A,B^{n+1}]=[A,B^n]B+B^n[A,B]=(n+1)B^nC$. Posons $F(t)=e^{tA}e^{tB}$ : $F'=AF+e^{tA}Be^{tB}$ et $e^{tA}B=(B+tC)e^{tA}$ (car $[e^{tA},B]=t\,e^{tA}C$), donc $F'=(A+B+tC)F$. Comme $A+B$ et $C$ commutent, $F(t)=e^{t(A+B)+\frac{t^2}2C}$ ; $t=1$ donne la première formule. La deuxième s'en déduit en échangeant $A,B$ ($[B,A]=-C$).

> [!tip]- Hors cas central
> Lemme de Hadamard $e^ABe^{-A}=\sum_{k\ge0}\frac1{k!}\operatorname{ad}_A^kB$ (vérifié numériquement). BCH : $e^Ae^B=\exp\big(A+B+\tfrac12[A,B]+\tfrac1{12}([A,[A,B]]+[B,[B,A]])+\cdots\big)$ (convergence près de $0$ pour des bornés ; formule de Zassenhaus analogue, admis). Pour des non bornés il faut des hypothèses de domaine : la relation de Weyl est la bonne formulation de $[X,P]=i\hbar$. Contexte groupes de Lie : [[Maths 08 Groupes et algebres de Lie]] ; quantification : [[QFT 04 Espace de Fock CCR CAR]].

## Voir aussi
- [[Maths 01 Algebre lineaire et Hilbert]] (prérequis), [[Maths 03 Transformee de Fourier L1 L2]] (spectre de $-d^2/dx^2$ sur $\mathbb R$, base de Fourier).
- [[Maths 05 Fourier et mecanique quantique]], [[Maths 06 Fourier ponts vers Bethe]], [[Maths 08 Groupes et algebres de Lie]].
- [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]] : $B=-\partial_x^2$ autoadjoint, base de modes, corde forcée.
- [[Livre F3 Operateurs et theorie spectrale]], [[Livre F2 Hilbert distributions et Sobolev]] ; matrices aléatoires et spectre : [[Livre RH3 Matrices aleatoires et corps finis]].
- [[00 Index]].

> [!warning]- Erreurs corrigées dans les sources
> 1. **Formule de Green** (Proposition « Symétrie et conditions aux limites ») : énoncée $\langle\tau u,v\rangle-\langle u,\tau v\rangle=[\bar u'v-\bar uv']_0^L$ ; la bonne formule est $[-\bar u'v+\bar uv']_0^L$ (la preuve de la source donne d'ailleurs le bon signe). Vérifié symboliquement (sympy) sur un couple $u,v$ explicite : le signe de la source est faux.
> 2. **Spectre de $-i\,d/dx$ avec $u(0)=e^{i\theta}u(1)$** : la source donne $\{\theta+2\pi n\}$ ; c'est $\{2\pi n-\theta\}$. Vérifié. Dans la même phrase, « un opérateur symétrique non fermé… peut avoir un spectre vide » mélangeait les cas : le spectre vide est celui d'un opérateur fermé **non symétrique** ($u(0)=0$ seul).
> 3. **Hilbert–Schmidt** : « famille au plus dénombrable » est faux si $\mathcal H$ n'est pas séparable ($\ker K$ peut être non séparable) ; la récurrence doit aussi s'arrêter quand $K|_{F_n}=0$ (rang fini). Ajouté.
> 4. **Diagonalisation simultanée, cas à résolvante compacte** : la restriction d'un opérateur normal à un sous-espace stable n'est pas normale en général ; il faut que le sous-espace soit réducteur, i.e. que $R_B^*$ commute aussi avec $R_A$ (donne (iii) pour $z$ et $\bar z$). L'hypothèse « $B$ à résolvante compacte » était inutile.
> 5. **Dégénérescence et symétrie** : « les $E_E(H)$ sont de dimension $>1$ » pour une algèbre de symétrie non abélienne est trop fort (des représentations triviales/de dimension $1$ peuvent apparaître) ; remplacé par « en général $>1$, égale à la dimension des irréductibles présentes ».
> 6. **Application d'Ingham** : l'observation au bord porte sur la **pente** $y_x(0,t)$ et non la « vitesse » ; pour une solution réelle il faut les fréquences $\pm\lambda_n$ (séparation $\ge\gamma$ conservée).
> 7. **Ingham, remarque numérique** : « j'ai vérifié… » non reproductible (aucun script) ; vérification refaite ici (matrices de Gram). Précision ajoutée : la constante explicite s'annule à $T=\pi/\gamma$ alors que le réseau y est orthogonal ; seul le résultat « faux pour $T<\pi/\gamma$ » est établi (réseau). Majoration non explicitée dans la source : dérivée ci-dessus.
> 8. **Preuve de $D(A_D^*)=D(A_D)$** : la source n'identifie $A_D$ à un multiplicateur qu'en **supposant** la totalité des $\varphi_n$ ; deux preuves directes (formule de Green sur $A_{\min}^*$, puis argument par la résolvante) ajoutées pour éviter la circularité avec Hilbert–Schmidt.
> 9. Vérifié sans erreur : Courant–Fischer, Cayley–Hamilton (numérique), $\|K\|=\sup|\langle x,Kx\rangle|$, BCH central, Hadamard, Weyl, noyau de Green $x_<(L-x_>)/L$ et valeurs propres $L^2/(n\pi)^2$. Non vérifié (cité) : théorème spectral général, Stone, équivalences de commutation forte, exemple de Nelson, indices de déficience $(2,2)\Rightarrow\mathrm U(2)$, dégénérescence coulombienne.
