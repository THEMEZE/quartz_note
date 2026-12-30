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

## 1. Conservation de la masse
$\partial_t\rho+\nabla\cdot(\rho\vec v)=0$ : la variation dans un volume fixe est l'opposé du flux sortant.

## 2. Navier–Stokes incompressible newtonien
$$\rho(\partial_t\vec v+\vec v\cdot\nabla\vec v)=-\nabla P+\eta\Delta\vec v+\rho\vec g,\quad\nabla\cdot\vec v=0.$$
$\eta=0$ : Euler.

## 3. Nombre de Reynolds
$Re=\rho VL/\eta$ compare inertie et viscosité. Deux écoulements de même géométrie et même $Re$ sont semblables (gravité absente ou absorbée dans la pression).

## 4. Poiseuille (tube de rayon $R$, régime laminaire établi)
$G=-dP/dz$. L'équation devient $\frac\eta r(rv')'=-G$ ; $v$ régulière en $0$ et nulle en $R$ :
$$v(r)=\frac{G}{4\eta}(R^2-r^2),\qquad Q=\int_0^Rv\,2\pi r\,dr=\frac{\pi GR^4}{8\eta}.$$

## 5. Statut mathématique
La régularité globale en 3D est un problème du millénaire ouvert à ma connaissance ; vos notes du Corpus rapportent des annonces marquées non vérifiées.

[[Physique des ondes]] · [[Phénomènes de transport]] · [[Lois de conservation en dynamique]]

## Pour continuer

- (fin de branche)

## Notions liées

- [[Physique des ondes]]
