---
title: "Spectroscopies et analyse structurale"
type: notion
domaine: "Agrégation de chimie"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Spectroscopie infrarouge FTIR]]"
  - "[[Systèmes à deux niveaux et résonance]]"
related: []
sources: []
paths:
  - "[[Parcours O]]"
tags:
  - encyclopedie
  - notion
---

# Spectroscopies et analyse structurale

> [!abstract] IR, RMN, UV, masse, étalonnage
> **Agrégation de chimie** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Spectroscopie infrarouge FTIR]] (n3)
- [[Systèmes à deux niveaux et résonance]] (n3)

**Concours :** leçons « Caractérisations par spectroscopie en synthèse organique » (L.C. 09), « Chimie et couleur » (L.C. 01), « Séparations, purifications, contrôles de pureté » (L.C. 02) ; composition de chimie. Physique sous-jacente : [[Systèmes à deux niveaux et résonance]], [[Vibrations moléculaires]], [[Spectroscopie infrarouge FTIR]].

## 1. Cours
**Insaturations.** Pour $\mathrm C_c\mathrm H_h\mathrm N_n\mathrm X_x\mathrm O_o$ : $\mathrm{DBE}=\dfrac{2c+2+n-h-x}{2}$ (cycles + liaisons $\pi$ ; l'oxygène ne compte pas).
**IR** ($\mathrm{cm^{-1}}$) : O–H $3200$–$3600$ (large), N–H $3300$–$3500$, C–H $2850$–$3100$, $\mathrm{C{\equiv}N}$ $2200$–$2260$, $\mathrm{C{=}O}$ $1650$–$1800$ (cétone $1715$, ester $1735$, amide $1650$, chlorure d'acyle $1800$), $\mathrm{C{=}C}$ $1620$–$1680$. Loi de Hooke : $\bar\nu=\dfrac1{2\pi c}\sqrt{k/\mu}$ ; la conjugaison abaisse $\nu(\mathrm{C{=}O}$).
**RMN $^1$H.** Fréquence de Larmor $\nu=\gamma B_0/2\pi$ (proton : $42{,}58$ MHz/T). **Déplacement chimique** $\delta=(\nu-\nu_{\rm réf})/\nu_{\rm réf}\times10^6$ (ppm), indépendant de $B_0$ : alkyle $0{,}9$–$1{,}7$ ; $\alpha$ de $\mathrm{C{=}O}$ $2$–$2{,}7$ ; $\mathrm{CH{-}O}$ $3{,}3$–$4{,}5$ ; vinyle $4{,}5$–$6{,}5$ ; aromatique $6{,}5$–$8{,}5$ ; aldéhyde $9$–$10$ ; acide $10$–$13$. **Intégration** : proportionnelle au nombre de H. **Couplage** $J$ (Hz, **indépendant de $B_0$**) : règle $n+1$ pour $n$ voisins équivalents ; $J_{\rm trans}=12$–$18$, $J_{\rm cis}=6$–$12$ Hz. Les $\mathrm{OH}$ s'échangent avec $\mathrm D_2\mathrm O$.
**RMN $^{13}$C** : $\mathrm{C{=}O}$ $160$–$220$ ; aromatique/alcène $100$–$160$ ; $\mathrm{C{-}O}$ $50$–$90$ ; alkyle $0$–$50$ ; expériences 2D (COSY, HSQC, HMBC).
**UV-visible.** **Beer–Lambert** $A=\varepsilon\ell c$ (solutions diluées, lumière monochromatique) ; $\pi\to\pi^*$, $n\to\pi^*$ ; la conjugaison augmente $\lambda_{\max}$ (voir [[Orbitales et liaison chimique]]).
**Spectrométrie de masse.** Ion moléculaire $M^{+\bullet}$ ; isotopes (Cl $3{:}1$, Br $1{:}1$ : pics $M$ et $M+2$) ; **règle de l'azote** (masse impaire $\Leftrightarrow$ nombre impair d'azotes) ; fragmentations ($\alpha$-clivage, McLafferty).

## 2. Exercices
>[!question]+ **Ex. 1 — ★ classique : le benzoate de méthyle**
>$\mathrm C_8\mathrm H_8\mathrm O_2$. Calculer $\mathrm{DBE}$, prévoir le spectre IR et le spectre RMN $^1$H du benzoate de méthyle.

>[!success]- Solution
>$\mathrm{DBE}=(16+2-8)/2=5$ : noyau aromatique ($4$) + $\mathrm{C{=}O}$ ($1$). IR : $\nu(\mathrm{C{=}O})\approx1720\ \mathrm{cm^{-1}}$ (ester conjugué, légèrement plus bas que $1735$), $\mathrm C{-}\mathrm O$ vers $1280$ et $1110$, aucune bande $\mathrm{O{-}H}$. RMN $^1$H : $\delta\approx3{,}9$ (s, $3$H, $\mathrm{OCH_3}$), $7{,}4$–$7{,}6$ (m, $3$H, positions méta et para), $8{,}0$ (d, $2$H, ortho, déblindés par $\mathrm{C{=}O}$). Intégration $3:3:2$. MS : $M^{+\bullet}=136$, fragment $\mathrm{PhCO^+}$ ($m/z=105$, pic de base) puis $\mathrm{Ph^+}$ ($77$).

>[!question]+ **Ex. 2 — ★★ astucieux : ppm contre hertz**
>Un quadruplet de $J=7{,}1$ Hz. Écart en ppm à $60$ MHz et à $400$ MHz ? Pourquoi les spectres à haut champ sont-ils plus lisibles ?

>[!success]- Solution
>$J$ en Hz est **fixe** : $7{,}1/60=0{,}118$ ppm contre $7{,}1/400=0{,}018$ ppm. Les écarts de **déplacement chimique** en Hz sont, eux, proportionnels à $B_0$ : à $400$ MHz, $1$ ppm vaut $400$ Hz. Le rapport $\Delta\delta\cdot\nu_0/J$ augmente donc avec le champ : les multiplets cessent de se chevaucher et les systèmes se simplifient (l'effet de « toit » des spectres du second ordre disparaît pour $\Delta\nu/J\gg1$).

>[!question]+ **Ex. 3 — ★★★ problème : identifier $\mathrm C_4\mathrm H_8\mathrm O_2$**
>IR : bande forte à $1740\ \mathrm{cm^{-1}}$, pas de bande large vers $3300$. RMN $^1$H : $1{,}26$ (t, $3$H, $J=7$ Hz), $2{,}05$ (s, $3$H), $4{,}12$ (q, $2$H, $J=7$ Hz). Déduire la structure.

>[!success]- Solution
>$\mathrm{DBE}=(8+2-8)/2=1$ : une liaison $\mathrm{C{=}O}$ (IR $1740$, ester, pas d'acide car pas de bande $\mathrm{O{-}H}$). Le triplet à $1{,}26$ (3H) et le quadruplet à $4{,}12$ (2H) forment un **éthyle** $\mathrm{CH_3CH_2{-}}$ lié à un oxygène (déplacement $4{,}12$ de $\mathrm{CH_2{-}O}$). Le singulet à $2{,}05$ (3H) est un méthyle en $\alpha$ de $\mathrm{C{=}O}$ sans voisin. Structure : $\mathrm{CH_3C(=O)OCH_2CH_3}$, **acétate d'éthyle**. L'isomère propanoate de méthyle donnerait un triplet à $1{,}1$, un quadruplet à $2{,}3$ et un singulet à $3{,}7$ : la position relative des signaux tranche.

>[!question]+ **Ex. 4 — ★★★ docteur : dosage spectrophotométrique et étalonnage**
>Le complexe $\mathrm{Fe(phen)_3^{2+}}$ ($\varepsilon=11\,100\ \mathrm{L\,mol^{-1}cm^{-1}}$ à $510$ nm). Une solution inconnue a $A=0{,}450$ (cuve de $1{,}00$ cm). Concentration ? À quelle concentration l'absorbance est-elle mesurable avec précision ? Pourquoi un étalonnage par plusieurs points plutôt que le seul $\varepsilon$ de la littérature ?

>[!success]- Solution
>$c=A/\varepsilon\ell=4{,}05\times10^{-5}$ mol/L. Zone optimale : $0{,}2\lesssim A\lesssim1{,}0$ (en dehors, l'incertitude relative sur $A$ augmente : $u(c)/c=u(T)/(T\ln T)$ est minimale vers $A=0{,}43$) ; avec $\varepsilon=11\,100$ cela correspond à $2\times10^{-5}$–$9\times10^{-5}$ mol/L. L'étalonnage ($6$ points de $0$ à $10^{-4}$ mol/L) donne la pente **de l'instrument réel** (largeur de la fente, lumière parasite, longueur de cuve) et teste la linéarité ; voir [[Dosages, incertitudes et métrologie]] pour l'incertitude sur $c$ obtenue par régression ($\pm0{,}35\%$ avec les données de la fiche). Limites de Beer–Lambert : concentrations élevées, équilibres (dimérisation), fluorescence.

## Pièges et attendus
- **Interpréter les spectres dans l'ordre** : formule brute et $\mathrm{DBE}$, IR (groupes), RMN (squelette), MS (confirmation) ; ne pas proposer une structure sans vérifier **toutes** les données.
- En RMN, $J$ est en Hz et $\delta$ en ppm : ne pas les confondre.
- Deux protons **chimiquement équivalents** ne se couplent pas entre eux de façon visible.

Liens : [[Spectroscopie infrarouge FTIR]] · [[Vibrations moléculaires]] · [[Systèmes à deux niveaux et résonance]] · [[Moment cinétique et spin]] · [[Dosages, incertitudes et métrologie]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours O]] — Chimie pour l'agrégation
