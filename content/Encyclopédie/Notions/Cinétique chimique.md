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

## 1. Loi d'action de masse
Pour une étape **élémentaire** (mélange idéal, volume constant), la vitesse est proportionnelle au produit des concentrations des réactifs. Pour une réaction globale, l'ordre se mesure : il ne se lit pas sur l'équation bilan.

| Ordre | Loi | Demi-vie |
|---|---|---|
| 0 | $a=a_0-kt$ (tant que $a>0$) | $a_0/2k$ |
| 1 | $a=a_0e^{-kt}$ | $\ln2/k$ |
| 2 ($\dot a=-ka^2$) | $1/a=1/a_0+kt$ | $1/ka_0$ |

## 2. Arrhenius (loi empirique)
$k=A\,e^{-E_a/RT}$ : $\ln k$ est affine en $1/T$, de pente $-E_a/R$.

## 3. A → B → C
$\dot a=-k_1a$, $\dot b=k_1a-k_2b$, $\dot c=k_2b$, $b(0)=c(0)=0$. Pour $k_1\ne k_2$, par facteur intégrant $e^{k_2t}$ :
$$b(t)=\frac{k_1a_0}{k_2-k_1}\big(e^{-k_1t}-e^{-k_2t}\big),\qquad t_{max}=\frac{\ln(k_2/k_1)}{k_2-k_1}.$$
$a+b+c$ est conservé.

## 4. État quasi stationnaire
Si $k_2\gg k_1$, alors $b\approx k_1a/k_2$ après un court transitoire. C'est une **approximation**, et le système est alors raide (schéma implicite).

## 5. Lien avec l'équilibre
Pour $A\rightleftharpoons B$ : $\dot a=-k_+a+k_-b$, d'où à l'équilibre $b/a=k_+/k_-=K$, approché exponentiellement, avec le temps caractéristique $1/(k_++k_-)$.

[[Système différentiel linéaire]] · [[Schémas numériques pour les EDO]]

## Pour continuer

- [[Cinétique électrochimique et corrosion]]
- [[Cinétique homogène et catalyse]]

## Parcours

- [[Parcours J]] — Les équations différentielles, langage des sciences
- [[Parcours M]] — Mathématiques et chimie
