---
title: "Probabilités"
type: chapitre
domaine: "Fondements mathématiques"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Analyse]]"
related: []
sources: []
paths:
  - "[[Parcours A]]"
  - "[[Parcours D]]"
tags:
  - encyclopedie
  - chapitre
---

# Probabilités

> [!abstract] Lois, espérance, processus
> **Fondements mathématiques** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Analyse]] (n1)

## Cadre (Kolmogorov)
$(\Omega,\mathcal F,P)$ ; variable aléatoire $X$ mesurable ; $E[X]=\int X\,dP$ ; $\mathrm{Var}X=E[(X-EX)^2]$.
>[!tip]+ Tchebychev. $P(|X-EX|\ge\varepsilon)\le\mathrm{Var}X/\varepsilon^2$.
>*Démonstration.* $\varepsilon^2\mathbf 1_{|X-EX|\ge\varepsilon}\le(X-EX)^2$, puis espérance. $\square$

D'où la loi faible des grands nombres pour des $X_i$ i.i.d. de variance finie.
## Théorème central limite
$\sqrt N(\bar X_N-\mu)/\sigma\to\mathcal N(0,1)$ en loi ($0<\sigma<\infty$).
## Bayes
$P(A|B)=P(B|A)P(A)/P(B)$.
## Liens
[[Méthode de Monte-Carlo]] · [[Entropie]]

## Pour continuer

- [[Entropie]]
- [[Physique statistique classique]]
- [[Thermodynamique de l'information]]
- [[Réseaux de neurones]]
- [[Softmax et distribution de Boltzmann]]
- [[Méthode de Monte-Carlo]]

## Parcours

- [[Parcours A]] — Physique générale
- [[Parcours D]] — De la thermodynamique aux gaz quantiques
