---
title: "Forme différentielle"
type: notion
domaine: "Fondements mathématiques"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Géométrie différentielle]]"
related:
  - "[[Dérivée extérieure]]"
sources:
  - "[[Unified Science Fondamentale/The Theory of Everything/sources/Forme-différentielle|Forme-différentielle]]"
  - "[[Unified Science Fondamentale/The Theory of Everything/sources/Calcul-differentiel-exterieur-geometrie|Calcul-differentiel-exterieur-geometrie]]"
paths:
  - "[[Parcours F]]"
tags:
  - encyclopedie
  - notion
---

# Forme différentielle

> [!abstract] Champ de formes alternées, objet d'intégration
> **Fondements mathématiques** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Géométrie différentielle]] (n3)

## Contenu déjà rédigé

- [[Unified Science Fondamentale/The Theory of Everything/sources/Forme-différentielle|Forme-différentielle]]
- [[Unified Science Fondamentale/The Theory of Everything/sources/Calcul-differentiel-exterieur-geometrie|Calcul-differentiel-exterieur-geometrie]]

## 1. Définition
$\omega\in\Omega^k(M)$ : champ de formes $k$-linéaires alternées, $\omega=\frac1{k!}\omega_{\mu_1\dots\mu_k}dx^{\mu_1}\wedge\dots\wedge dx^{\mu_k}$. Dimension en chaque point : $\binom nk$, donc $0$ si $k>n$.

## 2. Produit extérieur
Associatif et gradué-commutatif : $\alpha\wedge\beta=(-1)^{kl}\beta\wedge\alpha$ ([[Algèbre graduée (fiche)|Algèbre graduée]]). Une forme de degré impair vérifie $\alpha\wedge\alpha=0$.

## 3. Le déterminant apparaît
Pour $y=\phi(x)$ en dimension $n$ : $dy^1\wedge\dots\wedge dy^n=\det(\partial y/\partial x)\,dx^1\wedge\dots\wedge dx^n$. C'est la formule de changement de variables, au signe près (orientation).

## 4. Intégration
Une $k$-forme s'intègre sur une sous-variété orientée de dimension $k$, indépendamment du paramétrage (à orientation près).

## 5. Dictionnaire dans $\mathbb R^3$
| Degré | Objet physique |
|---|---|
| 0 | potentiel |
| 1 | travail, circulation |
| 2 | flux |
| 3 | densité |

[[Dérivée extérieure]] · [[Champs électromagnétiques]]

## Pour continuer

- [[Dérivée extérieure]]
- [[Cohomologie]]
- [[Géométrie symplectique]]

## Notions liées

- [[Dérivée extérieure]]

## Parcours

- [[Parcours F]] — Mathématiques et physique théorique avancée
