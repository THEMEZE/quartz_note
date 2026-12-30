---
title: "Trajectoires, chemins et champs"
type: chapitre
domaine: "Fondements mathématiques"
niveau: 1
niveau_label: "Fondations (L1)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Analyse]]"
  - "[[Algèbre linéaire (fiche)|Algèbre linéaire]]"
related:
  - "[[Principe de moindre action]]"
  - "[[Forme différentielle]]"
sources:
  - "[[Physique/IPSA/ipsa-mecanique-point/index|index]]"
paths:
  - "[[Parcours A]]"
  - "[[Parcours B]]"
  - "[[Parcours G]]"
tags:
  - encyclopedie
  - chapitre
---

# Trajectoires, chemins et champs

> [!abstract] Courbe, configuration, phases, action, ligne de champ
> **Fondements mathématiques** · niveau 1 (Fondations (L1)) · statut : rédigé (à relire)

## Prérequis

- [[Analyse]] (n1)
- [[Algèbre linéaire (fiche)|Algèbre linéaire]] (n1)

## Contenu déjà rédigé

- [[Physique/IPSA/ipsa-mecanique-point/index|index]]

## 1. Trois objets à ne pas confondre
| Objet | Application | Exemple |
|---|---|---|
| chemin | $\gamma:[t_0,t_1]\to M$ | trajectoire $q(t)$ |
| champ | $\phi:M\to V$ (ou section d'un fibré) | température, $A_\mu$ |
| champ de vecteurs | $X:M\to TM$ | vitesse d'un fluide |

Une courbe a une image (la trajectoire géométrique) et un paramétrage (l'horaire) : deux mouvements différents peuvent parcourir la même image.

## 2. Lignes de champ
$\dot\gamma=X(\gamma)$. Si $X$ est localement lipschitzien, il passe une seule ligne par chaque point ([[Théorème de Cauchy–Lipschitz]]) : deux lignes ne se croisent pas. Pour un champ **dépendant du temps**, trajectoires des particules et lignes de courant instantanées diffèrent.

## 3. Espaces
Configuration $Q\ni q$ ; états $TQ\ni(q,\dot q)$ ; phases $T^*Q\ni(q,p)$.

## 4. Vers les champs
$S[\gamma]=\int L(\gamma,\dot\gamma,t)\,dt$ est une fonction d'un chemin. Un chemin est un champ sur une variété de dimension 1 : la [[Théorie lagrangienne des champs]] remplace $t$ par $x^\mu$.

## Pour continuer

- [[Mécanique du point]]
- [[Principe de moindre action]]
- [[Champs classiques]]

## Notions liées

- [[Principe de moindre action]]
- [[Forme différentielle]]

## Parcours

- [[Parcours A]] — Physique générale
- [[Parcours B]] — De la mécanique classique à la théorie des champs
- [[Parcours G]] — Le fil de Noether
