---
title: "Oscillateurs"
type: chapitre
domaine: "Ondes, optique et électromagnétisme"
niveau: 1
niveau_label: "Fondations (L1)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Équations différentielles]]"
related: []
sources: []
paths:
  - "[[Parcours A]]"
  - "[[Parcours C]]"
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - chapitre
---

# Oscillateurs

> [!abstract] Harmonique, amortissement, résonance
> **Ondes, optique et électromagnétisme** · niveau 1 (Fondations (L1)) · statut : rédigé (à relire)

## Prérequis

- [[Équations différentielles]] (n1)

Modèle : $\ddot x+\dfrac{\omega_0}{Q}\dot x+\omega_0^2x=f(t)$. Notion de base : [[Oscillateur harmonique]].

## 1. Régimes libres
Racines de $r^2+\frac{\omega_0}Qr+\omega_0^2=0$ : $Q>\tfrac12$ pseudo-périodique, $Q=\tfrac12$ critique, $Q<\tfrac12$ apériodique. L'énergie $E=\tfrac12\dot x^2+\tfrac12\omega_0^2x^2$ vérifie $\dot E=-\frac{\omega_0}Q\dot x^2\le0$ (sans forçage).

## 2. Résonance
Pour $f=f_0e^{i\omega t}$ : $|X|=f_0\big/\sqrt{(\omega_0^2-\omega^2)^2+(\omega_0\omega/Q)^2}$.
>[!tip]+ Maximum en amplitude ssi $Q>1/\sqrt2$, à $\omega_r=\omega_0\sqrt{1-\frac1{2Q^2}}$.
>*Démonstration.* Minimiser en $s=\omega^2$ le polynôme $(\omega_0^2-s)^2+\omega_0^2s/Q^2$ : $s=\omega_0^2(1-1/2Q^2)$, admissible ssi positif. $\square$

La résonance en **vitesse** est toujours à $\omega_0$, et sa largeur à mi-puissance vaut exactement $\omega_0/Q$.

## 3. Deux oscillateurs couplés
$\ddot x_1=-\omega_0^2x_1-\kappa(x_1-x_2)$ et symétriquement. $x_1+x_2$ oscille à $\omega_0$, $x_1-x_2$ à $\sqrt{\omega_0^2+2\kappa}$. Couplage faible : battements, l'énergie passe de l'un à l'autre.

## 4. Chaîne infinie
$m\ddot u_n=k(u_{n+1}-2u_n+u_{n-1})$. L'onde $u_n=e^{i(qna-\omega t)}$ donne
$$\omega(q)=2\sqrt{k/m}\,\Big|\sin\frac{qa}2\Big|.$$
Pour $qa\ll1$, $\omega\simeq c|q|$ avec $c=a\sqrt{k/m}$ : la limite continue est une corde.

Suite : [[Physique des ondes]] · [[Vibrations moléculaires]]

## Pour continuer

- [[Physique des ondes]]
- [[Électrocinétique et systèmes bouclés]]
- [[Phonons et capacités thermiques]]

## Parcours

- [[Parcours A]] — Physique générale
- [[Parcours C]] — De l'optique à l'optique quantique
- [[Parcours N]] — Physique pour l'agrégation
