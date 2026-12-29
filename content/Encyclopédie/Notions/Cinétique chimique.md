---
title: "Cinétique chimique"
type: notion
domaine: "Chimie et molécules"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Équations différentielles]]"
related: []
sources: []
paths:
  - "[[Parcours J]]"
  - "[[Parcours M]]"
tags:
  - encyclopedie
  - notion
---

# Cinétique chimique

> [!abstract] Des lois de vitesse à un système d'EDO
> **Chimie et molécules** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Équations différentielles]] (n1)

## Modèle
Pour une étape **élémentaire** (loi d'action de masse, hypothèse de mélange idéal) la vitesse est proportionnelle au produit des concentrations des réactifs.
## A → B → C
$\dot a=-k_1a$, $\dot b=k_1a-k_2b$, $\dot c=k_2b$, avec $a(0)=a_0$. Pour $k_1\ne k_2$ :
$$b(t)=\frac{k_1a_0}{k_2-k_1}\left(e^{-k_1t}-e^{-k_2t}\right),\qquad t_{max}=\frac{\ln(k_2/k_1)}{k_2-k_1}.$$
$a+b+c$ est conservé.
## Approximation de l'état quasi stationnaire
Si $k_2\gg k_1$, alors $b\approx k_1a/k_2$ après un court transitoire. C'est une **approximation**, et le système est alors raide (utiliser un schéma implicite).
## Liens
[[Système différentiel linéaire]] · [[Schémas numériques pour les EDO]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours J]] — Les équations différentielles, langage des sciences
- [[Parcours M]] — Mathématiques et chimie
