---
title: "Algèbre graduée, dérivations et exponentielle"
tags: [Science, algèbre]
---

# 1. Vocabulaire

> [!success] Algèbre $M$-graduée
> $\mathcal A=\bigoplus_{i\in M}\mathcal A_i$ avec $\mathcal A_i\mathcal A_j\subset\mathcal A_{i+j}$, $M$ un monoïde ($\mathbb N$, $\mathbb Z$, $\mathbb Z_2$). La graduation triviale est $\mathcal A_0=\mathcal A$, $\mathcal A_i=\{0\}$ pour $i>0$.

> [!info]- Idéaux et quotients
> Un idéal bilatère $I$ est un sous-groupe additif stable par multiplication à gauche et à droite : c’est exactement le noyau d’un morphisme. Si $I$ est **homogène**, $\mathcal A/I$ est gradué avec $(\mathcal A/I)_i=\mathcal A_i/(I\cap\mathcal A_i)$.

> [!example]- Les quotients de l’algèbre tensorielle $T(V)$
> | idéal engendré par | quotient |
> |---|---|
> | $v\otimes w-w\otimes v$ | symétrique $S(V)$ (bosons) |
> | $v\otimes v$ | extérieure $\Lambda(V)$ (fermions) |
> | $v\otimes v-g(v,v)$ | Clifford (spineurs) |
> | $X\otimes Y-Y\otimes X-[X,Y]$ | enveloppante $U(\mathfrak g)$ |
>
> Les deux derniers idéaux ne sont pas homogènes pour $\mathbb N$ : Clifford garde seulement une $\mathbb Z_2$-graduation, $U(\mathfrak g)$ une filtration.

# 2. Dérivations graduées

$D$ de degré $|D|$ : $D(ab)=(Da)b+(-1)^{|D||a|}a(Db)$. Pour $a$ homogène, par récurrence :
$$D(a^n)=\sum_{k=0}^{n-1}(-1)^{|D||a|k}\,a^k\,(Da)\,a^{n-1-k}.$$
$$[x,y^n\}=\sum_{k=0}^{n-1}(-1)^{|x||y|k}\,y^k\,[x,y\}\,y^{n-1-k}.$$

> [!warning]- Ordre inversé de la somme
> En écrivant le terme $a^{n-k}(Da)a^{k-1}$, $k=1..n$, le signe est $(-1)^{|D||a|(n-k)}$ (l’exposant compte les $a$ **à gauche** de $Da$).

> [!success] Série entière
> $[x,f(x)\}=(1-(-1)^{|x|})\,x\,f_{\text{impaire}}(x)$. En particulier $[x,e^x\}=(1-(-1)^{|x|})\,x\sinh x$.

# 3. Différentielle de l’exponentielle

Soit $|D|\,|a|=0 \pmod 2$ et $\phi(z)=\dfrac{e^z-1}{z}$. Alors
$$\boxed{D(e^a)=\int_0^1e^{(1-s)a}\,(Da)\,e^{sa}\,ds=e^a\,\phi(-\mathrm{ad}_a)(Da)=\phi(\mathrm{ad}_a)(Da)\,e^a.}$$

> [!info]- Preuve par la limite de Trotter (ta méthode)
> $e^a=\lim(1+a/n)^n$ (convergence en norme dans une algèbre de Banach). Leibniz donne
> $$D\Big[(1+\tfrac an)^n\Big]=\sum_{k=0}^{n-1}(1+\tfrac an)^k\,\tfrac{Da}{n}\,(1+\tfrac an)^{n-1-k}.$$
> C’est une somme de Riemann avec $s=k/n$, de limite $\int_0^1e^{sa}(Da)e^{(1-s)a}ds$. $\qquad\blacksquare$

> [!warning] L’hypothèse de parité est nécessaire
> Si $D$ et $a$ sont impairs, $D(a^2)=(Da)a-a(Da)$, alors que la formule intégrale donnerait $\tfrac12\{Da,a\}$ à l’ordre 2. Le facteur $(-1)^{n(1-s)}$ n’a pas de limite.

Voir aussi [[01-superalgebre]] §5.

# 4. $\mathfrak{osp}(1|2)$, le plus petit exemple

Dimension $3|2$ : pairs $H,E,F$ ($\mathfrak{sl}_2$), impairs $e,f$.
$$[H,e]=e,\ [H,f]=-f,\ \{e,f\}=H,\ \{e,e\}=2E,\ \{f,f\}=-2F,\ [E,f]=-e,\ [F,e]=-f.$$

> [!warning]- Pourquoi $\{J_0,J_+,J_-\}$ seuls ne suffisent pas
> Jacobi donne, pour $x$ impair, $[x,\{x,y\}]=\tfrac12[\{x,x\},y]$. Si $\{J_+,J_+\}=0$, il faudrait $[J_+,2J_0]=-2J_+=0$. Contradiction.
> Matrices vérifiant les relations ci-dessus : $e=E_{13}+E_{21}$, $f=E_{12}-E_{31}$, $H=E_{22}-E_{33}$, $E=E_{23}$, $F=E_{32}$.
