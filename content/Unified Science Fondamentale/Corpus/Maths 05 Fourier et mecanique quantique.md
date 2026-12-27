---
title: "Maths 05 : Fourier et mécanique quantique"
tags: [maths, fourier, mécanique-quantique, weyl, hermite, métaplectique, su2, incertitude, schrödinger, gelfand]
---

# Fourier et mécanique quantique

> [!abstract] En bref
> $\mathcal F$ est le changement de base position $\to$ impulsion : $X,P$ autoadjoints de domaines précis, relations de Weyl, et **caractérisation** de $\mathcal F$ comme l'unique unitaire (à phase près) qui échange $X$ et $P$.
> Formalisme de Dirac rigoureux (triplet de Gelfand $\mathcal S\subset L^2\subset\mathcal S'$, bases généralisées $\langle x|$, $\langle p|$).
> $\mathcal F$ est la rotation de $\pi/2$ de l'espace des phases : conjugaison dans $SU(2)$, fonctions d'Hermite, $\mathcal F\varphi_n=(-i)^n\varphi_n$, $\mathcal F=e^{-i\frac\pi2N}$, Fourier fractionnaire (Mehler), Bargmann, groupe métaplectique. Puis incertitude (Robertson) et Schrödinger libre/piégé.
> Conventions : $\gamma=1/\hbar$ puis $\hbar=1$, $\alpha=\beta=(2\pi)^{-1/2}$ ([[Maths 03 Transformee de Fourier L1 L2]]). Cadre opérateur : [[Maths 02 Operateurs et theorie spectrale]].

## 1. Opérateurs $X$ et $P$

$D(X)=\{f\in L^2:xf\in L^2\}$, $(Xf)(x)=xf(x)$. On **définit** $P=\mathcal F^{-1}X\mathcal F$, $D(P)=\mathcal F^{-1}D(X)=H^1(\mathbb R)$, et $Pf=-if'$ sur $H^1$ (dualité de [[Maths 03 Transformee de Fourier L1 L2]] par densité).

> [!success] Autoadjonction
> $X$ et $P$ sont autoadjoints, de spectre $\mathbb R$ purement continu (aucune valeur propre : $(x-x_0)f=0$ p.p. $\Rightarrow f=0$). $\mathcal FP\mathcal F^{-1}=X$ et $\mathcal FX\mathcal F^{-1}=-P$.

*Preuve* : multiplication par une fonction réelle sur son domaine maximal : autoadjointe (Reed–Simon I, VIII.3, cité de mémoire, non vérifié) ; $P\simeq X$ unitairement. $\mathcal F^2=\Pi$ donne $\mathcal FX\mathcal F^{-1}=\Pi(\mathcal F^{-1}X\mathcal F)\Pi=\Pi P\Pi=-P$.

> [!warning] $[X,P]=i$ n'est pas une égalité d'opérateurs bornés
> Il n'a de sens que sur $D(XP)\cap D(PX)\supset\mathcal S$. Wintner–Wielandt : $[A,B]=i\,\mathrm{Id}$ est impossible pour $A,B$ bornés. *Preuve correcte (norme)* : $[A,B^n]=inB^{n-1}$, donc $n\|B^{n-1}\|\le2\|A\|\|B\|\|B^{n-1}\|$ ; si $B^{n-1}\neq0$ pour tout $n$, on obtient $n\le2\|A\|\|B\|$ pour tout $n$ : absurde ; sinon soit $n\ge2$ minimal avec $B^{n-1}=0$, alors $i(n-1)B^{n-2}=0$ contredit la minimalité ($n=1$ est exclu car $B^0=\mathrm{Id}\ne0$). L'argument « la trace de gauche est nulle » de l'article n'est valable qu'en dimension finie (pas de trace pour un borné sur $L^2$). On passe donc aux relations de Weyl.

## 2. Weyl, Stone–von Neumann, caractérisation de $\mathcal F$

Stone : $U(a)=e^{-iaP}$ (translations, $(U(a)f)(x)=f(x-a)$), $V(b)=e^{ibX}$ (multiplication par $e^{ibx}$). Calcul direct :
$$U(a)V(b)=e^{-iab}\,V(b)U(a),\qquad \mathcal FV(b)\mathcal F^{-1}=U(b),\qquad \mathcal FU(a)\mathcal F^{-1}=V(-a).$$
(Vérification de la phase : $U(a)V(b)f=e^{ib(x-a)}f(x-a)$, $V(b)U(a)f=e^{ibx}f(x-a)$.)

> [!success] Stone–von Neumann (admis, von Neumann 1931 ; Hall, chap. 14, cité de mémoire)
> Toute représentation unitaire fortement continue de la relation de Weyl sur un Hilbert séparable est somme directe de copies de la représentation de Schrödinger sur $L^2(\mathbb R)$ ; irréductible ssi une seule copie.

> [!success] Caractérisation de $\mathcal F$
> Soit $W$ unitaire sur $L^2(\mathbb R)$ avec $WV(b)W^{-1}=U(b)$ et $WU(a)W^{-1}=V(-a)$ (équivalent à $WXW^{-1}=-P$, $WPW^{-1}=X$). Alors $W=e^{i\varphi}\mathcal F$, $\varphi\in\mathbb R$.

*Preuve* : $T=\mathcal F^{-1}W$ commute avec tous les $U(a),V(b)$. Commuter avec les $V(b)$ = commuter avec l'algèbre de von Neumann qu'ils engendrent, $L^\infty(\mathbb R)$ (maximale abélienne : standard, admis) : $T=M_h$, $|h|=1$. Commuter avec $U(a)$ : $h(x-a)=h(x)$ p.p. pour tout $a$, donc $h$ constante.
Même argument : le commutant de $\{U,V\}$ est $\mathbb C\,\mathrm{Id}$ (irréductibilité de Schrödinger). Donc $\mathcal F$ est canonique : l'automorphisme de Weyl associé à la rotation $J$ de l'espace des phases est implémenté à une phase près par un unique unitaire (cf. §6, métaplectique).

**Représentations.** Position : $X=x$, $P=-i\partial_x$ ; impulsion ($\Psi=\mathcal F\psi\in L^2(dp)$) : $P=p$, $X=i\partial_p$. Les deux sont le **même** Hilbert abstrait écrit dans deux bases généralisées ; $\mathcal F$ est un changement de base (passif), non un opérateur physique qui modifie l'état. Sur le tore $\mathbb T_a$ : impulsion quantifiée $p_n=2\pi\hbar n/a$, représentation $\ell^2(\mathbb Z)$ (séries de Fourier, [[Maths 03 Transformee de Fourier L1 L2]]).

> [!info]- Origine de $\hat p=-i\hbar\,d/dx$ et de $\langle x|p\rangle$
> $(U(a)\psi)(x)=\psi(x-a)$ est un groupe unitaire fortement continu (continuité des translations dans $L^2$ : vrai sur $C_c$ dense, puis $3\varepsilon$). Son générateur (Stone) est $\hat p/\hbar$, $U(a)=e^{-ia\hat p/\hbar}$, de domaine $H^1$. Fonctions propres généralisées : $-i\hbar\omega'=p\omega\Rightarrow\omega=Ce^{ipx/\hbar}$ ; $\langle p|p'\rangle=|C|^2\,2\pi\hbar\,\delta(p-p')$, égal à $\delta$ ssi $|C|^2=1/2\pi\hbar$.

## 3. Bras, kets, triplet de Gelfand

- Kets : $|\psi\rangle\in\mathcal H=L^2(\mathbb R)$. Bras : formes linéaires continues ; $\langle\varphi|=\langle\varphi,\cdot\rangle$ est continue (Cauchy–Schwarz ; continuité $|\omega(\psi)|\le k\|\psi\|$ avec une constante $k$). Riesz : $|\varphi\rangle\mapsto\langle\varphi|$ est une bijection **antilinéaire** isométrique $\mathcal H\to\mathcal H^*$.
- Triplet $\mathcal S\subset\mathcal H\subset\mathcal S'$. Pour $T\in\mathcal S'$ : bra généralisé $\langle T|\varphi\rangle=\overline{\langle T,\bar\varphi\rangle}$, défini sur $\mathcal S$ seulement.
- $\langle x|\varphi\rangle=\varphi(x)$ ($=\delta_x$), $\langle p|\varphi\rangle=\tilde\varphi(p)$, $|p\rangle$ = la fonction $\omega_p(x)=\alpha e^{i\gamma px}\notin L^2$, $\langle x|p\rangle=\alpha e^{i\gamma px}=(2\pi\hbar)^{-1/2}e^{ipx/\hbar}$.

> [!success] Orthonormalité généralisée et fermeture
> Dans $\mathcal S'$ : $\langle x|x'\rangle=\delta(x-x')$ ; $\langle p|p'\rangle=\frac{2\pi|\alpha|^2}\gamma\delta(p-p')$, égal à $\delta(p-p')$ ssi $|\alpha|^2=\gamma/2\pi$ (unitarité, i.e. $\beta=\bar\alpha$). Pour $\varphi,\psi\in\mathcal H$ :
> $$\langle\varphi,\psi\rangle=\int\overline{\langle x|\varphi\rangle}\langle x|\psi\rangle dx=\int\overline{\langle p|\varphi\rangle}\langle p|\psi\rangle dp,\qquad \mathrm{Id}=\int|x\rangle\langle x|\,dx=\int|p\rangle\langle p|\,dp,$$
> égalités de formes sesquilinéaires sur $\mathcal S\times\mathcal S$, puis éléments de matrice sur $\mathcal H\times\mathcal H$.

Vecteurs propres généralisés : $\langle x|X\varphi\rangle=x\langle x|\varphi\rangle$, $\langle p|P\varphi\rangle=p\langle p|\varphi\rangle$ ; $P|p\rangle=p|p\rangle$ dans $\mathcal S'$.

> [!tip]- Lecture rigoureuse de $|\varphi\rangle=\int|x\rangle\langle x|\varphi\rangle dx$
> Cela n'a pas de sens comme intégrale de vecteurs de $\mathcal H$ ($|x\rangle\notin\mathcal H$). C'est vrai **évalué contre un bra** $\langle y|$ : $\varphi(y)=\int\varphi(x)\delta(y-x)dx$. De même $|\varphi\rangle=\int|p\rangle\langle p|\varphi\rangle dp$ évalué en $x$ donne $\varphi(x)=\beta\int\tilde\varphi(p)e^{i\gamma px}dp$ : la formule d'inversion. **La transformée de Fourier est l'écriture de $\varphi$ dans la base généralisée $\{|p\rangle\}$.**

> [!success] Base hilbertienne (version discrète)
> $(\varphi_n)$ **orthonormée** : base hilbertienne $\iff\psi=\sum|\varphi_n\rangle\langle\varphi_n|\psi\rangle\ \forall\psi\iff\|\psi\|^2=\sum|\langle\varphi_n|\psi\rangle|^2\iff\mathrm{Id}=\sum|\varphi_n\rangle\langle\varphi_n|$ (forte).

Sans orthonormalité c'est faux : $\varphi_n=e_n/\sqrt2$ donne $\sum|\varphi_n\rangle\langle\varphi_n|=\frac12\mathrm{Id}$.
**Base généralisée** : $(T_\lambda)_{\lambda\in\Lambda}\subset\mathcal S'$ avec $\|\varphi\|^2=\int|\langle T_\lambda|\varphi\rangle|^2d\mu$ ($\varphi\in\mathcal S$) ; $\{\langle x|\}$ et $\{\langle p|\}$ en sont. **Gelfand–Maurin** (admis, cité de mémoire) : pour $A$ autoadjoint continu $\mathcal S\to\mathcal S$ ($X$, $P$, $\frac12(X^2+P^2)$), il existe une base généralisée de vecteurs propres ; pour l'oscillateur c'est la base discrète d'Hermite. Théorie spectrale générale : [[Maths 02 Operateurs et theorie spectrale]].

## 4. Oscillateur, fonctions d'Hermite, spectre de $\mathcal F$

$a=\frac1{\sqrt2}(X+iP)$, $a^\dagger=\frac1{\sqrt2}(X-iP)$ sur $\mathcal S$, $[a,a^\dagger]=\mathbf 1$, $N=a^\dagger a$, $H=\frac12(X^2+P^2)=N+\frac12$. Algèbre de Fock : [[QFT 04 Espace de Fock CCR CAR]] ; oscillateur et phonons : [[QFT 02 Oscillateur et phonons]].

> [!success] Noyau et spectre de $N$
> (i) $\ker a\cap\mathcal S=\mathbb C\varphi_0$, $\varphi_0=\pi^{-1/4}e^{-x^2/2}$. (ii) $Na^\dagger=a^\dagger(N+1)$, $Na=a(N-1)$. (iii) Si $\varphi\in\mathcal S\setminus0$ et $N\varphi=\lambda\varphi$, alors $\lambda\in\mathbb N$ et $\varphi\in\mathbb C\varphi_\lambda$, $\varphi_n=(a^\dagger)^n\varphi_0/\sqrt{n!}$ : toute valeur propre est **simple**. (iv) $\|a^\dagger\varphi_n\|^2=(n+1)\|\varphi_n\|^2$, $(\varphi_n)$ orthonormée.
> Complétude : $(\varphi_n)$ est une base hilbertienne de $L^2$, $\varphi_n=(2^nn!\sqrt\pi)^{-1/2}H_n(x)e^{-x^2/2}$.

> [!info]- Preuves
> (i) $a\varphi=0\iff\varphi'=-x\varphi$. (iii) $\|a^m\varphi\|^2=\langle\varphi,(a^\dagger)^ma^m\varphi\rangle=\lambda(\lambda-1)\cdots(\lambda-m+1)\|\varphi\|^2\ge0$ car $(a^\dagger)^ma^m=N(N-1)\cdots(N-m+1)$. Si $\lambda\notin\mathbb N$ le produit change de signe quand $m$ croît : contradiction. Donc $\lambda\in\mathbb N$, $a^{\lambda+1}\varphi=0$, $a^\lambda\varphi\in\ker a$, et $(a^\dagger)^\lambda a^\lambda\varphi=\lambda!\varphi$. (iv) $\|a^\dagger\varphi\|^2=\langle\varphi,aa^\dagger\varphi\rangle=\langle\varphi,(N+1)\varphi\rangle$.
> Complétude : $\mathrm{Vect}(\varphi_n)=\{\text{polynôme}\times e^{-x^2/2}\}$. Si $g\perp\varphi_n\ \forall n$ alors $\int gx^ne^{-x^2/2}=0$ ; $G(z)=\int g\,e^{-x^2/2}e^{-izx}dx$ est entière (domination par la gaussienne) avec $G^{(n)}(0)=(-i)^n\int gx^ne^{-x^2/2}=0$, donc $G\equiv0$, donc $\mathcal F[ge^{-x^2/2}]=0$ et $g=0$ (Plancherel).

> [!success] Spectre de $\mathcal F$
> $\mathcal F\varphi_n=(-i)^n\varphi_n$ pour tout $n$. Donc $\sigma(\mathcal F)=\{1,-i,-1,i\}$, chaque valeur propre de multiplicité infinie, $L^2=\bigoplus_{j=0}^3E_j$, $E_j=\overline{\mathrm{Vect}}\{\varphi_n:n\equiv j\ (4)\}$, projecteurs $\mathsf P_j=\frac14(\mathrm{Id}+i^j\mathcal F+(-1)^j\Pi+(-i)^j\mathcal F^{-1})$, et
> $$\mathcal F=e^{-i\frac\pi2N}=e^{i\pi/4}\,e^{-i\frac\pi2H}.$$

*Preuve* : $\mathcal F\varphi_0=\varphi_0$ (lemme gaussien). $\mathcal Fa\mathcal F^{-1}=\frac1{\sqrt2}(-P+iX)=ia$ et $\mathcal Fa^\dagger\mathcal F^{-1}=-ia^\dagger$ ; donc $\mathcal F(a^\dagger)^n\varphi_0=(-i)^n(a^\dagger)^n\varphi_0$. Cela **ne demande pas** « $[\mathcal F,N]=0$ + simplicité » (démarche de l'annexe). Projecteurs : $\sum_{l=0}^3i^{jl}(-i)^{nl}=4\cdot\mathbf 1_{n\equiv j(4)}$.

> [!warning] Convention de signe et phase globale
> Avec $e^{-ikx}$ : $\mathcal F\varphi_n=(-i)^n\varphi_n$. Avec la convention opposée $e^{+ikx}$ ($\mathcal F_{\rm opp}=\mathcal F\Pi$, $\Pi\varphi_n=(-1)^n\varphi_n$) : $i^n$. Normalisation quelconque ($\gamma=1$) : $\mathcal F\varphi_0=\alpha\sqrt{2\pi}\varphi_0$. L'annexe écrit « $\mathcal F\simeq e^{-i\frac\pi2H}$ à un facteur près » : le facteur est exactement $e^{i\pi/4}$. **Vérifié** : $\max|\mathcal F\varphi_n-(-i)^n\varphi_n|=9\cdot10^{-13}$ pour $n\le5$.

## 5. Rotation de l'espace des phases, $SU(2)$

$\operatorname{Ad}_{\mathcal F}:(X,P)\mapsto(-P,X)$ est la rotation de matrice
$$J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}=-i\sigma_y,\qquad R(\theta)=e^{\theta J}=\cos\theta\,\mathbf 1-i\sin\theta\,\sigma_y,\quad R(\pi/2)=J,$$
dans $SO(2)\subset SL(2,\mathbb R)=\mathrm{Sp}(2,\mathbb R)$. Remarque : $R(\theta)=e^{-i\theta\sigma_y}\in SU(2)$ aussi.

**Diagonalisation dans $SU(2)$.** $e^{i\phi\sigma_x}\sigma_ye^{-i\phi\sigma_x}=e^{2i\phi\sigma_x}\sigma_y=\cos2\phi\,\sigma_y-\sin2\phi\,\sigma_z$ ($\sigma_x\sigma_y=i\sigma_z$, anticommutation). Pour $\phi=-\pi/4$ :
$$U=e^{-i\frac\pi4\sigma_x}=\tfrac1{\sqrt2}\begin{pmatrix}1&-i\\-i&1\end{pmatrix},\quad U\sigma_yU^\dagger=\sigma_z,\quad UR(\theta)U^\dagger=\mathrm{diag}(e^{-i\theta},e^{i\theta}).$$
Vecteurs propres de $J$ : $(1,\mp i)^T/\sqrt2$ pour $\pm i$. Interprétation : $z=(x+ip)/\sqrt2$ et $\bar z$ ; $\mathcal F$ agit par $z\mapsto iz$ ; son image quantique est $(a,a^\dagger)$ avec $\mathcal Fa\mathcal F^{-1}=ia$. Théorie des groupes : [[Maths 08 Groupes et algebres de Lie]].

> [!warning] Correction : signe de la conjugaison par $e^{\pm i\pi\sigma_x/4}$
> L'annexe affirme que $e^{+i\frac\pi4\sigma_x}$ envoie $\sigma_y$ sur $+\sigma_z$ ; c'est $-\sigma_z$ (le signe $+$ est obtenu avec $e^{-i\frac\pi4\sigma_x}$). La matrice $U'=\frac1{\sqrt2}\begin{pmatrix}1&i\\1&-i\end{pmatrix}$ est bien unitaire avec $U'\sigma_yU'^\dagger=-\sigma_z$ : même diagonalisation, ordre des vecteurs propres permuté. La paramétrisation $U=e^{i\bm n\cdot\bm\sigma}$ avec $|\bm n|=\pi/3$ et $\bm n_0=\mp\pi/4$ de l'annexe est injustifiée et inutile : il suffit d'une rotation d'axe $\hat x$ et d'angle $\pm\pi/2$. Vérifié par calcul matriciel.

> [!example]- Rotation quantique : $e^{i\theta H}$
> $[H,X]=-iP$, $[H,P]=iX$ ; en dérivant en $\theta$ :
> $$e^{i\theta H}Xe^{-i\theta H}=X\cos\theta+P\sin\theta,\qquad e^{i\theta H}Pe^{-i\theta H}=P\cos\theta-X\sin\theta .$$
> Pour $\theta=-\pi/2$ on retrouve $(X,P)\mapsto(-P,X)$ : $\mathcal F$ implémente (à phase près, caractérisation de §2) la rotation $R(\pi/2)$. La famille $e^{-i\theta H}$ est un sous-groupe à un paramètre du groupe **métaplectique** $\mathrm{Mp}(2,\mathbb R)$, revêtement double de $\mathrm{Sp}(2,\mathbb R)$ (Folland, cité de mémoire). Illustration du revêtement : $e^{-2\pi iH}\varphi_n=e^{-2\pi i(n+1/2)}\varphi_n=-\varphi_n$, donc $e^{-i\theta H}$ est $4\pi$-périodique tandis que la rotation classique $R(\theta)$ est $2\pi$-périodique ; $e^{-i\theta N}$ est $2\pi$-périodique, la phase $e^{i\theta/2}$ est ce que « voit » le revêtement.

### Fourier fractionnaire et Mehler

$\mathcal F_\theta=e^{-i\theta N}$ : $\mathcal F_\theta\mathcal F_{\theta'}=\mathcal F_{\theta+\theta'}$, $\mathcal F_{\pi/2}=\mathcal F$, $\mathcal F_\pi=\Pi$, $\mathcal F_{2\pi}=\mathrm{Id}$.

> [!success] Noyau de Mehler
> $|r|<1$ : $\sum_{n\ge0}r^n\varphi_n(x)\varphi_n(y)=\dfrac1{\sqrt{\pi(1-r^2)}}\exp\Big(-\dfrac{(1+r^2)(x^2+y^2)-4rxy}{2(1-r^2)}\Big)$. Pour $\theta\notin\pi\mathbb Z$ ($r\to e^{-i\theta}$) :
> $$K_\theta(x,y)=\sqrt{\tfrac{1-i\cot\theta}{2\pi}}\;\exp\Big(\tfrac i2\cot\theta\,(x^2+y^2)-\tfrac{ixy}{\sin\theta}\Big),\qquad K_{\pi/2}=\tfrac1{\sqrt{2\pi}}e^{-ixy}.$$

> [!warning] Correction : la vérification numérique de Mehler de l'article ne se reproduit pas telle quelle
> Le tableau de l'article annonce « noyau de Mehler, $r=0{,}8e^{-0{,}9i}$ : $7\cdot10^{-16}$ ». Relancés, les scripts donnent : `chk_fourier.py` $\to$ test « mehler_kernel_err_after_phase » $=0{,}55$ (une ligne de test est un *placeholder* inachevé, avec $|r|=1$) ; `chk2.py` $\to$ erreur $0{,}19$ car il sonde $|r|=1$ où la série de Mehler ne converge pas ; seule la valeur $7\cdot10^{-16}$ à $\theta=\pi/2$ est reproduite. Le **résultat est exact**, mais non validé par les scripts fournis.
> **Vérification faite ici** : (a) $|r|=0{,}8e^{-0{,}9i}$, série de $120$ termes contre forme fermée : erreur $1\cdot10^{-13}$ ; (b) $\int K_\theta(x,y)\varphi_n(y)dy=e^{-in\theta}\varphi_n(x)$ pour $n\le4$ et $\theta=0{,}9;\,2{,}0;\,-1{,}3$ : erreur $1{,}6\cdot10^{-13}$ ; idem pour $\theta=4{,}0$ avec la racine carrée principale, $n\le2$.

Dynamique : $e^{-itH}=e^{-it/2}\mathcal F_t$ ; période $2\pi$ (pour $\omega=1$) et **quart de période** $t=\pi/2$ : $\psi(\pi/2)=e^{-i\pi/4}\mathcal F\psi(0)$. La densité spatiale au quart de période est la distribution d'impulsion initiale, pour tout état initial libre (piège harmonique : [[Maths 06 Fourier ponts vers Bethe]]).

### Espace de Bargmann–Fock

$(\mathsf Bf)(z)=\pi^{-1/4}\int e^{-(z^2+x^2)/2+\sqrt2zx}f(x)dx$ est unitaire de $L^2(\mathbb R)$ sur l'espace de Fock des entières avec $\int|F|^2e^{-|z|^2}\frac{d^2z}\pi<\infty$ ; $\mathsf B\varphi_n=z^n/\sqrt{n!}$, $\mathsf Ba^\dagger\mathsf B^{-1}=z$, $\mathsf Ba\mathsf B^{-1}=\partial_z$ (Bargmann 1961, cité de mémoire ; $n=0$ vérifié à la main : $\pi^{-1/2}\sqrt\pi e^{z^2/2}e^{-z^2/2}=1$). Par le spectre de $\mathcal F$ : $\mathsf B\mathcal F\mathsf B^{-1}:F(z)\mapsto F(-iz)$. **La transformation de Fourier est la rotation de phase $z\to e^{-i\pi/2}z$ des fonctions entières.**

> [!example]- Moment cinétique : théorème de représentation de $\mathfrak{su}(2)$
> $J_x,J_y,J_z$ hermitiens, $[J_x,J_y]=iJ_z$ (cyclique), irréductible de dimension finie : il existe $j\in\{0,\frac12,1,\dots\}$, $\dim=2j+1$, base orthonormée $|j,m\rangle$ :
> $$J^2|j,m\rangle=j(j+1)|j,m\rangle,\quad J_z|j,m\rangle=m|j,m\rangle,\quad J_\pm|j,m\rangle=\sqrt{j(j+1)-m(m\pm1)}\,|j,m\pm1\rangle .$$
> Preuve : $J^2=J_-J_++J_z^2+J_z=J_+J_-+J_z^2-J_z$ scalaire (Schur) ; $\|J_\pm|m\rangle\|^2=\lambda-m(m\pm1)\ge0$ ; $m_{\max}=j$ ($J_+|j\rangle=0$) donne $\lambda=j(j+1)$, $m_{\min}=j'$ donne $\lambda=j'(j'-1)$ donc $j'=-j$ ; $2j\in\mathbb N$. Orbital : $L_z=-i\hbar\partial_\varphi$, unicité de $\psi$ $\Rightarrow m\in\mathbb Z$ ; les demi-entiers vivent sur $SU(2)\to SO(3)$ (spin $\frac12$). Voir [[Maths 08 Groupes et algebres de Lie]].

## 6. Principe d'incertitude

> [!success] Robertson
> $A,B$ autoadjoints, $\psi\in D(AB)\cap D(BA)$, $\|\psi\|=1$ : $\Delta A\,\Delta B\ge\frac12|\langle[A,B]\rangle_\psi|$, égalité ssi $(A-\langle A\rangle)\psi=i\lambda(B-\langle B\rangle)\psi$, $\lambda\in\mathbb R$.

*Preuve* : $z=\langle\tilde A\psi,\tilde B\psi\rangle$, $|z|\le\Delta A\Delta B$ (Cauchy–Schwarz) ; $\operatorname{Im}z=\frac1{2i}\langle[A,B]\rangle$, donc $|z|\ge|\operatorname{Im}z|$. Égalité : $\operatorname{Re}z=0$ et $\tilde A\psi=\mu\tilde B\psi$, d'où $\mu\in i\mathbb R$.

**Position–impulsion** : $[x,p]=i\hbar$ donne $\Delta x\Delta p\ge\hbar/2$, égalité ssi $\psi=C\exp\big(-\frac{(x-x_0)^2}{4\sigma^2}+\frac{ip_0x}\hbar\big)$ ($\sigma=\Delta x$). *Calcul* : $(\hat p-p_0)\psi=i\lambda(x-x_0)\psi\Rightarrow\psi'=\frac{ip_0}\hbar\psi-\frac\lambda\hbar(x-x_0)\psi$, normalisable ssi $\lambda>0$, $\sigma^2=\hbar/2\lambda$. Version « Fourier » : Heisenberg–Pauli–Weyl dans [[Maths 03 Transformee de Fourier L1 L2]].
**Vérifié** ($\hbar=1$) : $\Delta x\Delta p=n+\frac12$ pour $\varphi_n$, $n=0,\dots,3$ (valeurs $0{,}5000;\,1{,}5000;\,2{,}5000;\,3{,}5000$) : seule la gaussienne $\varphi_0$ sature.

> [!example]- Stabilité de l'atome d'hydrogène ($\psi(\bm r)=\psi(r)$ normalisée)
> $f=\psi+\lambda\hbar\partial_r\psi$ : $0\le4\pi\!\int|f|^2r^2dr=1-2\lambda\hbar\langle\tfrac1r\rangle+\lambda^2\langle p^2\rangle$ car $\operatorname{Re}\int\bar\psi\psi'r^2dr=\frac12\int(|\psi|^2)'r^2=-\int|\psi|^2r\,dr$ et $\langle p^2\rangle=4\pi\hbar^2\int|\psi'|^2r^2dr$. Discriminant $\le0$ :
> $$\langle p^2\rangle\ge\hbar^2\langle\tfrac1r\rangle^2 .$$
> Alors $\langle H\rangle\ge\frac{\hbar^2}{2m}u^2-e^2u$, $u=\langle1/r\rangle$ (unités de Gauss), trinôme minimal en $u=me^2/\hbar^2$ de valeur $-\frac{me^4}{2\hbar^2}$ : l'énergie est minorée, l'atome ne s'effondre pas. Égalité pour $\psi\propto e^{-r/\lambda_m\hbar}$ (fondamental).
> **Vérifié** ($\hbar=1$) : $\psi\propto e^{-r^2/2}$ : $\langle p^2\rangle=1{,}500$, $\langle1/r\rangle^2=1{,}273$ ; $\psi\propto e^{-r}$ : $1{,}000$ et $1{,}000$ (égalité).

## 7. Schrödinger : évolution, étalement, symétries

**Libre.** $i\hbar\partial_t\psi=-\frac{\hbar^2}{2m}\partial_x^2\psi$ devient $\tilde\psi(p,t)=\tilde\psi_0(p)e^{-ip^2t/2m\hbar}$ ($\tilde\psi=(2\pi\hbar)^{-1/2}\int\psi e^{-ipx/\hbar}dx$) : $|\tilde\psi|$ constant, donc $\langle p\rangle$, $\Delta p$ constants, norme conservée (Plancherel). Rotation de Wick $t\to-i\tau$ : $e^{-ip^2t/2m\hbar}\to e^{-p^2\tau/2m\hbar}$, c'est la chaleur avec $D=\hbar/2m$ ([[Calcul 02 Equation de la chaleur et schemas]]).

**Spectral.** $H$ autoadjoint : $\psi(t)=e^{-itH/\hbar}\psi_0=\sum_nc_ne^{-iE_nt/\hbar}\varphi_n$, $c_n=\langle\varphi_n,\psi_0\rangle$ (même structure que la séparation des variables de [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]] : $\partial_t^2\to i\partial_t$). Boîte $[0,L]$ : $E_n=\frac{\hbar^2\pi^2n^2}{2mL^2}=n^2E_1$, donc $\psi(t+2\pi\hbar/E_1)=\psi(t)$ : résurgence totale (temps $4mL^2/\pi\hbar$).

> [!example]- Étalement du paquet libre
> $X(t)=X+\frac Pmt$, $P(t)=P$ (Heisenberg, $[P^2,X]=-2i\hbar P$) :
> $$(\Delta x)^2(t)=(\Delta x_0)^2+\frac{2t}m\operatorname{cov}_0(x,p)+\frac{(\Delta p_0)^2}{m^2}t^2,\qquad\operatorname{cov}_0=\tfrac12\langle xp+px\rangle-\langle x\rangle\langle p\rangle .$$
> À l'extremum $(\Delta x)^2=(\Delta x_{\min})^2+(\Delta pt/m)^2$. Temps de doublement : $t_2=\frac{\sqrt3m\Delta x_{\min}}{\Delta p}=\frac{2\sqrt3m\Delta x_{\min}^2}\hbar$ si $\Delta x_{\min}\Delta p=\hbar/2$. **Recalculé** : électron, $\Delta x=10^{-19}$ m : $3{,}0\cdot10^{-34}$ s ; goutte ($m=10^{-4}$ kg) : $3{,}3\cdot10^{-8}$ s ; goutte localisée à $10^{-6}$ m : $3{,}3\cdot10^{18}$ s $\approx10^{11}$ ans.

## Voir aussi
- [[Maths 03 Transformee de Fourier L1 L2]] : $\mathcal F$ sur $L^1$, $L^2$, conventions $(\alpha,\beta,\gamma)$.
- [[Maths 04 Distributions peigne et Poisson]] : $\delta$, $\mathcal S'$, base généralisée.
- [[Maths 06 Fourier ponts vers Bethe]] : quart de période, autodualité GUE, noyau de Lieb.
- [[Maths 02 Operateurs et theorie spectrale]], [[Maths 01 Algebre lineaire et Hilbert]], [[Maths 08 Groupes et algebres de Lie]].
- [[QFT 02 Oscillateur et phonons]], [[QFT 04 Espace de Fock CCR CAR]], [[GHD 08 Matrices aleatoires et Hermite]].
- [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]] : convention $\mathcal F_{\alpha,\sigma}$ ; voir les incohérences listées dans [[Maths 03 Transformee de Fourier L1 L2]].

> [!warning]- Erreurs corrigées dans les sources
> 1. Wintner–Wielandt : l'article invoque la trace (invalide en dimension infinie) ; preuve par la norme de la partie cours reprise ci-dessus.
> 2. Signe de $e^{\pm i\frac\pi4\sigma_x}\sigma_ye^{\mp i\frac\pi4\sigma_x}=\pm\sigma_z$ (annexe inversée) ; paramétrisation $|\bm n|=\pi/3$ injustifiée.
> 3. Phase de $\mathcal F$ : $\mathcal F=e^{i\pi/4}e^{-i\frac\pi2H}$, valeurs propres $(-i)^n$ ($i^n$ pour la convention opposée).
> 4. Lemme de $N$ : énoncé vide dans l'annexe ; norme $\|a^\dagger\varphi\|^2=(\lambda+1)\|\varphi\|^2$ (non $\lambda\|\varphi\|^2$) ; manquaient simplicité, unicité de $\ker a$, complétude (analyticité de $G$).
> 5. Orthonormalité de $|p\rangle$ : la condition est $\beta=\bar\alpha$ (non « $\alpha=\beta$ », équivalent si $\alpha\in\mathbb R$) ; relation de fermeture : orthonormalité requise ; continuité d'une forme linéaire : constante $k$ manquante ; « à tout bra on associe un bra » $\to$ « un ket ».
> 6. Domaines de $X,P$, autoadjonction, Weyl, Stone–von Neumann et unicité de $\mathcal F$ : lacunes de l'annexe, comblées.
> 7. **Mehler** : vérification numérique annoncée non reproductible avec les scripts (placeholder à $0{,}55$, $|r|=1$ à $0{,}19$) ; résultat exact reverifié ici (erreurs $10^{-13}$).
> 8. Robertson (cours, remarque sur le TD 2) : correct. $|z|^2=(\operatorname{Re}z)^2+(\operatorname{Im}z)^2$ est une égalité, l'inégalité vient du terme réel omis ; le polynôme de Cohen-Tannoudji est $\langle B^2\rangle\lambda^2+i\langle[A,B]\rangle\lambda+\langle A^2\rangle$.
> 9. Références citées de mémoire (Reed–Simon VIII.3, von Neumann 1931, Hall chap. 14, Folland, Bargmann 1961, Gelfand–Maurin) : non vérifiées à la source.
> Convention de Fourier : cohérente entre article, cours et [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]] (à renommage près) ; incohérences de forme listées dans [[Maths 03 Transformee de Fourier L1 L2]].
