---
title: "Géodésique"
type: notion
domaine: "Relativité et gravitation"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Métrique]]"
  - "[[Principe de moindre action]]"
related:
  - "[[Relativité générale]]"
sources: []
paths:
  - "[[Parcours E]]"
tags:
  - encyclopedie
  - notion
---

# Géodésique

> [!abstract] Extremum de longueur, autoparallèle
> **Relativité et gravitation** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Métrique]] (n2)
- [[Principe de moindre action]] (n3)

Variété munie d'une [[Métrique]] $g$ et de la [[Connexion]] de Levi-Civita
$$\Gamma^\lambda_{\mu\nu}=\tfrac12g^{\lambda\sigma}(\partial_\mu g_{\sigma\nu}+\partial_\nu g_{\sigma\mu}-\partial_\sigma g_{\mu\nu}).$$

## 1. Deux définitions équivalentes
Autoparallèle : $\ddot x^\lambda+\Gamma^\lambda_{\mu\nu}\dot x^\mu\dot x^\nu=0$.
>[!tip]+ Ce sont les extrémales, à extrémités fixées, de $\int\tfrac12g_{\mu\nu}\dot x^\mu\dot x^\nu d\lambda$.
>*Démonstration.* Euler–Lagrange : $\dfrac d{d\lambda}(g_{\sigma\nu}\dot x^\nu)=\tfrac12\partial_\sigma g_{\mu\nu}\dot x^\mu\dot x^\nu$. Le membre de gauche vaut $g_{\sigma\nu}\ddot x^\nu+\partial_\mu g_{\sigma\nu}\dot x^\mu\dot x^\nu$ ; on symétrise en $\mu\nu$ puis on contracte avec $g^{\lambda\sigma}$. $\square$

## 2. Lois de conservation
- $g_{\mu\nu}\dot x^\mu\dot x^\nu$ est constant (la connexion est compatible avec $g$) : le genre temps, lumière ou espace ne change pas.
- Si $g$ ne dépend pas de $x^a$, alors $p_a=g_{a\nu}\dot x^\nu$ est constant ([[Théorème de Noether]]).

## 3. Exemple : la sphère
$ds^2=d\theta^2+\sin^2\theta\,d\phi^2$ :
$$\ddot\theta-\sin\theta\cos\theta\,\dot\phi^2=0,\qquad\frac d{d\lambda}(\sin^2\theta\,\dot\phi)=0.$$
L'équateur $\theta=\pi/2$ est solution ; par [[Matrice de rotation|rotation]], tous les grands cercles le sont.

## 4. Extrémale n'est pas minimum
Sur la sphère, un arc de grand cercle plus long que $\pi$ n'est plus le plus court. En espace-temps, une géodésique de genre temps **maximise** localement le temps propre.

Suite : [[Relativité générale]]

## Pour continuer

- [[Relativité générale]]

## Notions liées

- [[Relativité générale]]

## Parcours

- [[Parcours E]] — De la géométrie à la relativité générale
