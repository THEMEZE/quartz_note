---
title: "Théorie M"
tags: [Science, théorie-M]
---

# 1. Pourquoi 11 ?

Nahm (1978) : avec spins $\le2$ et signature lorentzienne, la SUSY existe jusqu’à $D=11$. Le spineur y a $32$ composantes.

# 2. Supergravité 11D (Cremmer–Julia–Scherk, 1978)

Champs $(g_{MN},C_{MNP},\psi_M)$, $F_4=dC_3$. Partie bosonique :
$$\boxed{S=\frac1{2\kappa^2}\int d^{11}x\sqrt{-g}\,\Big(R-\tfrac12|F_4|^2\Big)-\frac1{12\kappa^2}\int C_3\wedge F_4\wedge F_4}$$
avec $|F_4|^2=\frac1{4!}F_{MNPQ}F^{MNPQ}$.

> [!success] Comptage des degrés de liberté
> Petit groupe $SO(9)$ : graviton $44$, 3-forme $\binom93=84$, gravitino $128$. Ainsi $44+84=128$.

> [!info]- Équations et SUSY
> $$dF_4=0,\qquad d{\star}F_4+\tfrac12F_4\wedge F_4=0,$$
> $$\delta\psi_M=D_M\epsilon+\tfrac1{288}\big(\Gamma_M{}^{PQRS}-8\,\delta_M^P\Gamma^{QRS}\big)F_{PQRS}\,\epsilon.$$
> Un fond préserve une supercharge par solution de $\delta\psi_M=0$ (spineur de Killing). Les signes dépendent de l’orientation choisie.

# 3. Superalgèbre M et branes

$$\{Q,Q\}=(\Gamma^MC^{-1})P_M+\tfrac1{2!}(\Gamma^{MN}C^{-1})Z_{MN}+\tfrac1{5!}(\Gamma^{M_1\dots M_5}C^{-1})Z_{M_1\dots M_5}.$$

> [!success] Le compte est exact
> $\dim S^2(\mathbb R^{32})=528=11+55+462$. Les charges $Z_{MN}$ et $Z_{M_1\dots M_5}$ sont portées par la **M2** et la **M5**.

> [!info]- Tensions
> $$T_{M2}=\frac1{4\pi^2l_p^3},\qquad T_{M5}=\frac1{(2\pi)^5l_p^6}=\frac{T_{M2}^2}{2\pi},\qquad 2\kappa^2=(2\pi)^8l_p^9.$$
> La M2 est la source électrique de $C_3$, la M5 sa source magnétique.

> [!info]- BPS
> La positivité de $\{Q,Q^\dagger\}$ donne une borne masse $\ge$ |charge|. Sa saturation préserve une fraction de la SUSY et protège ces états, ce qui permet de suivre les dualités à fort couplage.

# 4. Le réseau des dualités

| relation | contenu |
|---|---|
| M sur $S^1$ | IIA |
| M sur $S^1/\mathbb Z_2$ | hétérotique $E_8\times E_8$ (Hořava–Witten) |
| M sur $T^2$ | IIB sur $S^1$ |
| T-dualité | IIA $\leftrightarrow$ IIB ; les deux hétérotiques entre elles ($R\to\alpha'/R$) |
| S-dualité | type I $\leftrightarrow$ hétérotique $SO(32)$ ; IIB $\leftrightarrow$ IIB, $SL(2,\mathbb Z)$ |

Witten (1995) propose que les cinq supercordes et la SUGRA 11D soient des limites d’une même théorie.

## IIA = M sur un cercle

$$ds_{11}^2=e^{-2\Phi/3}ds_{10}^2+e^{4\Phi/3}(dy+C_1)^2,\qquad R_{11}=g_s\,l_s,\qquad l_p=g_s^{1/3}l_s.$$

> [!success] La 11ᵉ dimension s’ouvre à fort couplage
> $g_s\to\infty\Rightarrow R_{11}\to\infty$. Les D0-branes, de masse $n/(g_sl_s)=n/R_{11}$, sont les modes de Kaluza–Klein. M2 enroulée $\to$ corde fondamentale ; M2 non enroulée $\to$ D2 ; M5 enroulée $\to$ D4 ; M5 non enroulée $\to$ NS5.

# 5. Compactification $G_2$

$X_{11}=\mathbb R^{1,3}\times Y_7$, $F_4=0$. La SUSY demande un spineur parallèle $\nabla\eta=0$.

> [!success]
> Holonomie exactement $G_2$ $\iff$ un seul spineur parallèle $\Rightarrow$ $\mathcal N=1$ en $4D$ : $4$ supercharges sur $32$, soit $1/8$.
> $G_2$ est caractérisée par une 3-forme $\varphi$ avec $d\varphi=0$, $d{\star}\varphi=0$.

> [!warning] Sur $Y_7$ lisse : $b_2$ multiplets vectoriels abéliens et $b_3$ multiplets chiraux, sans fermions chiraux. Il faut des **singularités** pour obtenir des groupes non abéliens et de la matière chirale.

> [!info]- Autres compactifications
> $T^7$ donne $\mathcal N=8$ (groupe de U-dualité $E_{7(7)}(\mathbb Z)$). Les supercordes sur un Calabi–Yau ($SU(3)$) donnent $\mathcal N=1$ pour l’hétérotique et $\mathcal N=2$ pour le type II.

# 6. Vers une définition

- **Matrice BFSS** (1996) : mécanique quantique supersymétrique de matrices $N\times N$ (D0-branes), conjecturée décrire M dans le référentiel du cône de lumière à grand $N$ :
$$H=R\,\mathrm{Tr}\Big(\tfrac12\Pi_i^2-\tfrac14[X^i,X^j]^2-\tfrac12\theta^T\gamma_i[X^i,\theta]\Big),\quad i=1..9$$
(en unités où la longueur de Planck est absorbée).
- **Holographie** : AdS$_4\times S^7$ (M2, théorie ABJM) et AdS$_7\times S^4$ (M5, théorie $(2,0)$ en $6D$, sans lagrangien usuel connu).

# 7. Structures supérieures

$C_3$ n’est pas une connexion sur un fibré principal ordinaire.

> [!info]- FDA de D’Auria–Fré
> On ajoute aux 1-formes $(e,\omega,\psi)$ une 3-forme $A_3$ avec
> $$dA_3=\tfrac12\,\bar\psi\,\Gamma_{ab}\,\psi\,e^ae^b$$
> dans le vide plat (normalisation conventionnelle). La fermeture de ce membre de droite repose sur une identité de Fierz à $D=11$. En langage moderne : une algèbre $L_\infty$ (un **4-cocycle** de la super-Minkowski $11|32$) et une théorie de jauge supérieure.

> [!question] Ouvert
> Définition non perturbative indépendante du fond, structure des M5 multiples, sélection du vide.
