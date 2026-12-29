---
title: "Analyse fonctionnelle"
type: chapitre
domaine: "Fondements mathématiques"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Espace de Hilbert]]"
  - "[[Analyse de Fourier]]"
related: []
sources: []
paths: []
tags:
  - encyclopedie
  - chapitre
---

# Analyse fonctionnelle

> [!abstract] Opérateurs, spectre, distributions
> **Fondements mathématiques** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Espace de Hilbert]] (n3)
- [[Analyse de Fourier]] (n2)

## Opérateurs
$A$ borné si $\|A\|=\sup_{\|x\|=1}\|Ax\|<\infty$. Spectre : $\sigma(A)=\{\lambda:A-\lambda I \text{ sans inverse borné}\}$, plus large que les valeurs propres en dimension infinie.
## Auto-adjoint
Pour un opérateur non borné, symétrique **n'implique pas** auto-adjoint : le domaine compte. Théorème spectral : $A=A^\dagger=\int\lambda\,dE_\lambda$. Stone : $e^{-itA}$ est un groupe unitaire fortement continu, et réciproquement.
## Distributions
Formes linéaires continues sur $C_c^\infty$ ; $\langle T',\varphi\rangle=-\langle T,\varphi'\rangle$. Exemple : $H'=\delta$.
## Liens
[[Espace de Hilbert]] · [[Transformée de Fourier (fiche)|Transformée de Fourier]] · [[Formalisme quantique]]

## Pour continuer

- (fin de branche)
