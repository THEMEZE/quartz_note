---
title: "Renormalisation"
type: chapitre
domaine: "Théories des champs"
niveau: 5
niveau_label: "Doctorat"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Théorie quantique des champs]]"
related: []
sources: []
paths: []
tags:
  - encyclopedie
  - chapitre
---

# Renormalisation

> [!abstract] Groupe de renormalisation, théories effectives
> **Théories des champs** · niveau 5 (Doctorat) · statut : rédigé (à relire)

## Prérequis

- [[Théorie quantique des champs]] (n5)

## 1. Idée
On change l'échelle d'observation ; les paramètres effectifs changent : $\beta(g)=\mu\,dg/d\mu$.

## 2. Exemple exact : décimation d'Ising 1D
>[!tip]+ Sommer sur un spin sur deux donne la même chaîne avec $K'=\tfrac12\ln\cosh 2K$ ($K=J/k_BT$).
>*Démonstration.* $\sum_{s=\pm1}e^{Ks(s_1+s_2)}=2\cosh K(s_1+s_2)=Ce^{K's_1s_2}$ ; les cas $s_1s_2=\pm1$ donnent $Ce^{K'}=2\cosh2K$ et $Ce^{-K'}=2$. $\square$

$K'<K$ pour $K>0$ : on coule vers $K=0$ (désordre). Pas de transition à $T>0$ ([[Transitions de phase]]).

## 3. Une boucle (résultats admis)
- QED, un électron : $\mu\,d\alpha/d\mu=2\alpha^2/3\pi>0$.
- QCD : $\beta=-\dfrac{bg^3}{16\pi^2}$, $b=11-\tfrac23n_f$. En intégrant :
$$\frac1{g^2(\mu)}=\frac1{g^2(\mu_0)}+\frac b{8\pi^2}\ln\frac\mu{\mu_0}.$$
Pour $n_f\le16$, $g\to0$ à haute énergie : **liberté asymptotique**.

## 4. Théories effectives
Les opérateurs de dimension $d>4$ sont supprimés par $(E/\Lambda)^{d-4}$. Les points fixes expliquent l'universalité des phénomènes critiques.

[[Théorie quantique des champs]] · [[Équations différentielles]]

## Pour continuer

- (fin de branche)
