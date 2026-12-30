---
title: "Thermodynamique de l'information"
type: chapitre
domaine: "Thermodynamique et physique statistique"
niveau: 4
niveau_label: "Master 2"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Entropie]]"
  - "[[Probabilités]]"
related:
  - "[[Information quantique]]"
sources: []
paths: []
tags:
  - encyclopedie
  - chapitre
---

# Thermodynamique de l'information

> [!abstract] Entropie de Shannon, Landauer
> **Thermodynamique et physique statistique** · niveau 4 (Master 2) · statut : rédigé (à relire)

## Prérequis

- [[Entropie]] (n2)
- [[Probabilités]] (n2)

## 1. Shannon
$H=-\sum p\log_2p$ bits.
>[!tip]+ Tout code préfixe binaire a une longueur moyenne $L\ge H$.
>*Démonstration.* Kraft : $Z=\sum2^{-l_i}\le1$. Avec $q_i=2^{-l_i}/Z$ : $L-H=D_2(p\|q)-\log_2Z\ge0$. $\square$

On peut atteindre $L<H+1$.

## 2. Landauer
Effacer un bit équiprobable diminue son entropie de $k_B\ln2$ ; le second principe impose de céder au moins $k_BT\ln2$ de chaleur à l'environnement (environ $3\times10^{-21}$ J à 300 K).

## 3. Démon de Maxwell (Szilard)
Le démon extrait au plus $k_BT\ln2$ par bit mesuré ; effacer sa mémoire paie la dette.

## 4. En IA
Entropie croisée $H(p,q)=H(p)+D(p\|q)$ : la perte de classification.

[[Entropie]] · [[Information quantique]] · [[Softmax et distribution de Boltzmann]]

## Pour continuer

- (fin de branche)

## Notions liées

- [[Information quantique]]
