---
title: "Précipitation et complexation"
type: notion
domaine: "Agrégation de chimie"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Acides et bases en solution]]"
related: []
sources: []
paths:
  - "[[Parcours O]]"
tags:
  - encyclopedie
  - notion
---

# Précipitation et complexation

> [!abstract] Solubilité, EDTA, Mohr, séparation du fer
> **Agrégation de chimie** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Acides et bases en solution]] (n2)

**Concours :** leçons « Solubilité » (L.C. 28), « Dosages » (L.C. 07), « Synthèses inorganiques » (L.C. 05), « Détermination de constantes d'équilibre » (L.C. 21) ; composition de chimie.

## 1. Cours
**Produit de solubilité.** Pour $\mathrm{M}_p\mathrm{X}_q(s)\rightleftharpoons p\mathrm M^{q+}+q\mathrm X^{p-}$ : $K_s=[\mathrm M^{q+}]^p[\mathrm X^{p-}]^q$ (à l'équilibre, **avec solide présent**). Solubilité $s$ : par exemple $\mathrm{AgCl}$ : $s=\sqrt{K_s}$. Effet d'ion commun ($s$ diminue), effet de pH (hydroxydes, sels d'acide faible : $s$ augmente en milieu acide), effet de complexation ($s$ augmente), voir ci-dessous. Condition de précipitation : $Q>K_s$.
**Complexes.** $\mathrm M+n\mathrm L\rightleftharpoons \mathrm{ML}_n$, constante globale $\beta_n=\prod K_{f,i}$ ($\mathrm{p}K_d=\log\beta_n$ pour la dissociation globale). L'EDTA ($\mathrm H_4Y$) forme des complexes $1:1$ très stables avec la plupart des cations. La **constante conditionnelle** $K'=K_f\,\alpha_{Y^{4-}}(\mathrm{pH})$ tient compte de la protonation du ligand : $\log\alpha_{Y^{4-}}=-13{,}5;\ -8{,}4;\ -4{,}7;\ -2{,}3;\ -0{,}45$ à $\mathrm{pH}=2,4,6,8,10$. Un dosage est faisable si $\log K'C\gtrsim6$.
**Lien avec l'oxydoréduction.** La complexation modifie le potentiel : $E^\circ(\mathrm{ML_{ox}}/\mathrm{ML_{red}})=E^\circ(\mathrm M_{ox}/\mathrm M_{red})+0{,}059\log(\beta_{red}/\beta_{ox})$ (pour $n=1$).

## 2. Exercices
>[!question]+ **Ex. 1 — ★ classique : le chlorure d'argent**
>$\mathrm pK_s(\mathrm{AgCl})=9{,}75$. Solubilité dans l'eau pure, dans $\mathrm{NaCl}$ à $0{,}10$ mol/L, puis dans $\mathrm{NH_3}$ à $1{,}0$ mol/L ($\mathrm{Ag^++2NH_3\rightleftharpoons Ag(NH_3)_2^+}$, $\log\beta_2=7{,}2$).

>[!success]- Solution
>Eau : $s=10^{-4{,}875}=1{,}33\times10^{-5}$ mol/L. Avec $[\mathrm{Cl^-}]=0{,}10$ : $s=K_s/0{,}10=1{,}8\times10^{-9}$ mol/L (effet d'ion commun, $7\,500$ fois moindre). Avec $\mathrm{NH_3}$ : $\mathrm{AgCl+2NH_3\rightleftharpoons Ag(NH_3)_2^++Cl^-}$, $K=K_s\beta_2=10^{-2{,}55}=2{,}8\times10^{-3}$ ; $s^2/(1-2s)^2=K$ donne $s=0{,}048$ mol/L : le précipité se redissout dans l'ammoniac concentré (test de reconnaissance de $\mathrm{AgCl}$ parmi les halogénures d'argent).

>[!question]+ **Ex. 2 — ★★ astucieux : le dosage de Mohr**
>On dose $\mathrm{Cl^-}$ par $\mathrm{Ag^+}$ en présence d'un peu de chromate (indicateur) : le point final est l'apparition du précipité rouge $\mathrm{Ag_2CrO_4}$ ($\mathrm pK_s=12$). Quelle concentration en chromate faut-il pour que le virage coïncide avec l'équivalence ?

>[!success]- Solution
>À l'équivalence $[\mathrm{Ag^+}]=\sqrt{K_s(\mathrm{AgCl})}=1{,}33\times10^{-5}$ mol/L. $\mathrm{Ag_2CrO_4}$ apparaît pour $[\mathrm{CrO_4^{2-}}]=K_s'/[\mathrm{Ag^+}]^2=10^{-12}/1{,}78\times10^{-10}=5{,}6\times10^{-3}$ mol/L. En pratique on prend $\sim5\times10^{-3}$ mol/L (la couleur du chromate gêne la détection : valeur légèrement plus faible, correction à l'aide d'un témoin). Le dosage exige $\mathrm{pH}\in[6{,}5;10]$ (en milieu acide $\mathrm{CrO_4^{2-}}$ est protoné ; en milieu basique $\mathrm{Ag_2O}$ précipite).

>[!question]+ **Ex. 3 — ★★★ problème : séparer $\mathrm{Fe^{3+}}$ de $\mathrm{Fe^{2+}}$**
>$[\mathrm{Fe^{3+}}]=[\mathrm{Fe^{2+}}]=0{,}010$ mol/L, $\mathrm pK_s(\mathrm{Fe(OH)_3})=38$, $\mathrm pK_s(\mathrm{Fe(OH)_2})=15$. Calculer les pH de début de précipitation, et le pH de précipitation quasi complète ($[\mathrm{Fe^{3+}}]=10^{-6}$ mol/L). Fenêtre de séparation ?

>[!success]- Solution
>$\mathrm{Fe(OH)_3}$ : $[\mathrm{OH^-}]=(10^{-38}/10^{-2})^{1/3}=10^{-12}$, $\mathrm{pH}=2{,}0$ ; précipitation complète : $[\mathrm{OH^-}]=(10^{-38}/10^{-6})^{1/3}=10^{-10{,}67}$, $\mathrm{pH}=3{,}33$. $\mathrm{Fe(OH)_2}$ : $[\mathrm{OH^-}]=(10^{-15}/10^{-2})^{1/2}=10^{-6{,}5}$, $\mathrm{pH}=7{,}5$. À $\mathrm{pH}\in[3{,}4;\,7{,}4]$ le fer(III) est précipité et le fer(II) reste en solution : c'est la méthode de **séparation sélective** (traitement d'un minerai, élimination du fer d'une eau). Les calculs supposent $\mathrm{Fe^{3+}}$ seul : en réalité les complexes hydroxo ($\mathrm{FeOH^{2+}}$) élargissent la zone de pH et se manifestent dès $\mathrm{pH}\approx1{,}5$.

>[!question]+ **Ex. 4 — ★★★ docteur : complexation et pouvoir oxydant**
>$E^\circ(\mathrm{Fe^{3+}/Fe^{2+}})=0{,}77$ V et $E^\circ(\mathrm{Fe(CN)_6^{3-}/Fe(CN)_6^{4-}})=0{,}36$ V. Déduire le rapport $\beta(\mathrm{Fe(CN)_6^{3-}})/\beta(\mathrm{Fe(CN)_6^{4-}})$. Pourquoi l'EDTA dosant $\mathrm{Ca^{2+}}$ à $\mathrm{pH}\ 10$ mais pas à $\mathrm{pH}\ 4$ ($\log K_f=10{,}7$, $C=0{,}01$ mol/L) ?

>[!success]- Solution
>Avec ligand, $[\mathrm{Fe^{3+}}]=[\mathrm{FeL_{ox}}]/\beta_{ox}[L]^n$ et $[\mathrm{Fe^{2+}}]=[\mathrm{FeL_{red}}]/\beta_{red}[L]^n$, d'où $E^\circ_{\rm cplx}=E^\circ+0{,}059\log(\beta_{red}/\beta_{ox})$. Ici $E$ **diminue** ($0{,}36<0{,}77$) : $\log(\beta_{ox}/\beta_{red})=(0{,}77-0{,}36)/0{,}059=6{,}9$, soit $\beta(\mathrm{Fe(CN)_6^{3-}})/\beta(\mathrm{Fe(CN)_6^{4-}})\approx10^{7}$ (en accord avec $\log\beta_6\approx42$ et $35$). Le cyanure stabilise davantage le fer(III) : le couple devient moins oxydant et $\mathrm{Fe(CN)_6^{4-}}$ est un réducteur **plus fort** que $\mathrm{Fe^{2+}}$ aqueux. EDTA : $\log K'=10{,}7-0{,}45=10{,}25$ à $\mathrm{pH}\ 10$ ($\log K'C=8{,}25$ : dosage net) ; à $\mathrm{pH}\ 4$, $10{,}7-8{,}4=2{,}3$ ($\log K'C=0{,}3$) : l'EDTA est surtout sous forme protonée, le complexe se dissocie, pas de saut. On tamponne donc à $\mathrm{pH}\ 10$ ($\mathrm{NH_3/NH_4^+}$) pour doser le calcium (dureté de l'eau, indicateur NET).

## Pièges et attendus
- $K_s$ ne s'applique qu'en présence du solide : sans précipité, calculer d'abord $Q$.
- **Solubilité** (mol/L de soluté dissous au total) ≠ $K_s$ ; comparer des $K_s$ de sels de stœchiométries différentes demande de calculer $s$.
- Dans un diagramme de prédominance d'un complexe, l'axe est $\mathrm{p}L=-\log[L]$.

Liens : [[Acides et bases en solution]] · [[Oxydoréduction et diagrammes potentiel-pH]] · [[Thermodynamique chimique et équilibres]] · [[Dosages, incertitudes et métrologie]]

## Pour continuer

- [[Oxydoréduction et diagrammes potentiel-pH]]
- [[Complexes et organométallique]]
- [[Dosages, incertitudes et métrologie]]

## Parcours

- [[Parcours O]] — Chimie pour l'agrégation
