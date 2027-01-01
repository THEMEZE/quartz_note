---
title: "Stratégie de synthèse et chimie durable"
type: notion
domaine: "Agrégation de chimie"
niveau: 4
niveau_label: "Master 2"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Mécanismes et sélectivité en chimie organique]]"
  - "[[Stéréochimie]]"
related:
  - "[[Complexes et organométallique]]"
sources: []
paths:
  - "[[Parcours O]]"
tags:
  - encyclopedie
  - notion
---

# Stratégie de synthèse et chimie durable

> [!abstract] Rétrosynthèse, économie d'atomes, facteur E
> **Agrégation de chimie** · niveau 4 (Master 2) · statut : rédigé (à relire)

## Prérequis

- [[Mécanismes et sélectivité en chimie organique]] (n3)
- [[Stéréochimie]] (n3)

**Concours :** leçons « Chimie durable » (L.C. 04), « Stratégies et sélectivités en synthèse organique » (L.C. 06), « Optimisation d'un procédé chimique » (L.C. 25), « Molécules de la santé » (L.C. 12), « Séparations, purifications » (L.C. 02) ; composition de chimie.

## 1. Cours
**Rétrosynthèse.** On part de la molécule cible et on la déconnecte en **synthons** (fragments idéaux) pour remonter à des réactifs disponibles. Outils : déconnexion d'une liaison C–C (organomagnésien, énolate, Diels–Alder, Wittig), **interconversion de groupes fonctionnels**, groupes protecteurs, **convergence** (deux fragments assemblés tard : rendement global $=\prod$ rendements, donc favorisant les synthèses courtes et convergentes : $10$ étapes à $90\%$ donnent $35\%$).
**Mesures de durabilité.** **Économie d'atomes** $\mathrm{EA}=\dfrac{M_{\rm produit}}{\sum M_{\rm réactifs}}$ (selon l'équation bilan ; Trost). **Rendement** $\eta$ ; **efficacité massique** $\mathrm{RME}=\eta\times\mathrm{EA}$ (quand les réactifs sont stœchiométriques) ; **facteur E** $=\dfrac{\text{masse de déchets}}{\text{masse de produit}}$ (Sheldon) ; **PMI** $=\dfrac{\text{masse totale engagée}}{\text{masse de produit}}$ ($\mathrm{PMI}=E+1$). Ordres de grandeur du facteur E : raffinage $<0{,}1$ ; chimie de base $1$–$5$ ; chimie fine $5$–$50$ ; pharmacie $25$–$100$ et plus.
**Les 12 principes de la chimie verte** (Anastas et Warner) : prévention, économie d'atomes, synthèses moins dangereuses, produits plus sûrs, solvants/auxiliaires plus sûrs, efficacité énergétique, matières premières renouvelables, moins de dérivés (protections), **catalyse**, conception pour la dégradation, analyse en temps réel, chimie intrinsèquement sûre.
**Procédés.** Choix $T,P$, stœchiométrie, recyclage, séparation ([[Corps purs et mélanges binaires]]), équilibre contre cinétique ([[Thermodynamique chimique et équilibres]], [[Cinétique homogène et catalyse]]).

## 2. Exercices
>[!question]+ **Ex. 1 — ★ classique : synthèse de l'aspirine**
>Acide salicylique ($138{,}12$ g/mol) + anhydride éthanoïque ($102{,}09$) $\to$ aspirine ($180{,}16$) + acide éthanoïque ($60{,}05$). Économie d'atomes ; efficacité massique pour un rendement de $75\%$.

>[!success]- Solution
>$\mathrm{EA}=180{,}16/(138{,}12+102{,}09)=75{,}0\%$ ; l'acide éthanoïque est le sous-produit. $\mathrm{RME}=0{,}75\times0{,}75=56\%$ (en supposant réactifs stœchiométriques ; avec un excès d'anhydride elle est plus faible). Le sous-produit est valorisable (acide éthanoïque) : **recyclage** comme amélioration possible.

>[!question]+ **Ex. 2 — ★★ astucieux : le rendement d'une synthèse longue**
>Une synthèse linéaire de $10$ étapes, rendement $90\%$ chacune. Rendement global ? Même chose avec une version convergente ($3+3$ étapes puis $1$, soit $4$ étapes sur le chemin le plus long) ; quelle est la conséquence sur le facteur E ?

>[!success]- Solution
>Linéaire : $0{,}9^{10}=0{,}35$. Convergente : chaque branche $0{,}9^3=0{,}73$ et l'assemblage $0{,}9$ donne $0{,}9\times0{,}73=0{,}66$ **par rapport à la branche limitante** : presque le double. Chaque étape ajoute solvants, réactifs, traitements : le facteur E augmente **à peu près linéairement** avec le nombre d'étapes, d'où la recherche de synthèses **courtes** (réactions tandem, « one-pot »), et de voies **sans protection** (principe n°8).

>[!question]+ **Ex. 3 — ★★★ problème : rétrosynthèse d'un alcool tertiaire**
>Proposer trois voies pour le 2-phénylpropan-2-ol. Laquelle choisir ?

>[!success]- Solution
>Cible $\mathrm{PhC(CH_3)_2OH}$ : déconnexion d'une liaison C–C en $\alpha$ de $\mathrm{OH}$. (1) $\mathrm{PhMgBr}$ + propanone ; (2) $\mathrm{CH_3MgBr}$ + acétophénone ; (3) $2\ \mathrm{CH_3MgBr}$ + benzoate de méthyle (deux additions successives, cétone intermédiaire plus réactive que l'ester). **Choix** : (1) ou (2), réactifs bon marché, une seule addition ; (3) consomme **deux équivalents** de réactif et produit du méthanol, donc moins bonne économie d'atomes, mais elle part d'un ester stable. Précautions : milieu **anhydre** (le Grignard est une base forte), hydrolyse en milieu acide faible ($\mathrm{NH_4Cl}$) pour éviter la déshydratation de l'alcool tertiaire en $\alpha$-méthylstyrène.

>[!question]+ **Ex. 4 — ★★★ docteur : ibuprofène, Boots contre BHC**
>Procédé Boots (années 1960, $6$ étapes stœchiométriques) et procédé BHC (années 1990, $3$ étapes catalytiques : acylation de Friedel–Crafts par $\mathrm{HF}$ recyclé, hydrogénation sur nickel de Raney, carbonylation au palladium). Comparer leur économie d'atomes et discuter le rôle de la catalyse.

>[!success]- Solution
>L'ordre de grandeur généralement cité est $\mathrm{EA}\approx40\%$ pour Boots et $\approx77\%$ pour BHC (environ $99\%$ si l'acide éthanoïque coproduit est valorisé). Les raisons : le procédé Boots utilise des réactifs stœchiométriques qui ne se retrouvent pas dans le produit ($\mathrm{AlCl_3}$ en quantité stœchiométrique, chloroacétate, hydroxylamine) et génère des déchets salins ; BHC remplace ces réactifs par des **catalyseurs** régénérés ($\mathrm{HF}$ à la fois solvant et catalyseur, recyclé à plus de $99\%$ ; Ni, Pd) et réduit le nombre d'étapes (donc le facteur E). L'exemple illustre que **la catalyse améliore à la fois l'économie d'atomes et l'énergie**, et que l'évaluation doit inclure la toxicité (HF : dangereux, confiné). Ces valeurs viennent de la littérature de chimie verte et sont à vérifier avec l'équation bilan complète lors d'une leçon.

## Pièges et attendus
- L'économie d'atomes est un critère **théorique** (équation bilan) ; le facteur E est **expérimental** (déchets réels, solvants, lavages).
- « Vert » ne veut pas dire « sans danger » : pesée toxicité/énergie/déchets (analyse du cycle de vie).
- En leçon, relier systématiquement un choix de synthèse à un critère quantifié.

Liens : [[Mécanismes et sélectivité en chimie organique]] · [[Stéréochimie]] · [[Complexes et organométallique]] · [[Cinétique homogène et catalyse]] · [[Thermodynamique chimique et équilibres]]

## Pour continuer

- (fin de branche)

## Notions liées

- [[Complexes et organométallique]]

## Parcours

- [[Parcours O]] — Chimie pour l'agrégation
