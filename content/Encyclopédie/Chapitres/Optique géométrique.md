---
title: "Optique géométrique"
type: chapitre
domaine: "Ondes, optique et électromagnétisme"
niveau: 1
niveau_label: "Fondations (L1)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Analyse]]"
related: []
sources:
  - "[[Physique/IPSA/ipsa-tp/index|index]]"
paths:
  - "[[Parcours C]]"
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - chapitre
---

# Optique géométrique

> [!abstract] Rayons, Fermat, instruments
> **Ondes, optique et électromagnétisme** · niveau 1 (Fondations (L1)) · statut : rédigé (à relire)

## Prérequis

- [[Analyse]] (n1)

## Contenu déjà rédigé

- [[Physique/IPSA/ipsa-tp/index|index]]

## 1. Principe de Fermat
Le chemin optique $\int n\,ds$ est **stationnaire** ([[Calcul des variations]]).
>[!tip]+ Snell–Descartes : $n_1\sin i_1=n_2\sin i_2$.
>*Démonstration.* Annuler la dérivée de $n_1\sqrt{a^2+x^2}+n_2\sqrt{b^2+(d-x)^2}$. $\square$

Réflexion totale si $\sin i_1>n_2/n_1$ (avec $n_2<n_1$).

## 2. Optique paraxiale
Un rayon est repéré par (hauteur $y$, angle $\theta$).
- Propagation sur $d$ : $\begin{pmatrix}1&d\\0&1\end{pmatrix}$.
- Lentille mince : $\begin{pmatrix}1&0\\-1/f'&1\end{pmatrix}$.

## 3. Conjugaison
>[!tip]+ Objet à la distance $p$ avant la lentille, image à $p'$ après : $\dfrac1p+\dfrac1{p'}=\dfrac1{f'}$.
>*Démonstration.* La matrice totale a pour coefficient en haut à droite $B=p+p'-pp'/f'$. Il y a image si tous les rayons issus d'un point arrivent au même point : $B=0$. $\square$

En mesures algébriques : $\dfrac1{\overline{OA'}}-\dfrac1{\overline{OA}}=\dfrac1{f'}$, grandissement $\overline{OA'}/\overline{OA}$.

## 4. Analogie
Fermat ↔ Maupertuis : la géométrique est la limite des courtes longueurs d'onde, comme la mécanique classique pour la quantique.

Suite : [[Optique ondulatoire]]

## Pour continuer

- [[Optique ondulatoire]]

## Parcours

- [[Parcours C]] — De l'optique à l'optique quantique
- [[Parcours N]] — Physique pour l'agrégation
