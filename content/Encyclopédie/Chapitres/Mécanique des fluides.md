---
title: "Mécanique des fluides"
type: chapitre
domaine: "Mécanique classique"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Mécanique du point]]"
  - "[[Calcul tensoriel]]"
related:
  - "[[Physique des ondes]]"
sources:
  - "[[Aggregation Physique-Chimie/LP/L.P. 08 - F1 - Notion de viscosité d'un fuide. Écoulements visqueux|L.P. 08 - F1 - Notion de viscosité d'un fuide. Écouleme]]"
  - "[[Aggregation Physique-Chimie/LP/L.P. 09 - F2 - Modèle de l'écoulement parfait d'un fluide|L.P. 09 - F2 - Modèle de l'écoulement parfait d'un flui]]"
  - "[[Aggregation Physique-Chimie/LP/L.P. 10 - F3 - Phénomènes interfaciaux impliquant des fuides|L.P. 10 - F3 - Phénomènes interfaciaux impliquant des f]]"
paths: []
tags:
  - encyclopedie
  - chapitre
---

# Mécanique des fluides

> [!abstract] Euler, Navier–Stokes, viscosité, interfaces
> **Mécanique classique** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Mécanique du point]] (n1)
- [[Calcul tensoriel]] (n3)

## Contenu déjà rédigé

- [[Aggregation Physique-Chimie/LP/L.P. 08 - F1 - Notion de viscosité d'un fuide. Écoulements visqueux|L.P. 08 - F1 - Notion de viscosité d'un fuide. Écouleme]]
- [[Aggregation Physique-Chimie/LP/L.P. 09 - F2 - Modèle de l'écoulement parfait d'un fluide|L.P. 09 - F2 - Modèle de l'écoulement parfait d'un flui]]
- [[Aggregation Physique-Chimie/LP/L.P. 10 - F3 - Phénomènes interfaciaux impliquant des fuides|L.P. 10 - F3 - Phénomènes interfaciaux impliquant des f]]

## Conservation de la masse
$\partial_t\rho+\nabla\cdot(\rho\vec v)=0$.
## Navier–Stokes incompressible newtonien
$$\rho(\partial_t\vec v+\vec v\cdot\nabla\vec v)=-\nabla P+\eta\Delta\vec v+\rho\vec g,\quad\nabla\cdot\vec v=0.$$
$\eta=0$ : Euler.
## Nombre de Reynolds
$Re=\rho VL/\eta$.
>[!example]- Poiseuille (tube de rayon $R$)
>$v(r)=\frac{G}{4\eta}(R^2-r^2)$, débit $Q=\frac{\pi GR^4}{8\eta}$, $G=-dP/dz$.
## Statut mathématique
La régularité globale en 3D est un problème du millénaire ouvert à ma connaissance ; vos notes du Corpus rapportent des annonces marquées non vérifiées.
## Liens
[[Physique des ondes]] · [[Phénomènes de transport]]

## Pour continuer

- (fin de branche)

## Notions liées

- [[Physique des ondes]]
