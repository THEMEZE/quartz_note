---
title: "Poincaré, représentations et spins"
tags: [Science, symétrie, représentations]
---

> [!info] Vidéo associée
> Antoine Bourget, chaîne Scientia Egregia, [Symétries, groupes et représentations dans l’espace-temps](https://www.youtube.com/watch?v=TNxd5_51siA). Le tableau du §2 suit sa capture d’écran ; les compléments sont les miens.

> [!info]- Repères dans la vidéo (d’après le résumé, non vérifiés)
> | temps | sujet |
> |---|---|
> | 10:28, 34:45, 45:48 | symétries de l’espace-temps, Galilée et Poincaré |
> | 51:40 à 1:04:04 | groupes finis, représentations irréductibles, caractères |
> | 1:31:10 à 2:16:35 | groupes continus, algèbres de Lie, Casimirs, spin |
> | 2:23:23 à 3:23:46 | Lorentz, Poincaré, particules et champs, limites |

> [!example]- Échauffement : tables de caractères
> $\mathbb Z_2=\{1,g\}$ :
> | | $1$ | $g$ |
> |---|---|---|
> | triviale | 1 | 1 |
> | signe | 1 | $-1$ |
>
> $S_3$ (exemple ajouté) :
> | | $e$ | 3 transpositions | 2 cycles d’ordre 3 |
> |---|---|---|---|
> | triviale | 1 | 1 | 1 |
> | signature | 1 | $-1$ | 1 |
> | standard | 2 | 0 | $-1$ |
>
> Dans les deux cas $\sum(\dim)^2=|G|$.

# 1. Le groupe

$x'^\mu=\Lambda^\mu{}_\nu x^\nu+a^\mu$, $\Lambda^T\eta\Lambda=\eta$ : $ISO(1,3)=\mathbb R^{1,3}\rtimes O(1,3)$, dimension $10$.
$$[J,J]\sim J,\quad[J_{ab},P_c]=\eta_{bc}P_a-\eta_{ac}P_b,\quad[P_a,P_b]=0.$$

| générateurs | nombre | charge de Noether |
|---|---|---|
| translation du temps | 1 | énergie |
| translations d’espace | 3 | impulsion |
| rotations | 3 | moment angulaire |
| boosts | 3 | mouvement du centre d’énergie |

# 2. Représentations de Lorentz (champs)

Avec $J_i$ (rotations) et $K_i$ (boosts) :
$$[J_i,J_j]=i\epsilon_{ijk}J_k,\qquad[J_i,K_j]=i\epsilon_{ijk}K_k,\qquad[K_i,K_j]=-i\epsilon_{ijk}J_k.$$

> [!success] Lorentz complexifié $=$ deux copies de $\mathfrak{su}(2)$
> $$N^\pm_i=\tfrac12(J_i\pm iK_i),\qquad[N^\pm_i,N^\pm_j]=i\epsilon_{ijk}N^\pm_k,\qquad[N^+_i,N^-_j]=0.$$

> [!info]- Preuve
> $[J_i+iK_i,J_j+iK_j]=2i\epsilon_{ijk}J_k-2\epsilon_{ijk}K_k=2i\epsilon_{ijk}(J_k+iK_k)$.
> $[J_i+iK_i,J_j-iK_j]=i\epsilon_{ijk}J_k+\epsilon_{ijk}K_k-\epsilon_{ijk}K_k-i\epsilon_{ijk}J_k=0$. Le cas $N^-$ est identique. $\qquad\blacksquare$

Une représentation irréductible de dimension finie est donc un couple $(j_1,j_2)$, de dimension $(2j_1+1)(2j_2+1)$. Comme $\mathbf J=\mathbf N^++\mathbf N^-$, Clebsch–Gordan donne les spins $|j_1-j_2|,\dots,j_1+j_2$.

## Le tableau $(j_1,j_2)$

$j_1$ en colonnes, $j_2$ en lignes ; la dimension est entre parenthèses.

| $j_2\backslash j_1$ | $0$ | $\frac12$ | $1$ | $\frac32$ |
|---|---|---|---|---|
| $0$ | scalaire, Higgs (1) | Weyl **droit** (2) | 2-forme autoduale (3) | courbure du gravitino (4) |
| $\frac12$ | Weyl **gauche** (2) | vecteur $A_\mu$ : $\gamma$, $W$, $Z$ (4) | vecteur-spineur (6) | spin élevé (8) |
| $1$ | 2-forme anti-autoduale (3) | vecteur-spineur (6) | symétrique sans trace : graviton (9) | spin élevé (12) |
| $\frac32$ | courbure du gravitino (4) | spin élevé (8) | spin élevé (12) | spin élevé (16) |

> [!info]- Les « ? » de la vidéo
> - $(1,\frac12)\oplus(\frac12,1)$ : le **gravitino** de Rarita–Schwinger, présent en supersymétrie locale ([[04-supergravite]]).
> - $(\frac32,0)\oplus(0,\frac32)$ : sa courbure (le « Susy » de la case).
> - « Spin élevé » : aucune particule élémentaire connue.

> [!warning]- Précisions de lecture
> - **Gauche et droit** sont une convention : certains livres (Wess–Bagger) appellent gauche $(\frac12,0)$.
> - L’électron et les quarks sont des spineurs de Dirac $(\frac12,0)\oplus(0,\frac12)$ : les **deux** chiralités ([[19-equation-de-dirac]]).
> - Le champ électromagnétique réel $F_{\mu\nu}$ est $(1,0)\oplus(0,1)$, de dimension $3+3=6$.
> - Les neutrinos ne sont des Weyl gauches que si l’on néglige leur masse.
> - $(\frac12,\frac12)$ contient les spins $1$ **et** $0$ ; $(1,1)$ les spins $2,1,0$. Des contraintes ou la jauge éliminent les spins en trop.

> [!success] Pourquoi la jauge est obligatoire (Weinberg, 1964)
> Un champ covariant $(j_1,j_2)$ ne crée une particule **sans masse** que d’hélicité $\pm(j_1-j_2)$, le signe dépendant de la convention. Ainsi $A_\mu$, de type $(\frac12,\frac12)$, ne peut pas être un vrai vecteur pour le photon $h=\pm1$ : il ne se transforme comme un vecteur **qu’à une transformation de jauge près**. Même chose pour $h_{\mu\nu}$ et le graviton.

> [!warning] Les représentations de dimension finie de Lorentz ne sont pas unitaires
> Les champs les portent ; les **particules** portent les représentations unitaires (de dimension infinie) de Poincaré.

# 3. Particules : Wigner (1939)

Casimirs : $P^2=-m^2$ et $W^2=m^2s(s+1)$, avec $W^\mu=\frac12\epsilon^{\mu\nu\rho\sigma}J_{\nu\rho}P_\sigma$ (générateurs hermitiens).

| orbite | impulsion type | petit groupe | états |
|---|---|---|---|
| massive $m>0$ | $(m,0,0,0)$ | $SO(3)\to SU(2)$ | spin $s$, $2s+1$ états |
| sans masse | $(E,0,0,E)$ | $ISO(2)$ | hélicité $h$ (et $-h$ avec CPT) |
| vide | $0$ | $SO(1,3)$ | invariant |
| tachyonique | $(0,0,0,m)$ | $SO(1,2)$ | pathologique |

> [!info]- Pourquoi des spins demi-entiers ?
> Les états sont des **rayons** : on utilise le revêtement $SL(2,\mathbb C)$. Une rotation de $2\pi$ donne $(-1)^{2s}$. Les représentations « à spin continu » sans masse existent mathématiquement et ne sont pas observées.

# 4. Tableau par spin

| spin | statistique | champ | exemples | ddl (sans masse / massif) |
|---|---|---|---|---|
| 0 | boson | $\phi$ | Higgs | 1 / 1 |
| 1/2 | fermion | $\psi$ | quarks, leptons | 2 hélicités / 2 (×antiparticule si Dirac) |
| 1 | boson | $A_\mu$ | $\gamma$, $g$ ; $W,Z$ | 2 / 3 |
| 3/2 | fermion | $\psi_\mu$ | gravitino (hypothétique) | 2 / 4 |
| 2 | boson | $h_{\mu\nu}$ | graviton (non détecté) | 2 / 5 |

> [!warning] Au-delà
> Weinberg–Witten et les théorèmes de Weinberg interdisent, sous leurs hypothèses, des interactions à longue portée cohérentes pour des particules sans masse de spin $>2$.

> [!info]- Symétries discrètes
> $P$, $T$, $C$ ; les interactions faibles violent $P$ et $CP$ ; $CPT$ est un théorème des QFT locales invariantes de Lorentz.

# 5. En $D$ dimensions

| | petit groupe | graviton | $p$-forme |
|---|---|---|---|
| sans masse | $SO(D-2)$ | $\frac{D(D-3)}2$ | $\binom{D-2}p$ |
| massif | $SO(D-1)$ | $\frac{D(D-1)}2-1$ | $\binom{D-1}p$ |

À $D=11$ : $44$ et $84$, voir [[06-theorie-M]].
