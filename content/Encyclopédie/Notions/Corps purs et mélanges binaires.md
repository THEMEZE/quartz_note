---
title: "Corps purs et mélanges binaires"
type: notion
domaine: "Agrégation de chimie"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Thermodynamique chimique et équilibres]]"
  - "[[Transitions de phase]]"
related: []
sources: []
paths:
  - "[[Parcours O]]"
tags:
  - encyclopedie
  - notion
---

# Corps purs et mélanges binaires

> [!abstract] Raoult, azéotrope, lacune de miscibilité
> **Agrégation de chimie** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Thermodynamique chimique et équilibres]] (n2)
- [[Transitions de phase]] (n3)

**Concours :** leçons « Corps purs et mélanges binaires » (L.C. 19), « Séparations, purifications, contrôles de pureté » (L.C. 02) ; composition de chimie, leçon « Transitions de phase » (L.P. 15). Thermodynamique : [[Transitions de phase]].

## 1. Cours
**Corps pur.** Diagramme $(P,T)$ : points triple et critique, courbes de coexistence. **Clapeyron** : $\dfrac{dP}{dT}=\dfrac{\Delta_{\rm trans}H}{T\,\Delta V}$ ; pour la vaporisation d'un corps pur loin du point critique (vapeur parfaite, $V_{liq}$ négligeable) : $\dfrac{d\ln P}{dT}=\dfrac{\Delta_{\rm vap}H}{RT^2}$ (**Clausius–Clapeyron**).
**Mélange binaire idéal.** Loi de **Raoult** : $P_i=x_iP_i^*(T)$ pour chaque constituant du liquide, loi de Dalton pour la vapeur : $y_iP=P_i$. Diagramme isotherme $P(x,y)$ : droite d'ébullition, courbe de rosée. Diagramme isobare $T(x,y)$ : fuseau (le plus volatil est enrichi dans la vapeur). **Théorème des moments** (règle du levier) : la fraction molaire de vapeur est $\dfrac{n_v}{n}=\dfrac{z-x_\ell}{y-x_\ell}$.
**Mélange non idéal.** Déviation positive (interactions défavorables) $\Rightarrow$ azéotrope à $T_{éb}$ minimal (éthanol-eau, $95{,}6$ % massique) ; déviation négative $\Rightarrow$ azéotrope à maximum. **Azéotrope** : $x=y$ et $d P=0$ (théorème de Gibbs–Konovalov) : distillation simple impossible au-delà. **Hétéroazéotrope** (liquides non miscibles) : eau-toluène bout à une température inférieure à celle des deux corps purs (Dean–Stark, entraînement à la vapeur). **Miscibilité partielle** : un liquide se sépare en deux phases sous une température critique.
**Équilibres liquide-solide** : eutectique (fusion à $T$ constante d'un mélange de composition définie) ; composé défini (point congruent).
**Variance** $v=c+2-\varphi$ (réduite de $1$ à $P$ fixée ; réduite de $1$ de plus si $x=y$ : azéotrope).

## 2. Exercices
>[!question]+ **Ex. 1 — ★ classique : benzène-toluène idéal**
>À $25\,^\circ$C, $P^*_{\rm B}=12{,}7$ kPa, $P^*_{\rm T}=3{,}8$ kPa. Liquide équimolaire : $P$ totale, composition de la première vapeur.

>[!success]- Solution
>$P=0{,}5\times12{,}7+0{,}5\times3{,}8=8{,}25$ kPa ; $y_{\rm B}=0{,}5\times12{,}7/8{,}25=0{,}770$ : la vapeur est enrichie en benzène (le plus volatil). La distillation fractionnée répète l'opération (**plateaux théoriques**) ; avec $\alpha=P^*_B/P^*_T=3{,}3$, le nombre de plateaux minimal à reflux total est donné par $N_{\min}=\ln\Big[\dfrac{x_D}{1-x_D}\dfrac{1-x_W}{x_W}\Big]/\ln\alpha$ (Fenske) : par exemple $0{,}99$ en tête et $0{,}01$ en pied exigent $N_{\min}=7{,}7$ plateaux.

>[!question]+ **Ex. 2 — ★★ astucieux : bouillir de l'eau en altitude**
>$\Delta_{\rm vap}H=40{,}7$ kJ/mol. Pression de vapeur saturante de l'eau à $90\,^\circ$C ; température d'ébullition au sommet où $P=70$ kPa ?

>[!success]- Solution
>$\ln\dfrac{P}{101{,}3}=-\dfrac{40\,700}{8{,}314}\Big(\dfrac1{363{,}15}-\dfrac1{373{,}15}\Big)$ donne $P(90\,^\circ\mathrm C)=70{,}6$ kPa (valeur tabulée $70{,}1$ kPa). Ainsi, l'eau **bout à $90\,^\circ$C sous $\approx70$ kPa**, soit à environ $3\,000$ m d'altitude : les pâtes cuisent plus lentement (autocuiseur : le raisonnement inverse, sous $2$ bar l'eau bout à $120\,^\circ$C).

>[!question]+ **Ex. 3 — ★★★ problème : règle du levier et distillation**
>Un mélange de fraction molaire globale $z=0{,}40$ se vaporise partiellement à $T$ où $x_\ell=0{,}30$ et $y=0{,}60$. Fraction molaire de vapeur ? Même question en **fractions massiques** si $M_1=78$ et $M_2=92$ g/mol (en tenant compte du passage molaire/massique).

>[!success]- Solution
>$n_v/n=(0{,}40-0{,}30)/(0{,}60-0{,}30)=1/3$. Pour les fractions massiques, il faut convertir : $w=xM_1/(xM_1+(1-x)M_2)$ donne $w_z=0{,}361$, $w_\ell=0{,}267$, $w_v=0{,}560$ ; alors $m_v/m=(0{,}361-0{,}267)/(0{,}560-0{,}267)=0{,}32$ : la fraction de **masse** ($0{,}32$) diffère de la fraction de **moles** ($0{,}33$), faiblement ici car $M_1\approx M_2$. Le théorème des moments s'applique dans les variables d'abscisse du diagramme (les deux écritures sont possibles, à condition de ne pas les mélanger).

>[!question]+ **Ex. 4 — ★★★ docteur : lacune de miscibilité (solution régulière)**
>$\Delta_{\rm mix}G=RT[x\ln x+(1-x)\ln(1-x)]+\Omega x(1-x)$ ($\Omega>0$). Montrer qu'une lacune de miscibilité apparaît sous $T_c=\Omega/2R$ ; donner la courbe spinodale.

>[!success]- Solution
>Stabilité : $\partial^2\Delta G/\partial x^2=\dfrac{RT}{x(1-x)}-2\Omega>0$. La **spinodale** est $x(1-x)=RT/2\Omega$ : elle n'a de solution que si $RT/2\Omega\le\tfrac14$, soit $T\le T_c=\Omega/2R$, avec $x_c=\tfrac12$ (symétrie). Sous $T_c$ les compositions entre $x_1,x_2$ (**binodale**, tangente commune de $\Delta G$ ; pour ce modèle symétrique $\ln\dfrac{x}{1-x}=\dfrac{\Omega}{RT}(2x-1)$) se séparent en deux phases. L'entropie de mélange idéal $-R\sum x\ln x>0$ favorise la miscibilité ; l'enthalpie ($\Omega>0$) la défavorise : la compétition donne la température critique. C'est un traitement de **champ moyen**, de même nature que celui du ferromagnétisme d'Ising ([[Magnétisme de la matière]]) : mêmes exposants critiques ($\beta=\tfrac12$) et mêmes défauts près du point critique.

## Pièges et attendus
- Ne pas confondre diagramme **isotherme** ($P$ en ordonnée) et **isobare** ($T$) : les courbes sont inversées.
- Le liquide le plus volatil est celui de pression de vapeur saturante la plus **grande** (température d'ébullition la plus faible).
- Un azéotrope n'est pas un corps pur (la composition dépend de $P$).

Liens : [[Transitions de phase]] · [[Thermodynamique chimique et équilibres]] · [[Gaz réels, machines et bilans thermiques]] · [[Entropie]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours O]] — Chimie pour l'agrégation
