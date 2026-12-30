---
title: "Groupe de Lie"
type: notion
domaine: "Fondements mathématiques"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Algèbre linéaire (fiche)|Algèbre linéaire]]"
  - "[[Variété différentielle]]"
related:
  - "[[Théorème de Noether]]"
sources: []
paths:
  - "[[Parcours F]]"
  - "[[Parcours I]]"
tags:
  - encyclopedie
  - notion
---

# Groupe de Lie

> [!abstract] Groupe qui est une variété, symétries continues
> **Fondements mathématiques** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Algèbre linéaire (fiche)|Algèbre linéaire]] (n1)
- [[Variété différentielle]] (n3)

Références : [[07_Groupes_de_Lie]], [[Maths 08 Groupes et algebres de Lie]]. Ici : **groupes matriciels**, c'est-à-dire sous-groupes fermés de $GL_n(\mathbb C)$.

## 1. Définition
Un groupe de Lie est une variété lisse et un groupe, avec $(g,h)\mapsto gh^{-1}$ lisse. **Théorème de Cartan** (admis) : un sous-groupe fermé de $GL_n$ est un groupe de Lie.

## 2. Sous-groupes à un paramètre
>[!tip]+ Tout morphisme continu $\gamma:(\mathbb R,+)\to GL_n$ s'écrit $\gamma(t)=e^{tX}$.
>*Démonstration.* Pour $\varepsilon$ petit, $M=\int_0^\varepsilon\gamma$ est proche de $\varepsilon I$, donc inversible. Or $\gamma(t)M=\int_t^{t+\varepsilon}\gamma$, donc $\gamma$ est $C^1$. En dérivant $\gamma(t+s)=\gamma(s)\gamma(t)$ en $s=0$ : $\gamma'=\gamma'(0)\gamma$. Conclure par unicité ([[Théorème de Cauchy–Lipschitz]]). $\square$

## 3. Compacité et moyennage
Un groupe compact possède une mesure de Haar invariante de masse 1 (admis).
>[!tip]+ Toute représentation de dimension finie d'un groupe compact est unitarisable et complètement réductible.
>*Démonstration.* $(u,v)=\int_G\langle\rho(g)u,\rho(g)v\rangle\,dg$ est un produit scalaire invariant. Alors l'orthogonal d'un sous-espace stable est stable ; on conclut par récurrence sur la dimension. $\square$

## 4. Lemme de Schur
>[!tip]+ Sur $\mathbb C$, un opérateur $T$ commutant à une représentation irréductible **de dimension finie** est scalaire.
>*Démonstration.* $T$ a une valeur propre $\lambda$. $\ker(T-\lambda I)$ est non nul et stable, donc égal à tout l'espace. $\square$

Conséquence : si $[H,U(g)]=0$, $H$ est constant sur chaque composante irréductible **de multiplicité 1** : c'est l'origine des dégénérescences.

## 5. Exemples et topologie
| Groupe | dim | $\pi_1$ | compact |
|---|---|---|---|
| $U(1)$ | 1 | $\mathbb Z$ | oui |
| $SU(2)\cong S^3$ | 3 | $0$ | oui |
| $SO(3)$ | 3 | $\mathbb Z/2$ | oui |
| $SL_2(\mathbb R)$ | 3 | $\mathbb Z$ | non |

## Suite
[[Algèbre de Lie]] · [[SU(2) et SO(3)]] · [[Fibré principal]]

## Pour continuer

- [[Algèbre de Lie]]
- [[Fibré principal]]
- [[SU(2) et SO(3)]]
- [[Théories de jauge]]

## Notions liées

- [[Théorème de Noether]]

## Parcours

- [[Parcours F]] — Mathématiques et physique théorique avancée
- [[Parcours I]] — Les rotations, de la géométrie au spin
