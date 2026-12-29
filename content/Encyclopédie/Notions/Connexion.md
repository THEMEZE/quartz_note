---
title: "Connexion"
type: notion
domaine: "Fondements mathématiques"
niveau: 4
niveau_label: "Master 2"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Variété différentielle]]"
  - "[[Tenseur]]"
related:
  - "[[Courbure]]"
sources:
  - "[[Mathématique/Connexions|Connexions]]"
  - "[[Unified Science Fondamentale/The Theory of Everything/sources/Unified Science Fondamentale/ChatGPT-Connexion et courbure|ChatGPT-Connexion et courbure]]"
paths:
  - "[[Parcours E]]"
  - "[[Parcours F]]"
tags:
  - encyclopedie
  - notion
---

# Connexion

> [!abstract] Transport parallèle, dérivée covariante
> **Fondements mathématiques** · niveau 4 (Master 2) · statut : rédigé (à relire)

## Prérequis

- [[Variété différentielle]] (n3)
- [[Tenseur]] (n3)

## Contenu déjà rédigé

- [[Mathématique/Connexions|Connexions]]
- [[Unified Science Fondamentale/The Theory of Everything/sources/Unified Science Fondamentale/ChatGPT-Connexion et courbure|ChatGPT-Connexion et courbure]]

**Conventions** (celles de [[04_Connexions]]) : $E\to M$ fibré vectoriel de rang $r$, $D=d+A$, $A$ 1-forme à valeurs matricielles, sommation sur les indices répétés.

## 1. Définition
Une connexion est une application $\mathbb R$-linéaire $\nabla:\Gamma(E)\to\Omega^1(M,E)$ telle que
$$\nabla(f\sigma)=df\otimes\sigma+f\,\nabla\sigma.$$
Dans un repère local $e=(e_1,\dots,e_r)$, $\nabla e_b=A^a{}_b\,e_a$, et pour $\sigma=e_a\psi^a$ : $\nabla\sigma=e\,(d\psi+A\psi)$.

## 2. Existence et structure affine
>[!tip]+ Proposition. Tout fibré vectoriel admet une connexion, et l'ensemble des connexions est un espace affine dirigé par $\Omega^1(M,\mathrm{End}\,E)$.
>*Démonstration.* Soit $(U_i)$ des ouverts trivialisants, $\nabla^i=d$ sur $U_i$, et $(\rho_i)$ une partition de l'unité subordonnée. Posons $\nabla=\sum\rho_i\nabla^i$ : $\nabla(f\sigma)=\sum\rho_i(df\,\sigma+f\nabla^i\sigma)=df\,\sigma+f\nabla\sigma$ car $\sum\rho_i=1$. Enfin $(\nabla-\nabla')(f\sigma)=f(\nabla-\nabla')\sigma$ : la différence est $C^\infty(M)$-linéaire, donc tensorielle. $\square$

## 3. Changement de jauge
>[!tip]+ Si $e'=e\,g$ avec $g:U\to GL_r$, alors $\psi'=g^{-1}\psi$ et $A'=g^{-1}Ag+g^{-1}dg$.
>*Démonstration.* $\sigma=e\psi=e'\psi'$ donne $\psi'=g^{-1}\psi$. Ensuite $\nabla e'=\nabla(eg)=e\,Ag+e\,dg=e'(g^{-1}Ag+g^{-1}dg)$. $\square$

## 4. Transport parallèle
Le long de $\gamma:[0,1]\to U$, $\sigma$ est parallèle si $\dot\psi+A(\dot\gamma)\psi=0$. C'est une [[Équations différentielles|EDO]] linéaire : solution unique sur tout $[0,1]$, $\psi(1)=H_\gamma\psi(0)$ avec
$$H_\gamma=\mathcal P\exp\Big(-\int_\gamma A\Big),\qquad H'_\gamma=g(\gamma(1))^{-1}H_\gamma\,g(\gamma(0)).$$
*Preuve de la seconde formule :* $\psi'=g^{-1}\psi$ aux deux extrémités. Pour un lacet, la classe de conjugaison de $H_\gamma$ (donc $\mathrm{tr}H_\gamma$, boucle de Wilson) est invariante de jauge. $\square$

## 5. Levi-Civita
>[!tip]+ Théorème. Sur $(M,g)$, il existe une unique connexion sur $TM$ sans torsion et compatible avec $g$.
>*Démonstration.* La compatibilité donne $Xg(Y,Z)=g(\nabla_XY,Z)+g(Y,\nabla_XZ)$. Écrivons-la pour les trois permutations circulaires, ajoutons les deux premières, retranchons la troisième, et utilisons $\nabla_XY-\nabla_YX=[X,Y]$ :
>$$\begin{aligned}2g(\nabla_XY,Z)={}&Xg(Y,Z)+Yg(Z,X)-Zg(X,Y)\\&+g([X,Y],Z)-g([Y,Z],X)+g([Z,X],Y).\end{aligned}$$
>Le membre de droite ne dépend pas de $\nabla$ : unicité. Il est $C^\infty$-linéaire en $Z$, donc définit $\nabla_XY$, et l'on vérifie les axiomes : existence. $\square$

En coordonnées : $\Gamma^\lambda{}_{\mu\nu}=\tfrac12g^{\lambda\sigma}(\partial_\mu g_{\sigma\nu}+\partial_\nu g_{\sigma\mu}-\partial_\sigma g_{\mu\nu})$.

## 6. Exemple calculé : la sphère unité
$g=d\theta^2+\sin^2\theta\,d\phi^2$ donne
$$\Gamma^\theta{}_{\phi\phi}=-\sin\theta\cos\theta,\qquad\Gamma^\phi{}_{\theta\phi}=\cot\theta.$$
Dans le repère orthonormé $(e_\theta,e_\phi)=(\partial_\theta,\ \partial_\phi/\sin\theta)$ :
$$A=\begin{pmatrix}0&-\cos\theta\\\cos\theta&0\end{pmatrix}d\phi\ \in\mathfrak{so}(2).$$
Le long du parallèle $\theta=\theta_0$, $A(\dot\gamma)$ est constant, donc $H=\exp(-2\pi\cos\theta_0\,J)$ avec $J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$. L'angle de rotation vaut $-2\pi\cos\theta_0\equiv2\pi(1-\cos\theta_0)$ : c'est **l'angle solide** de la calotte. Le pendule de Foucault réalise ce transport.

## Suite
[[Courbure]] mesure la dépendance de $H_\gamma$ au chemin.

## Pour continuer

- [[Courbure]]
- [[Théories de jauge]]

## Notions liées

- [[Courbure]]

## Parcours

- [[Parcours E]] — De la géométrie à la relativité générale
- [[Parcours F]] — Mathématiques et physique théorique avancée
