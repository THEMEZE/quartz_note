---
title: "Équations différentielles"
type: chapitre
domaine: "Fondements mathématiques"
niveau: 1
niveau_label: "Fondations (L1)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Analyse]]"
  - "[[Algèbre linéaire (fiche)|Algèbre linéaire]]"
related: []
sources: []
paths:
  - "[[Parcours A]]"
  - "[[Parcours J]]"
tags:
  - encyclopedie
  - chapitre
---

# Équations différentielles

> [!abstract] Flots, stabilité, systèmes dynamiques
> **Fondements mathématiques** · niveau 1 (Fondations (L1)) · statut : rédigé (à relire)

## Prérequis

- [[Analyse]] (n1)
- [[Algèbre linéaire (fiche)|Algèbre linéaire]] (n1)

## 1. Cadre
$\dot y=f(t,y)$, $y(t_0)=y_0\in\mathbb R^n$. Un ordre $k$ se ramène à l'ordre 1 avec $Y=(y,\dot y,\dots,y^{(k-1)})$.

## 2. Ce qui peut mal tourner
- **Explosion** : $\dot y=y^2$, $y(0)=1$ donne $y=1/(1-t)$, définie seulement avant $t=1$.
- **Non-unicité** : $\dot y=2\sqrt{|y|}$, $y(0)=0$ admet $y=0$ et $y=t^2$ (pour $t\ge0$). $f$ n'est pas lipschitzienne en $0$.

Le cadre sûr : [[Théorème de Cauchy–Lipschitz]].

## 3. Lemme de Grönwall
>[!tip]+ Si $u\ge0$ continue vérifie $u(t)\le C+L\int_0^tu$ ($C,L\ge0$), alors $u(t)\le Ce^{Lt}$.
>*Démonstration.* Soit $v=C+L\int_0^tu$. Alors $v'=Lu\le Lv$, donc $(ve^{-Lt})'\le0$, et $u\le v\le Ce^{Lt}$. $\square$

Conséquence : pour $f$ $L$-lipschitzienne en $y$, $\|y_1(t)-y_2(t)\|\le\|y_1(0)-y_2(0)\|e^{Lt}$. Cette borne permet l'unicité, et autorise une forte sensibilité aux conditions initiales.

## 4. Méthodes élémentaires
Variables séparables ; ordre 1 linéaire $y'+a(t)y=b(t)$ par le facteur $e^{\int a}$.

## 5. Carte du chapitre
- Linéaire : [[Système différentiel linéaire]]
- Qualitatif : [[Stabilité des équilibres]]
- Numérique : [[Schémas numériques pour les EDO]]
- Applications : [[Oscillateur harmonique]] · [[Cinétique chimique]] · [[Équation de la chaleur]]
- [[Labo — Équations différentielles]] · [[Descente de gradient]] (flot $\dot\theta=-\nabla L$)

## Pour continuer

- [[Mécanique du point]]
- [[Oscillateur harmonique]]
- [[Oscillateurs]]
- [[Optique non linéaire et solitons]]
- [[Équation de la chaleur]]
- [[Dynamique quantique]]
- [[Cinétique chimique]]
- [[Schémas numériques pour les EDO]]
- [[Réseaux informés par la physique (PINN)]]
- [[Python — Atlas scientifique]]

## Parcours

- [[Parcours A]] — Physique générale
- [[Parcours J]] — Les équations différentielles, langage des sciences
