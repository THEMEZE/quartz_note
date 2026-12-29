---
title: "Analyse fonctionnelle"
type: chapitre
domaine: "Fondements mathématiques"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Espace de Hilbert]]"
  - "[[Analyse de Fourier]]"
related: []
sources: []
paths: []
tags:
  - encyclopedie
  - chapitre
---

# Analyse fonctionnelle

> [!abstract] Opérateurs, spectre, distributions
> **Fondements mathématiques** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Espace de Hilbert]] (n3)
- [[Analyse de Fourier]] (n2)

## 1. Opérateurs bornés
$\|A\|=\sup_{\|x\|=1}\|Ax\|$. Pour $A$ linéaire entre espaces normés : **borné ⇔ continu**.

## 2. Spectre
$\sigma(A)=\{\lambda:A-\lambda I\ \text{sans inverse borné}\}$.
>[!tip]+ Sur un espace de Banach, $|\lambda|>\|A\|\Rightarrow\lambda\notin\sigma(A)$.
>*Démonstration.* $-\lambda^{-1}\sum_n(A/\lambda)^n$ converge en norme et inverse $A-\lambda I$. $\square$

>[!example]- Un spectre sans valeur propre
>$(Mf)(x)=xf(x)$ sur $L^2[0,1]$ : $xf=\lambda f$ impose $f=0$ p.p. Pourtant $\sigma(M)=[0,1]$, car des fonctions concentrées près de $\lambda$ rendent $\|(M-\lambda)f\|/\|f\|$ arbitrairement petit.

## 3. Auto-adjoint borné : spectre réel
>[!tip]+ Si $A=A^\dagger$ borné, $\sigma(A)\subset\mathbb R$.
>*Démonstration.* Si $\lambda=a+ib$, $b\ne0$ : $\|(A-\lambda)x\|^2=\|(A-a)x\|^2+b^2\|x\|^2$. Donc $A-\lambda$ est injectif à image fermée ; l'orthogonal de l'image est $\ker(A-\bar\lambda)=0$. $\square$

## 4. Non borné : le domaine compte
Pour $p=-i\,d/dx$ sur $[0,L]$, l'intégration par parties laisse le terme $-i[\bar f g]_0^L$. Avec $f(0)=f(L)=0$, $p$ est symétrique mais **pas** auto-adjoint. Les extensions auto-adjointes imposent $f(L)=e^{i\theta}f(0)$, et le spectre $(\theta+2\pi n)/L$ dépend de $\theta$.

## 5. Théorèmes admis
Spectral : $A=\int\lambda\,dE_\lambda$. Stone : les groupes unitaires fortement continus sont les $e^{-itA}$, $A$ auto-adjoint.

[[Espace de Hilbert]] · [[Distributions tempérées]] · [[Formalisme quantique]]

## Pour continuer

- (fin de branche)
