---
title: "Mécanismes et sélectivité en chimie organique"
type: notion
domaine: "Agrégation de chimie"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Orbitales et liaison chimique]]"
  - "[[Cinétique homogène et catalyse]]"
related:
  - "[[Stéréochimie]]"
sources: []
paths:
  - "[[Parcours O]]"
tags:
  - encyclopedie
  - notion
---

# Mécanismes et sélectivité en chimie organique

> [!abstract] SN/E, Hammond, Curtin-Hammett
> **Agrégation de chimie** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Orbitales et liaison chimique]] (n3)
- [[Cinétique homogène et catalyse]] (n3)

**Concours :** leçons « Stratégies et sélectivités en synthèse organique » (L.C. 06), « Du macroscopique au microscopique dans les synthèses organiques » (L.C. 10), « Solvants » (L.C. 16), « Molécules de la santé » (L.C. 12) ; composition de chimie.

## 1. Cours
**Substitutions et éliminations.**
- **S$_N$2** : une étape, vitesse $k[\mathrm{Nu}][\mathrm{RX}]$, **inversion de configuration** (Walden), favorisée par un substrat primaire, un bon nucléophile, un solvant aprotique polaire (DMF, DMSO).
- **S$_N$1** : deux étapes (carbocation), vitesse $k[\mathrm{RX}]$, **racémisation** partielle, favorisée par un substrat tertiaire ou stabilisé par mésomérie, un solvant polaire protique.
- **E2** : une étape, $\mathrm H$ et le groupe partant **anti-périplanaires** ; avec une base forte volumineuse ($t$-BuOK), l'oléfine **la moins substituée** (Hofmann) ; avec une base petite, la plus substituée (**Zaïtsev**). **E1** : après le carbocation, en compétition avec S$_N$1 ; la chaleur favorise l'élimination ($\Delta S>0$).
**Postulat de Hammond.** Un état de transition ressemble à l'espèce (réactif ou intermédiaire) dont il est le plus proche en énergie : l'étape endothermique a un TS tardif.
**Contrôle cinétique / thermodynamique.** Le produit **majoritaire** est celui d'activation la plus faible (cinétique, basse $T$, réaction irréversible) ou le plus stable (thermodynamique, haute $T$, réversibilité). Le rapport de deux produits formés en **parallèle** vaut $\dfrac{[P_1]}{[P_2]}=\exp\Big(-\dfrac{\Delta\Delta G^\ddagger}{RT}\Big)$.
**Curtin–Hammett.** Si deux espèces $A$ et $B$ (conformères, diastéréoisomères) s'interconvertissent **beaucoup plus vite** qu'elles ne réagissent, le rapport des produits dépend **uniquement** de l'écart d'énergie libre des **états de transition** (indépendamment des populations de $A$ et $B$).
**Chimio-, régio-, stéréosélectivité.** Chimiosélectivité : réaction d'un groupe fonctionnel parmi plusieurs ($\mathrm{NaBH_4}$ réduit la cétone, pas l'ester) ; régiosélectivité : choix de la position (Markovnikov, orientation de Diels–Alder) ; stéréosélectivité : formation préférentielle d'un stéréoisomère (voir [[Stéréochimie]]). **Groupes protecteurs** : acétal pour $\mathrm{C{=}O}$, silyle pour $\mathrm{OH}$.
**Organomagnésiens** : $\mathrm{RMgX}$, nucléophile et base forte, réagit sur $\mathrm{C{=}O}$ (alcool), sur $\mathrm{CO_2}$ (acide) ; milieu **anhydre** impératif.

## 2. Exercices
>[!question]+ **Ex. 1 — ★ classique : de $\Delta\Delta G^\ddagger$ à une sélectivité**
>Quelle différence d'énergie libre d'activation donne un rapport $7{,}5:1$, $57:1$ et $99:1$ à $25\,^\circ$C ? Et que devient le rapport à $-78\,^\circ$C pour $\Delta\Delta G^\ddagger=5$ kJ/mol ?

>[!success]- Solution
>$\Delta\Delta G^\ddagger=RT\ln r$ : $5{,}0$ kJ/mol pour $r=7{,}5$ ; $10{,}0$ pour $57$ ; $11{,}4$ pour $99$. À $T=195$ K, $RT=1{,}62$ kJ/mol : $r=e^{5/1{,}62}=22$ (au lieu de $7{,}5$ à $298$ K). C'est pourquoi les réactions sélectives (énolates, organolithiens, réductions asymétriques) sont réalisées à $-78\,^\circ$C. Une sélectivité de $99{:}1$ exige donc **moins de $12$ kJ/mol** d'écart entre états de transition, ce qui est modeste (un seul contact stérique).

>[!question]+ **Ex. 2 — ★★ astucieux : énolate cinétique et thermodynamique**
>La 2-méthylcyclohexanone, traitée par $\mathrm{LDA}$ à $-78\,^\circ$C puis $\mathrm{MeI}$, donne la 2,6-diméthylcyclohexanone ; avec $\mathrm{NaH}$ à $25\,^\circ$C (ou $\mathrm{NaOEt}$), la 2,2-diméthyl. Expliquer.

>[!success]- Solution
>$\mathrm{LDA}$ (base forte, volumineuse, irréversible) arrache le proton le plus **accessible** et le plus acide cinétiquement : celui du $\mathrm{CH_2}$ (côté le moins substitué) ; l'énolate **cinétique** est le moins substitué, et à $-78\,^\circ$C il ne s'équilibre pas. Avec une base plus faible à $25\,^\circ$C, les énolates s'interconvertissent (échanges de protons) et l'énolate **thermodynamique** (double liaison plus substituée, plus stable) domine ; son alkylation conduit au produit $2,2$. Idée à retenir : **réversibilité + température** décident du produit.

>[!question]+ **Ex. 3 — ★★★ problème : S$_N$2 contre E2**
>Prévoir le produit majoritaire de : (a) 1-bromobutane + $\mathrm{EtO^-}$/EtOH ; (b) 2-bromo-2-méthylpropane + $\mathrm{EtO^-}$/EtOH, chauffé ; (c) 2-bromobutane + $t$-BuOK ; (d) bromométhylcyclohexane diastéréoisomérique (le groupe partant est-il axial ?).

>[!success]- Solution
>(a) Substrat primaire, nucléophile non encombré : **S$_N$2**, éther $\mathrm{BuOEt}$. (b) Substrat tertiaire, base forte : **E2** (isobutène) ; S$_N$2 impossible (encombrement) et S$_N$1/E1 minoritaires avec une base forte. (c) Base volumineuse sur un substrat secondaire : **E2 de Hofmann**, but-1-ène majoritaire (le proton du méthyle est le plus accessible). (d) En E2 sur un cyclohexane, $\mathrm H$ et $\mathrm{X}$ doivent être **antipériplanaires**, donc tous deux **axiaux** : le conformère portant le groupe partant en position **équatoriale** ne réagit pas par E2 ; le diastéréoisomère dont la conformation réactive est peu peuplée réagit plus lentement, comme pour le chlorure de néomenthyle (E2 $\sim200$ fois plus rapide que le chlorure de menthyle). Le critère stéréoélectronique l'emporte sur la stabilité de l'alcène (règle de Zaïtsev).

>[!question]+ **Ex. 4 — ★★★ docteur : Curtin–Hammett**
>Deux conformères $A\rightleftharpoons B$ (équilibre rapide, $\Delta G^\circ=G_B-G_A$) donnent respectivement $P_A$ (par $\mathrm{TS_A}$) et $P_B$ (par $\mathrm{TS_B}$). Montrer que $[P_B]/[P_A]=\exp[-(G_{\mathrm{TS}_B}-G_{\mathrm{TS}_A})/RT]$ quel que soit $K_{AB}$.

>[!success]- Solution
>Avec $k_A=\dfrac{k_BT}h\,e^{-(G_{TS_A}-G_A)/RT}$ et $k_B$ analogue : $\dfrac{d[P_B]}{d[P_A]}=\dfrac{k_B[B]}{k_A[A]}$. L'équilibre rapide impose $[B]/[A]=e^{-(G_B-G_A)/RT}$. Alors $\dfrac{k_B[B]}{k_A[A]}=e^{-(G_{TS_B}-G_B)/RT}\,e^{+(G_{TS_A}-G_A)/RT}\,e^{-(G_B-G_A)/RT}=e^{-(G_{TS_B}-G_{TS_A})/RT}$ : les énergies de $A$ et $B$ **s'éliminent**. Conséquence : un conformère minoritaire peut conduire au produit majoritaire (hydrogénation asymétrique de Halpern ; E2 du cyclohexane). **Condition** : interconversion plus rapide que la réaction ($k_{\rm interconv}\gg k_A,k_B$) ; dans le cas contraire (contrôle des populations), le rapport vaut le rapport initial $[A]_0/[B]_0$ pondéré par les rendements.

## Pièges et attendus
- Un mécanisme est une **hypothèse** compatible avec la cinétique, la stéréochimie, les effets de solvant et d'isotopes ; ne pas l'affirmer sans arguments.
- Le solvant protique **solvate** le nucléophile (anion) et le rend moins réactif ; aprotique polaire : nucléophile « nu ».
- Flèches : une flèche courbe part d'un doublet/liaison (source) et va vers un atome ou une liaison (cible) ; ne jamais partir d'un noyau.

Liens : [[Stéréochimie]] · [[Orbitales et liaison chimique]] · [[Thermodynamique chimique et équilibres]] · [[Cinétique homogène et catalyse]] · [[Complexes et organométallique]]

## Pour continuer

- [[Stratégie de synthèse et chimie durable]]

## Notions liées

- [[Stéréochimie]]

## Parcours

- [[Parcours O]] — Chimie pour l'agrégation
