---
title: "Thermodynamique chimique et équilibres"
type: notion
domaine: "Agrégation de chimie"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Thermodynamique]]"
  - "[[Entropie]]"
related:
  - "[[Calorimétrie et principes de la thermodynamique]]"
sources: []
paths:
  - "[[Parcours O]]"
tags:
  - encyclopedie
  - notion
---

# Thermodynamique chimique et équilibres

> [!abstract] Van't Hoff, Ellingham, variance, Haber-Bosch
> **Agrégation de chimie** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Thermodynamique]] (n1)
- [[Entropie]] (n2)

**Concours :** leçons « Application du premier principe à la réaction chimique », « Évolution et équilibre chimique », « Détermination de constantes d'équilibre », « Optimisation d'un procédé chimique » (L.C. 20, 21, 23, 25) ; composition de chimie. Base physique : [[Thermodynamique]] et [[Entropie]].

## 1. Cours
**Avancement et affinité.** Pour $\sum\nu_iA_i=0$, à $T,P$ fixées, $dG=\Delta_rG\,d\xi$ avec $\Delta_rG=\sum\nu_i\mu_i=\Delta_rG^\circ+RT\ln Q$. L'évolution spontanée a lieu dans le sens $\Delta_rG\,d\xi<0$ ; l'équilibre vérifie $Q_{\rm éq}=K^\circ(T)=\exp(-\Delta_rG^\circ/RT)$, avec $\Delta_rG^\circ=\Delta_rH^\circ-T\Delta_rS^\circ$.
**Relations de Van't Hoff.** $\dfrac{d\ln K^\circ}{dT}=\dfrac{\Delta_rH^\circ}{RT^2}$ : une réaction endothermique est favorisée par une élévation de $T$. Si $\Delta_rH^\circ$ est constant, $\ln\dfrac{K(T_2)}{K(T_1)}=-\dfrac{\Delta_rH^\circ}R\Big(\dfrac1{T_2}-\dfrac1{T_1}\Big)$. Les lois de Hess permettent le calcul de $\Delta_rH^\circ,\ \Delta_rS^\circ$ à partir des tables de formation.
**Déplacement d'équilibre** (Le Châtelier–Braun, qualitatif) : une élévation de $P$ à $T$ fixée favorise la diminution de la quantité de gaz ; l'ajout d'un constituant inerte à $T,P$ fixées déplace dans le sens d'une augmentation de la quantité de gaz.
**Variance.** $v=c+2-\varphi$ où $c=N-r-s$ ($N$ constituants, $r$ équilibres indépendants, $s$ relations de composition imposées) ; avec une température et une pression données, $v'=c-\varphi$.
**Approximation d'Ellingham.** On suppose $\Delta_rH^\circ$ et $\Delta_rS^\circ$ indépendants de $T$ dans un intervalle sans changement d'état : $\Delta_rG^\circ(T)$ est une droite de pente $-\Delta_rS^\circ$. Les oxydations « à un mole de $\mathrm O_2$ » ont une pente positive (un gaz disparaît) ; deux droites se coupent à la température où un oxyde est réduit par le couple voisin.

## 2. Exercices
>[!question]+ **Ex. 1 — ★ classique : dissociation de $\mathrm{N_2O_4}$**
>$\mathrm{N_2O_4(g)\rightleftharpoons2NO_2(g)}$ : $\Delta_rH^\circ=57{,}2$ kJ/mol, $\Delta_rS^\circ=175{,}9$ J/mol/K. Calculer $K^\circ$ à $298$ K, le taux de dissociation $\alpha$ sous $1$ bar, puis à $323$ K.

>[!success]- Solution
>$\Delta_rG^\circ=57\,200-298{,}15\times175{,}9=4{,}76$ kJ/mol, d'où $K^\circ(298)=0{,}147$. Avec $n_0$ moles de $\mathrm{N_2O_4}$, $K^\circ=\dfrac{4\alpha^2}{1-\alpha^2}\dfrac P{P^\circ}$ donc $\alpha=\sqrt{K/(K+4)}=0{,}188$. Van't Hoff : $K(323)=0{,}875$ et $\alpha=0{,}424$ : le mélange fonce (couleur brune de $\mathrm{NO_2}$) quand on chauffe. Sous $P=10$ bar, $\alpha$ tombe à $0{,}06$ (déplacement vers la diminution de la quantité de gaz).

>[!question]+ **Ex. 2 — ★★ astucieux : pourquoi le carbone réduit-il les oxydes ?**
>Données (par mole de $\mathrm O_2$) : $2\mathrm C+\mathrm O_2=2\mathrm{CO}$ : $\Delta H=-221$ kJ, $\Delta S=+179$ J/K ; $2\mathrm{CO}+\mathrm O_2=2\mathrm{CO_2}$ : $\Delta H=-566$ kJ, $\Delta S=-173$ J/K. Déterminer la température où les deux droites d'Ellingham se coupent et conclure.

>[!success]- Solution
>$\Delta G_1=-221-0{,}179T$ et $\Delta G_2=-566+0{,}173T$ (kJ) ; égalité pour $T=345/0{,}352=980$ K, c'est l'équilibre de **Boudouard** $\mathrm{C}+\mathrm{CO_2}=2\mathrm{CO}$. Au-dessus de $980$ K, la droite du CO est la plus basse : CO est le produit d'oxydation stable du carbone. La pente **négative** de $2\mathrm C+\mathrm O_2\to2\mathrm{CO}$ (création de gaz) la fait passer sous les droites de la plupart des oxydes à haute température, ce qui explique la **réduction carbothermique** (haut-fourneau, $T>1\,000$ K). Pour un oxyde donné, la réduction par C exige que sa droite soit au-dessus de celle de 2C/2CO.

>[!question]+ **Ex. 3 — ★★★ problème : calcination du calcaire**
>$\mathrm{CaCO_3(s)=CaO(s)+CO_2(g)}$, $\Delta_rH^\circ=178{,}3$ kJ/mol, $\Delta_rS^\circ=160{,}5$ J/mol/K. (a) Variance. (b) $P_{\mathrm{CO_2}}$ à $1\,000$ K. (c) Température de décomposition sous $1$ bar. (d) Que se passe-t-il dans un four ouvert, dans un four fermé ?

>[!success]- Solution
>(a) $N=3$, $r=1$, $s=0$ donc $c=2$ ; avec $\varphi=3$ (deux solides, un gaz) : $v=2+2-3=1$. Fixer $T$ fixe $P_{\mathrm{CO_2}}=K^\circ(T)P^\circ$ : **la pression d'équilibre ne dépend que de $T$** tant que les trois phases coexistent. (b) $K^\circ(1\,000)=\exp[-(178\,300-160\,500)/8{,}314/1000]=0{,}118$, soit $0{,}118$ bar. (c) $K^\circ=1$ pour $T=\Delta H/\Delta S=1\,111$ K ($838\ ^\circ$C) ; la valeur mesurée est de l'ordre de $1\,170$ K : l'approximation d'Ellingham donne $\sim5\%$ d'écart car $\Delta_rH^\circ$ et $\Delta_rS^\circ$ varient avec $T$. (d) À l'air libre $P_{\mathrm{CO_2}}\approx4\times10^{-4}$ bar, $K^\circ(T)=4\times10^{-4}$ est atteint vers $T\approx 800$ K : la décomposition se produit dès $\sim530\,^\circ$C, mais lentement ; dans un four fermé elle s'arrête quand $P_{\mathrm{CO_2}}=K^\circ P^\circ$, donc on **balaye** le gaz (déplacement d'équilibre par extraction).

>[!question]+ **Ex. 4 — ★★★ docteur : compromis de Haber–Bosch**
>$\mathrm{N_2+3H_2\rightleftharpoons2NH_3}$, $\Delta_rH^\circ=-92{,}2$ kJ/mol, $\Delta_rS^\circ=-198{,}7$ J/mol/K. (a) $K^\circ$ à $298$ K et $700$ K. (b) Conditions favorables thermodynamiquement ; pourquoi opère-t-on pourtant vers $700$ K et $200$ bar ? (c) Démontrer la loi de Van't Hoff à partir de Gibbs–Helmholtz.

>[!success]- Solution
>(a) $K^\circ(298)=5{,}9\times10^5$ et $K^\circ(700)=3{,}2\times10^{-4}$ : la constante chute de $9$ ordres de grandeur. (b) Thermodynamique : basse $T$ (exothermique) et haute $P$ ($\Delta\nu_g=-2$). Cinétique : la rupture de $\mathrm{N{\equiv}N}$ est très lente à basse $T$ ; le catalyseur au fer (surface activée, [[Cinétique chimique]]) rend la vitesse acceptable vers $700$ K, d'où le **compromis** ; la pression élevée compense la faible $K^\circ$, et l'on **retire $\mathrm{NH_3}$** par condensation et on recycle les réactifs. (c) $\Big(\dfrac{\partial(G/T)}{\partial T}\Big)_P=-\dfrac H{T^2}$ ; appliqué à $\Delta_rG^\circ=-RT\ln K^\circ$ : $\dfrac{d\ln K^\circ}{dT}=\dfrac{\Delta_rH^\circ}{RT^2}$.

## Pièges et attendus
- $K^\circ$ ne dépend que de $T$ ; $Q$ dépend des activités (jamais des quantités brutes pour un solide ou un solvant : $a=1$).
- « Une réaction est quantitative si $K^\circ>10^4$ » dépend des **concentrations** : toujours discuter l'avancement avec les quantités initiales.
- Un équilibre n'a de sens que s'il est atteint : relier à la cinétique ([[Cinétique chimique]]).

Liens : [[Thermodynamique]] · [[Entropie]] · [[Acides et bases en solution]] · [[Précipitation et complexation]] · [[Oxydoréduction et diagrammes potentiel-pH]] · [[Corps purs et mélanges binaires]]

## Pour continuer

- [[Acides et bases en solution]]
- [[Cinétique homogène et catalyse]]
- [[Corps purs et mélanges binaires]]
- [[Solides cristallins et énergie réticulaire]]

## Notions liées

- [[Calorimétrie et principes de la thermodynamique]]

## Parcours

- [[Parcours O]] — Chimie pour l'agrégation
