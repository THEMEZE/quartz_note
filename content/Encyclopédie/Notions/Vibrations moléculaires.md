---
title: "Vibrations moléculaires"
type: notion
domaine: "Chimie et molécules"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Oscillateur harmonique]]"
  - "[[Groupe ponctuel]]"
related: []
sources:
  - "[[Unified Science Fondamentale/Corpus/QFT 02 Oscillateur et phonons|QFT 02 Oscillateur et phonons]]"
paths:
  - "[[Parcours K]]"
  - "[[Parcours M]]"
tags:
  - encyclopedie
  - notion
---

# Vibrations moléculaires

> [!abstract] Modes normaux d'une molécule
> **Chimie et molécules** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Oscillateur harmonique]] (n1)
- [[Groupe ponctuel]] (n3)

## Contenu déjà rédigé

- [[Unified Science Fondamentale/Corpus/QFT 02 Oscillateur et phonons|QFT 02 Oscillateur et phonons]]

## 1. Petites oscillations
Près de l'équilibre : $M\ddot x=-Kx$, avec $K$ la hessienne de l'énergie potentielle.
>[!tip]+ Les modes vérifient $Kv=\omega^2Mv$, avec $\omega^2\ge0$ à un minimum.
>*Démonstration.* $\tilde K=M^{-1/2}KM^{-1/2}$ est symétrique positive ; on la diagonalise ([[Algèbre linéaire (fiche)|Algèbre linéaire]]) et $v=M^{-1/2}w$. $\square$

Molécule non linéaire : $3N-6$ vibrations ; linéaire : $3N-5$. Les modes retirés sont ceux de translation et de rotation ($\omega=0$).

## 2. Diatomique
$\omega=\sqrt{k/\mu}$, $\mu=\dfrac{m_1m_2}{m_1+m_2}$, nombre d'onde $\tilde\nu=\omega/2\pi c$.
>[!example]- CO
>$\tilde\nu\approx2170$ cm⁻¹ (harmonique) donne $k\approx1{,}9$ kN/m. L'isotope $^{13}$C abaisse $\tilde\nu$ d'un facteur $\sqrt{\mu_{12}/\mu_{13}}$.

## 3. Quantique
$E_v=\hbar\omega(v+\tfrac12)$ ([[Oscillateur harmonique]]). Dans l'approximation harmonique dipolaire, $\Delta v=\pm1$ ; l'anharmonicité autorise les harmoniques, faibles.

## 4. Activité
IR : le moment dipolaire varie dans le mode. Raman : la polarisabilité varie. Une diatomique homonucléaire est inactive en IR ([[Groupe ponctuel]]).

[[Spectroscopie infrarouge FTIR]] · [[Système différentiel linéaire]]

## Pour continuer

- [[Spectroscopie infrarouge FTIR]]

## Parcours

- [[Parcours K]] — Fourier, de la corde à la molécule
- [[Parcours M]] — Mathématiques et chimie
