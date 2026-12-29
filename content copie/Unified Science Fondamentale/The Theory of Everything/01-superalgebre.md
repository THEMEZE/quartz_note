---
title: "Superalgèbres de Lie et formes graduées"
tags: [Science, superalgèbre]
---

# 1. Superalgèbres de Lie

> [!success] Définition
> Un superespace vectoriel est $\mathfrak g=\mathfrak g_0\oplus\mathfrak g_1$. Une **superalgèbre de Lie** est munie d’un crochet bilinéaire pair $[\mathfrak g_i,\mathfrak g_j\}\subset\mathfrak g_{i+j}$ tel que
> $$[X,Y\}=-(-1)^{|X||Y|}[Y,X\},$$
> $$[X,[Y,Z\}\}=[[X,Y\},Z\}+(-1)^{|X||Y|}[Y,[X,Z\}\}.$$

Autrement dit : $\mathfrak g_0$ est une algèbre de Lie, $\mathfrak g_1$ en est un module, et $\{\cdot,\cdot\}:S^2\mathfrak g_1\to\mathfrak g_0$ est un morphisme équivariant vérifiant $[\{Q,Q\},Q]=0$ pour tout $Q\in\mathfrak g_1$.

> [!info]- Toute algèbre associative graduée en est une
> Avec $[X,Y\}=XY-(-1)^{|X||Y|}YX$, l’antisymétrie est immédiate et Jacobi se vérifie en développant les douze mots, qui se détruisent deux à deux. L’identité de Jacobi dit que $\mathrm{ad}_X=[X,\cdot\}$ est une **superdérivation** du crochet.

> [!example]- Exemples
> - $\mathfrak{gl}(m|n)$ : matrices $\begin{pmatrix}A&B\\C&D\end{pmatrix}$, avec $A,D$ pairs et $B,C$ impairs. La **supertrace** $\mathrm{str}=\mathrm{tr}A-\mathrm{tr}D$ annule tout supercommutateur.
> - $\mathfrak{sl}(m|n)=\ker\mathrm{str}$. Si $m=n$, l’identité est dans $\mathfrak{sl}$ : on quotiente pour obtenir $\mathfrak{psl}(n|n)$.
> - $\mathfrak{osp}(m|2n)$ : préserve une forme bilinéaire paire, supersymétrique. Partie paire $\mathfrak{so}(m)\oplus\mathfrak{sp}(2n)$, partie impaire de dimension $2mn$.
> - $\mathfrak{osp}(1|4)$ : $N=1$ AdS$_4$ (dimension $10|4$). $\mathfrak{osp}(1|32)$ : partie paire $\mathfrak{sp}(32,\mathbb R)$ de dimension $528$.

> [!info]- Classification (Kac, 1977)
> Les superalgèbres de Lie simples classiques complexes sont $A(m|n)$, $B(m|n)$, $C(n)$, $D(m|n)$, les exceptionnelles $D(2,1;\alpha)$, $G(3)$, $F(4)$, et les « étranges » $P(n)$, $Q(n)$. S’ajoutent les superalgèbres de type Cartan (champs de vecteurs en variables impaires).

# 2. Puissances d’un élément

Dans une algèbre **associative**, $X^nX=XX^n=X^{n+1}$ toujours : la parité ne change que le **signe mis dans le crochet**.

> [!success] Formule
> Si $X$ est impair, $|X^n|=n \bmod 2$, donc
> $$[X,X^n\}=\big(1-(-1)^n\big)X^{n+1}=\begin{cases}2X^{n+1}&n\ \text{impair},\\0&n\ \text{pair}.\end{cases}$$
> Si $X$ est pair, $[X,X^n\}=0$.

> [!example]- $X^2$ n’est pas forcément nul
> $X^2=\tfrac12\{X,X\}$. Pour $Q=\begin{pmatrix}0&1\\H&0\end{pmatrix}$ on a $Q^2=H\,\mathbb 1$. En revanche une **variable de Grassmann** vérifie $\theta^2=0$. Ne pas confondre « impair » et « nilpotent ».

> [!info]- Série entière d’un impair
> $f(X)=\sum a_nX^n=f_{\text{pair}}(X)+f_{\text{impair}}(X)$ et $[X,f(X)\}=2X\,f_{\text{impair}}(X)$.

# 3. Formes à valeurs dans $\mathfrak g$

On travaille dans $\mathcal E=\Omega^\bullet(U)\otimes\Lambda\otimes\mathfrak g$, où $\Lambda$ est une algèbre de Grassmann. Pour $\mathcal A=\mathcal A^IT_I$ pair,

$$\boxed{[\mathcal A,\mathcal B]=(-1)^{|I||J|}\,\mathcal A^I\wedge\mathcal B^J\,[T_I,T_J\}}$$

et, si $\mathcal A,\mathcal B$ sont de degrés $p,q$ :
$$[\mathcal A,\mathcal B]=(-1)^{pq+1}[\mathcal B,\mathcal A].$$

> [!info]- D’où vient le signe $(-1)^{|I||J|}$ ?
> Le coefficient impair $\mathcal B^J$ traverse le générateur impair $T_I$ :
> $$(\mathcal A^IT_I)(\mathcal B^JT_J)=(-1)^{|I||J|}\mathcal A^I\mathcal B^J\,T_IT_J.$$
> Pour deux 1-formes et $\mathcal A=\mathcal B$ :
> $$\mathcal A\wedge\mathcal A=\tfrac12[\mathcal A,\mathcal A].$$
> Sans contraction avec les coefficients, $T_IT_J\neq\frac12[T_I,T_J\}$ : la formule n’est vraie **que sous la somme**.

> [!success] Table des 1-formes $\omega$ (paire), $e$ (paire), $\psi$ (impaire)
> | composantes | signe d’échange |
> |---|---|
> | $\omega\,\omega$, $\omega\, e$, $e\,e$ | $-1$ |
> | $\omega\,\psi$, $e\,\psi$ | $-1$ |
> | $\psi^\alpha\psi^\beta$ | $+1$ |
>
> En revanche le **crochet** de deux 1-formes paires en bloc est symétrique : $[\omega,e]=[e,\omega]$.

# 4. Connexion, courbure, Bianchi

$$F=d\mathcal A+\tfrac12[\mathcal A,\mathcal A],\qquad D=d+[\mathcal A,\cdot\,],\qquad DF=0,\qquad D^2=[F,\cdot\,].$$

> [!info]- Preuve de Bianchi
> $dF=\tfrac12d[\mathcal A,\mathcal A]=[d\mathcal A,\mathcal A]$ et $[\mathcal A,F]=[\mathcal A,d\mathcal A]+\tfrac12[\mathcal A,[\mathcal A,\mathcal A]]$. Or $[\mathcal A,d\mathcal A]=-[d\mathcal A,\mathcal A]$, et $[\mathcal A,[\mathcal A,\mathcal A]]=0$ par Jacobi. $\qquad\blacksquare$

> [!warning]- $d+A$ ou $d+[A,\cdot]$ ?
> Même connexion, deux représentations. Fondamentale : $D\chi=d\chi+A\chi$ et $D^2\chi=F\chi$. Adjointe : $DX=dX+[A,X]$ et $D^2X=[F,X]$. Comme opérateurs, $[d,a\}=(da)\wedge$.

# 5. $\mathrm{Ad}$, exponentielle et conjugaison

Soit $X$ **pair au total** (par exemple $\theta Q$ avec $\theta,Q$ impairs, ou une 0-forme paire). Alors
$$\mathrm{Ad}_{e^X}Y=e^XYe^{-X}=e^{\mathrm{ad}_X}Y.$$

> [!info]- Preuve
> $f(s)=e^{sX}Ye^{-sX}$ vérifie $f'(s)=Xf(s)-f(s)X=[X,f(s)]$. Comme $X$ est pair au total, ce commutateur **est** le supercommutateur : on n’impose rien. Avec $f(0)=Y$, $f(s)=e^{s\,\mathrm{ad}_X}Y$.
> Attention : $e^{\mathrm{ad}_X}Y$ n’est pas $e^{[X,Y]}$.

$$\boxed{e^X\circ d\circ e^{-X}=d-\frac{e^{\mathrm{ad}_X}-1}{\mathrm{ad}_X}(dX)},\qquad \frac{e^{z}-1}{z}:=\int_0^1e^{tz}dt .$$

> [!info]- Preuve
> Le membre de gauche vaut $d+e^X\,d(e^{-X})$. Poser $g(s)=e^{sX}d(e^{-sX})$. Alors $g'(s)=e^{sX}Xd(e^{-sX})-e^{sX}d(Xe^{-sX})=-e^{sX}(dX)e^{-sX}=-e^{s\,\mathrm{ad}_X}dX$. On intègre de $0$ à $1$. $\qquad\blacksquare$
> La « division par $\mathrm{ad}_X$ » n’est qu’une notation pour la série $\sum_{n\ge0}\mathrm{ad}_X^n/(n+1)!$.

De même, $e^{-X}\circ d\circ e^{X}=d+\sum_{n\ge0}\dfrac{(-\mathrm{ad}_X)^n}{(n+1)!}\,dX$.
