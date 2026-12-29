---
title: "Livre PC1 — Variétés de dimension 3, géométrisation, géométrie riemannienne"
tags: [livre, poincare, topologie, geometrisation, thurston, riemann, courbure, bonnet-myers]
---

# Livre PC1 — Variétés de dimension 3 et géométrisation

> [!abstract] En bref
> Chapitres 23–24 du livre (partie IV).
> **Ch. 23** : Poincaré en dim. 2 (classification), exemples en dim. 3 (espaces lenticulaires, sphère d'homologie de Poincaré $I^*\backslash SU(2)$), les 8 géométries de Thurston, Kneser–Milnor, et la preuve **géométrisation $\Rightarrow$ Poincaré** (la partie facile).
> **Ch. 24** : connexion de Levi-Civita, courbure, symétries, dim. 2 conforme, **en dim. 3 $\mathrm{Ric}$ détermine $\mathrm{Rm}$**, tableau des $\mathrm{Ric}$ des géométries, Bonnet–Myers.
> Suite (flot de Ricci, Perelman) : [[Livre PC2 Flot de Ricci et Perelman]].
> Prérequis : $\pi_1$, revêtements, variétés ([[Livre F5 Groupes de Lie topologie et varietes]]).

## 1. Dimension 2 : le modèle

- **Classification** (admise) : une surface fermée connexe est $S^2$, $\Sigma_g$ ($g\ge1$) ou $N_k$ ($k\ge1$). On admet $H_1=\pi_1^{ab}$, $H_1(\Sigma_g)=\mathbb Z^{2g}$, $H_1(N_k)=\mathbb Z^{k-1}\oplus\mathbb Z/2$.
- **Poincaré 2D** : fermée + simplement connexe $\Rightarrow S^2$ (si $\pi_1=1$ alors $H_1=0$, ce qui exclut $\Sigma_g$, $N_k$).
- **Uniformisation + Gauss–Bonnet** (admis) : métrique de courbure constante de signe $\operatorname{sgn}\chi$, $\int K\,dA=2\pi\chi$, $\chi=2-2g$. Toute surface fermée est un quotient de $S^2,\mathbb R^2,\mathbb H^2$ par un groupe discret agissant librement : la géométrisation est l'analogue 3D.

## 2. Exemples en dimension 3

| Objet | Définition | $\pi_1$ | Remarque |
|---|---|---|---|
| $L(p,q)$ | $S^3/\langle(z_1,z_2)\mapsto(\zeta z_1,\zeta^qz_2)\rangle$, $\zeta=e^{2i\pi/p}$, $q\wedge p=1$ | $\mathbb Z/p$ | $L(2,1)=\mathbb{RP}^3$ ; orientable |
| $\Sigma_P=I^*\backslash SU(2)$ | $I^*=\rho^{-1}(A_5)$, $\rho:SU(2)\to SO(3)$, $\lvert I^*\rvert=120$ | $I^*$ (parfait) | $H_1=0$ mais $\ne S^3$ |
| $S^2\times S^1$, $T^3$, $\Sigma_g\times S^1$ | produits | $\mathbb Z$, $\mathbb Z^3$, $\pi_1(\Sigma_g)\times\mathbb Z$ | |

**Prop. (lenticulaires).** L'action est libre, $L(p,q)$ est une variété fermée de $\pi_1=\mathbb Z/p$ ; donc $\ne S^3$ pour $p\ge2$.
*Preuve* : si $g^k$ fixe $(z_1,z_2)\ne0$, $\zeta^k=1$ ou $\zeta^{qk}=1$, et $p\mid qk\iff p\mid k$.

**Prop. (Poincaré, 1904).** $I^*$ est parfait ; $\Sigma_P$ est une variété fermée, $\pi_1=I^*$ d'ordre 120, $H_1=0$ (et $H_2=0$, par dualité, admis). L'énoncé de 1900 (« $H_*$ de sphère $\Rightarrow S^3$ ») était faux ; la correction de 1904 remplace l'homologie par $\pi_1$.

> [!success]- Preuve : $I^*$ est parfait
> Soit $D=[I^*,I^*]$. Alors $\rho(D)=[A_5,A_5]=A_5$ ($A_5$ simple non abélien), donc $D\cdot\{\pm1\}=I^*$.
> Si $-1\notin D$, $\rho|_D:D\to A_5$ est un isomorphisme. Un élément $g\in A_5$ d'ordre 2 donne $h\in D$, $h^2=1$, $h\neq1$. Dans $SU(2)$, $h^2=1$ force $h$ diagonalisable de valeurs propres $\pm1$ et $\det=1$, donc $h=\pm1$, donc $h=-1\in D$ : contradiction. Ainsi $-1\in D$ et $D=I^*$.
> Ensuite $I^*$ agit librement sur $SU(2)\simeq S^3$ par multiplication : $\pi_1(\Sigma_P)=I^*$, $H_1=I^{*,ab}=0$.

> [!info]- Vérification numérique de $I^*$ (faite)
> Génération par quaternions unitaires : $\lvert I^*\rvert=120$ ; ordres $1,2,3,4,5,6,10$ en $1,1,20,30,24,20,24$ éléments. Déduction à la main : un élément d'ordre 2 de $SU(2)$ est $-1$ ; $x\in A_5$ d'ordre impair $m$ a deux antécédents d'ordres $m$ et $2m$ ; d'ordre 2 il a deux antécédents d'ordre 4 ($15\times2=30$).

> [!example]- Exercices corrigés (exemples)
> - **$L(p,q)\simeq L(p,q')$ si $qq'\equiv1$** : $h=g^{q'}=(\zeta^{q'}z_1,\zeta z_2)$ engendre le même groupe ; l'échange $z_1\leftrightarrow z_2$ conjugue $h$ à l'action de $L(p,q')$.
> - **$L(p,q)\simeq L(p,-q)$** : conjuguer par $(z_1,z_2)\mapsto(z_1,\bar z_2)$.
> - **Classes** (Reidemeister–Franz, admis : $q'\equiv\pm q^{\pm1}$). $p=5$ : $\{1,4\},\{2,3\}$, 2 classes. $p=7$ : $\{1,6\},\{2,3,4,5\}$, 2 classes. Donc $L(7,1)\not\simeq L(7,2)$ alors que $\pi_1=\mathbb Z/7$ : $\pi_1$ ne classe pas les lenticulaires.
> - **$I^*$ sans sous-groupe d'indice 2** : $H$ d'indice 2 contient les carrés, donc $-1=x^2$ ; $H/\{\pm1\}$ serait d'indice 2 dans $A_5$, contredisant la simplicité.
> - **Abélien $\Rightarrow$ cyclique** : un sous-groupe fini abélien de $SU(2)$ est dans un tore $\{\mathrm{diag}(\lambda,\bar\lambda)\}$, donc cyclique, quotient $L(p,-1)\simeq L(p,1)$. Le contre-exemple de Poincaré exige un groupe parfait ; $A_5$ n'agit librement sur aucune sphère (contient $(\mathbb Z/2)^2$, Smith, admis), d'où le passage à $I^*$.

## 3. Les huit géométries de Thurston

**Définition.** Une géométrie $(X,G)$ : $X$ simplement connexe de dim. 3, $G$ de Lie transitif à stabilisateurs compacts, maximal, avec un $\Gamma\subset G$ discret de covolume fini.

**Théorème (Thurston 1982, admis).** Exactement huit modèles :

| Modèle | Topologie | Exemple fermé | Valeurs propres de $\mathrm{Ric}$ ($R$) |
|---|---|---|---|
| $S^3$ | compact | $L(p,q)$, $\Sigma_P$ | $2,2,2$ ($6$) |
| $\mathbb R^3$ | $\mathbb R^3$ | $T^3$ | $0,0,0$ |
| $\mathbb H^3$ | $\mathbb R^3$ | hyperboliques fermées | $-2,-2,-2$ ($-6$) |
| $S^2\times\mathbb R$ | | $S^2\times S^1$ | $1,1,0$ ($2$) |
| $\mathbb H^2\times\mathbb R$ | $\mathbb R^3$ | $\Sigma_g\times S^1$, $g\ge2$ | $-1,-1,0$ ($-2$) |
| Nil | $\mathbb R^3$ | quotients de Heisenberg | $-\tfrac12,-\tfrac12,\tfrac12$ ($-\tfrac12$) |
| $\widetilde{SL_2(\mathbb R)}$ | $\mathbb R^3$ | fibré unitaire tangent de $\Sigma_g$ | non détaillé dans le livre |
| Sol | $\mathbb R^3$ | fibrés en tores d'holonomie hyperbolique | $0,0,-2$ ($-2$) |

Un seul modèle est compact : $S^3$. Les valeurs propres de $\mathrm{Ric}$ ont été **revérifiées symboliquement** (sympy) pour Nil ($dx^2+dy^2+(dz-x\,dy)^2$), Sol ($e^{2z}dx^2+e^{-2z}dy^2+dz^2$), $S^3$, $\mathbb H^3$, $S^2\times\mathbb R$, $\mathbb H^2\times\mathbb R$.

## 4. Décomposition, géométrisation, Poincaré

- **Kneser–Milnor** (admis) : $M^3$ fermée orientable $=M_1\#\dots\#M_k$ de variétés premières, unique ; première $\Rightarrow$ irréductible ou $S^2\times S^1$.
- $\pi_1(M\#N)=\pi_1(M)*\pi_1(N)$ (van Kampen ; enlever une boule ne change pas $\pi_1$ en dim. 3).
- **Géométrisation** (Thurston conjecture, Perelman preuve, admis) : chaque facteur irréductible contient une famille finie de tores incompressibles disjoints qui la découpent en pièces géométriques (volume fini si hyperbolique).

> [!success]- Preuve : géométrisation $\Rightarrow$ Poincaré
> $M$ fermée simplement connexe (orientable ; lisse par Moise, admis). $M=\#M_i$ et $1=*\pi_1(M_i)$ force chaque $\pi_1(M_i)=1$ (un facteur s'injecte dans le produit libre). Aucun $M_i$ n'est $S^2\times S^1$ ($\pi_1=\mathbb Z$), donc irréductibles. Un tore incompressible injecterait $\mathbb Z^2$ dans $\pi_1=1$ : pas de tore, $M_i$ est une pièce unique, $M_i=\Gamma\backslash X$ avec $\Gamma=\pi_1=1$, donc $M_i=X$ compact, donc $X=S^3$. Ainsi $M$ est somme connexe de sphères, soit $S^3$.
> Toute la difficulté est dans la géométrisation.

> [!tip]- Corollaire : variétés à $\pi_1$ fini
> De même, $\pi_1(M)$ fini $\Rightarrow M=S^3/\Gamma$ : un produit libre de deux groupes non triviaux est infini, donc un seul facteur est non simplement connexe ; les autres sont $S^3$.

> [!question]- Piste de l'auteur : stratégie Hamilton–Perelman
> Hamilton (1982) : flot $\partial_tg=-2\mathrm{Ric}$ ; si $\mathrm{Ric}>0$ sur $M^3$ fermée, le flot normalisé converge vers une métrique de courbure constante $>0$ (quotient de $S^3$). Perelman : entropie monotone (non-effondrement), classification des modèles locaux (cous/capuchons), chirurgie, extinction en temps fini pour $\pi_1=1$. Détails : [[Livre PC2 Flot de Ricci et Perelman]].

## 5. Géométrie riemannienne et courbure (ch. 24)

### 5.1 Connexion de Levi-Civita

$\nabla$ est une connexion **sans torsion** ($\nabla_XY-\nabla_YX=[X,Y]$) et **compatible** ($Xg(Y,Z)=g(\nabla_XY,Z)+g(Y,\nabla_XZ)$) : elle existe et est unique, donnée par Koszul
$$2g(\nabla_XY,Z)=Xg(Y,Z)+Yg(X,Z)-Zg(X,Y)+g([X,Y],Z)-g([X,Z],Y)-g([Y,Z],X),$$
$\Gamma_{ij}^k=\tfrac12g^{kl}(\partial_ig_{jl}+\partial_jg_{il}-\partial_lg_{ij})$. Unicité : écrire la compatibilité trois fois (permutation circulaire), faire (1)+(2)−(3), utiliser la torsion nulle. Existence : le second membre est $C^\infty$-linéaire en $Z$ (les termes en $Xf$, $Yf$ se compensent), d'où $\nabla_XY$.
Géodésique : $\nabla_{\dot\gamma}\dot\gamma=0$ (vitesse constante). **Hopf–Rinow** (admis) : complet $\iff$ géodésiques sur $\mathbb R\iff$ fermés bornés compacts ; compact $\Rightarrow$ complet. Voir [[Maths 07 Relativite et geometrie]] pour le point de vue physique.

### 5.2 Courbure

$R(X,Y)Z=\nabla_X\nabla_YZ-\nabla_Y\nabla_XZ-\nabla_{[X,Y]}Z$ (tensorielle), $\mathrm{Rm}(X,Y,Z,W)=g(R(X,Y)W,Z)$,
$$K(\Pi)=\frac{\mathrm{Rm}(X,Y,X,Y)}{|X\wedge Y|^2},\quad \mathrm{Ric}(Y,W)=\sum_i\mathrm{Rm}(e_i,Y,e_i,W),\quad R=\operatorname{tr}\mathrm{Ric}.$$
Symétries : antisymétrie en $(X,Y)$ et $(Z,W)$, échange des paires, 1re Bianchi $\sum_{cyc}R(X,Y)Z=0$ (via Jacobi). 2e Bianchi admise ; contractée : $\operatorname{div}\mathrm{Ric}=\tfrac12dR$. Échelle $g\to\lambda^2g$ : $\nabla,R(X,Y)Z,\mathrm{Ric}$ inchangés, $K\to\lambda^{-2}K$, $R\to\lambda^{-2}R$.

### 5.3 Dimension 2

$\mathrm{Rm}=K(g\wedge g)$, $\mathrm{Ric}=Kg$, $R=2K$. Pour $g=e^{2u}(dx^2+dy^2)$ : $K=-e^{-2u}\Delta u$. Vérifié : $\mathbb H^2$ ($u=-\ln y$) $K=-1$ ; sphère stéréographique ($e^{2u}=4/(1+r^2)^2$) $K=1$. Métrique de révolution $dr^2+f^2d\theta^2$ : $K=-f''/f$ ; Gauss–Bonnet vérifié sur un disque géodésique de $S^2$ ($\int K+\oint k_g=2\pi$, $k_g=\cot r_0$).

> [!info]- Géodésiques de $\mathbb H^2$
> $\ddot x-\tfrac2y\dot x\dot y=0\iff\frac d{dt}(\dot x/y^2)=0$, donc $\dot x=cy^2$ ; vitesse 1 : $(x-x_0)^2+y^2=c^{-2}$ (demi-cercles) ou verticales ($c=0$).

### 5.4 Dimension 3 : $\mathrm{Ric}$ détermine $\mathrm{Rm}$

**Théorème.** En base orthonormée, $A=\tfrac R2g-\mathrm{Ric}$ et $R_{ijkl}=\sum\varepsilon_{ijp}\varepsilon_{klq}A_{pq}$ ; $K(e_i,e_j)=A_{kk}$. Si $\mathrm{Ric}$ a pour valeurs propres $\lambda_1,\lambda_2,\lambda_3$ :
$$K_{12}=\tfrac{\lambda_1+\lambda_2-\lambda_3}2,\ K_{13}=\tfrac{\lambda_1+\lambda_3-\lambda_2}2,\ K_{23}=\tfrac{\lambda_2+\lambda_3-\lambda_1}2.$$
*Schéma* : par antisymétries, $R_{ijkl}=\varepsilon_{ijp}\varepsilon_{klq}A_{pq}$ avec $A$ symétrique ; contraction avec $\sum_i\varepsilon_{ijp}\varepsilon_{ilq}=\delta_{jl}\delta_{pq}-\delta_{jq}\delta_{pl}$ donne $\mathrm{Ric}=(\operatorname{tr}A)g-A$.
**Conséquences** : $\mathrm{Ric}=\lambda g\Rightarrow K\equiv\lambda/2$ ; Einstein ($\mathrm{Ric}=\varphi g$, $\varphi$ fonction) $\Rightarrow\varphi$ constante (Schur, via Bianchi contractée). Ce n'est plus vrai en dim. $\ge4$ (tenseur de Weyl).

> [!example]- Sectionnelles des géométries
> Sol $(-2,0,0)$ : $K=-1,-1,+1$ (plan $(x,y)$ positif, plans contenant $\partial_z$ négatifs). Nil $(-\tfrac12,-\tfrac12,\tfrac12)$ : $-\tfrac34,\tfrac14,\tfrac14$. $S^2\times\mathbb R$ : $K=1$ sur $S^2$, $0$ sinon. Contre-exemple de signe : valeurs propres $(0{,}1;0{,}1;1)$ donnent $K_{12}=-0{,}4<0$ avec $\mathrm{Ric}>0$ : $\mathrm{Ric}>0$ est strictement plus faible que $K>0$ (la 1re Bianchi est automatique en dim. 3).
> Symétrie sphérique $dr^2+f^2g_{S^2}$ : $K_r=-f''/f$, $K_t=(1-f'^2)/f^2$, $\mathrm{Ric}_{rr}=2K_r$, $\mathrm{Ric}(v,v)=K_r+K_t$, $R=-4f''/f+2(1-f'^2)/f^2$ ; $S^3$ ($f=\sin$) : $R=6$ ; $\mathbb H^3$ ($f=\sinh$) : $R=-6$.

### 5.5 Bonnet–Myers

**Théorème.** $(M^n,g)$ complète, $\mathrm{Ric}\ge(n-1)k\,g$, $k>0$ $\Rightarrow\operatorname{diam}\le\pi/\sqrt k$, $M$ compacte, $\pi_1$ fini.
*Schéma* (seconde variation admise) : $\gamma$ minimisante de longueur $L$, $V_i=\sin(\pi t/L)E_i$ avec $E_i$ parallèles :
$$0\le\sum_iL_i''(0)=\int_0^L\Big((n-1)\tfrac{\pi^2}{L^2}\cos^2\tfrac{\pi t}L-\sin^2\tfrac{\pi t}L\,\mathrm{Ric}(\dot\gamma,\dot\gamma)\Big)dt\le(n-1)\Big(\tfrac{\pi^2}{L^2}-k\Big)\tfrac L2,$$
donc $L\le\pi/\sqrt k$ ; le revêtement universel vérifie la même hypothèse, est compact, d'où $\pi_1$ fini.
**Corollaire** : $T^3$, $S^2\times S^1$, $\Sigma_g\times S^1$ n'ont aucune métrique $\mathrm{Ric}>0$. $L(p,q)$ et $\Sigma_P$ en ont une (métrique ronde descendue). **Optimalité** : $S^n$ de rayon $1/\sqrt k$. **Complétude nécessaire** : demi-sphère ouverte ($\mathrm{Ric}=2g$, non compacte).
Hamilton (admis, [[Livre PC2 Flot de Ricci et Perelman]]) : en dim. 3, $\mathrm{Ric}>0$ fermée $\iff$ quotient de $S^3$ ; Bonnet–Myers n'en donne que la finitude de $\pi_1$.

## 6. Statut

**Poincaré est un théorème** : Perelman, 3 prépublications 2002–2003, exposées dans Kleiner–Lott et Morgan–Tian (une correction publiée sur une section de ce dernier). Fields 2006 et Clay 2010 refusés. Le livre mentionne des formalisations Lean en 2026 (Qin–Liao–Khaitan–Chow, Liao, Zhang et al.) : **non vérifié par moi**, information rapportée par la source ; elles ne changent pas le statut. Pour le cadre commun du livre : [[Livre 00 Etat de l art et structures communes]].

## Voir aussi

- [[Livre PC2 Flot de Ricci et Perelman]] (suite directe)
- [[Livre F5 Groupes de Lie topologie et varietes]] ($\pi_1$, revêtements, $SU(2)=S^3$)
- [[Maths 07 Relativite et geometrie]], [[Maths 08 Groupes et algebres de Lie]]
- [[Livre NS2 Stokes Leray et solutions faibles]] (équation de la chaleur utilisée par le flot)
- [[Livre 00 Etat de l art et structures communes]], [[00 Index]]

> [!warning]- Erreurs corrigées dans les sources
> - **Aucune erreur mathématique** trouvée dans les ch. 23–24 après relecture complète des preuves (Koszul, tensorialité, Bianchi, formule conforme, théorème dim. 3, Bonnet–Myers) et vérification symbolique des tableaux de $\mathrm{Ric}$ et numérique de $I^*$.
> - Coquille typographique : « le cadre de la théorème~po:huit » (genre) ; sans conséquence.
> - Précision ajoutée : la preuve de Poincaré via géométrisation utilise aussi Moise (lissage) et $\pi_1(M\#N)=\pi_1(M)*\pi_1(N)$, tous deux admis ou renvoyés ; le tableau $\mathrm{Ric}$ de $\widetilde{SL_2(\mathbb R)}$ manque dans la source.
> - Les affirmations sur les formalisations Lean de 2026 et la « note de transparence » du ch. 23 sont des informations non vérifiables ici : signalées comme telles.
