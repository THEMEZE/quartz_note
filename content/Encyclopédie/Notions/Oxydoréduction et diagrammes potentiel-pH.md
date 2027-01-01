---
title: "Oxydoréduction et diagrammes potentiel-pH"
type: notion
domaine: "Agrégation de chimie"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Précipitation et complexation]]"
related: []
sources: []
paths:
  - "[[Parcours O]]"
tags:
  - encyclopedie
  - notion
---

# Oxydoréduction et diagrammes potentiel-pH

> [!abstract] Nernst, dismutation, dosage, diagramme du fer
> **Agrégation de chimie** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Précipitation et complexation]] (n2)

**Concours :** leçons « Diagrammes potentiel-pH » (L.C. 24), « Conversion réciproque d'énergie » (L.C. 27), « Capteurs électrochimiques » (L.C. 11), « Dosages » (L.C. 07) ; composition de chimie. Constante $\dfrac{RT\ln10}F=0{,}059$ V à $25\,^\circ$C.

## 1. Cours
**Nernst.** Pour $\mathrm{Ox}+n\mathrm e^-\rightleftharpoons\mathrm{Red}$ : $E=E^\circ+\dfrac{0{,}059}n\log\dfrac{a_{ox}}{a_{red}}$. Pour une réaction d'oxydoréduction, $\ln K^\circ=\dfrac{nF\Delta E^\circ}{RT}$, c'est-à-dire $\log K^\circ=\dfrac{n\,\Delta E^\circ}{0{,}059}$ ; pour une pile, $\Delta_rG=-nFE_{\rm pile}$, $E_{\rm pile}=E_+-E_-$ (cathode $+$ : réduction ; anode $-$ : oxydation).
**Potentiels standard.** $E^\circ$ ($\mathrm{V/ESH}$) : $\mathrm{Li^+/Li}$ $-3{,}04$ ; $\mathrm{Zn^{2+}/Zn}$ $-0{,}76$ ; $\mathrm{Fe^{2+}/Fe}$ $-0{,}44$ ; $\mathrm{H^+/H_2}$ $0$ ; $\mathrm{Cu^{2+}/Cu}$ $0{,}34$ ; $\mathrm{I_2/I^-}$ $0{,}54$ ; $\mathrm{Fe^{3+}/Fe^{2+}}$ $0{,}77$ ; $\mathrm{Ag^+/Ag}$ $0{,}80$ ; $\mathrm{Cr_2O_7^{2-}/Cr^{3+}}$ $1{,}33$ ; $\mathrm{MnO_4^-/Mn^{2+}}$ $1{,}51$. Les couples d'un même élément se combinent par les **énergies libres** : $nE^\circ=\sum n_iE_i^\circ$.
**Eau.** $\mathrm{O_2/H_2O}$ : $E=1{,}23-0{,}059\,\mathrm{pH}$ ; $\mathrm{H^+/H_2}$ : $E=-0{,}059\,\mathrm{pH}$. Entre ces deux droites l'eau est stable. Un oxydant plus fort que $\mathrm{O_2}$ ou un réducteur plus fort que $\mathrm{H_2}$ réagit avec l'eau (cinétique permettant).
**Diagramme E–pH.** On trace, pour un élément, les frontières entre espèces avec une **concentration de tracé** convenue : verticales si la frontière est acide-base ($\mathrm{pH}$ fixé), horizontales si elle est redox sans $\mathrm H^+$, obliques dans les autres cas (pente $-0{,}059\,m/n$ pour $m$ protons échangés). Disjonction/dismutation : une espèce n'a pas de domaine de stabilité si elle dismute.

## 2. Exercices
>[!question]+ **Ex. 1 — ★ classique : pile Daniell**
>$\mathrm{Zn\,|\,Zn^{2+}(0{,}10)\,\|\,Cu^{2+}(0{,}010)\,|\,Cu}$. Force électromotrice, énergie libre de réaction, constante d'équilibre.

>[!success]- Solution
>$E^\circ_{\rm pile}=0{,}34-(-0{,}76)=1{,}10$ V. Nernst : $E=1{,}10+\tfrac{0{,}059}2\log\dfrac{[\mathrm{Cu^{2+}}]}{[\mathrm{Zn^{2+}}]}=1{,}10-0{,}030=1{,}07$ V. Avec les conditions standard : $\Delta_rG^\circ=-2F\times1{,}10=-212$ kJ/mol et $K^\circ=10^{2\times1{,}10/0{,}059}\approx10^{37}$ : la réaction est totale. La pile cesse de débiter quand $E=0$, à la composition d'équilibre.

>[!question]+ **Ex. 2 — ★★ astucieux : le cuivre(I) dismute**
>$E^\circ(\mathrm{Cu^{2+}/Cu^+})=0{,}16$ V et $E^\circ(\mathrm{Cu^{2+}/Cu})=0{,}34$ V. Calculer $E^\circ(\mathrm{Cu^+/Cu})$ et la constante de dismutation de $\mathrm{Cu^+}$.

>[!success]- Solution
>$\mathrm{Cu^{2+}+2e^-\to Cu}$ ($2\times0{,}34$) $=$ $\mathrm{Cu^{2+}+e^-\to Cu^+}$ ($1\times0{,}16$) $+$ $\mathrm{Cu^++e^-\to Cu}$ ($1\times E_x$) : $E_x=0{,}68-0{,}16=0{,}52$ V (les potentiels **ne s'additionnent pas**, ce sont les énergies libres qui le font). $\mathrm{2Cu^+\to Cu^{2+}+Cu}$ : $\Delta E^\circ=0{,}52-0{,}16=0{,}36$ V, $K^\circ=10^{0{,}36/0{,}059}=1{,}3\times10^6$ : $\mathrm{Cu^+}$ n'est pas stable en solution aqueuse (sauf complexé, comme $\mathrm{CuCl_2^-}$, ou précipité, comme $\mathrm{CuI}$). Le diagramme E–pH montre qu'il n'a pas de domaine propre.

>[!question]+ **Ex. 3 — ★★★ problème : dosage de $\mathrm{Fe^{2+}}$ par $\mathrm{MnO_4^-}$**
>$20{,}0$ mL de $\mathrm{Fe^{2+}}$ $0{,}100$ mol/L en milieu acide ($\mathrm{H^+}$ à $1$ mol/L) dosés par $\mathrm{MnO_4^-}$ $0{,}0200$ mol/L. Volume équivalent ; potentiel à la demi-équivalence ; potentiel à l'équivalence. Que peut-on dire de la dépendance en pH ?

>[!success]- Solution
>$5\mathrm{Fe^{2+}}+\mathrm{MnO_4^-}+8\mathrm H^+\to5\mathrm{Fe^{3+}}+\mathrm{Mn^{2+}}+4\mathrm H_2\mathrm O$ : $V_{\rm éq}=\dfrac{0{,}100\times20{,}0}{5\times0{,}0200}=20{,}0$ mL. À $V=10$ mL, $[\mathrm{Fe^{3+}}]=[\mathrm{Fe^{2+}}]$ donc $E=E^\circ(\mathrm{Fe^{3+}/Fe^{2+}})=0{,}77$ V. À l'équivalence, les deux couples ont le même potentiel : $E=E_1^\circ+0{,}059\log\dfrac{[\mathrm{Fe^{3+}}]}{[\mathrm{Fe^{2+}}]}=E_2^\circ+\dfrac{0{,}059}5\log\dfrac{[\mathrm{MnO_4^-}]}{[\mathrm{Mn^{2+}}]}$ ; en multipliant la seconde par $5$ et en sommant ($[\mathrm{Fe^{3+}}]=5[\mathrm{Mn^{2+}}]$, $[\mathrm{Fe^{2+}}]=5[\mathrm{MnO_4^-}]$), les logarithmes se compensent : $E_{\rm éq}=\dfrac{5E_2^\circ+E_1^\circ}{6}=1{,}39$ V à $\mathrm{pH}\ 0$. Le potentiel du couple $\mathrm{MnO_4^-/Mn^{2+}}$ vaut $1{,}51-0{,}094\,\mathrm{pH}$ : en milieu non acide ($\mathrm{pH}\ 7$) $E=0{,}85$ V et $\mathrm{MnO_4^-}$ forme $\mathrm{MnO_2}$, d'où l'obligation d'acidifier. L'auto-indication (rose persistant au premier excès de $\mathrm{MnO_4^-}$) évite tout indicateur.

>[!question]+ **Ex. 4 — ★★★ docteur : le fer dans l'eau (lecture de diagramme)**
>(a) Établir l'équation de la frontière $\mathrm{Fe(OH)_3/Fe^{2+}}$ ($\mathrm pK_s=38$, $[\mathrm{Fe^{2+}}]=1$ mol/L). (b) Le fer métallique est-il stable en eau aérée à $\mathrm{pH}\ 7$ ? (c) Pourquoi la rouille se forme-t-elle plus vite en eau salée ?

>[!success]- Solution
>(a) $\mathrm{Fe(OH)_3+3H^++e^-\to Fe^{2+}+3H_2O}$ : $E=E^\circ(\mathrm{Fe^{3+}/Fe^{2+}})+0{,}059\log[\mathrm{Fe^{3+}}]$ avec $[\mathrm{Fe^{3+}}]=K_s/[\mathrm{OH^-}]^3=10^{4-3\mathrm{pH}}$ ; $E=0{,}77+0{,}059(4-3\,\mathrm{pH})=1{,}006-0{,}177\,\mathrm{pH}$ (pente $-0{,}059\times3/1$). À $\mathrm{pH}\ 7$ : $E=-0{,}23$ V. (b) Le couple $\mathrm{Fe^{2+}/Fe}$ ($-0{,}44$ V ; $-0{,}62$ V pour $10^{-6}$ mol/L) est bien en dessous de $\mathrm{O_2/H_2O}$ ($1{,}23-0{,}41=0{,}82$ V à $\mathrm{pH}\ 7$) : **le fer n'est pas stable**, il s'oxyde ; la thermodynamique prévoit la corrosion et la cinétique ([[Cinétique électrochimique et corrosion]]) en fixe la vitesse. Les domaines de **passivité** ($\mathrm{Fe_2O_3}$, $\mathrm{Fe_3O_4}$) existent en milieu basique. (c) Les chlorures complexent $\mathrm{Fe^{2+}}$, détruisent la couche passive localement (corrosion par piqûres) et augmentent la conductivité de l'électrolyte, ce qui facilite la circulation du courant entre zones anodiques et cathodiques.

## Pièges et attendus
- Préciser **toujours** la convention de concentration de tracé et si les frontières horizontales dépendent de $\mathrm{pH}$ ou non.
- Les piles : $E=E_+-E_-$ ; l'électrode **négative** est celle où l'oxydation se produit (anode) : à ne pas confondre avec une électrolyse où les signes sont inversés.
- Un couple lent (grande surtension, $\mathrm{O_2/H_2O}$) ne suit pas Nernst : voir [[Cinétique électrochimique et corrosion]].

Liens : [[Thermodynamique chimique et équilibres]] · [[Acides et bases en solution]] · [[Précipitation et complexation]] · [[Cinétique électrochimique et corrosion]] · [[Dosages, incertitudes et métrologie]]

## Pour continuer

- [[Cinétique électrochimique et corrosion]]
- [[Dosages, incertitudes et métrologie]]

## Parcours

- [[Parcours O]] — Chimie pour l'agrégation
