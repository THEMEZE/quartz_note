---
title: "Calcul des variations"
type: notion
domaine: "Fondements mathématiques"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Analyse]]"
related: []
sources:
  - "[[Unified Science Fondamentale/Corpus/QFT 01 Mecanique analytique et relativiste|QFT 01 Mecanique analytique et relativiste]]"
paths:
  - "[[Parcours L]]"
tags:
  - encyclopedie
  - notion
---

# Calcul des variations

> [!abstract] Dériver une fonctionnelle
> **Fondements mathématiques** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Analyse]] (n1)

## Contenu déjà rédigé

- [[Unified Science Fondamentale/Corpus/QFT 01 Mecanique analytique et relativiste|QFT 01 Mecanique analytique et relativiste]]

$S[q]=\int_{t_0}^{t_1}L(q,\dot q,t)\,dt$, extrémités fixées, $L$ de classe $C^2$, $q$ de classe $C^2$.
$$\delta S=\int\Big(\partial_qL-\tfrac d{dt}\partial_{\dot q}L\Big)\delta q\,dt.$$
>[!tip]+ Lemme fondamental. Si $g$ est continue et $\int g\,h=0$ pour tout $h\in C_c^\infty$, alors $g=0$.
>*Démonstration.* Si $g(t_*)>0$, $g>0$ près de $t_*$ ; une bosse positive $h$ donne $\int gh>0$. $\square$

D'où les équations d'Euler–Lagrange. Une extrémale n'est pas forcément un minimum.
## Liens
[[Principe de moindre action]] · [[Descente de gradient]] · [[Réseaux informés par la physique (PINN)]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours L]] — De la variation à l'intelligence artificielle
