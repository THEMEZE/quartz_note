---
title: "Poincaré, représentations et spins"
tags: [Science, symétrie, représentations]
---

> [!info] Vidéo associée
> ScienceEgregia, [Symétries, groupes et représentations dans l’espace-temps](https://www.youtube.com/watch?v=TNxd5_51siA). Les tableaux ci-dessous sont construits à partir de la classification de Wigner, **pas recopiés de la vidéo**.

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

$\mathfrak{so}(1,3)_{\mathbb C}\simeq\mathfrak{sl}_2\oplus\mathfrak{sl}_2$ : on étiquette par $(j_1,j_2)$, de dimension $(2j_1+1)(2j_2+1)$.

| $(j_1,j_2)$ | dim. | objet | spins contenus |
|---|---|---|---|
| $(0,0)$ | 1 | scalaire | 0 |
| $(\frac12,0)$, $(0,\frac12)$ | 2 | Weyl gauche, droit | 1/2 |
| $(\frac12,0)\oplus(0,\frac12)$ | 4 | Dirac, Majorana | 1/2 |
| $(\frac12,\frac12)$ | 4 | vecteur $A_\mu$ | 1, 0 |
| $(1,0)\oplus(0,1)$ | 6 | $F_{\mu\nu}$ | 1 |
| $(1,\frac12)\oplus(\frac12,1)$ | 12 | Rarita–Schwinger (contraint) | 3/2, 1/2 |
| $(1,1)$ | 9 | symétrique sans trace $h_{\mu\nu}$ | 2, 1, 0 |

> [!warning] Les représentations de dimension finie de Lorentz ne sont pas unitaires
> Les champs les portent ; les **particules** portent les représentations unitaires (de dimension infinie) de Poincaré. Les équations d’onde et la jauge éliminent les composantes en trop.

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
