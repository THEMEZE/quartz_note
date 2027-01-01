---
title: "Stéréochimie"
type: notion
domaine: "Agrégation de chimie"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Atomistique, périodicité et géométrie des molécules]]"
  - "[[Groupe ponctuel]]"
related:
  - "[[Mécanismes et sélectivité en chimie organique]]"
sources: []
paths:
  - "[[Parcours O]]"
tags:
  - encyclopedie
  - notion
---

# Stéréochimie

> [!abstract] CIP, ee, diastéréoisomères, catalyse asymétrique
> **Agrégation de chimie** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Atomistique, périodicité et géométrie des molécules]] (n3)
- [[Groupe ponctuel]] (n3)

**Concours :** leçons « Stéréochimie et molécules du vivant » (L.C. 13), « Molécules de la santé » (L.C. 12), « Stratégies et sélectivités » (L.C. 06) ; composition de chimie.

## 1. Cours
**Isoméries.** Stéréoisomères de **configuration** (énantiomères : images non superposables ; diastéréoisomères : tous les autres, dont $Z/E$) et de **conformation** (rotation autour de liaisons simples). Une molécule est **chirale** si elle n'a aucun élément de symétrie impropre (plan, centre, axe $S_n$). Pour $n$ centres stéréogènes il y a au plus $2^n$ stéréoisomères ; moins s'il y a des formes **méso** (achirales, malgré les centres).
**Descripteurs CIP.** On classe les substituants par numéro atomique décroissant (puis, en cas d'égalité, on explore plus loin ; une liaison multiple compte double), on place le plus petit en arrière : le sens $1\to2\to3$ horaire est $R$, antihoraire $S$. $Z/E$ : priorités des deux côtés de la double liaison.
**Activité optique.** $\alpha=[\alpha]_\lambda^T\,\ell\,c$ ($\ell$ en dm, $c$ en g/mL). Un mélange racémique est inactif. **Excès énantiomérique** $ee=\dfrac{|[R]-[S]|}{[R]+[S]}$ et $[\alpha]_{\rm obs}=ee\,[\alpha]_{\rm max}$ (en l'absence d'effets non linéaires).
**Conformations.** Cyclohexane chaise : substituant équatorial favorisé ; **valeur A** (écart d'énergie axial/équatorial) $=7{,}3$ kJ/mol pour $\mathrm{CH_3}$. Ordre de grandeur : $\Delta G=RT\ln K$.
**Relations énergétiques.** Les énantiomères ont les **mêmes** propriétés physiques (sauf $\alpha$ et interactions avec un autre objet chiral) ; les diastéréoisomères ont des propriétés **différentes**, d'où la séparation.

## 2. Exercices
>[!question]+ **Ex. 1 — ★ classique : excès énantiomérique**
>Un mélange $90{:}10$ de $R$ et $S$. Calculer $ee$. Le pouvoir rotatoire du $R$ pur est $+40^\circ$ (conditions fixées) : pouvoir observé ?

>[!success]- Solution
>$ee=(90-10)/100=80\%$. $\alpha_{\rm obs}=0{,}80\times40=+32^\circ$. Un mélange $90{:}10$ se comporte donc comme $80\%$ de $R$ pur plus $20\%$ de racémique (inactif).

>[!question]+ **Ex. 2 — ★★ astucieux : L-cystéine est $R$**
>Les acides aminés naturels sont de série $L$ ; la plupart ont la configuration $S$. Pourquoi la L-cystéine est-elle $R$ ?

>[!success]- Solution
>Autour du carbone $\alpha$ : $\mathrm{NH_2}$, $\mathrm{COOH}$, chaîne latérale $\mathrm R$, $\mathrm H$. Pour l'alanine ($\mathrm R=\mathrm{CH_3}$) : $\mathrm{NH_2}>\mathrm{COOH}>\mathrm{CH_3}>\mathrm H$ : L-alanine $=S$. Pour la cystéine ($\mathrm R=\mathrm{CH_2SH}$) : l'atome lié au carbone du $\mathrm{CH_2SH}$ est $\mathrm S$ ($Z=16$) alors que $\mathrm{COOH}$ est lié à $(\mathrm O,\mathrm O,\mathrm O)$ : au premier point de différence, $\mathrm{CH_2SH}$ $(\mathrm S,\mathrm H,\mathrm H)$ l'emporte sur $\mathrm{COOH}$ $(\mathrm O,\mathrm O,\mathrm O)$ car $\mathrm S>\mathrm O$. L'ordre devient $\mathrm{NH_2}>\mathrm{CH_2SH}>\mathrm{COOH}>\mathrm H$ : deux priorités sont échangées, le descripteur change : **L-cystéine $=R$**, bien que sa disposition spatiale soit identique à celle des autres acides $L$. Moralité : $R/S$ est une convention de priorités, pas une propriété géométrique.

>[!question]+ **Ex. 3 — ★★★ problème : compter les stéréoisomères**
>Donner le nombre de stéréoisomères de l'acide 2,3-dihydroxybutanedioïque (tartrique), puis de l'acide 2,3,4-trihydroxypentanedioïque (trihydroxyglutarique). Expliquer la résolution de Pasteur.

>[!success]- Solution
>**Tartrique** : $2$ centres, mais la molécule est symétrique : $(R,R)$, $(S,S)$ (énantiomères) et $(R,S)$ **méso** : $3$ stéréoisomères (et non $4$). **Trihydroxyglutarique** : $3$ centres, $C_3$ est **pseudo-asymétrique** (ses deux branches sont de même constitution mais de configuration opposée ou identique) : $4$ stéréoisomères, deux méso et une paire d'énantiomères. **Pasteur** (1848) : le tartrate double de sodium et d'ammonium cristallise en cristaux hémièdres images l'un de l'autre, qu'il triait à la main. Méthode générale moderne : faire réagir un racémique avec un acide ou une base **chirale pure** (brucine, quinine) ; les sels sont des **diastéréoisomères** de solubilités différentes, séparables par cristallisation fractionnée, puis régénérés. Le rendement maximal d'une résolution classique est de $50\%$ pour chaque énantiomère, à moins de racémiser et recycler le mauvais.

>[!question]+ **Ex. 4 — ★★★ docteur : catalyse énantiosélective et conformations**
>(a) Quelle différence d'énergie libre d'activation donne $ee=99\%$ à $25\,^\circ$C ? (b) Un méthylcyclohexane : proportion de conformère équatorial. (c) Pourquoi la catalyse asymétrique « multiplie » la chiralité ?

>[!success]- Solution
>(a) $ee=99\%$ correspond à $99{,}5:0{,}5$, soit un rapport $199$ : $\Delta\Delta G^\ddagger=RT\ln199=13{,}1$ kJ/mol, soit seulement trois fois la valeur d'un petit effet stérique. (b) $K=e^{7300/RT}=19$ : $95\%$ équatorial. (c) Un catalyseur chiral, présent en quantité substœchiométrique, **différencie** les états de transition diastéréoisomères menant aux deux énantiomères ; il est régénéré et produit donc un très grand nombre de molécules chirales à partir d'une seule molécule de catalyseur (nombre de rotation élevé), ce qui change le coût du « chiral pool » (acides aminés, sucres) vers la synthèse asymétrique (Noyori, Knowles, Sharpless, prix Nobel 2001). La relation entre $ee$ du produit et du catalyseur peut être non linéaire (effet non linéaire de Kagan).

## Pièges et attendus
- Une molécule à centres stéréogènes peut être achirale (méso) ; une molécule sans carbone asymétrique peut être chirale (allènes, atropoisomères type BINAP).
- $R/S$ **ne dit rien** du signe de $\alpha$ ; il faut le mesurer.
- Dans une réaction, bien dire si le **stéréocentre est impliqué** (inversion $\mathrm S_N2$, racémisation $\mathrm S_N1$, rétention).

Liens : [[Mécanismes et sélectivité en chimie organique]] · [[Groupe ponctuel]] · [[Complexes et organométallique]] · [[Stratégie de synthèse et chimie durable]]

## Pour continuer

- [[Stratégie de synthèse et chimie durable]]

## Notions liées

- [[Mécanismes et sélectivité en chimie organique]]

## Parcours

- [[Parcours O]] — Chimie pour l'agrégation
