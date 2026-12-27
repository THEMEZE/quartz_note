---
title: "Maths 01 : Algèbre linéaire et espaces de Hilbert"
tags: [maths, algèbre-linéaire, hilbert, cauchy-schwarz, parseval, riesz]
---

# Algèbre linéaire et espaces de Hilbert

> [!abstract] En bref
> Les états d'un système linéaire (corde, onde, système quantique) forment un espace vectoriel ; la structure hilbertienne y ajoute longueurs, angles et projections.
> On fixe ici : dimension, rang, changements de base (passif/actif), invariants de similitude, matrices unitaires ; Cauchy–Schwarz (3 preuves) ; Bessel/Parseval ; complétude, projection, Riesz, Riesz–Fischer (tout Hilbert séparable $\simeq\ell^2$).
> Conventions : $\mathbb K\in\{\mathbb R,\mathbb C\}$, produit scalaire **antilinéaire à gauche** $\langle\lambda x,y\rangle=\bar\lambda\langle x,y\rangle$ (physique). Suite : [[Maths 02 Operateurs et theorie spectrale]] (opérateurs, spectre), [[Maths 03 Transformee de Fourier L1 L2]] (l'isomorphisme explicite $L^2\simeq L^2$).

## 1. Espaces vectoriels, dimension, rang

| Énoncé | Hypothèse | Idée de preuve |
|---|---|---|
| Steinitz : une famille libre a $\le n$ éléments si $E$ est engendré par $n$ vecteurs | — | échange vecteur libre / vecteur générateur |
| Dimension : toutes les bases ont même cardinal ; libre $\to$ base, génératrice $\to$ base | $\dim E<\infty$ | Steinitz |
| **Rang** : $\dim E=\dim\ker f+\operatorname{rg}f$ | $\dim E<\infty$ | base de $\ker f$ complétée en base de $E$ ; images des vecteurs ajoutés = base de $\operatorname{Im}f$ |
| $f\in\mathcal L(E)$ : injectif $\iff$ surjectif $\iff$ bijectif | $\dim E<\infty$ | rang |
| Superposition : $Lx=b$ a pour solutions $x_0+\ker L$ (ou aucune) | $L$ linéaire | $L(x-x_0)=0$ |

> [!warning] Dimension infinie
> Le décalage $S(u_0,u_1,\dots)=(0,u_0,u_1,\dots)$ de $\ell^2$ est injectif non surjectif ; $S^*$ est surjectif non injectif. Toute la théorie des opérateurs ([[Maths 02 Operateurs et theorie spectrale]]) vient de là. Les bases de Hamel (algébriques) sont inutiles ; on utilise des **bases hilbertiennes** (§5).

> [!info]- Preuve du théorème du rang
> Soit $(k_1,\dots,k_p)$ une base de $\ker f$, complétée en base $(k_i,u_j)_{j\le q}$ de $E$.
> - *Génératrice* : si $x=\sum a_ik_i+\sum b_ju_j$, alors $f(x)=\sum b_jf(u_j)$.
> - *Libre* : $\sum b_jf(u_j)=0\Rightarrow\sum b_ju_j\in\ker f=\operatorname{Vect}(k_i)$, donc tous les $b_j$ et les coefficients sur les $k_i$ sont nuls (famille $(k_i,u_j)$ libre).
>
> Donc $\operatorname{rg}f=q$ et $\dim E=p+q$.

## 2. Changements de base, similitude, unitaires

**Matrice de passage** $P$ : $e'_j=\sum_ip_{ij}e_i$ (colonnes = nouveaux vecteurs en ancienne base). Alors
$$X=PX',\qquad A'=P^{-1}AP .$$

- **Passif** : le vecteur est fixe, ses coordonnées changent par $P^{-1}$ (contragrédient aux vecteurs de base).
- **Actif** : $T$ envoie $x$ sur $Tx$. Si $Te_j=e'_j$, alors $[T]_B=P$.
- **Invariants de similitude** ($A'=P^{-1}AP$) : rang, trace, déterminant, $\chi_A$ (donc spectre et multiplicités algébriques), polynôme minimal, $\dim\ker(A-\lambda)$, et $f(A')=P^{-1}f(A)P$.
- Une **équivalence** $QAP$ ne conserve que le rang ; une **forme bilinéaire** se transforme par congruence $G\mapsto P^{\mathsf T}GP$ (conserve la signature, pas le spectre).
- Matrice de Gram de la base $B'$ : $G'=P^*P$ ($\langle e'_j,e'_l\rangle=(P^*P)_{jl}$).

> [!success] Théorème (caractérisation des unitaires, $\dim<\infty$)
> Pour $U\in M_n(\mathbb C)$ équivalent : (i) $U^*U=\mathrm{Id}$ ; (ii) $UU^*=\mathrm{Id}$ ; (iii) $\langle Ux,Uy\rangle=\langle x,y\rangle$ ; (iv) $\|Ux\|=\|x\|$ ; (v) colonnes orthonormées ; (vi) $U$ envoie une (toute) base orthonormée sur une base orthonormée. Alors $|\det U|=1$ et $\operatorname{spec}U\subset\mathbb U$.
> **Polarisation** (antilinéaire à gauche) : $\langle x,y\rangle=\frac14\sum_{k=0}^3 i^{-k}\|x+i^ky\|^2$ (vérifié numériquement).

**Changement de base orthonormée** $(b_i)\to(t_i)$ : $S=\sum_i|t_i\rangle\langle b_i|$ est unitaire, $Sb_i=t_i$, et la matrice dans $(t_i)$ est $S^*AS=S^{-1}AS$.

| Classe | Préserve | Ne préserve pas |
|---|---|---|
| similitude $P^{-1}AP$ | spectre, diagonalisabilité | hermiticité, normes |
| similitude unitaire | spectre, hermiticité, normalité, $\|A\|$ | — |
| congruence $P^{\mathsf T}GP$ | signature | spectre |

Si $A=A^*$, $P^{-1}AP$ est hermitienne ssi $PP^*$ commute avec $A$. Unitaire $\ne$ hermitienne : $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ est unitaire non hermitienne ; unitaire **et** hermitienne $\iff U=2\Pi-\mathrm{Id}$ avec $\Pi$ projecteur orthogonal, $\operatorname{spec}\subset\{\pm1\}$.

> [!info]- Dualité, bases duales, lien avec Dirac
> $E^*=\mathcal L(E,\mathbb K)$ ; la base duale $(e^i)$, $e^i(e_j)=\delta^i_j$, est une base de $E^*$ et $x=\sum e^i(x)e_i$. Si les vecteurs de base changent par $P$, les $e'^i$ sont les **lignes de $P^{-1}$** (action contragrédiente $(P^{-1})^{\mathsf T}$ sur les coordonnées).
> Avec un produit scalaire, Riesz identifie $E^*\simeq E$ (antilinéairement) : $\langle\varphi|=\langle\varphi,\cdot\rangle$. Pour une base de Gram $G_{ij}=\langle e_i,e_j\rangle$ :
> $$e^i=\sum_j(G^{-1})^{ij}\langle e_j|,\qquad \mathrm{Id}=\sum_{i,j}|e_i\rangle(G^{-1})^{ij}\langle e_j| ,$$
> qui se réduit à $\sum|e_i\rangle\langle e_i|=\mathrm{Id}$ en base orthonormée (formule de fermeture ; vérifiée numériquement pour $G$ quelconque). Voir [[Maths 05 Fourier et mecanique quantique]] pour la version continue.

## 3. Produit scalaire et Cauchy–Schwarz

Une forme sesquilinéaire hermitienne $\varphi$ (antilinéaire à gauche, $\varphi(y,x)=\overline{\varphi(x,y)}$), de forme quadratique $\Phi(x)=\varphi(x,x)\in\mathbb R$.

> [!success] Cauchy–Schwarz
> Si $\Phi\ge0$ : $|\varphi(x,y)|^2\le\Phi(x)\Phi(y)$. Si $\varphi$ est un produit scalaire, égalité $\iff(x,y)$ liée.
> Conséquences : inégalité triangulaire ($\sqrt\Phi$ est une semi-norme/norme), continuité de $\langle\cdot,\cdot\rangle$ : $|\langle x,y\rangle-\langle x_0,y_0\rangle|\le\|x\|\|y-y_0\|+\|x-x_0\|\|y_0\|$.

> [!info]- Preuve 1 : trinôme (forme hermitienne positive quelconque)
> Posons $\theta=\arg\varphi(x,y)$ et $\tilde x=e^{i\theta}x$. Comme $\varphi(e^{i\theta}x,y)=e^{-i\theta}\varphi(x,y)$, on a $\varphi(\tilde x,y)=|\varphi(x,y)|\in\mathbb R$, $\Phi(\tilde x)=\Phi(x)$. Pour $\lambda\in\mathbb R$ :
> $$0\le\Phi(\tilde x+\lambda y)=\Phi(\tilde x)+2\lambda\varphi(\tilde x,y)+\lambda^2\Phi(y).$$
> - Si $\Phi(y)=0$ : l'expression affine en $\lambda$ reste $\ge0$, donc $\varphi(\tilde x,y)=0$ et l'inégalité est triviale.
> - Si $\Phi(y)>0$ : le discriminant réduit est $\le0$, soit $\varphi(\tilde x,y)^2\le\Phi(\tilde x)\Phi(y)$.
> - Égalité (produit scalaire, $x,y\neq0$) : discriminant nul $\iff$ racine double $\lambda_0$ avec $\Phi(\tilde x+\lambda_0y)=0$, donc $\tilde x=-\lambda_0y$.

> [!info]- Preuve 2 : positivité (produit scalaire, sans choisir de phase)
> Pour $y\ne0$, $\lambda=\langle y,x\rangle/\langle y,y\rangle$ :
> $$0\le\|x-\lambda y\|^2=\|x\|^2-\frac{|\langle y,x\rangle|^2}{\|y\|^2}.$$
> Égalité ssi $x=\lambda y$.

> [!info]- Preuve 3 : projection
> Avec $e=y/\|y\|$ et $p(x)=\langle e,x\rangle e$, $r=x-p(x)\perp e$. Pythagore : $\|x\|^2=|\langle e,x\rangle|^2+\|r\|^2\ge|\langle e,x\rangle|^2$. C'est la distance de $x$ à la droite $\mathbb Ky$ (voir §5).

> [!tip]- Hölder, Young, Minkowski (cadre $L^p$)
> | | Énoncé | Idée |
> |---|---|---|
> | Young | $ab\le a^p/p+b^q/q$, $\frac1p+\frac1q=1$ | concavité de $\ln$ |
> | Hölder | $\|fg\|_1\le\|f\|_p\|g\|_q$ ($p=q=2$ : Cauchy–Schwarz) | Young sur $f/\|f\|_p,\ g/\|g\|_q$ puis intégrer |
> | Minkowski | $\|f+g\|_p\le\|f\|_p+\|g\|_p$, $1\le p\le\infty$ | $\lvert f+g\rvert^p\le(\lvert f\rvert+\lvert g\rvert)\lvert f+g\rvert^{p-1}$ + Hölder |
> | Young (convolution) | $\|f*g\|_p\le\|f\|_1\|g\|_p$ ; plus généralement $\frac1r+1=\frac1p+\frac1q\Rightarrow\|f*g\|_r\le\|f\|_p\|g\|_q$ (cas général admis) | Hölder pour la mesure $\lvert f\rvert\,dy$, puis Tonelli |
>
> Cadre mesure/intégrale : [[Livre F1 Espaces metriques normes et Lebesgue]]. La convolution reparaît en [[Maths 03 Transformee de Fourier L1 L2]].

## 4. Bessel et Parseval

> [!success] Bessel
> Pour $(e_n)$ orthonormée (préhilbertien) : $x_N=\sum_{n\le N}\langle e_n,x\rangle e_n$ est la projection orthogonale sur $\operatorname{Vect}(e_1..e_N)$ et
> $$\|x-x_N\|^2=\|x\|^2-\sum_{n\le N}|\langle e_n,x\rangle|^2,\qquad\sum_n|\langle e_n,x\rangle|^2\le\|x\|^2 .$$
> En particulier $\langle e_n,x\rangle\to0$.

> [!success] Parseval (base hilbertienne)
> Pour $(e_n)$ orthonormée dans un **Hilbert** $\mathcal H$, équivalent : (i) totale ($\overline{\operatorname{Vect}}=\mathcal H$) ; (ii) $x=\sum\langle e_n,x\rangle e_n$ ; (iii) $\|x\|^2=\sum|\langle e_n,x\rangle|^2$ ; (iv) $\langle x,y\rangle=\sum\overline{\langle e_n,x\rangle}\langle e_n,y\rangle$ ; (v) $\{e_n\}^\perp=\{0\}$.
> La complétude n'intervient que dans (v)$\Rightarrow$(i) (théorème de projection).

> [!example]- Contre-exemple : (v) sans (i) dans un préhilbertien non complet
> Dans $\ell^2$, $K_0=\operatorname{Vect}(e_n,n\ge2)$ (suites à support fini), $w=e_1+\sum_{n\ge2}2^{-n}e_n$, $E=K_0+\mathbb Cw$.
> - Si $x=u+\lambda w\perp e_n$ pour tout $n\ge2$ : $u_n+\lambda2^{-n}=0$ ; $u$ à support fini $\Rightarrow\lambda=0\Rightarrow u=0$ : l'orthogonal est $\{0\}$.
> - Mais $(e_n)_{n\ge2}$ n'est pas totale dans $E$ (la 1re coordonnée est continue, nulle sur $\operatorname{Vect}(e_n)_{n\ge2}$, égale à $1$ en $w$), et Parseval échoue : $\|w\|^2=1+\sum_{n\ge2}4^{-n}=\frac{13}{12}\neq\frac1{12}=\sum_{n\ge2}|\langle e_n,w\rangle|^2$ (valeurs vérifiées).

> [!example]- Application : une somme de série par Parseval
> Dans $L^2(0,L)$, $\varphi_n=\sqrt{2/L}\sin(n\pi x/L)$ est orthonormée ; $\langle\varphi_n,x(L-x)\rangle=\sqrt{2/L}\,\frac{4L^3}{(n\pi)^3}$ ($n$ impair, $0$ sinon) et $\|x(L-x)\|^2=L^5/30$. Parseval donne $\frac{L^5}{30}=\frac{32L^5}{\pi^6}\sum_{n\text{ impair}}n^{-6}$, d'où $\sum_{n\ \mathrm{impair}}n^{-6}=\pi^6/960$ (vérifié numériquement : $1{,}0014470766\ldots$). Totalité des $\varphi_n$ : [[Maths 02 Operateurs et theorie spectrale]] (§4) et [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]].

## 5. Hilbert : complétude, projection, Riesz

Un **Hilbert** est un préhilbertien complet. $\ell^2(\mathbb N)$ en est un (suite de Cauchy $\Rightarrow$ limite coordonnée par coordonnée, puis $\sum_{n\le M}|u^{(k)}_n-u_n|^2\le\varepsilon^2$ et $M\to\infty$). Un sous-espace fermé d'un complet est complet.

| Théorème | Énoncé | Preuve en une ligne |
|---|---|---|
| **Projection** | $C$ convexe fermé non vide : $\exists!\,p\in C$, $\|x-p\|=d(x,C)$. Si $C=F$ sous-espace fermé : $p$ caractérisé par $x-p\perp F$, $\mathcal H=F\oplus F^\perp$ | parallélogramme $\Rightarrow$ suite minimisante de Cauchy |
| Biorthogonal | $(F^\perp)^\perp=\overline F$ ; $F^\perp=0\iff F$ dense | décomposition sur $\overline F\oplus F^\perp$ |
| **Riesz** | $\omega\in\mathcal H^*$ continue : $\exists!\,a$, $\omega=\langle a,\cdot\rangle$, $\|\omega\|=\|a\|$ ; $a\mapsto\langle a,\cdot\rangle$ bijection **antilinéaire** isométrique | $u\in(\ker\omega)^\perp$ unitaire, $\omega(x)=\omega(u)\langle u,x\rangle$ |
| Continuité | $T$ linéaire continue $\iff\exists k$, $\|Tx\|\le k\|x\|$ ; $\mathcal B(\mathcal H_1,\mathcal H_2)$ est de Banach | — |
| **Riesz–Fischer** | $(c_n)\in\ell^2\Rightarrow\sum c_ne_n$ converge, $\|\sum c_ne_n\|^2=\sum\lvert c_n\rvert^2$ ; $x\mapsto(\langle e_n,x\rangle)$ est unitaire $\mathcal H\to\ell^2$ ssi $(e_n)$ base | Cauchy dans $\mathcal H$ |
| Séparable | tout Hilbert séparable de dimension infinie est isométrique à $\ell^2$ | Gram–Schmidt sur une suite dense |

> [!warning] Ce que « séparable $\Rightarrow\ell^2$ » ne dit pas
> $\ell^2(\mathbb Z)$, $L^2(0,a)$, $L^2(\mathbb R)$ sont abstraitement isomorphes : le contenu est dans l'isomorphisme **explicite** (série de Fourier, transformée de Fourier, Zak, base de Hermite) : voir [[Maths 03 Transformee de Fourier L1 L2]], [[Maths 05 Fourier et mecanique quantique]], et pour $L^2$, Sobolev : [[Livre F2 Hilbert distributions et Sobolev]].

> [!info]- Preuve de la projection sur un convexe fermé
> Soit $c_n\in C$ avec $\|x-c_n\|\to d$. Parallélogramme avec $a=x-c_n,\,b=x-c_m$ :
> $$\|c_n-c_m\|^2=2\|x-c_n\|^2+2\|x-c_m\|^2-4\Big\|x-\tfrac{c_n+c_m}2\Big\|^2\le2\|x-c_n\|^2+2\|x-c_m\|^2-4d^2\to0 .$$
> $(c_n)$ est de Cauchy, converge vers $p\in C$ ; l'unicité vient de la même identité. Pour $F$ sous-espace : $\|x-p-tv\|^2\ge\|x-p\|^2$ pour tout $t\in\mathbb R$, $v\in F$ force $\operatorname{Re}\langle x-p,v\rangle=0$, et avec $iv$ : $\langle x-p,v\rangle=0$.

> [!tip]- Lien physique
> $\sum_n|c_n|^2=1$ pour $\psi=\sum c_n\varphi_n$ est la normalisation de la probabilité ; l'énergie de la corde est la somme des énergies modales ([[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]]). Espace de Fock et CCR : [[QFT 04 Espace de Fock CCR CAR]]. Algèbre linéaire pour l'apprentissage : [[IA 01 Algebre et probabilites]].

## Voir aussi
- [[Maths 02 Operateurs et theorie spectrale]] : adjoint, spectre, théorème spectral.
- [[Maths 03 Transformee de Fourier L1 L2]], [[Maths 04 Distributions peigne et Poisson]], [[Maths 05 Fourier et mecanique quantique]].
- [[Maths 08 Groupes et algebres de Lie]] (unitaires, $\mathrm U(n)$, $\mathrm{SU}(2)$).
- [[Livre F1 Espaces metriques normes et Lebesgue]], [[Livre F2 Hilbert distributions et Sobolev]].
- [[00 Index]].

> [!warning]- Erreurs corrigées dans les sources
> 1. **Cauchy–Schwarz, preuve 1** : le choix de la phase était écrit de façon contradictoire (« $e^{i\theta}\varphi=|\varphi|$ et $\tilde x=e^{-i\theta}x$ », puis corrigé en cours de phrase). Avec $\varphi$ antilinéaire à gauche, il faut $\tilde x=e^{i\theta}x$, $\theta=\arg\varphi(x,y)$ ; version propre ci-dessus.
> 2. **TD 2, Q1 (approfondissement)** : le discriminant était écrit $\varphi(\tilde x,y)-\Phi(\tilde x)\Phi(y)\le0$ : il manque le **carré** ($\varphi(\tilde x,y)^2$). De plus l'hypothèse « $\Phi$ définie » n'est utile que pour le cas d'égalité, pas pour l'inégalité (valable pour toute forme positive).
> 3. **Riesz** : l'annexe d'origine écrivait « continue $\iff|\omega(x)|\le\|x\|$ » ; la condition correcte est $|\omega(x)|\le k\|x\|$ pour *un* $k$ (errata 16).
> 4. **Dirac** : $\sum|\varphi_n\rangle\langle\varphi_n|=\mathrm{Id}$ exige l'orthonormalité ; pour une base quelconque il faut $G^{-1}$ (errata 15, formule ci-dessus).
> 5. Vérifié numériquement sans erreur : polarisation, base duale/Gram, valeur de $\pi^6/960$, valeurs du contre-exemple de Parseval. Les preuves de Steinitz, rang, invariants de similitude, Bessel, Parseval, projection, Riesz, Riesz–Fischer n'appellent pas de correction.
> 6. Hors périmètre vérifié : le théorème de Young général (exposants quelconques) est cité sans preuve (non vérifié).
