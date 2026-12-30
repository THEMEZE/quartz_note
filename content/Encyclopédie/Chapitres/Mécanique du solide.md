---
title: "Mécanique du solide"
type: chapitre
domaine: "Mécanique classique"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Systèmes de points]]"
related:
  - "[[Calcul tensoriel]]"
sources:
  - "[[Mathématique/Algèbre/I - Arithmétique, Groupes et Anneaux|I - Arithmétique, Groupes et Anneaux]]"
  - "[[Mathématique/Algèbre/II - Groupes (suite de 2.1)|II - Groupes (suite de 2.1)]]"
  - "[[Physique/Mécanique du Solide/IV - Dynamique des systèmes matériels — formulation tensorielle et métrique (nD , torseur)|IV - Dynamique des systèmes matériels — formulation ten]]"
paths:
  - "[[Parcours A]]"
  - "[[Parcours H]]"
tags:
  - encyclopedie
  - chapitre
---

# Mécanique du solide

> [!abstract] Torseurs, tenseur d'inertie, rotation
> **Mécanique classique** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Systèmes de points]] (n2)

## Contenu déjà rédigé

- [[Mathématique/Algèbre/I - Arithmétique, Groupes et Anneaux|I - Arithmétique, Groupes et Anneaux]]
- [[Mathématique/Algèbre/II - Groupes (suite de 2.1)|II - Groupes (suite de 2.1)]]
- [[Physique/Mécanique du Solide/IV - Dynamique des systèmes matériels — formulation tensorielle et métrique (nD , torseur)|IV - Dynamique des systèmes matériels — formulation ten]]

## 1. Champ des vitesses
$\vec v_B=\vec v_A+\vec\omega\times\vec{AB}$ : conséquence de la conservation des distances (si $R(t)$ est une [[Matrice de rotation]], $\dot RR^T$ est antisymétrique).

## 2. Inertie
$I_O=\sum m\big(|r|^2\mathbf 1-rr^T\big)$.
>[!tip]+ Symétrique positive, donc il existe des axes principaux orthogonaux.
>*Démonstration.* $n^TI_On=\sum m\,|\vec r\times\vec n|^2\ge0$ pour $|n|=1$. $\square$

**Huygens** : $I_\Delta=I_{\Delta_G}+Md^2$ (axes parallèles distants de $d$).

## 3. Énergie
$E_c=\tfrac12Mv_G^2+\tfrac12\vec\omega^TI_G\vec\omega$.
>[!example]- Cylindre plein roulant sans glisser
>$I=\tfrac12MR^2$, $v=R\omega$. $E=\tfrac34Mv^2-Mgx\sin\alpha$ constante donne $a=\tfrac23g\sin\alpha$.

## 4. Équations d'Euler (sans couple, axes principaux)
$I_1\dot\omega_1=(I_2-I_3)\,\omega_2\omega_3$, et permutations circulaires.
>[!tip]+ La rotation autour de l'axe **intermédiaire** est instable.
>*Démonstration.* Autour de l'axe 1 : en linéarisant, $\ddot\omega_2=\dfrac{(I_3-I_1)(I_1-I_2)}{I_2I_3}\Omega^2\omega_2$. Le coefficient est positif ssi $I_1$ est strictement entre $I_2$ et $I_3$. $\square$

[[Rotation en mécanique classique]] · [[Tenseur]] · [[Stabilité des équilibres]]

## Pour continuer

- (fin de branche)

## Notions liées

- [[Calcul tensoriel]]

## Parcours

- [[Parcours A]] — Physique générale
- [[Parcours H]] — Déjà rédigé : Mécanique du Solide I → VIII
