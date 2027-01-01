---
title: "Acides et bases en solution"
type: notion
domaine: "Agrégation de chimie"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Thermodynamique chimique et équilibres]]"
related: []
sources: []
paths:
  - "[[Parcours O]]"
tags:
  - encyclopedie
  - notion
---

# Acides et bases en solution

> [!abstract] pH, tampons, polyacides, pouvoir tampon
> **Agrégation de chimie** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Thermodynamique chimique et équilibres]] (n2)

**Concours :** leçons « Acides et bases » (L.C. 14), « Dosages » (L.C. 07), « Constantes d'équilibre » (L.C. 21), « Solvants » (L.C. 16) ; composition de chimie. Les constantes sont données à $25\,^\circ$C.

## 1. Cours
**Couples** $\mathrm{HA/A^-}$ : $K_a=\dfrac{[\mathrm H_3O^+][A^-]}{[HA]}$ (concentrations de référence $c^\circ=1$ mol/L), $\mathrm{p}K_a=-\log K_a$, $K_w=10^{-14}$, $\mathrm{p}K_a(\mathrm{H_3O^+/H_2O})=0$, $\mathrm{p}K_a(\mathrm{H_2O/HO^-})=14$. Un acide plus fort que $\mathrm{H_3O^+}$ est **nivelé** par l'eau.
**pH usuels.** Acide fort $c$ : $\mathrm{pH}=-\log c$ (si $c\gg10^{-6{,}5}$). Acide faible : $h^2+K_ah-K_ac=0$ ; approchée $\mathrm{pH}=\tfrac12(\mathrm pK_a-\log c)$ si $\alpha\ll1$. Ampholyte : $\mathrm{pH}=\tfrac12(\mathrm pK_{a1}+\mathrm pK_{a2})$. Tampon : $\mathrm{pH}=\mathrm pK_a+\log\dfrac{[A^-]}{[HA]}$ (Henderson–Hasselbalch) ; **pouvoir tampon** $\beta=\ln10\,\dfrac{CK_ah}{(K_a+h)^2}$, maximal en $\mathrm{pH}=\mathrm pK_a$ où $\beta=\dfrac{\ln10}4C=0{,}576\,C$.
**Dosage** acide faible par base forte : demi-équivalence $\mathrm{pH}=\mathrm pK_a$ ; équivalence $\mathrm{pH}=\tfrac12(\mathrm pK_a+14+\log C_{\rm éq})$ (base faible conjuguée). Un saut de pH se voit si $\mathrm pK_a<9$–10 pour des concentrations de l'ordre de $0{,}1$ mol/L. Les polyacides donnent plusieurs sauts séparés si $\Delta\mathrm pK_a\gtrsim4$.
**Diagramme de prédominance** : $\mathrm{pH}<\mathrm pK_a$ : l'acide domine ; $\mathrm{pH}>\mathrm pK_a$ : la base domine. Exemples : acide acétique $4{,}76$ ; $\mathrm{NH_4^+}$ $9{,}2$ ; $\mathrm{HF}$ $3{,}2$ ; $\mathrm{H_3PO_4}$ $2{,}15\,/\,7{,}2\,/\,12{,}35$ ; $\mathrm{CO_2,H_2O/HCO_3^-}$ $6{,}35$, $\mathrm{HCO_3^-/CO_3^{2-}}$ $10{,}3$.

## 2. Exercices
>[!question]+ **Ex. 1 — ★ classique : acide éthanoïque**
>$c=0{,}10$ mol/L ($\mathrm pK_a=4{,}76$). pH de la solution ; pH à l'équivalence du dosage par $\mathrm{NaOH}$ ; pH d'un mélange $\mathrm{AcOH}\,(0{,}06\text{ mol/L})$ + $\mathrm{AcO^-}\,(0{,}04\text{ mol/L})$.

>[!success]- Solution
>$h=\tfrac12(-K_a+\sqrt{K_a^2+4K_ac})$ donne $\mathrm{pH}=2{,}88$ (l'approximation $\tfrac12(4{,}76+1)=2{,}88$ convient, $\alpha=1{,}3\%$). À l'équivalence, $C=0{,}05$ mol/L d'acétate : $\mathrm{pH}=7+\tfrac12(4{,}76-1{,}30)=8{,}73$. Tampon : $4{,}76+\log(0{,}04/0{,}06)=4{,}58$ ; après ajout de $1$ mmol d'acide fort dans $100$ mL ($\Delta c=0{,}01$ mol/L), $\mathrm{pH}=4{,}39$ : variation de $0{,}19$ unité seulement.

>[!question]+ **Ex. 2 — ★★ astucieux : $10^{-8}$ mol/L d'acide fort**
>Le pH d'une solution de $\mathrm{HCl}$ à $10^{-8}$ mol/L est-il $8$ ?

>[!success]- Solution
>Non : une solution d'acide ne peut pas être basique. Il faut tenir compte de l'autoprotolyse de l'eau : électroneutralité $h=c+K_w/h$, soit $h^2-ch-K_w=0$ et $h=\tfrac12(c+\sqrt{c^2+4K_w})=1{,}05\times10^{-7}$, donc $\mathrm{pH}=6{,}98$. Règle : on peut négliger l'autoprotolyse si $h\gg10^{-6{,}5}$ mol/L.

>[!question]+ **Ex. 3 — ★★★ problème : acide phosphorique**
>$\mathrm H_3\mathrm{PO}_4$ ($\mathrm pK_a=2{,}15;\ 7{,}2;\ 12{,}35$). Dosage de $20$ mL à $0{,}10$ mol/L par $\mathrm{NaOH}$ $0{,}10$ mol/L. pH aux deux premières équivalences ; combien de sauts observe-t-on ; forme majoritaire à $\mathrm{pH}\ 7{,}4$ (sang).

>[!success]- Solution
>Première équivalence : ampholyte $\mathrm{H_2PO_4^-}$, $\mathrm{pH}=\tfrac12(2{,}15+7{,}2)=4{,}68$ ; seconde : $\mathrm{HPO_4^{2-}}$, $\mathrm{pH}=\tfrac12(7{,}2+12{,}35)=9{,}78$. On observe **deux** sauts bien marqués ($\Delta\mathrm pK_a=5{,}05$ et $5{,}15$) ; le troisième ($\mathrm pK_a=12{,}35$) est noyé par la basicité de l'eau. À $\mathrm{pH}\ 7{,}4$ : $\log([\mathrm{HPO_4^{2-}}]/[\mathrm{H_2PO_4^-}])=0{,}2$ donc le couple $\mathrm{H_2PO_4^-/HPO_4^{2-}}$ ($\mathrm pK_a=7{,}2$) joue le rôle de tampon intracellulaire (rapport $1{,}6:1$). Titrant : volumes d'équivalence $20$ et $40$ mL.

>[!question]+ **Ex. 4 — ★★★ docteur : pluie « normale » et pouvoir tampon**
>(a) pH de l'eau pure en équilibre avec $\mathrm{CO_2}$ atmosphérique ($420$ ppm, $K_H=3{,}3\times10^{-2}$ mol L$^{-1}$ atm$^{-1}$, $\mathrm pK_{a1}=6{,}35$). (b) Montrer que $\beta_{\max}=0{,}576C$. (c) Pourquoi l'océan reste-t-il à $\mathrm{pH}\approx8{,}1$ ?

>[!success]- Solution
>(a) $[\mathrm{CO_2}]=K_HP=1{,}4\times10^{-5}$ mol/L et $h=\sqrt{K_{a1}[\mathrm{CO_2}]}=2{,}5\times10^{-6}$, soit $\mathrm{pH}=5{,}60$ : l'eau de pluie **non polluée** est déjà légèrement acide ; on parle de « pluie acide » sous $5{,}0$ environ (acides forts $\mathrm{H_2SO_4}$, $\mathrm{HNO_3}$). (b) $\beta=-dC_b/d\mathrm{pH}$ ; avec $C_b=C\dfrac{K_a}{K_a+h}-h+\dots$ on trouve $\beta=\ln10\dfrac{CK_ah}{(K_a+h)^2}$, maximum en $h=K_a$ où le dénominateur vaut $4K_a^2$ : $\beta=\ln10\,C/4$. (c) L'océan est tamponné par le système $\mathrm{CO_2/HCO_3^-/CO_3^{2-}}$ (alcalinité) et par la dissolution de $\mathrm{CaCO_3}$ ; l'absorption de $\mathrm{CO_2}$ anthropique consomme les ions carbonate et fait baisser le pH (acidification), réduisant la saturation en calcite des coquilles.

## Pièges et attendus
- Les **approximations** (négliger l'autoprotolyse, $\alpha\ll1$) doivent être **vérifiées** a posteriori.
- Ne pas confondre pH à la demi-équivalence ($\mathrm pK_a$) et pH à l'équivalence.
- Activités : à force ionique élevée ($>0{,}1$), les $\mathrm pK_a$ apparents changent (Debye–Hückel).

Liens : [[Thermodynamique chimique et équilibres]] · [[Précipitation et complexation]] · [[Oxydoréduction et diagrammes potentiel-pH]] · [[Dosages, incertitudes et métrologie]]

## Pour continuer

- [[Précipitation et complexation]]
- [[Dosages, incertitudes et métrologie]]

## Parcours

- [[Parcours O]] — Chimie pour l'agrégation
