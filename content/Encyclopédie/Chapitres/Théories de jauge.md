---
title: "Théories de jauge"
type: chapitre
domaine: "Théories des champs"
niveau: 4
niveau_label: "Master 2"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Champs électromagnétiques]]"
  - "[[Connexion]]"
  - "[[Groupe de Lie]]"
related:
  - "[[Fibré principal]]"
sources:
  - "[[Unified Science Fondamentale/Théorie de jauge|Théorie de jauge]]"
  - "[[Unified Science Fondamentale/The Theory of Everything/sources/Unified Science Fondamentale/Quelques Notation pour théorie de jauge|Quelques Notation pour théorie de jauge]]"
  - "[[Unified Science Fondamentale/Théorie de jauge en électromagnétisme et Yang–Mills|Théorie de jauge en électromagnétisme et Yang–Mills]]"
paths:
  - "[[Parcours F]]"
  - "[[Parcours G]]"
tags:
  - encyclopedie
  - chapitre
---

# Théories de jauge

> [!abstract] U(1), Yang–Mills, gravité comme jauge
> **Théories des champs** · niveau 4 (Master 2) · statut : rédigé (à relire)

## Prérequis

- [[Champs électromagnétiques]] (n4)
- [[Connexion]] (n4)
- [[Groupe de Lie]] (n3)

## Contenu déjà rédigé

- [[Unified Science Fondamentale/Théorie de jauge|Théorie de jauge]]
- [[Unified Science Fondamentale/The Theory of Everything/sources/Unified Science Fondamentale/Quelques Notation pour théorie de jauge|Quelques Notation pour théorie de jauge]]
- [[Unified Science Fondamentale/Théorie de jauge en électromagnétisme et Yang–Mills|Théorie de jauge en électromagnétisme et Yang–Mills]]

Conventions de [[03_Jauge_EM_YM_Gravite]] : $D_\mu=\partial_\mu+A_\mu$, $A_\mu$ anti-hermitien, signature $-+++$.

## 1. Principe
Une symétrie globale $\psi\to g^{-1}\psi$ ($g\in G$ unitaire constant) devient locale si l'on remplace $\partial$ par $D$, avec
$$\psi'=g^{-1}\psi,\qquad A'=g^{-1}Ag+g^{-1}dg.$$
>[!tip]+ $D'\psi'=g^{-1}D\psi$.
>*Démonstration.* $d(g^{-1}\psi)=-g^{-1}dg\,g^{-1}\psi+g^{-1}d\psi$, et $A'g^{-1}\psi=g^{-1}A\psi+g^{-1}dg\,g^{-1}\psi$. Sommer. $\square$

## 2. Lagrangien
$$\mathcal L=-(D_\mu\psi)^\dagger(D^\mu\psi)-V(\psi^\dagger\psi)-\frac1{4g_c^2}F^a_{\mu\nu}F^{a\,\mu\nu}$$
($g_c$ : couplage, distinct de la transformation $g$). Chaque terme est invariant : $D\psi$ et $\psi$ tournent par $g^{-1}$, $F$ par conjugaison ([[Courbure]]). Un terme de masse $A_\mu A^\mu$ ne l'est pas.

## 3. Cas $U(1)$
$A_\mu^{conn}=-\dfrac{iq}{\hbar}A_\mu$, d'où $D_\mu=\partial_\mu-\dfrac{iq}\hbar A_\mu$ et $[D_\mu,D_\nu]=-\dfrac{iq}\hbar F_{\mu\nu}$. Avec $g=e^{-iq\chi/\hbar}$ : $\psi'=e^{iq\chi/\hbar}\psi$, $A'_\mu=A_\mu+\partial_\mu\chi$.

## 4. Courant et conservation ($U(1)$, $\hbar=1$)
Ici $A_\mu$ est le potentiel physique, $D_\mu=\partial_\mu-iqA_\mu$, et le terme de jauge est $-\tfrac14F_{\mu\nu}F^{\mu\nu}$. La variation en $A_\nu$ du terme de matière donne
$$J^\nu=iq\big[(D^\nu\psi)^\dagger\psi-\psi^\dagger D^\nu\psi\big],$$
et l'équation du champ $\partial_\mu F^{\mu\nu}=-J^\nu$.
>[!tip]+ $\partial_\nu J^\nu=0$ sur les solutions.
>*Démonstration.* $\partial_\nu\partial_\mu F^{\mu\nu}=0$ identiquement (symétrique contre antisymétrique). $\square$

C'est le [[Deuxième théorème de Noether]] : la symétrie locale impose une **identité** sur les équations du champ.

## 5. Exemple : Aharonov–Bohm
Solénoïde de flux $\Phi$, et $B=0$ à l'extérieur, où $A=\frac{\Phi}{2\pi}d\varphi$. Localement $F=0$, mais
$$H=\exp\Big(\frac{iq}\hbar\oint A\Big)=e^{iq\Phi/\hbar}.$$
La phase est observable par interférence et disparaît seulement si $\Phi\in\frac{2\pi\hbar}{q}\mathbb Z$.

## 6. Dictionnaire
| Géométrie | Physique |
|---|---|
| [[Fibré principal]] | choix du groupe et du secteur topologique |
| section | jauge |
| [[Connexion]] | potentiel |
| [[Courbure]] | champ |
| holonomie | boucle de Wilson |

La gravité suit le schéma « connexion, courbure, Bianchi » mais son action est **linéaire** en courbure, pas quadratique comme [[Yang–Mills]].

## Pour continuer

- [[Deuxième théorème de Noether]]
- [[Yang–Mills]]
- [[Théories topologiques des champs]]
- [[Supergravité (fiche)|Supergravité]]

## Notions liées

- [[Fibré principal]]

## Parcours

- [[Parcours F]] — Mathématiques et physique théorique avancée
- [[Parcours G]] — Le fil de Noether
