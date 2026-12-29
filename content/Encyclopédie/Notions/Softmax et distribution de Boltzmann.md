---
title: "Softmax et distribution de Boltzmann"
type: notion
domaine: "Informatique et IA"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Probabilités]]"
related: []
sources:
  - "[[Unified Science Fondamentale/Corpus/IA 01 Algebre et probabilites|IA 01 Algebre et probabilites]]"
  - "[[Unified Science Fondamentale/Corpus/Maths 09 Physique statistique et dictionnaire|Maths 09 Physique statistique et dictionnaire]]"
paths:
  - "[[Parcours L]]"
tags:
  - encyclopedie
  - notion
---

# Softmax et distribution de Boltzmann

> [!abstract] Une même formule : maximum d'entropie
> **Informatique et IA** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Probabilités]] (n2)

## Contenu déjà rédigé

- [[Unified Science Fondamentale/Corpus/IA 01 Algebre et probabilites|IA 01 Algebre et probabilites]]
- [[Unified Science Fondamentale/Corpus/Maths 09 Physique statistique et dictionnaire|Maths 09 Physique statistique et dictionnaire]]

>[!tip]+ Parmi les lois sur $\{1..n\}$ d'énergie moyenne $U$ (strictement entre $\min E$ et $\max E$), l'entropie $-\sum p_i\ln p_i$ est maximale pour $p_i=e^{-\beta E_i}/Z$.
>*Démonstration.* Soit $p$ de cette forme avec la bonne moyenne, et $q$ une autre loi admissible. $0\le D(q\|p)=\sum q\ln q-\sum q\ln p=-S(q)+\beta U+\ln Z=S(p)-S(q)$. $\square$

**Softmax** : $p_i=e^{z_i/T}/\sum_je^{z_j/T}$, soit $E_i=-z_i$ et $kT\to T$.
## Liens
[[Entropie]] · [[Ensembles statistiques]] · [[Méthode de Monte-Carlo]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours L]] — De la variation à l'intelligence artificielle
