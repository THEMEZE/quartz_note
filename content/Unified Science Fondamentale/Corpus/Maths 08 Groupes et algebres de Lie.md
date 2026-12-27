---
title: "Maths 08 : Groupes et algèbres de Lie"
tags: [maths, groupes-de-lie, su2, so3, clebsch-gordan, young, su3, fock, susy, errata]
---

# Groupes et algèbres de Lie : $SO(3)$, $SU(2)$, $SU(3)$, Fock, SUSY

> [!abstract] En bref
> Symétrie $\Rightarrow$ charges conservées et dégénérescences ; $SU(2)\to SO(3)$ revêtement double ; représentations $D^j$, Clebsch–Gordan par comptage de poids ; tableaux de Young et formule des équerres pour $SU(N)$ ; $SU(3)$ (Gell-Mann, Casimirs, multiplets) ; opérateurs de création/annihilation (CCR/CAR, Jordan–Wigner) ; mécanique quantique supersymétrique (appariement, indice de Witten).
> Tout ce qui est numérique a été revérifié (scripts de la source relancés + scripts propres). **Corrections** : « état stationnaire = fonction de $H$ » (faux), tenseur Fock fermionique sans chaînes de Jordan–Wigner, représentations de Poincaré (revêtement), précisions sur $SU(3)$ de saveur approchée.

## 1. Symétrie, générateurs, conservation

Groupe de Lie matriciel : sous-groupe fermé de $GL_n(\mathbb C)$ ; algèbre $\mathfrak g=\{X:e^{tX}\in G\ \forall t\}$, stable par $[X,Y]=XY-YX$ (car $e^{tX}e^{tY}e^{-tX}e^{-tY}=e^{t^2[X,Y]+O(t^3)}$). Exemples : $\mathfrak{su}(2)=\{X^*=-X,\ \mathrm{tr}X=0\}$, $\mathfrak{so}(3)$ (antisymétriques), $\mathfrak{su}(3)$. Une représentation unitaire $U$ donne des observables $J_a=i\,\mathrm dU(X_a)$ avec $[J_a,J_b]=i f_{ab}{}^cJ_c$.

> [!success] Symétrie $\Rightarrow$ conservation et dégénérescence
> Si $U(g)H=HU(g)$ pour tout $g$ : (i) $[J_a,H]=0$, donc $\frac{\mathrm d}{\mathrm dt}\langle J_a\rangle=\frac i\hbar\langle[H,J_a]\rangle=0$ ; (ii) chaque sous-espace propre de $H$ est stable, porte une représentation de $G$ ; si elle est irréductible de dimension $d$, le niveau est (au moins) $d$ fois dégénéré.

Cadre opératoriel (commutation forte, diagonalisation simultanée) : [[Maths 02 Operateurs et theorie spectrale]] ; $SU(2)$ comme rotation de l'espace des phases et oscillateur : [[Maths 05 Fourier et mecanique quantique]].

## 2. $SU(2)$ et $SO(3)$

> [!success] Théorème (revêtement)
> Pour $U\in SU(2)$, $\rho(U)\in GL(\mathbb R^3)$ défini par $(\rho(U)\mathbf x)\cdot\sigma=U(\mathbf x\cdot\sigma)U^*$ est dans $SO(3)$ ; $\rho$ est un morphisme **surjectif** de noyau $\{\pm\mathbf 1\}$. $SU(2)\simeq S^3$ étant simplement connexe, c'est le revêtement universel à deux feuillets. Si $U=e^{-i\frac\theta2\hat n\cdot\sigma}$, $\rho(U)$ est la rotation d'angle $\theta$ autour de $\hat n$.

*Preuve* : $\mathbf x\cdot\sigma$ décrit les hermitiennes de trace nulle et $\det(\mathbf x\cdot\sigma)=-|\mathbf x|^2$ est conservé : $\rho(U)\in O(3)$ ; $SU(2)$ connexe et $\det$ continu à valeurs $\pm1$, égal à $1$ en $\mathbf 1$ : $\rho(U)\in SO(3)$. Noyau : $U$ commute avec $\sigma_{1,2,3}$, donc avec $\mathrm{Mat}_2(\mathbb C)$, donc $U=\lambda\mathbf 1$, $\lambda^2=1$. Surjectivité : $e^{-i\frac\theta2\sigma_3}\sigma_1e^{i\frac\theta2\sigma_3}=\cos\theta\,\sigma_1+\sin\theta\,\sigma_2$ (rotation d'angle $\theta$ ; l'angle moitié vient de $[\hat n\cdot\sigma,\mathbf x\cdot\sigma]=2i(\hat n\times\mathbf x)\cdot\sigma$) et les rotations autour des axes engendrent $SO(3)$.

**Spin** : un état est un rayon, donc les représentations physiques de $SO(3)$ sont les représentations projectives, i.e. celles de $SU(2)$ : $j$ entier ou demi-entier. Spin $\frac12$ : $\mathbb C^2$, $S_i=\frac\hbar2\sigma_i$ ; rotation de $2\pi$ : $e^{-i\pi\hat n\cdot\sigma}=-\mathbf 1$ (signe des fermions). Algèbre : $[J_i,J_j]=i\varepsilon_{ijk}J_k$.

> [!success] Représentations irréductibles de $\mathfrak{su}(2)$
> En dimension finie, à équivalence près : $D^j$, $j\in\{0,\frac12,1,\dots\}$, $\dim=2j+1$, base $|j,m\rangle$ :
> $$J_3|j,m\rangle=m|j,m\rangle,\quad J_\pm|j,m\rangle=\sqrt{j(j+1)-m(m\pm1)}\,|j,m\pm1\rangle,\quad \mathbf J^2=j(j+1).$$
> Seules les $j$ entières sont des représentations de $SO(3)$.

*Preuve* : $J_\pm=J_1\pm iJ_2$, $[J_3,J_\pm]=\pm J_\pm$, $[J_+,J_-]=2J_3$. Vecteur de plus haut poids $J_+|j,j\rangle=0$, $\mathbf J^2=J_-J_++J_3^2+J_3=j(j+1)$ ; $|j,m\rangle\propto J_-^{j-m}|j,j\rangle$ ; $\|J_-|j,m\rangle\|^2=(j+m)(j-m+1)$ s'annule en $m=-j$, la chaîne s'arrête ssi $2j\in\mathbb N$.

> [!example]- Exemples
> $\frac12\otimes\frac12=0\oplus1$ : singulet $\frac1{\sqrt2}(\uparrow\downarrow-\downarrow\uparrow)$, triplet $\uparrow\uparrow,\ \frac1{\sqrt2}(\uparrow\downarrow+\downarrow\uparrow),\ \downarrow\downarrow$. Isospin : le triplet $(\pi^+,\pi^0,\pi^-)$ est $D^1$ de $SU(2)_{\rm isospin}$ ; le champ complexe $\phi=(\phi_1+i\phi_2)/\sqrt2$ décrit $\pi^\pm$ (symétrie $U(1)\subset SU(2)$). Harmoniques sphériques : $D^\ell$ de $SO(3)$ ; voir [[Maths 07 Relativite et geometrie]] pour le laplacien sur $S^2$.

## 3. Clebsch–Gordan

> [!success] Théorème
> $D^{j_1}\otimes D^{j_2}\simeq\bigoplus_{J=|j_1-j_2|}^{j_1+j_2}D^J$ (sans multiplicité), et $|J,M\rangle=\sum_{m_1+m_2=M}\langle j_1m_1j_2m_2|JM\rangle|j_1m_1\rangle|j_2m_2\rangle$ (coefficients réels, convention de Condon–Shortley).

*Preuve (poids)* : caractère $\chi_j(\theta)=\sum_{m=-j}^je^{-im\theta}$ ; $\chi_{j_1}\chi_{j_2}=\sum_MN(M)e^{-iM\theta}$, $N(M)=\#\{m_1+m_2=M\}$. Pour $j_1\ge j_2$, $M\ge0$ : $N(M)=2j_2+1$ si $M\le j_1-j_2$, $N(M)=j_1+j_2-M+1$ ensuite ; donc $N(M)-N(M+1)=1$ pour $j_1-j_2\le M\le j_1+j_2$ et $0$ sinon. Multiplicité de $D^J$ $=N(J)-N(J+1)$ (on retire les plus hauts poids). Égalité des caractères $\Rightarrow$ isomorphisme (réductibilité complète : groupe compact). Vérifié numériquement : $\frac12\otimes1$ et $1\otimes1$ (erreur $<10^{-15}$).

## 4. Tableaux de Young et $SU(N)$

Partition $\lambda=(\lambda_1\ge\lambda_2\ge\cdots)$ de $n$ ; contenu $c(i,j)=j-i$ ; équerre $h(i,j)$ = (cases à droite) + (cases dessous) + 1.

> [!success] Formule des équerres
> $\dim S_\lambda(\mathbb C^N)=\prod_{(i,j)\in\lambda}\dfrac{N+c(i,j)}{h(i,j)}$. Une colonne de hauteur $N$ est triviale (déterminant) ; le conjugué s'obtient par complément dans le rectangle à $N$ lignes. (Preuve : Weyl / Schur–Weyl, Fulton–Harris ; **admise**, vérifiée numériquement pour $N=2,3,4$.)

| $\lambda$ | $(1)$ | $(2)$ | $(1,1)$ | $(3)$ | $(2,1)$ | $(1,1,1)$ |
|---|---|---|---|---|---|---|
| $SU(3)$ | $\mathbf3$ | $\mathbf6$ | $\bar{\mathbf3}$ | $\mathbf{10}$ | $\mathbf8$ | $\mathbf1$ |
| $SU(2)$ | $\mathbf2$ | $\mathbf3$ | $\mathbf1$ | $\mathbf4$ | $\mathbf2$ | – |

Décompositions ($N=3$) : $\mathbf3\otimes\bar{\mathbf3}=\mathbf1\oplus\mathbf8$ ; $\mathbf3\otimes\mathbf3=\mathbf6\oplus\bar{\mathbf3}$ ; $\mathbf3^{\otimes3}=(3)\oplus2(2,1)\oplus(1,1,1)=\mathbf{10}\oplus\mathbf8\oplus\mathbf8\oplus\mathbf1$ ($27=10+8+8+1$ ; la source écrit l'ordre inverse, même somme).

> [!info]- Exemple de calcul : $(2,1)$ pour $SU(3)$
> Contenus $0,1,-1$ : numérateur $3\cdot4\cdot2=24$ ; équerres $3,1,1$ : $24/3=8$. Pour $(3)$ : $\frac{3\cdot4\cdot5}{3\cdot2\cdot1}=10$. Pour $(2)$ : $\frac{3\cdot4}{2\cdot1}=6$.

## 5. $SU(3)$

Générateurs $T^a=\lambda^a/2$ (Gell-Mann, hermitiennes, $\mathrm{tr}\lambda^a\lambda^b=2\delta^{ab}$), $[T^a,T^b]=if^{abc}T^c$ :
$f^{123}=1$, $f^{147}=-f^{156}=f^{246}=f^{257}=f^{345}=-f^{367}=\frac12$, $f^{458}=f^{678}=\frac{\sqrt3}2$ (vérifié par $f^{abc}=-2i\,\mathrm{tr}(T^a[T^b,T^c])$). Rang $2$ (sous-algèbre de Cartan $T^3,T^8$). Casimir : $C_2(\mathbf3)=\frac43$, adjointe $f^{acd}f^{bcd}=3\delta^{ab}$.

$$C_2(\lambda)=\tfrac12\Big(nN-\tfrac{n^2}N+\sum_i\lambda_i^2-\sum_j\lambda_j'^2\Big)\ \Rightarrow\ C_2(\mathbf3)=\tfrac43,\ C_2(\mathbf8)=3,\ C_2(\mathbf6)=\tfrac{10}3,\ C_2(\mathbf{10})=6$$
(formule et valeurs vérifiées numériquement ; $\lambda'$ partition transposée, $n=|\lambda|$).

Physique : quarks $u,d,s$ en $\mathbf3$ ; mésons $\mathbf1\oplus\mathbf8$, baryons $\mathbf1\oplus\mathbf8\oplus\mathbf8\oplus\mathbf{10}$ (octet, décuplet). **La saveur $SU(3)$ n'est qu'approchée** (les masses $m_s\neq m_{u,d}$ la brisent) ; la **couleur** $SU(3)$ est exacte, symétrie de jauge ([[QFT 08 Jauge Higgs et Weinberg-Salam]], [[Livre YM1 Champs de jauge et instantons]]).

> [!example]- Produit $\mathbf8\otimes\mathbf8$ (hors source, comptage de dimensions seulement)
> $\mathbf8\otimes\mathbf8=\mathbf1\oplus\mathbf8_S\oplus\mathbf8_A\oplus\mathbf{10}\oplus\overline{\mathbf{10}}\oplus\mathbf{27}$ ($64=1+8+8+10+10+27$). Dimension vérifiée ; décomposition citée de mémoire (non revérifiée par caractères).

**Jauge** : invariance locale $\phi\to e^{i\alpha(x)}\phi$ exige $D_\mu=\partial_\mu+ieA_\mu$, $A_\mu\to A_\mu-\frac1e\partial_\mu\alpha$ ; non abélien $D_\mu=\partial_\mu+igA^a_\mu T^a$, $F^a_{\mu\nu}=\partial_\mu A^a_\nu-\partial_\nu A^a_\mu-gf^{abc}A^b_\mu A^c_\nu$ (convention vérifiée par $[D_\mu,D_\nu]=igF^a_{\mu\nu}T^a$). Théorème de Noether $U(1)$ : $j^\mu=i(\bar\phi\partial^\mu\phi-\phi\partial^\mu\bar\phi)$, $\partial_\mu j^\mu=0$.

**Particules** (énoncé admis, Wigner) : les particules sont les représentations unitaires irréductibles **à énergie positive du revêtement universel du groupe de Poincaré** ($ISL(2,\mathbb C)$) : masse et spin (hélicité si $m=0$). Voir [[QFT 06 Champ de Dirac]], [[QFT 07 Matrice S et diffusion]].

## 6. Création et annihilation

- **Bosons** : $[a,a^\dagger]=1$, $N=a^\dagger a$, spectre $\mathbb N$ ; Fock $\ell^2(\mathbb N)$. Oscillateur : [[Maths 05 Fourier et mecanique quantique]], [[QFT 02 Oscillateur et phonons]].
- **Fermions** : $\{c,c^\dagger\}=1$, $c^2=0$ ; $n=c^\dagger c$ vérifie $n^2=c^\dagger(1-c^\dagger c)c=n$, spectre $\{0,1\}$, Fock de dimension $2$.
- $N$ modes : $\bigotimes\mathbb C^2$ (fermions) ou $\bigotimes\ell^2$ (bosons) **comme espaces de Hilbert**. Pour les fermions, il faut des **chaînes de Jordan–Wigner** : $c_k=Z^{\otimes(k-1)}\otimes\sigma_-\otimes\mathbf 1^{\otimes(N-k)}$ pour avoir $\{c_i,c_j\}=0$, $\{c_i,c_j^\dagger\}=\delta_{ij}$. Vérifié numériquement ($N=2$) : sans la chaîne $\{c_1,c_2\}\neq0$ (norme $2$), avec elle $0$.
- Champ libre : $\phi=\sum_{\mathbf k}\frac1{\sqrt{2\omega_kV}}(a_ke^{-i\omega_kt+i\mathbf k\cdot\mathbf x}+\mathrm{h.c.})$, $H=\sum\omega_k(a^\dagger_ka_k+\frac12)$ ; énergie du vide divergente (renormalisation) et vides inéquivalents en dimension infinie (Stone–von Neumann n'a plus lieu) : [[QFT 03 Ligne continue et champ scalaire]], [[QFT 04 Espace de Fock CCR CAR]], [[QFT 09 Ponts phonons Bogoliubov et Lieb-Liniger]].

## 7. Supersymétrie en bref

Superalgèbre de Lie : $\mathfrak g=\mathfrak g_0\oplus\mathfrak g_1$, commutateur sauf sur $\mathfrak g_1\times\mathfrak g_1$ (anticommutateur). Superalgèbre de Poincaré : $\{Q_\alpha,\bar Q_{\dot\beta}\}=2\sigma^\mu_{\alpha\dot\beta}P_\mu$ : le carré d'une supersymétrie est une translation.

> [!success] Mécanique quantique supersymétrique
> $\mathcal H=\mathcal H_B\oplus\mathcal H_F$, $Q:\mathcal H_B\to\mathcal H_F$, $Q|_{\mathcal H_F}=0$ ($Q^2=0$), $H=\{Q,Q^*\}$. Alors (i) $H\ge0$ ; (ii) $[H,Q]=[H,Q^*]=0$ ; (iii) tout niveau $E>0$ est apparié : $Q:\ker(H-E)\cap\mathcal H_B\to\ker(H-E)\cap\mathcal H_F$ est un isomorphisme ; (iv) $E=0\iff Q\psi=Q^*\psi=0$ ; indice de Witten $\mathrm{tr}(-1)^Fe^{-\beta H}=\dim\ker H_B-\dim\ker H_F$ indépendant de $\beta$ (si multiplicités finies et trace définie).

*Preuve* : (i) $\langle\psi,H\psi\rangle=\|Q\psi\|^2+\|Q^*\psi\|^2$. (ii) $HQ=QQ^*Q=QH$ car $Q^2=0$. (iii) $H|_B=Q^*Q$, $H|_F=QQ^*$ ; si $H\psi=E\psi$, $\|Q\psi\|^2=E\|\psi\|^2\ne0$, $Q\psi$ est d'énergie $E$ et $Q^*Q\psi=E\psi$ donne l'inverse. (iv) par (i). Index : les niveaux $E>0$ contribuent $e^{-\beta E}(\dim_B-\dim_F)=0$.

> [!example]- Oscillateur supersymétrique (vérifié)
> $\mathcal H=L^2(\mathbb R)\otimes\mathbb C^2$, $Q=a\otimes\sigma_+$ ($Q^2=0$), $H=\mathrm{diag}(N+1,N)$ : spectre $\{0,1,1,2,2,\dots\}$, fondamental d'énergie $0$ (composante « bosonique », $n=0$), niveaux $E>0$ doubles. Numérique avec troncature $N_{\max}$ : on obtient $0,0,1,1,2,2,\dots$ ; le second $0$ est un **artefact de troncature** (haut du spectre, $a a^\dagger$ tronqué) et non un état supplémentaire (vérifié sur la diagonale de $H$). Les énergies de point zéro $\pm\frac12\omega$ se compensent : mécanisme d'annulation de l'énergie du vide.

> [!question]- Piste : supergravité, cordes, théorie M (situation, non démontré)
> - **Supergravité** : SUSY locale $\Rightarrow$ graviton (spin 2) + gravitino ($\frac32$) ; en $D=11$ : $g_{MN}$, gravitino de Majorana, 3-forme $C_{MNP}$.
> - **Cordes** : $S=-T\int\sqrt{-\det(\partial_aX\cdot\partial_bX)}\,\mathrm d^2\sigma$ ; en jauge conforme $(\partial_\tau^2-\partial_\sigma^2)X^\mu=0$ : la corde vibrante, modes = oscillateurs ; ouvertes (Dirichlet/Neumann) et fermées (périodiques) = trois domaines de $-\mathrm d^2/\mathrm dx^2$ ([[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]], [[Maths 02 Operateurs et theorie spectrale]]). Cohérence : $D=26$ (bosonique), $D=10$ (supercordes) — admis.
> - **Compactification** sur un cercle de rayon $R$ : $m_n=|n|/R$ (spectre du laplacien, [[Maths 07 Relativite et geometrie]]) ; dualité T $R\leftrightarrow\alpha'/R$. **Théorie M** : $D=11$, basse énergie = supergravité 11D. Tout ceci : références Polchinski, Freedman–Van Proeyen, non revérifié.

## Voir aussi

[[Maths 07 Relativite et geometrie]] · [[Maths 09 Physique statistique et dictionnaire]] · [[Maths 05 Fourier et mecanique quantique]] · [[Livre F5 Groupes de Lie topologie et varietes]] · [[QFT 04 Espace de Fock CCR CAR]] · [[QFT 08 Jauge Higgs et Weinberg-Salam]] · [[00 Index]]

> [!warning]- Erreurs corrigées dans les sources
> 1. **« Un état stationnaire est une fonction de $H$ qui commute avec $H$ »** (chapitre statistique) : être stationnaire $\iff[\rho,H]=0$, ce qui **n'implique pas** $\rho=f(H)$ (niveaux dégénérés, autres charges conservées $J_a$ : $\rho\propto e^{-\beta H+\mu J_3}$). Corrigé dans [[Maths 09 Physique statistique et dictionnaire]].
> 2. **Fock fermionique** : « $\bigotimes\mathbb C^2$ … l'antisymétrie découle de $\{c_i,c_j^\dagger\}=\delta_{ij}$ » est incomplet : l'isomorphisme d'espaces ne donne pas les opérateurs ; il faut Jordan–Wigner et la relation $\{c_i,c_j\}=0$ (vérifié).
> 3. **Wigner** : « représentations du groupe de Poincaré » $\to$ de son **revêtement universel**, à énergie positive (sinon pas de spin $\frac12$).
> 4. **« $SU(3)$ de saveur »** présentée à côté de la couleur : la saveur est une symétrie **approchée** ; seule la couleur est exacte.
> 5. Ordre de $3^{\otimes3}$ : somme identique ($1+8+8+10$), pas d'erreur de fond. Corollaire « $\ell$ entier et $j$ demi-entier » : formulation confuse (les représentations de $SU(2)$ sont $j\in\frac12\mathbb N$, dont $SO(3)$ n'utilise que $j\in\mathbb N$).
> 6. Mineur : la source dit que $S_\lambda\subset(\mathbb C^N)^{\otimes n}$ est « partie associée par le foncteur de Schur » sans hypothèse $\ell(\lambda)\le N$ (sinon $S_\lambda=0$).
> Vérifié sans erreur : revêtement $SU(2)\to SO(3)$ ($\rho\in SO(3)$ à $10^{-15}$, $\rho(-U)=\rho(U)$), caractères de Clebsch–Gordan, équerres, constantes de structure, Casimirs, théorème SUSY-QM, convention de $F^a_{\mu\nu}$.
