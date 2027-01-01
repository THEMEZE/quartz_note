---
title: "Orbitales moléculaires (Hückel)"
type: notion
domaine: "Chimie et molécules"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Espace de Hilbert]]"
  - "[[Groupe ponctuel]]"
related: []
sources: []
paths:
  - "[[Parcours M]]"
tags:
  - encyclopedie
  - notion
---

# Orbitales moléculaires (Hückel)

> [!abstract] La liaison π comme problème aux valeurs propres
> **Chimie et molécules** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Espace de Hilbert]] (n3)
- [[Groupe ponctuel]] (n3)

## 1. Modèle (approché)
Base d'orbitales $p_z$ supposée orthonormée ; $H_{ii}=\alpha$, $H_{ij}=\beta<0$ entre voisins, $0$ sinon. On résout $Hc=Ec$. Électrons indépendants : la répulsion n'est pas traitée explicitement.

Ainsi $H=\alpha I+\beta\,\mathcal A$, où $\mathcal A$ est la matrice d'adjacence du squelette.

## 2. Cycle à $N$ atomes
$H=\alpha I+\beta(S+S^{-1})$, diagonalisée par Fourier discret $c_n=e^{2\pi ikn/N}$ :
$$E_k=\alpha+2\beta\cos\frac{2\pi k}N.$$
Le niveau $k=0$ est seul, les suivants vont par paires (sauf $k=N/2$ si $N$ est pair) : hors bande entièrement remplie, les couches fermées demandent $4m+2$ électrons (**règle de Hückel**, pour les monocycles).

Benzène : énergie π $6\alpha+8\beta$, soit $2|\beta|$ de stabilisation face à trois doubles liaisons isolées.

## 3. Chaîne ouverte à $N$ atomes
$c_n=\sin\dfrac{n\pi k}{N+1}$ vérifie les bords, d'où $E_k=\alpha+2\beta\cos\dfrac{k\pi}{N+1}$, $k=1,\dots,N$.
>[!example]- Butadiène
>$E=\alpha\pm1{,}618\,\beta$ et $\alpha\pm0{,}618\,\beta$.

Quand $N$ croît, les niveaux forment une bande de largeur $4|\beta|$, comme la chaîne d'[[Oscillateurs]].

[[Transformée de Fourier discrète et FFT]] · [[Groupe ponctuel]] · [[Symétrie et invariance]]

## Pour continuer

- [[Orbitales et liaison chimique]]

## Parcours

- [[Parcours M]] — Mathématiques et chimie
