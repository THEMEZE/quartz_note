---
title: "Relativité générale"
type: chapitre
domaine: "Relativité et gravitation"
niveau: 4
niveau_label: "Master 2"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Relativité restreinte]]"
  - "[[Courbure]]"
  - "[[Géodésique]]"
related: []
sources: []
paths:
  - "[[Parcours E]]"
tags:
  - encyclopedie
  - chapitre
---

# Relativité générale

> [!abstract] Principe d'équivalence, métrique dynamique
> **Relativité et gravitation** · niveau 4 (Master 2) · statut : rédigé (à relire)

## Prérequis

- [[Relativité restreinte]] (n2)
- [[Courbure]] (n4)
- [[Géodésique]] (n3)

La gravitation est décrite par la géométrie d'une métrique lorentzienne ($-+++$, $x^0=ct$).

## 1. Principes
**Équivalence** : en chaque point on peut choisir des coordonnées où $g=\eta$ et $\Gamma=0$ ; la courbure, elle, ne peut pas être annulée par un choix de coordonnées. **Mouvement libre** : [[Géodésique]].

## 2. Limite newtonienne
Champ faible et statique, $g_{00}=-1-2\Phi/c^2$, vitesses $\ll c$. L'équation géodésique donne $\ddot x^i\simeq-\Gamma^i_{00}c^2$, avec $\Gamma^i_{00}=-\tfrac12\partial_ig_{00}=\partial_i\Phi/c^2$. Donc $\ddot{\vec x}=-\nabla\Phi$. $\square$

## 3. Schwarzschild
Extérieur vide à symétrie sphérique :
$$ds^2=-f\,c^2dt^2+\frac{dr^2}f+r^2d\Omega^2,\qquad f=1-\frac{r_s}r,\quad r_s=\frac{2GM}{c^2}.$$
$r=r_s$ est un horizon (singularité de coordonnées) ; $r=0$ est une vraie singularité, car $R_{abcd}R^{abcd}=12r_s^2/r^6$.

## 4. Orbites
Plan équatorial, $E=fc^2\,dt/d\tau$ et $L=r^2d\phi/d\tau$ constants. Avec $u=1/r$, la normalisation de la vitesse, dérivée en $\phi$, donne
$$u''+u=\frac{GM}{L^2}+\frac{3GM}{c^2}u^2.$$
Le dernier terme est la correction à Kepler ([[Problème de Kepler]]).

>[!tip]+ Précession : $\Delta\phi\simeq\dfrac{6\pi GM}{c^2a(1-e^2)}$ par orbite.
>*Démonstration au premier ordre.* Poser $u_0=(1+e\cos\phi)/p$, $p=a(1-e^2)$. Dans $3GMu_0^2/c^2$, seul le terme en $\cos\phi$ est résonant ; il produit $u_1=\dfrac{3GMe}{c^2p^2}\phi\sin\phi$. Ainsi $u\simeq\big(1+e\cos((1-\delta)\phi)\big)/p$ avec $\delta=3GM/(c^2p)$, et l'avance vaut $2\pi\delta$. $\square$

Mercure : $\approx43''$ par siècle ([[Précession de Mercure]]).

## 5. Lumière
$u''+u=3GMu^2/c^2$. Avec $u_0=\sin\phi/b$, la correction est $u_1=\dfrac{GM}{c^2b^2}(1+\cos^2\phi)$ ; les asymptotes donnent la déflexion $4GM/(c^2b)$, soit $1{,}75''$ au bord du Soleil.

## 6. Décalage gravitationnel
Entre deux observateurs statiques : $\nu_{recu}/\nu_{emis}=\sqrt{f_{emis}/f_{recu}}$.

Suite : [[Équations d'Einstein]]

## Pour continuer

- [[Équations d'Einstein]]
- [[Précession de Mercure]]
- [[Supergravité (fiche)|Supergravité]]
- [[Théorie des cordes]]
- [[Gravitation quantique]]

## Parcours

- [[Parcours E]] — De la géométrie à la relativité générale
