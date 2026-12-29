---
title: "Fibré principal"
type: notion
domaine: "Fondements mathématiques"
niveau: 4
niveau_label: "Master 2"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Variété différentielle]]"
  - "[[Groupe de Lie]]"
related:
  - "[[Connexion]]"
sources:
  - "[[Mathématique/Fibrés|Fibrés]]"
paths:
  - "[[Parcours F]]"
tags:
  - encyclopedie
  - notion
---

# Fibré principal

> [!abstract] Espace total, groupe structural (note source vide)
> **Fondements mathématiques** · niveau 4 (Master 2) · statut : rédigé (à relire)

## Prérequis

- [[Variété différentielle]] (n3)
- [[Groupe de Lie]] (n3)

## Contenu déjà rédigé

- [[Mathématique/Fibrés|Fibrés]]

Référence : [[03_Fibres]]. $G$ groupe de Lie matriciel, $\mathfrak g$ son algèbre.

## 1. Définition
$\pi:P\to M$ avec une action à droite de $G$, et des trivialisations $\pi^{-1}(U)\cong U\times G$ équivariantes : $(x,h)\cdot g=(x,hg)$. Les transitions $g_{\alpha\beta}:U_\alpha\cap U_\beta\to G$ vérifient $g_{\alpha\beta}g_{\beta\gamma}=g_{\alpha\gamma}$.

## 2. Sections et trivialité
>[!tip]+ $P$ est trivial si et seulement s'il admet une section globale.
>*Démonstration.* Si $P=M\times G$, $s(x)=(x,e)$ convient. Réciproquement $(x,g)\mapsto s(x)g$ est lisse, équivariante, et bijective car l'action est libre et transitive sur les fibres ; son inverse est lisse dans chaque trivialisation. $\square$

Une section locale est un **choix de jauge**.

## 3. Connexion
Pour $\xi\in\mathfrak g$, $\xi^\#_p=\frac d{dt}\big|_0\,p\,e^{t\xi}$. Une connexion est $\omega\in\Omega^1(P,\mathfrak g)$ avec
$$\omega(\xi^\#)=\xi,\qquad R_g^*\omega=g^{-1}\omega\,g.$$
Alors $TP=\ker\pi_*\oplus\ker\omega$ (vertical et horizontal).

## 4. Potentiel local
>[!tip]+ Avec $A=s^*\omega$ et $s'=sg$ : $A'=g^{-1}Ag+g^{-1}dg$.
>*Démonstration.* Par la règle de Leibniz, $s'_*X=(R_g)_*s_*X+\big(g^{-1}dg(X)\big)^\#$. Appliquer $\omega$ et ses deux propriétés. $\square$

## 5. Courbure
$\Omega=d\omega+\tfrac12[\omega\wedge\omega]$ est horizontale et équivariante ; $F=s^*\Omega=dA+A\wedge A$.

## 6. Exemple complet : la fibration de Hopf
$S^3=\{|z_1|^2+|z_2|^2=1\}\to S^2$, groupe $U(1)$. La forme $\omega=\bar z_1dz_1+\bar z_2dz_2$ est imaginaire pure (car $d|z|^2=0$), vérifie $\omega(\xi^\#)=\xi$ pour $\xi=i\alpha$ et est invariante : c'est une connexion.

| Carte | Section | Potentiel |
|---|---|---|
| hors pôle sud | $s_N=(\cos\frac\theta2,\ e^{i\phi}\sin\frac\theta2)$ | $A_N=\frac i2(1-\cos\theta)\,d\phi$ |
| hors pôle nord | $s_S=(e^{-i\phi}\cos\frac\theta2,\ \sin\frac\theta2)$ | $A_S=-\frac i2(1+\cos\theta)\,d\phi$ |

Recollement : $s_N=s_Se^{i\phi}$, et bien $A_N-A_S=i\,d\phi=g^{-1}dg$. Courbure globale :
$$F=\tfrac i2\sin\theta\,d\theta\wedge d\phi,\qquad c_1=\frac{i}{2\pi}\int_{S^2}F=-1.$$
$c_1\neq0$ : **pas de potentiel global**, donc fibré non trivial. C'est le monopôle de Dirac de charge minimale (signe fixé par l'orientation).

## 7. Fibré associé
$E=P\times_\rho V$, avec $(pg,v)\sim(p,\rho(g)v)$. La connexion induit $D=d+\rho_*(A)$ : voir [[Théories de jauge]].

## Pour continuer

- (fin de branche)

## Notions liées

- [[Connexion]]

## Parcours

- [[Parcours F]] — Mathématiques et physique théorique avancée
