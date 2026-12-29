---
title: "SU(2) et SO(3)"
type: notion
domaine: "Fondements mathématiques"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Groupe de Lie]]"
  - "[[Groupe spécial orthogonal]]"
related: []
sources:
  - "[[Unified Science Fondamentale/Corpus/Maths 08 Groupes et algebres de Lie|Maths 08 Groupes et algebres de Lie]]"
paths:
  - "[[Parcours I]]"
tags:
  - encyclopedie
  - notion
---

# SU(2) et SO(3)

> [!abstract] Le revêtement double qui autorise le spin
> **Fondements mathématiques** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Groupe de Lie]] (n3)
- [[Groupe spécial orthogonal]] (n2)

## Contenu déjà rédigé

- [[Unified Science Fondamentale/Corpus/Maths 08 Groupes et algebres de Lie|Maths 08 Groupes et algebres de Lie]]

Référence : [[Maths 08 Groupes et algebres de Lie]]. $\sigma_a\sigma_b=\delta_{ab}I+i\varepsilon_{abc}\sigma_c$.

## 1. $SU(2)$ est la sphère $S^3$
$U=\begin{pmatrix}\alpha&-\bar\beta\\\beta&\bar\alpha\end{pmatrix}$ avec $|\alpha|^2+|\beta|^2=1$. Il est donc simplement connexe.

## 2. Exponentielle
Pour $n$ unitaire, $(n\cdot\sigma)^2=I$, d'où
$$U(n,\theta)=e^{-i\theta\,n\cdot\sigma/2}=\cos\tfrac\theta2\,I-i\sin\tfrac\theta2\,n\cdot\sigma.$$

## 3. Le revêtement
>[!tip]+ $\rho:SU(2)\to SO(3)$, défini par $(\rho(U)v)\cdot\sigma=U(v\cdot\sigma)U^\dagger$, est un morphisme surjectif de noyau $\{\pm I\}$, et $\rho(U(n,\theta))$ est la rotation $R(n,\theta)$.
>*Démonstration.* $X=v\cdot\sigma$ parcourt les hermitiennes de trace nulle et $\det X=-|v|^2$ est conservé : $\rho(U)\in O(3)$, et $\det\rho=1$ par connexité. Posons $f(\theta)=U(n,\theta)XU(n,\theta)^\dagger$. Alors $f'=-\tfrac i2[n\cdot\sigma,f]$ et $[n\cdot\sigma,w\cdot\sigma]=2i(n\times w)\cdot\sigma$, d'où $\dot w=n\times w$ : $w(\theta)=R(n,\theta)v$. Toute rotation a un axe (théorème d'Euler) : surjectivité. Noyau : $U$ commute aux trois $\sigma_a$, donc $U=\lambda I$ avec $\lambda^2=1$. $\square$

## 4. Conséquences
- $SO(3)\cong SU(2)/\{\pm I\}\cong\mathbb{RP}^3$, $\pi_1=\mathbb Z/2$.
- Un lacet de rotations de $2\pi$ n'est pas contractile ; un lacet de $4\pi$ l'est.
- Les états quantiques sont des rayons : les représentations physiques sont celles de $SU(2)$, d'où le spin demi-entier.

## 5. Exemple
$U(z,2\pi)=-I$ : un spineur change de signe, alors que $R(z,2\pi)=I$. Le signe est observable **par interférence** avec un faisceau non tourné.

## Liens
[[Quaternions et rotations]] · [[Moment cinétique et spin]] · [[Labo — Rotations]]

## Pour continuer

- [[Rotation en mécanique quantique]]

## Parcours

- [[Parcours I]] — Les rotations, de la géométrie au spin
