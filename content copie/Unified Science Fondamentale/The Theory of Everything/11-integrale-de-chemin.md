---
title: "Intégrale de chemin et le problème de Df"
tags: [Science, quantique, mesure]
---

# 1. Construction heuristique

Trotter : $e^{-iHt/\hbar}=\lim_{N\to\infty}\big(e^{-iT\Delta t/\hbar}e^{-iV\Delta t/\hbar}\big)^N$, $\Delta t=t/N$. En insérant des identités :
$$K(x_f,x_i;t)=\lim_{N\to\infty}\Big(\frac{m}{2\pi i\hbar\Delta t}\Big)^{N/2}\int\prod_{k=1}^{N-1}dx_k\;e^{\frac i\hbar\sum_{k=0}^{N-1}\Delta t\big[\frac m2\big(\frac{x_{k+1}-x_k}{\Delta t}\big)^2-V(x_k)\big]}$$

et l’on **écrit** $\int\mathcal Dx\,e^{iS[x]/\hbar}$. La limite a un sens (sous hypothèses sur $V$) ; le symbole $\mathcal Dx$ pris **seul** n’en a pas.

# 2. Pourquoi $\mathcal Df$ n’existe pas

> [!success] Théorème
> Sur un espace de Banach séparable de dimension infinie, il n’y a pas de mesure borélienne invariante par translation, non nulle, finie sur les boules.

> [!info]- Preuve
> Par le lemme de Riesz, la boule de rayon $r$ contient une infinité de boules disjointes de rayon $r/8$. Invariantes par translation, elles ont même mesure $m$. La grande boule étant de mesure finie, $m=0$. Par séparabilité, l’espace est réunion dénombrable de ces petites boules : la mesure est nulle. $\qquad\blacksquare$

> [!warning] Et le poids $e^{iS/\hbar}$ ?
> La « mesure » complexe formelle aurait une variation totale infinie (Cameron, 1960) : on ne peut pas non plus définir le produit $e^{iS}\mathcal Df$ comme mesure.

# 3. Ce qui existe rigoureusement

- **Temps euclidien** $t=-i\tau$ : le terme cinétique et la « mesure » se combinent en la mesure de **Wiener**, portée par des chemins continus nulle part dérivables. Feynman–Kac :
$$(e^{-\tau H/\hbar}\psi)(x)=\mathbb E_x\Big[e^{-\frac1\hbar\int_0^\tau V(X_s)ds}\,\psi(X_\tau)\Big].$$
- **Champ libre** : mesure gaussienne de covariance $(-\Delta+m^2)^{-1}$ sur les distributions $\mathcal S'(\mathbb R^d)$ (Bochner–Minlos). Pour $d\ge2$, un champ typique n’est **pas une fonction**, donc $\phi^4$ n’est pas défini sans renormalisation.
- **Reconstruction** : les axiomes d’Osterwalder–Schrader ramènent à la théorie lorentzienne.
- **Intégrales oscillantes** (Albeverio, Høegh-Krohn) pour certaines classes de potentiels.

| modèle | statut |
|---|---|
| $\phi^4_2$, $\phi^4_3$ | construits (Glimm–Jaffe et al.) |
| $\phi^4_4$ | limite gaussienne pour le modèle réticulaire (Aizenman, Duminil-Copin, 2021) |
| Yang–Mills 4D | ouvert (problème du millénaire) |
| gravité | ouvert |

# 4. Définitions opérationnelles des physiciens

1. **Perturbative** : on *définit* l’intégrale par les moments gaussiens (Wick) et les diagrammes de Feynman.
2. **Réseau** : intégrale en dimension finie, puis limite continue.
3. **Déterminants** régularisés : $\det A:=e^{-\zeta_A'(0)}$, avec $\zeta_A(s)=\mathrm{tr}A^{-s}$.
4. **Berezin** pour les fermions : $\int d\bar\theta\,d\theta\,e^{-\bar\theta A\theta}=\det A$, pure algèbre en dimension finie.

> [!success] Phase stationnaire
> Quand $\hbar\to0$, les contributions dominantes vérifient $\delta S=0$ : on retrouve la mécanique classique, et les fluctuations redonnent [[10-mecanique-quantique|WKB]].
