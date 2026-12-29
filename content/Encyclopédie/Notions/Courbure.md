---
title: "Courbure"
type: notion
domaine: "Fondements mathématiques"
niveau: 4
niveau_label: "Master 2"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Connexion]]"
related:
  - "[[Équations d'Einstein]]"
sources:
  - "[[Unified Science Fondamentale/The Theory of Everything/sources/Unified Science Fondamentale/ChatGPT-Connexion et courbure|ChatGPT-Connexion et courbure]]"
paths:
  - "[[Parcours E]]"
  - "[[Parcours F]]"
tags:
  - encyclopedie
  - notion
---

# Courbure

> [!abstract] Obstruction au transport parallèle : R = dω + ω∧ω
> **Fondements mathématiques** · niveau 4 (Master 2) · statut : rédigé (à relire)

## Prérequis

- [[Connexion]] (n4)

## Contenu déjà rédigé

- [[Unified Science Fondamentale/The Theory of Everything/sources/Unified Science Fondamentale/ChatGPT-Connexion et courbure|ChatGPT-Connexion et courbure]]

**Conventions** : $D=d+A$ (voir [[Connexion]]).

## 1. Définition
Sur les formes à valeurs dans $E$, $D(\psi)=d\psi+A\wedge\psi$. Alors
$$D^2\psi=d(A\wedge\psi)+A\wedge d\psi+A\wedge A\wedge\psi=F\wedge\psi,\qquad\boxed{F=dA+A\wedge A}$$
car $d(A\wedge\psi)=dA\wedge\psi-A\wedge d\psi$. Ainsi $D^2$ ne dérive plus $\psi$ : la courbure est un **tenseur**.

En composantes : $F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu+[A_\mu,A_\nu]=[D_\mu,D_\nu]$.

## 2. Covariance
>[!tip]+ $F'=g^{-1}Fg$.
>*Démonstration.* $D'=g^{-1}\circ D\circ g$ sur les composantes (car $A'=g^{-1}Ag+g^{-1}dg$), donc $D'^2=g^{-1}D^2g$. $\square$

Si $G$ est abélien, $F$ est invariante.

## 3. Identité de Bianchi
>[!tip]+ $DF\doteq dF+A\wedge F-F\wedge A=0$.
>*Démonstration.* $dF=dA\wedge A-A\wedge dA$. Or
>$$A\wedge F-F\wedge A=A\wedge dA+A^3-dA\wedge A-A^3.$$
>La somme est nulle. $\square$

## 4. Courbure nulle
>[!tip]+ Théorème. $F=0$ sur une boule $U$ si et seulement s'il existe $g:U\to GL_r$ avec $A'=0$.
>*Démonstration.* Si $A'=0$, $F'=0$ donc $F=0$. Réciproque : on cherche $h$ vérifiant $dh=-Ah$. Les conditions de compatibilité sont $d(Ah)=dA\,h-A\wedge dh=(dA+A\wedge A)h=Fh=0$. Le théorème de Frobenius (admis) fournit alors $h$ inversible avec $h(x_0)=I$. Prendre $g=h$ : $A'=h^{-1}(Ah+dh)=0$. $\square$

Sur un domaine non simplement connexe, $F=0$ n'implique **pas** $H_\gamma=I$ (Aharonov–Bohm).

## 5. Holonomie d'un petit lacet
Pour un carré de côté $\varepsilon$ dans le plan $(x^\mu,x^\nu)$, parcouru $\mu$ puis $\nu$ :
$$H=I-\varepsilon^2F_{\mu\nu}+O(\varepsilon^3).$$
*Idée de preuve :* en jauge de Fock–Schwinger au coin, $A_\nu(x)=\tfrac12x^\mu F_{\mu\nu}+O(x^2)$, et $-\oint A=-\varepsilon^2F_{\mu\nu}+\dots$

## 6. Exemple : la sphère
Avec la connexion de [[Connexion]], $A\wedge A=0$ (une seule 1-forme $d\phi$) et
$$F=dA=\begin{pmatrix}0&1\\-1&0\end{pmatrix}\sin\theta\,d\theta\wedge d\phi,$$
soit $F^\theta{}_\phi=\mathrm{vol}$ : **courbure de Gauss $K=1$**. Vérification de Gauss–Bonnet : $\int K\,\mathrm{vol}=4\pi=2\pi\chi(S^2)$. L'angle d'holonomie de la calotte, $2\pi(1-\cos\theta_0)$, est bien $\int K\,\mathrm{vol}$.

## 7. Riemann
Pour Levi-Civita : $R^\rho{}_{\sigma\mu\nu}=(F_{\mu\nu})^\rho{}_\sigma$ avec $(A_\mu)^\rho{}_\sigma=\Gamma^\rho{}_{\mu\sigma}$. La gravité lit $F$ comme champ gravitationnel ([[Relativité générale]]).

## Pour continuer

- [[Relativité générale]]
- [[Yang–Mills]]

## Notions liées

- [[Équations d'Einstein]]

## Parcours

- [[Parcours E]] — De la géométrie à la relativité générale
- [[Parcours F]] — Mathématiques et physique théorique avancée
