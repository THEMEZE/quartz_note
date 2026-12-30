---
title: "Intégrale de chemin"
type: notion
domaine: "Mécanique quantique"
niveau: 4
niveau_label: "Master 2"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Dynamique quantique]]"
  - "[[Principe de moindre action]]"
related:
  - "[[Quantification]]"
sources: []
paths: []
tags:
  - encyclopedie
  - notion
---

# Intégrale de chemin

> [!abstract] Amplitude comme somme sur les trajectoires
> **Mécanique quantique** · niveau 4 (Master 2) · statut : rédigé (à relire)

## Prérequis

- [[Dynamique quantique]] (n3)
- [[Principe de moindre action]] (n3)

## 1. Propagateur
$$K(x_b,t;x_a,0)=\int_{x(0)=x_a}^{x(t)=x_b}\mathcal Dx\,e^{iS[x]/\hbar},$$
défini comme limite de découpages (formule de Trotter, admise).

## 2. Particule libre
$K=\sqrt{\dfrac{m}{2\pi i\hbar t}}\,e^{im(x_b-x_a)^2/2\hbar t}$. La phase est l'action classique divisée par $\hbar$.

## 3. Limite classique
Phase stationnaire : seuls les chemins voisins de $\delta S=0$ s'additionnent en phase ([[Principe de moindre action]]). C'est un argument asymptotique.

## 4. Euclidien
$t=-i\tau$ : poids $e^{-S_E/\hbar}$, et $\mathrm{tr}\,e^{-\beta H}$ devient une somme sur les chemins périodiques de durée $\hbar\beta$. La mesure n'est rigoureuse (Wiener) que dans le cas euclidien.
>[!example]- Oscillateur
>$Z=\sum_ne^{-\beta\hbar\omega(n+1/2)}=\dfrac1{2\sinh(\beta\hbar\omega/2)}$ : le découpage discret y converge.

[[Ensembles statistiques]] · [[Méthode de Monte-Carlo]]

## Pour continuer

- (fin de branche)

## Notions liées

- [[Quantification]]
