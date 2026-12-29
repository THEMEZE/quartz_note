---
title: "Réseaux de neurones"
type: notion
domaine: "Informatique et IA"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Rétropropagation]]"
  - "[[Probabilités]]"
related: []
sources:
  - "[[Unified Science Fondamentale/Corpus/IA 04 Theorie de l apprentissage|IA 04 Theorie de l apprentissage]]"
paths:
  - "[[Parcours L]]"
tags:
  - encyclopedie
  - notion
---

# Réseaux de neurones

> [!abstract] Composition d'applications affines et non linéaires
> **Informatique et IA** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Rétropropagation]] (n3)
- [[Probabilités]] (n2)

## Contenu déjà rédigé

- [[Unified Science Fondamentale/Corpus/IA 04 Theorie de l apprentissage|IA 04 Theorie de l apprentissage]]

$f_\theta=A_N\circ\varphi\circ A_{N-1}\circ\dots\circ\varphi\circ A_1$, avec $A_l$ affine.

## 1. Approximation : preuve en dimension 1
>[!tip]+ Toute $f$ continue sur $[0,1]$ est approchée uniformément par un réseau ReLU à une couche cachée.
>*Démonstration.* Soit $g$ l'interpolation affine par morceaux de $f$ aux points $x_k=k/n$, de pentes $s_k$. Alors, sur $[0,1]$,
>$$g(x)=f(0)+s_0\,\mathrm{ReLU}(x)+\sum_{k=1}^{n-1}(s_k-s_{k-1})\,\mathrm{ReLU}(x-x_k).$$
>Par continuité uniforme, $\|f-g\|_\infty\to0$. $\square$

En dimension supérieure : théorème d'approximation universelle (admis ; Leshno et al., 1993). Il ne dit **rien** sur la largeur nécessaire en pratique, l'apprentissage ou la généralisation.

## 2. Initialisation (He)
Poids centrés indépendants de variance $\sigma^2$, biais nuls, entrées symétriques : $\mathbb E[z_l^2]=n\sigma^2\,\mathbb E[\mathrm{ReLU}(z_{l-1})^2]=\tfrac{n\sigma^2}2\mathbb E[z_{l-1}^2]$. La variance est conservée ssi $\sigma^2=2/n$.

## 3. Sortie et perte
| Tâche | Sortie | Perte |
|---|---|---|
| régression | identité | quadratique |
| classification | [[Softmax et distribution de Boltzmann]] | entropie croisée |

Avec softmax $p$ et cible $y$ : $\partial\ell/\partial z=p-y$. *Preuve :* $\ell=-\sum y_iz_i+\ln\sum e^{z_j}$.

## 4. Structure
Imposer une symétrie (translation : [[Convolution]]) réduit le nombre de paramètres ([[Symétrie et invariance]]).

Suite : [[Réseaux informés par la physique (PINN)]]

## Pour continuer

- [[Réseaux informés par la physique (PINN)]]

## Parcours

- [[Parcours L]] — De la variation à l'intelligence artificielle
