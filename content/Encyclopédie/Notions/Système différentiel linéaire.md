---
title: "Système différentiel linéaire"
type: notion
domaine: "Fondements mathématiques"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Exponentielle de matrice]]"
related: []
sources: []
paths:
  - "[[Parcours J]]"
tags:
  - encyclopedie
  - notion
---

# Système différentiel linéaire

> [!abstract] Résolution par exponentielle et modes propres
> **Fondements mathématiques** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Exponentielle de matrice]] (n2)

$\dot y=Ay+b(t)$ a pour solution (variation de la constante)
$$y(t)=e^{(t-t_0)A}y_0+\int_{t_0}^te^{(t-s)A}b(s)\,ds.$$
*Vérification :* dériver, avec $\frac d{dt}e^{tA}=Ae^{tA}$.
## Modes propres
Si $Av=\lambda v$, alors $e^{\lambda t}v$ est solution. $\mathrm{Re}\,\lambda$ règle la croissance, $\mathrm{Im}\,\lambda$ l'oscillation.
## Liens
[[Stabilité des équilibres]] · [[Oscillateur harmonique]] · [[Vibrations moléculaires]]

## Pour continuer

- [[Stabilité des équilibres]]

## Parcours

- [[Parcours J]] — Les équations différentielles, langage des sciences
