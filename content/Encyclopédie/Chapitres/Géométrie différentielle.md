---
title: "Géométrie différentielle"
type: chapitre
domaine: "Fondements mathématiques"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Topologie]]"
  - "[[Algèbre linéaire (fiche)|Algèbre linéaire]]"
related:
  - "[[Calcul tensoriel]]"
sources:
  - "[[Unified Science Fondamentale/The Theory of Everything/sources/Calcul-differentiel-exterieur-geometrie|Calcul-differentiel-exterieur-geometrie]]"
paths:
  - "[[Parcours E]]"
  - "[[Parcours F]]"
tags:
  - encyclopedie
  - chapitre
---

# Géométrie différentielle

> [!abstract] Variétés, champs, formes, intégration
> **Fondements mathématiques** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Topologie]] (n3)
- [[Algèbre linéaire (fiche)|Algèbre linéaire]] (n1)

## Contenu déjà rédigé

- [[Unified Science Fondamentale/The Theory of Everything/sources/Calcul-differentiel-exterieur-geometrie|Calcul-differentiel-exterieur-geometrie]]

## 1. Programme
[[Variété différentielle]] → [[Tenseur]] → [[Forme différentielle]] → [[Dérivée extérieure]] → [[Connexion]] → [[Courbure]] → [[Fibré principal]].

## 2. Transporter des objets
Pour $\phi:M\to N$ lisse : les vecteurs se poussent ($\phi_*X=D\phi\,X$), les formes se tirent en arrière ($(\phi^*\omega)(X,\dots)=\omega(\phi_*X,\dots)$). Le tiré en arrière commute avec $\wedge$ et $d$.

## 3. Dérivée de Lie
$\mathcal L_X\omega=\dfrac d{dt}\Big|_0\phi_t^*\omega$, où $\phi_t$ est le flot de $X$.
>[!tip]+ Formule de Cartan : $\mathcal L_X=d\,\iota_X+\iota_Xd$ sur les formes.
>*Démonstration.* Les deux membres sont des dérivations de $\wedge$ de degré 0 qui commutent avec $d$. Ils coïncident sur les fonctions ($X f$), donc sur les $df$, donc partout (localement). $\square$

## 4. Stokes
$\int_Md\omega=\int_{\partial M}\omega$ ($M$ orientée, $\omega$ à support compact, orientation induite). Il contient le théorème fondamental de l'analyse, Green, Ostrogradski et la formule du rotationnel.

[[Relativité générale]] · [[Théories de jauge]] · [[Géométrie symplectique]]

## Pour continuer

- [[Forme différentielle]]
- [[Calcul tensoriel]]

## Notions liées

- [[Calcul tensoriel]]

## Parcours

- [[Parcours E]] — De la géométrie à la relativité générale
- [[Parcours F]] — Mathématiques et physique théorique avancée
