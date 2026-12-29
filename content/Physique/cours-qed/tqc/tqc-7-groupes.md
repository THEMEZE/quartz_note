---
title: "TQC — Groupes, représentations, SO(3), SU(2), SU(3)"
tags: [tqc, groupes, su2, su3]
---
Retour : [[tqc-index|sommaire TQC]]. Précédent : [[tqc-6-feynman]]. Suite : [[tqc-8-jauge-higgs]].

## Structures algébriques

Un **groupe** $(G,\cdot)$ : loi associative, neutre $e$, inverses ; abélien si commutative. **Anneau** : groupe abélien $(A,+)$ avec un produit associatif distributif. **Corps** : anneau dont les éléments non nuls forment un groupe pour le produit. **Espace vectoriel** sur $K$ : groupe abélien $(V,+)$ avec une loi externe vérifiant les quatre axiomes usuels. **Algèbre** : espace vectoriel avec un produit bilinéaire ; **de Lie** s'il est antisymétrique et vérifie Jacobi.

### Rb-1 à Rb-6 · Propriétés élémentaires

> [!success]- Unicité du neutre et de l'inverse (Rb-1)
> Si $e,e'$ sont neutres, $e=ee'=e'$. Si $y,y'$ sont inverses de $x$ : $y=y(xy')=(yx)y'=y'$.

> [!success]- Fonctions nulles aux bords (Rb-2)
> Somme et produit de fonctions continues nulles en $0$ et $1$ le sont encore ; les axiomes d'anneau commutatif se vérifient point par point. Un neutre $\mathbf 1$ du produit vérifierait $\mathbf 1\cdot\sin\pi x=\sin\pi x$, donc $\mathbf 1(x)=1$ sur $]0,1[$, et par continuité $\mathbf 1(0)=1$ : contradiction.

> [!success]- Zéro absorbant et calcul vectoriel (Rb-3, Rb-4, Rb-5)
> $x\cdot0=x\cdot(0+0)=x\cdot0+x\cdot0$, d'où $x\cdot0=0$ ; de même à gauche.
> $0\times x=(0+0)\times x=0\times x+0\times x$, d'où $0\times x=\theta$.
> $(\alpha\times x)+((-\alpha)\times x)=0\times x=\theta$ et $\alpha\times x+\alpha\times(-x)=\alpha\times\theta=\theta$ : par unicité de l'inverse, $(-\alpha)\times x=-(\alpha\times x)=\alpha\times(-x)$.

> [!success]- Un corps est un espace vectoriel sur lui-même (Rb-6)
> Avec $\alpha\times u:=\alpha\cdot u$, les quatre axiomes sont : distributivité à gauche, distributivité à droite, associativité, neutre du produit. Les axiomes passent composante par composante à $K^n$.

### Rb-7 et Rb-8 · Algèbres de Lie

> [!success]- Commutateur et produit vectoriel
> **Commutateur** : $[x,y]=xy-yx$ est bilinéaire et antisymétrique. En développant,
> $$
> [x,[y,z]]=xyz-xzy-yzx+zyx .
> $$
> La somme des trois permutations circulaires contient chacun des six mots une fois avec chaque signe : elle est nulle.
> **Produit vectoriel** : bilinéaire, antisymétrique, et $x\wedge(y\wedge z)=y(x\cdot z)-z(x\cdot y)$ ; la somme circulaire s'annule.

## Représentations et groupes de Lie

Une représentation est un morphisme $g\mapsto\rho_g$ de $G$ dans les automorphismes linéaires de $V$ : $\rho_{g'g}=\rho_{g'}\circ\rho_g$.

### Rb-9 à Rb-11 · Exemple de U(1)

> [!success]- Démonstration
> **Rb-9** : $\rho_e=\rho_{ee}=\rho_e^2$, et $\rho_e$ inversible donne $\rho_e=I$. Puis $\rho_g\rho_{g^{-1}}=\rho_e=I$.
> **Rb-10** : avec $M(e^{i\theta})$ la rotation d'angle $\theta$, les formules d'addition donnent $M(z')M(z)=M(z'z)$, et $M$ est linéaire.
> **Rb-11** : $A=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ vérifie $A^2=-I$. En séparant les puissances paires et impaires :
> $$
> e^{\theta A}=\cos\theta\,I+\sin\theta\,A=M(e^{i\theta}).
> $$

Algèbre de Lie : $[X_a,X_b]=C^c{}_{ab}X_c$ ; groupe (près de $e$) : $g=\exp(\theta^aX_a)$. Une représentation de l'algèbre par des matrices $A_a$ avec les mêmes constantes de structure fournit celle du groupe, $\rho_g=\exp(\theta^aA_a)$.

## Le groupe SO(3)

Rotation infinitésimale : $\mathbf r'=\mathbf r+\boldsymbol\epsilon\wedge\mathbf r=(I+\boldsymbol\epsilon\cdot\mathbf A)\mathbf r$, avec
$$
A_x=\begin{pmatrix}0&0&0\\0&0&-1\\0&1&0\end{pmatrix},\ A_y=\begin{pmatrix}0&0&1\\0&0&0\\-1&0&0\end{pmatrix},\ A_z=\begin{pmatrix}0&-1&0\\1&0&0\\0&0&0\end{pmatrix}.
$$

### Rb-12 · La limite exponentielle

> [!success]- Démonstration
> $$
> \Big(1+\frac xN\Big)^N=\sum_{n=0}^N\frac{x^n}{n!}\,\prod_{k=0}^{n-1}\Big(1-\frac kN\Big).
> $$
> Chaque produit tend vers $1$ et est majoré par $1$. La série $\sum\|x\|^n/n!$ converge : par convergence dominée (Tannery), la limite est $\sum x^n/n!=e^x$. Valable pour toute matrice $x$, qui commute avec elle-même.

Ainsi $R_{\boldsymbol\theta}=\lim(I+\boldsymbol\theta\cdot\mathbf A/N)^N=\exp(\theta^aA_a)$.

### Rb-13 et Rb-14 · Algèbre et anti-hermiticité

> [!success]- Démonstration
> $A_a\mathbf v=\mathbf e_a\wedge\mathbf v$. L'identité de Jacobi donne
> $$
> [A_a,A_b]\mathbf v=\mathbf e_a\wedge(\mathbf e_b\wedge\mathbf v)-\mathbf e_b\wedge(\mathbf e_a\wedge\mathbf v)=(\mathbf e_a\wedge\mathbf e_b)\wedge\mathbf v,
> $$
> soit $[A_a,A_b]=\epsilon_{abc}A_c$.
> Pour une représentation unitaire, on dérive $e^{\theta A_a^\dagger}e^{\theta A_a}=I$ en $\theta=0$ : $A_a^\dagger=-A_a$.

### Rb-15 à Rb-18 · Construction des représentations

On pose $H_a=iA_a$ (hermitiens), $H_\pm=H_1\pm iH_2$.

> [!success]- Commutateurs (Rb-15)
> $[H_a,H_b]=i\epsilon_{abc}H_c$, donc $[H_+,H_-]=-2i[H_1,H_2]=2H_3$ et $[H_3,H_\pm]=iH_2\pm i(-iH_1)=\pm H_\pm$.

> [!success]- Valeurs propres et opérateurs d'échelle (Rb-16)
> $H_3$ hermitien : valeurs propres réelles, et $(\lambda-\mu)\langle\mu|\lambda\rangle=0$. Puis $H_3H_\pm|\lambda\rangle=(H_\pm H_3\pm H_\pm)|\lambda\rangle=(\lambda\pm1)H_\pm|\lambda\rangle$ : $H_-$ abaisse d'une unité.

> [!success]- Récurrence et dimension (Rb-17, Rb-18)
> Soit $H_-|\lambda\rangle=\alpha_\lambda|\lambda-1\rangle$, $H_+|\lambda\rangle=\beta_\lambda|\lambda+1\rangle$. Appliqué à $|\lambda\rangle$, $[H_+,H_-]=2H_3$ donne $\alpha_\lambda\beta_{\lambda-1}=\alpha_{\lambda+1}\beta_\lambda+2\lambda$. Comme $H_-=H_+^\dagger$, on peut choisir les phases avec $\beta_{\lambda-1}=\alpha_\lambda\ge0$ :
> $$
> \alpha_\lambda^2=\alpha_{\lambda+1}^2+2\lambda .
> $$
> La dimension étant finie, il existe $\lambda_{\max}=j$ avec $H_+|j\rangle=0$, d'où $\alpha_{j+1}=0$ et $\alpha_{j-k}^2=\sum_{i=0}^k2(j-i)$. En irréductible, les $n$ vecteurs $|j\rangle,\dots,|j-n+1\rangle$ forment une base et $H_-|j-n+1\rangle=0$ :
> $$
> 0=\sum_{i=0}^{n-1}2(j-i)=n\,(2j-n+1)\;\Longrightarrow\;j=\frac{n-1}2 .
> $$
> $j$ est entier ($n$ impair) ou demi-entier ($n$ pair).

### Rb-19 et Rb-20 · Casimir et éléments de matrice

> [!success]- Démonstration
> La somme précédente donne $\alpha_m^2=j(j+1)-m(m-1)$. Or $H_+H_-=H_1^2+H_2^2-i[H_1,H_2]=H_1^2+H_2^2+H_3$, donc
> $$
> \begin{gathered}\mathbf H^2=H_+H_-+H_3^2-H_3,\\[4pt]\mathbf H^2|j,m\rangle=\big(\alpha_m^2+m^2-m\big)|j,m\rangle=j(j+1)|j,m\rangle .\end{gathered}
> $$
> Enfin
> $$
> H_\pm|j,m\rangle=\sqrt{j(j+1)-m(m\pm1)}\;|j,m\pm1\rangle .
> $$

### Rb-21 · Spin 1

> [!success]- Démonstration
> $|0\rangle=\mathbf e_z$, $|\pm\rangle=(\mathbf e_x\pm i\mathbf e_y)/\sqrt2$. $A_z$ envoie $\mathbf e_x\to\mathbf e_y$, $\mathbf e_y\to-\mathbf e_x$, donc $H_3|\pm\rangle=\pm|\pm\rangle$ et $H_3|0\rangle=0$. La matrice est $\mathrm{diag}(1,0,-1)$ dans la base ordonnée $\{|+\rangle,|0\rangle,|-\rangle\}$. La représentation vectorielle **est** le spin 1 : les états circulaires sont les polarisations d'un photon.

> [!warning] Coquille
> Le polycopié donne $\mathrm{diag}(1,0,-1)$ dans la base $\{|-\rangle,|0\rangle,|+\rangle\}$ : dans cet ordre c'est $\mathrm{diag}(-1,0,1)$.

## SU(2)

### Rb-22 · Spineurs

> [!success]- Démonstration
> Avec $A_a=-i\sigma_a/2$ : $[A_a,A_b]=-\tfrac14[\sigma_a,\sigma_b]=-\tfrac i2\epsilon_{abc}\sigma_c=\epsilon_{abc}A_c$. Donc une rotation $\boldsymbol\theta$ agit par $\Psi'=e^{-i\boldsymbol\theta\cdot\boldsymbol\sigma/2}\Psi$. Pour $\theta_z=2\pi$ on obtient $-I$ : la représentation de SO(3) n'est que **projective**.

### Rb-23 · L'algèbre de SU(2)

$A=\begin{pmatrix}a&b\\-b^*&a^*\end{pmatrix}$, $|a|^2+|b|^2=1$.

> [!success]- Démonstration
> Avec $a=1+x+iy$, $b=z+it$ petits, $|a|^2+|b|^2=1+2x+\dots$ impose $x=0$. En posant $y=-\epsilon^3/2$, $z=-\epsilon^2/2$, $t=-\epsilon^1/2$ :
> $$
> A=I-\tfrac i2\epsilon^a\sigma_a .
> $$
> Réciproquement $U=\exp(-\tfrac i2\theta^a\sigma_a)$ est unitaire (exposant anti-hermitien) et $\det U=e^{\mathrm{tr}}=e^0=1$. De plus tout élément s'écrit ainsi : $U=\cos\frac\theta2-i\sin\frac\theta2\,\mathbf n\cdot\boldsymbol\sigma$ paramètre toute la sphère $|a|^2+|b|^2=1$.

### Rb-24 · Angles d'Euler et recouvrement double

> [!success]- Démonstration
> $\sigma_x^2=I$ donne $e^{-i\theta\sigma_x/2}=\cos\frac\theta2\,I-i\sin\frac\theta2\,\sigma_x$. Le produit $e^{-i\varphi\sigma_z/2}e^{-i\theta\sigma_x/2}e^{-i\psi\sigma_z/2}$ vaut $\begin{pmatrix}a&b\\-b^*&a^*\end{pmatrix}$ avec
> $$
> a=e^{-i(\varphi+\psi)/2}\cos\frac\theta2,\qquad b=-i\,e^{i(\psi-\varphi)/2}\sin\frac\theta2 .
> $$
> $|a|$ parcourt $[0,1]$ et les deux phases sont indépendantes : on obtient tout SU(2). De plus $A(\varphi+2\pi,\theta,\psi)=-A(\varphi,\theta,\psi)$ : à une rotation correspondent $\pm A$, donc $\mathrm{SO}(3)\simeq\mathrm{SU}(2)/\mathbb Z_2$.

## Composition des spins

$H_i=H_{1,i}\otimes I+I\otimes H_{2,i}$ et $(2j_1+1)\otimes(2j_2+1)=\bigoplus_{j=|j_1-j_2|}^{j_1+j_2}(2j+1)$.

### Rb-25 · Deux spins 1/2

> [!success]- Démonstration
> $H_-|{+}{+}\rangle=|{-}{+}\rangle+|{+}{-}\rangle$, d'où $|1,0\rangle=(|{+}{-}\rangle+|{-}{+}\rangle)/\sqrt2$ ; puis $H_-|1,0\rangle=\sqrt2\,|{-}{-}\rangle$. Le vecteur orthogonal $|0,0\rangle=(|{+}{-}\rangle-|{-}{+}\rangle)/\sqrt2$ est annulé par $H_\pm$ et $H_3$ : $2\otimes2=3\oplus1$.

### Rb-26 et Rb-27 · Spin 1 et spin 1/2, coefficients de Clebsch–Gordan

Notation : $|m\rangle\uparrow$ pour $|1,m\rangle\otimes|\tfrac12,+\tfrac12\rangle$.

> [!success]- Démonstration
> $|1\rangle\uparrow$ a $m=\frac32$ maximal. On applique $H_-$, avec $H_-|1,1\rangle=\sqrt2|1,0\rangle$, $H_-|\tfrac32,\tfrac32\rangle=\sqrt3\,|\tfrac32,\tfrac12\rangle$, etc. :
> $$
> \begin{gathered}|\tfrac32,\tfrac12\rangle=\sqrt{\tfrac23}\,|0\rangle{\uparrow}+\sqrt{\tfrac13}\,|1\rangle{\downarrow},\\[4pt]|\tfrac32,-\tfrac12\rangle=\sqrt{\tfrac13}\,|{-1}\rangle{\uparrow}+\sqrt{\tfrac23}\,|0\rangle{\downarrow},\\[4pt]|\tfrac32,-\tfrac32\rangle=|{-1}\rangle{\downarrow}.\end{gathered}
> $$
> Dans $m=\frac12$, le vecteur orthogonal (annulé par $H_+$) puis son image par $H_-$ :
> $$
> |\tfrac12,\tfrac12\rangle=\sqrt{\tfrac13}\,|0\rangle{\uparrow}-\sqrt{\tfrac23}\,|1\rangle{\downarrow},\qquad|\tfrac12,-\tfrac12\rangle=\sqrt{\tfrac23}\,|{-1}\rangle{\uparrow}-\sqrt{\tfrac13}\,|0\rangle{\downarrow}.
> $$
> Les coefficients ci-dessus **sont** les $C(1,\tfrac12,j;m_1m_2m)$. La matrice est réelle orthogonale, donc la décomposition s'inverse avec les mêmes nombres : $3\otimes2=4\oplus2$.

## Tenseurs spinoriels

$\varphi_a$ se transforme par $U$, $\varphi_a^*$ par $U^*$. On pose $\varepsilon=i\sigma_y$, $\varphi^a=\epsilon^{ab}\varphi_b$, $\epsilon^{12}=\epsilon_{12}=+1$.

### Rb-28 et Rb-29 · Équivalence de 2 et de son conjugué

> [!success]- Démonstration
> Sur les trois matrices de Pauli on vérifie $\varepsilon^{-1}\sigma_a^*\varepsilon=-\sigma_a$. Donc $\varepsilon^{-1}U^*\varepsilon=\exp\big(\tfrac i2\theta^a\varepsilon^{-1}\sigma_a^*\varepsilon\big)=U$ : $\varepsilon^{-1}\varphi^*$ se transforme comme $\varphi$.
> Pour toute matrice $2\times2$, $U_a{}^\alpha U_b{}^\beta\epsilon_{\alpha\beta}=(\det U)\,\epsilon_{ab}$. Comme $\det U=1$, $\epsilon_{ab}$ est invariant, et la contraction $\psi^a\varphi_a$ aussi.

### Rb-30 · Deux indices

> [!success]- Démonstration
> $\psi_{[a}\varphi_{b]}$ est antisymétrique, donc proportionnel à $\epsilon_{ab}$ ; la composante $12$ donne
> $$
> \psi_{[a}\varphi_{b]}=\epsilon_{ab}\,\psi_m\varphi^m,
> $$
> invariant : le singulet. La partie symétrique a trois composantes $(11,12,22)$ : le triplet. On retrouve $2\otimes2=1\oplus3$ (diagrammes de Young vertical et horizontal).

### Rb-31 · Trois indices

$T_{abc}=\psi_{(a}\varphi_{b)}\chi_c$, $S_{abc}=T_{abc}+T_{bca}+T_{cab}$.

> [!success]- Démonstration
> $3T_{abc}-S_{abc}=(T_{bac}-T_{bca})+(T_{abc}-T_{acb})$. La première parenthèse est antisymétrique en $(a,c)$, donc $\epsilon_{ac}V_b$ avec $V_b=T_{b12}-T_{b21}=\psi_{(b}\varphi_{m)}\chi^m$. Ainsi
> $$
> 3T_{abc}=S_{abc}+M_{abc},\qquad M_{abc}=\epsilon_{ac}V_b+\epsilon_{bc}V_a .
> $$
> **Composantes.** $S_{111}=6\psi_1\varphi_1\chi_1$, $S_{222}=6\psi_2\varphi_2\chi_2$,
> $S_{112}=2(\psi_1\varphi_1\chi_2+\psi_1\varphi_2\chi_1+\psi_2\varphi_1\chi_1)$, $S_{122}=2(\psi_2\varphi_2\chi_1+\psi_1\varphi_2\chi_2+\psi_2\varphi_1\chi_2)$, les autres par symétrie.
> $M_{111}=M_{222}=0$, $M_{112}=2V_1$, $M_{121}=M_{211}=-V_1$, $M_{221}=-2V_2$, $M_{212}=M_{122}=V_2$.
> **Vecteurs.** $S_{abc}|abc\rangle$ donne $|111\rangle$, $|112\rangle+|121\rangle+|211\rangle$, etc. : spin $\frac32$. Et
> $$
> M_{abc}|abc\rangle=V_1\big(2|112\rangle-|121\rangle-|211\rangle\big)+V_2\big(|122\rangle+|212\rangle-2|221\rangle\big):
> $$
> deux composantes, spin $\frac12$. Donc $3\otimes2=4\oplus2$.

## SU(3) et les quarks

$3$ : $(u,d,s)$, transformations $\exp(-\tfrac i2\theta\cdot\lambda)$ (matrices de Gell-Mann). $T_3=\lambda_3/2$, $Y=\lambda_8/\sqrt3$, $Q=T_3+Y/2$.

| | $u$ | $d$ | $s$ | $\bar u$ | $\bar d$ | $\bar s$ |
|---|---|---|---|---|---|---|
| $T_3$ | 1/2 | −1/2 | 0 | −1/2 | 1/2 | 0 |
| $Y$ | 1/3 | 1/3 | −2/3 | −1/3 | −1/3 | 2/3 |
| $Q$ | 2/3 | −1/3 | −1/3 | −2/3 | 1/3 | 1/3 |

### Rb-32 et Rb-33 · Tenseur ε et représentation conjuguée

> [!success]- Invariance de ε
> Par définition du déterminant, $U_a{}^\alpha U_b{}^\beta U_c{}^\gamma\epsilon_{\alpha\beta\gamma}=(\det U)\,\epsilon_{abc}=\epsilon_{abc}$. Même identité, transposée, pour $\epsilon^{abc}$.

> [!success]- L'antisymétrique de 3⊗3 est le conjugué de 3
> $\bar\psi^a=\epsilon^{abc}\varphi_b\chi_c=\tfrac12\epsilon^{abc}\varphi_{[b}\chi_{c]}$. L'invariance donne $\epsilon^{abc}U_b{}^\beta U_c{}^\gamma=\epsilon^{\alpha\beta\gamma}(U^{-1})_\alpha{}^a$, et l'unitarité $(U^{-1})_\alpha{}^a=(U_a{}^\alpha)^*$. Donc $\bar\psi'^a=(U^*)_{a\alpha}\bar\psi^\alpha$.
> Nombres quantiques additifs : $\bar s\sim[ud]$ : $(0,\tfrac23,\tfrac13)$ ; $\bar u\sim[ds]$ : $(-\tfrac12,-\tfrac13,-\tfrac23)$ ; $\bar d\sim[su]$ : $(\tfrac12,-\tfrac13,\tfrac13)$. La partie symétrique a 6 composantes : $3\otimes3=\bar3\oplus6$.
> Enfin $\xi_a\bar\psi^b=(\xi_a\bar\psi^b-\tfrac13\delta_a^b\,\xi\cdot\bar\psi)+\tfrac13\delta_a^b\,\xi\cdot\bar\psi$ : la trace est invariante, le reste a 8 composantes, $\bar3\otimes3=1\oplus8$, et $3\otimes3\otimes3=1\oplus8\oplus8\oplus10$.

## Le groupe symétrique S₃

$n^{\otimes3}$ a pour base $|ijk\rangle$. On note $a=P_{12}$, $b=P_{13}$, $c=P_{23}$.

### Rb-34 et Rb-35 · Matrices de permutation

> [!success]- Démonstration
> $P_{12}|ijk\rangle=|jik\rangle$ permute la base : sa matrice ne contient que des $0$ et un $1$ par colonne. C'est une involution orthogonale, donc $P^t=P^{-1}=P$ (hermitienne). Toute combinaison réelle de permutations est une matrice réelle.
> $S_3$ a $3!=6$ éléments : $\{1,a,b,c,ab,ba\}$, avec $a^2=b^2=c^2=1$ et, en composant les échanges, $ab=bc=ca$, $ba=ac=cb$.

### Rb-36 · Les quatre projecteurs

$$
\begin{gathered}P_\epsilon=\tfrac16\big(1+\epsilon(a+b+c)+ab+ba\big),\\[4pt]Q_\epsilon=\tfrac16(1+\epsilon a)\big(2-\epsilon(b+c)\big),\\[4pt]\epsilon=\pm1.\end{gathered}
$$

> [!warning] Coquille
> Le polycopié écrit $Q_\epsilon=\frac16(1+\epsilon a)(2-b-c)$. Pour $\epsilon=-1$ il faut $2+b+c$, sinon la relation de fermeture est fausse.

> [!success]- Démonstration
> Posons $s=b+c$, $r=ab+ba$. On a $as=sa=r$ et $s^2=2+bc+cb=2+r$. Donc $P_\epsilon=\tfrac16(1+\epsilon a)(1+\epsilon s)$.
> Les $e_\epsilon=(1+\epsilon a)/2$ sont des projecteurs orthogonaux, de somme $1$, commutant avec $s$. Sur l'image de $e_\epsilon$, $a=\epsilon$, et $t=\epsilon s$ vérifie $t^2=2+t$, soit $(t-2)(t+1)=0$. Les projecteurs spectraux de $t$ sont $(1+t)/3$ (pour $t=2$) et $(2-t)/3$ (pour $t=-1$). Ainsi
> $$
> P_\epsilon=e_\epsilon\,\frac{1+t}3,\qquad Q_\epsilon=e_\epsilon\,\frac{2-t}3 .
> $$
> Ce sont donc des projecteurs, deux à deux orthogonaux, et $\sum_\epsilon(P_\epsilon+Q_\epsilon)=\sum e_\epsilon=1$.

### Rb-37 et Rb-38 · Hermiticité et symétries

> [!success]- Démonstration
> $(ab)^t=ba$ : $a$, $s$, $r$ sont symétriques, donc $P_\epsilon$ et $Q_\epsilon$ aussi (et réels, donc hermitiens). Alors $\langle P_ru|P_{r'}v\rangle=\langle u|P_rP_{r'}v\rangle=0$ : sous-espaces orthogonaux. Sur les composantes, $T=\sum_rP_r^2T=\sum_r(P_rT)_\alpha\,P_r|\alpha\rangle$ : mêmes combinaisons sur les kets et sur les tenseurs.
> **$S$ et $A$** : $a=\epsilon$ et $b+c=2\epsilon$. Comme $b,c$ sont unitaires, $\|(b+c)v\|=2\|v\|$ force $bv=cv=\epsilon v$.
> **$M_S$, $M_A$** (images de $Q_+$, $Q_-$) : $a=\pm1$ et $b+c=\mp1=-a$. Séparément, $b$ et $c$ mélangent $M_S$ et $M_A$.

Une transformation $R\otimes R\otimes R$ de SU(n) commute avec toute permutation des facteurs, donc avec les $P_r$ : leurs images sont des représentations.

### Rb-39 · Trois spins 1/2

> [!success]- Démonstration
> $A$ est nul : impossible d'antisymétriser trois indices prenant deux valeurs.
> $M_A$ : $Q_-|{\uparrow\downarrow\uparrow}\rangle=\tfrac12(|{\uparrow\downarrow\uparrow}\rangle-|{\downarrow\uparrow\uparrow}\rangle)\propto|0,0\rangle\otimes|{\uparrow}\rangle$, et de même avec $\downarrow$ : un doublet.
> $M_S$ : $Q_+|{\uparrow\uparrow\downarrow}\rangle=\tfrac13\big(2|{\uparrow\uparrow\downarrow}\rangle-|{\downarrow\uparrow\uparrow}\rangle-|{\uparrow\downarrow\uparrow}\rangle\big)$, plus son image retournée : un doublet.
> $S$ : les quatre états symétriques (spin $\frac32$). Total $2+2+4=8$.

### Rb-40 · Fonction d'onde du proton

Saveur et spin ont la même symétrie : $F=2uud-duu-udu$, $F'=udu-duu$, et $S$, $S'$ de même avec $u\to\uparrow$, $d\to\downarrow$.

> [!success]- Démonstration
> $F$ et $S$ viennent de $Q_+$, $F'$ et $S'$ de $Q_-$ (Rb-39). Sous $b=P_{13}$, en identifiant les coefficients :
> $$
> bF=-\tfrac12F-\tfrac32F',\qquad bF'=-\tfrac12F+\tfrac12F',
> $$
> idem pour $S,S'$. Imposer $b(\alpha FS+\beta F'S')=\alpha FS+\beta F'S'$ : le coefficient de $FS$ donne $(\alpha+\beta)/4=\alpha$, soit $\beta=3\alpha$ (les trois autres sont alors satisfaits). Norme : $\|FS\|^2=36$, $\|F'S'\|^2=4$, d'où $72\alpha^2=1$. En développant, la partie où $d$ est en premier vaut
> $$
> \frac1{\sqrt{18}}\big(2\,d_\downarrow u_\uparrow u_\uparrow-d_\uparrow u_\uparrow u_\downarrow-d_\uparrow u_\downarrow u_\uparrow\big),
> $$
> et les deux autres termes s'obtiennent en déplaçant $d$ en deuxième puis troisième position.

