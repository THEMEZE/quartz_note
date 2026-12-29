---
title: "Gravitation quantique"
tags: [Science, gravitation-quantique]
---

# 1. Le problème

$g_{\mu\nu}=\eta_{\mu\nu}+\kappa h_{\mu\nu}$ : on obtient un champ sans masse de spin 2. Mais $[G]=\text{masse}^{-2}$ : à l’énergie $E$, la boucle d’ordre $L$ est supprimée seulement par $(E^2/M_{Pl}^2)^L$, avec $M_{Pl}=G^{-1/2}\approx1{,}22\times10^{19}$ GeV.

> [!success] Ce qu’on sait
> - Une boucle, gravité pure : finie sur couche de masse ('t Hooft–Veltman, 1974). Elle diverge avec de la matière.
> - Deux boucles : divergence non nulle (Goroff–Sagnotti, 1985 ; van de Ven, 1992),
> $$\Gamma_{\text{div}}=\frac{209}{2880\,(4\pi)^4}\frac{\kappa^2}{4\epsilon}\int\sqrt{-g}\;C_{\mu\nu}{}^{\rho\sigma}C_{\rho\sigma}{}^{\lambda\tau}C_{\lambda\tau}{}^{\mu\nu}\quad(\kappa^2=32\pi G),$$
> la normalisation dépendant des conventions de régularisation.

> [!info]- Pourquoi la première boucle est spéciale
> Les contre-termes possibles sont $R^2$, $R_{\mu\nu}R^{\mu\nu}$, $R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}$. Les deux premiers s’annulent sur couche ; le troisième se ramène aux deux autres par Gauss–Bonnet, à un terme topologique près.

> [!warning] « Non renormalisable » ne veut pas dire « inutilisable »
> Comme **théorie effective** (Donoghue, 1994), la gravité quantique prédit à basse énergie, par exemple des corrections au potentiel newtonien. Il manque la complétion ultraviolette.

> [!info]- Et la supergravité ?
> La SUSY repousse les divergences. $N=8$, $D=4$ est finie dans tous les calculs explicites effectués à ce jour ; sa finitude à tous les ordres n’est pas établie.

# 2. La proposition des cordes

Action de Polyakov :
$$S=-\frac1{4\pi\alpha'}\int d^2\sigma\sqrt{-h}\,h^{ab}\partial_aX^\mu\partial_bX^\nu g_{\mu\nu}(X).$$

Le spectre de la corde fermée contient un état sans masse de spin 2 : le **graviton**.

> [!success] Dimension critique
> L’anomalie de Weyl s’annule si la charge centrale totale est nulle. Bosonique : $D-26=0$. Supercorde : $\tfrac32D-15=0$, donc $D=10$.

> [!info]- Einstein sort de la corde
> L’invariance conforme impose la nullité des fonctions bêta. Au premier ordre en $\alpha'$ :
> $$R_{\mu\nu}+2\nabla_\mu\nabla_\nu\Phi-\tfrac14H_{\mu\rho\sigma}H_\nu{}^{\rho\sigma}=0,\qquad H=dB.$$

# 3. Trous noirs et holographie

$$S_{BH}=\frac{A}{4G\hbar}.$$

- Strominger–Vafa (1996) : comptage microscopique exact de cette entropie pour certains trous noirs supersymétriques.
- AdS/CFT (Maldacena, 1997) : cordes IIB sur AdS$_5\times S^5$ $\leftrightarrow$ $\mathcal N=4$ super-Yang–Mills $SU(N)$ en $4D$. C’est une **conjecture**, très largement testée.
- Ryu–Takayanagi : $S_{\text{intrication}}=\dfrac{\text{aire}(\gamma_{\min})}{4G}$.
- Depuis 2019, les « îles » reproduisent la courbe de Page dans des modèles contrôlés.

# 4. Autres approches

| approche | idée | point ouvert |
|---|---|---|
| Gravité quantique à boucles | variables d’Ashtekar, réseaux de spins, aires discrètes | limite semi-classique, dynamique |
| Sûreté asymptotique | point fixe UV non gaussien (Weinberg) | contrôle des troncatures |
| Triangulations dynamiques causales | somme sur géométries discrétisées | limite continue |

> [!warning] Aucune de ces approches n’est validée par l’expérience.
