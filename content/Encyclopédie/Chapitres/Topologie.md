---
title: "Topologie"
type: chapitre
domaine: "Fondements mathématiques"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Analyse]]"
related:
  - "[[Cohomologie]]"
sources: []
paths:
  - "[[Parcours E]]"
  - "[[Parcours F]]"
tags:
  - encyclopedie
  - chapitre
---

# Topologie

> [!abstract] Continuité, connexité, homotopie
> **Fondements mathématiques** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Analyse]] (n1)

## 1. Définitions
Topologie : famille d'ouverts stable par réunions quelconques et intersections finies. $f$ est **continue** si l'image réciproque de tout ouvert est ouverte. **Compact** (séparé) : de tout recouvrement ouvert on extrait un fini. **Connexe** : non réunion de deux ouverts disjoints non vides.

## 2. $[a,b]$ est compact
>[!tip]+ *Démonstration.* Soit $c$ le sup des $x$ tels que $[a,x]$ soit recouvert par un nombre fini d'ouverts. Un ouvert contient $c$, donc un voisinage $]c-\varepsilon,c+\varepsilon[$ : on recouvre au-delà de $c$, sauf si $c=b$. $\square$

## 3. Images continues
>[!tip]+ L'image continue d'un compact est compacte ; celle d'un connexe est connexe.
>*Démonstration.* Tirer en arrière le recouvrement (ou la partition en deux ouverts). $\square$

Corollaires sur $\mathbb R$ : une fonction continue sur $[a,b]$ atteint ses bornes, et prend toutes les valeurs intermédiaires. Point fixe : $f:[0,1]\to[0,1]$ continue en a un, car $f(x)-x$ change de signe (Brouwer en dimension 1).

## 4. Homotopie
$\pi_1(X,x_0)$ : lacets à déformation près. C'est un invariant topologique.
- $\pi_1(S^1)=\mathbb Z$ (nombre de tours, admis).
- $\pi_1(S^n)=0$ pour $n\ge2$.
- $\pi_1(SO(3))=\mathbb Z/2$ : un tour complet n'est pas contractile, deux le sont ([[SU(2) et SO(3)|SU(2)]]). D'où le spin $\tfrac12$.

[[Cohomologie]] · [[Variété différentielle]] · [[Théories topologiques des champs]]

## Pour continuer

- [[Géométrie différentielle]]
- [[Variété différentielle]]
- [[Cohomologie]]

## Notions liées

- [[Cohomologie]]

## Parcours

- [[Parcours E]] — De la géométrie à la relativité générale
- [[Parcours F]] — Mathématiques et physique théorique avancée
