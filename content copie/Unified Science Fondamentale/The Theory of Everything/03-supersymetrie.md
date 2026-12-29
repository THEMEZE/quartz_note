---
title: "Supersymétrie"
tags: [Science, supersymétrie]
---

# 1. Spineurs

$\{\gamma_a,\gamma_b\}=2\eta_{ab}$, $\gamma_{a_1\dots a_k}=\gamma_{[a_1}\cdots\gamma_{a_k]}$. Les $\Sigma_{ab}=\tfrac12\gamma_{ab}$ représentent $\mathfrak{so}(1,D-1)$ : c’est la représentation spinorielle de $\mathrm{Spin}(1,D-1)$.

> [!info]- Majorana et Weyl
> La matrice de conjugaison de charge $C$ vérifie en $D=4$ : $C^T=-C$, $\gamma_a^T=-C\gamma_aC^{-1}$. Un spineur de Majorana vérifie une condition de réalité, équivalente à $\bar\psi=\psi^TC$. En $D=4$, les matrices $C\gamma^a$ et $C\gamma^{ab}$ sont **symétriques**.
>
> | $D$ | plus petit spineur | composantes réelles |
> |---|---|---|
> | 4 | Majorana (ou Weyl) | 4 |
> | 10 | Majorana–Weyl | 16 |
> | 11 | Majorana | 32 |

# 2. Pourquoi la super-Poincaré ?

Coleman–Mandula : sous des hypothèses physiques naturelles sur la matrice $S$, une **algèbre de Lie** de symétries est Poincaré $\oplus$ symétries internes. Haag–Łopuszański–Sohnius : en autorisant une **superalgèbre**, on peut ajouter des supercharges de spin $1/2$.

En $D=4$, $N=1$ (notation de Weyl) :
$$\{Q_\alpha,\bar Q_{\dot\beta}\}=2\sigma^\mu_{\alpha\dot\beta}P_\mu,\quad\{Q,Q\}=\{\bar Q,\bar Q\}=0,\quad[P_\mu,Q_\alpha]=0,$$
et $Q$ est un spineur sous Lorentz.

> [!success] Conséquences
> 1. **Énergie positive** : $H=\tfrac14\sum_{\alpha}\{Q_\alpha,Q_\alpha^\dagger\}\ge0$.
> 2. Le vide est supersymétrique $\iff E_{\text{vide}}=0$.
> 3. $[P^2,Q]=0$ : partenaires de **même masse**. Comme on n’en observe pas, la SUSY, si elle existe, est brisée.
> 4. Dans un multiplet (avec $P\neq0$), autant d’états bosoniques que fermioniques.

> [!info]- Preuve de 4
> $\mathrm{Tr}\big[(-1)^F\{Q,Q^\dagger\}\big]=0$ par cyclicité, puisque $Q$ anticommute avec $(-1)^F$. Le membre de gauche est $\propto P\cdot\mathrm{Tr}(-1)^F$. $\qquad\blacksquare$

> [!info]- Multiplets sans masse, $N$ étendu
> Seule la moitié des $Q$ agit non trivialement : $N$ opérateurs d’annihilation-création, abaissant l’hélicité de $1/2$, d’où $2^N$ états. Pour $|h|\le1$ : $N\le4$. Pour $|h|\le2$ : $N\le8$, soit $32$ supercharges.

# 3. Superespace $\mathbb R^{4|4}$

Coordonnées $(x^\mu,\theta^\alpha,\bar\theta^{\dot\alpha})$ :
$$Q_\alpha=\partial_\alpha-i(\sigma^\mu\bar\theta)_\alpha\partial_\mu,\qquad D_\alpha=\partial_\alpha+i(\sigma^\mu\bar\theta)_\alpha\partial_\mu,$$
avec $\bar Q,\bar D$ par conjugaison, et $\{D,Q\}=\{D,\bar Q\}=0$.

> [!success] Superchamp chiral : $\bar D_{\dot\alpha}\Phi=0$
> Avec $y^\mu=x^\mu+i\theta\sigma^\mu\bar\theta$,
> $$\Phi=\phi(y)+\sqrt2\,\theta\psi(y)+\theta\theta\,F(y).$$
> Transformations :
> $$\delta\phi=\sqrt2\,\epsilon\psi,\quad\delta\psi=\sqrt2\,\epsilon F+i\sqrt2\,\sigma^\mu\bar\epsilon\,\partial_\mu\phi,\quad\delta F=i\sqrt2\,\bar\epsilon\bar\sigma^\mu\partial_\mu\psi.$$
> $F$ varie d’une dérivée totale : $\int d^4x\,F$ est invariant.

# 4. Modèle de Wess–Zumino

$$S=\int d^4x\,d^4\theta\,\Phi^\dagger\Phi+\Big[\int d^4x\,d^2\theta\,W(\Phi)+\text{h.c.}\Big].$$

En composantes :
$$\mathcal L=i\,\partial_\mu\bar\psi\bar\sigma^\mu\psi+\phi^*\Box\phi+F^*F+\Big[W'(\phi)F-\tfrac12W''(\phi)\,\psi\psi+\text{h.c.}\Big].$$

> [!info]- Élimination de l’auxiliaire
> $\delta S/\delta F^*=0$ donne $F=-\overline{W'(\phi)}$, d’où $V(\phi)=|W'(\phi)|^2\ge0$.

> [!success] Non-renormalisation
> Le superpotentiel $W$ n’est pas renormalisé perturbativement (supergraphes ; argument d’holomorphie de Seiberg). Les divergences quadratiques des masses scalaires se compensent entre bosons et fermions.
