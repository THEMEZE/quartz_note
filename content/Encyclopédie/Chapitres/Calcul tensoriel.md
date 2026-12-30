---
title: "Calcul tensoriel"
type: chapitre
domaine: "Fondements mathématiques"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Tenseur]]"
  - "[[Géométrie différentielle]]"
related:
  - "[[Mécanique du solide]]"
sources:
  - "[[Physique/Mécanique du Solide/VI - Problème de Kepler, vecteur de Runge–Lenz–Laplace, symétrie $SO(n+1)$, version quantique, précession de Mercure, exercices corrigés|VI - Problème de Kepler, vecteur de Runge–Lenz–Laplace,]]"
  - "[[Physique/Mécanique du Solide/VII - Cinématique et géométrie différentielle des référentiels — formulation tensorielle|VII - Cinématique et géométrie différentielle des référ]]"
  - "[[Physique/Mécanique du Solide/VIII - Opérateurs différentiels métriques|VIII - Opérateurs différentiels métriques]]"
paths:
  - "[[Parcours E]]"
  - "[[Parcours H]]"
tags:
  - encyclopedie
  - chapitre
---

# Calcul tensoriel

> [!abstract] Opérateurs différentiels métriques, coordonnées curvilignes
> **Fondements mathématiques** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Tenseur]] (n3)
- [[Géométrie différentielle]] (n3)

## Contenu déjà rédigé

- [[Physique/Mécanique du Solide/VI - Problème de Kepler, vecteur de Runge–Lenz–Laplace, symétrie $SO(n+1)$, version quantique, précession de Mercure, exercices corrigés|VI - Problème de Kepler, vecteur de Runge–Lenz–Laplace,]]
- [[Physique/Mécanique du Solide/VII - Cinématique et géométrie différentielle des référentiels — formulation tensorielle|VII - Cinématique et géométrie différentielle des référ]]
- [[Physique/Mécanique du Solide/VIII - Opérateurs différentiels métriques|VIII - Opérateurs différentiels métriques]]

## 1. Dérivée covariante
$\nabla_\mu V^\nu=\partial_\mu V^\nu+\Gamma^\nu_{\mu\lambda}V^\lambda$, $\nabla_\mu\omega_\nu=\partial_\mu\omega_\nu-\Gamma^\lambda_{\mu\nu}\omega_\lambda$ : le signe est imposé par $\nabla(\omega_\nu V^\nu)=\partial(\omega_\nu V^\nu)$.

Pour Levi-Civita, $\nabla g=0$ et $\Gamma$ symétrique ([[Connexion]]).

## 2. Divergence
>[!tip]+ $\nabla_\mu V^\mu=\dfrac1{\sqrt{|g|}}\partial_\mu\big(\sqrt{|g|}\,V^\mu\big)$.
>*Démonstration.* $\Gamma^\mu_{\mu\lambda}=\tfrac12g^{\mu\nu}\partial_\lambda g_{\mu\nu}=\partial_\lambda\ln\sqrt{|g|}$ (dérivée d'un déterminant). $\square$

D'où le laplacien :
$$\Delta f=\frac1{\sqrt{|g|}}\partial_\mu\big(\sqrt{|g|}\,g^{\mu\nu}\partial_\nu f\big).$$

>[!example]- Sphériques
>$\sqrt g=r^2\sin\theta$ :
>$$\Delta f=\frac1{r^2}\partial_r(r^2\partial_rf)+\frac1{r^2\sin\theta}\partial_\theta(\sin\theta\,\partial_\theta f)+\frac1{r^2\sin^2\theta}\partial_\phi^2f.$$

[[Métrique]] · [[Tenseur]]

## Pour continuer

- [[Mécanique des fluides]]

## Notions liées

- [[Mécanique du solide]]

## Parcours

- [[Parcours E]] — De la géométrie à la relativité générale
- [[Parcours H]] — Déjà rédigé : Mécanique du Solide I → VIII
