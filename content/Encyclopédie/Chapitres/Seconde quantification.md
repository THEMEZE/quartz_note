---
title: "Seconde quantification"
type: chapitre
domaine: "Mécanique quantique"
niveau: 4
niveau_label: "Master 2"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Quantification]]"
related: []
sources: []
paths:
  - "[[Parcours C]]"
  - "[[Parcours D]]"
tags:
  - encyclopedie
  - chapitre
---

# Seconde quantification

> [!abstract] Fock, opérateurs a, a†
> **Mécanique quantique** · niveau 4 (Master 2) · statut : rédigé (à relire)

## Prérequis

- [[Quantification]] (n4)

## 1. Espace de Fock
$\mathcal F=\bigoplus_{N\ge0}\mathcal H_N^{sym\ ou\ anti}$ : le nombre de particules devient un observable.

## 2. Relations
Bosons : $[a_i,a_j^\dagger]=\delta_{ij}$, $[a_i,a_j]=0$. Fermions : $\{c_i,c_j^\dagger\}=\delta_{ij}$, $\{c_i,c_j\}=0$.
>[!tip]+ Pauli : $(c_i^\dagger)^2=0$, et $n_i=c_i^\dagger c_i$ a pour valeurs propres $0$ ou $1$.
>*Démonstration.* La première identité est $\{c_i^\dagger,c_i^\dagger\}=0$. Puis $n_i^2=c_i^\dagger(1-c_i^\dagger c_i)c_i=n_i$. $\square$

Avec $M$ modes fermioniques, $\dim\mathcal F=2^M$.

## 3. Opérateurs à un corps
$\hat O=\sum_{ij}\langle i|o|j\rangle a_i^\dagger a_j$. Si $o$ est diagonalisé ($o=\sum\epsilon_k|k\rangle\langle k|$), alors $\hat O=\sum\epsilon_kn_k$.

## 4. Champ
$\hat\psi(x)=\sum\phi_i(x)a_i$ ; $\hat N=\int\hat\psi^\dagger\hat\psi$.

[[Théorie quantique des champs]] · [[Statistique quantique]] · [[Super-algèbre de Lie (fiche)|Super-algèbre de Lie]]

## Pour continuer

- [[Optique quantique]]
- [[Théorie quantique des champs]]

## Parcours

- [[Parcours C]] — De l'optique à l'optique quantique
- [[Parcours D]] — De la thermodynamique aux gaz quantiques
