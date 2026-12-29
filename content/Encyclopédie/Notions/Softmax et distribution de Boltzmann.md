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

## 1. Maximum d'entropie
>[!tip]+ Parmi les lois sur $\{1..n\}$ d'énergie moyenne $U$ (strictement entre $\min E$ et $\max E$), l'entropie $-\sum p_i\ln p_i$ est maximale pour $p_i=e^{-\beta E_i}/Z$.
>*Démonstration.* Soit $p$ de cette forme avec la bonne moyenne ($\beta$ existe car la moyenne décroît continûment de $\max E$ à $\min E$), et $q$ une autre loi admissible. $0\le D(q\|p)=-S(q)+\beta U+\ln Z=S(p)-S(q)$. $\square$

## 2. Softmax
$p_i=e^{z_i/T}/\sum_je^{z_j/T}$, soit $E_i=-z_i$ et $kT\to T$.
- $T\to0$ : la masse se répartit sur les maxima de $z$.
- $T\to\infty$ : loi uniforme.
- $p$ est invariante par $z\mapsto z+c$.

## 3. Log-somme d'exponentielles
$\Lambda(z)=\ln\sum e^{z_i}$ (un « $\ln Z$ »). Alors $\nabla\Lambda=p$ et la hessienne est $\mathrm{diag}(p)-pp^T$, matrice de covariance : $\Lambda$ est **convexe**.

## 4. Entropie croisée
Pour la cible $y$ (une loi) : $\mathcal L=-\sum y_i\ln p_i=\Lambda(z)-y\cdot z$ (à $T=1$), donc $\nabla_z\mathcal L=p-y$. C'est le point de départ de la [[Rétropropagation]].

[[Entropie]] · [[Ensembles statistiques]] · [[Méthode de Monte-Carlo]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours L]] — De la variation à l'intelligence artificielle
