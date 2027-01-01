---
title: "Solides cristallins et énergie réticulaire"
type: notion
domaine: "Agrégation de chimie"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Cristallographie et diffraction]]"
  - "[[Thermodynamique chimique et équilibres]]"
related: []
sources: []
paths:
  - "[[Parcours O]]"
tags:
  - encyclopedie
  - notion
---

# Solides cristallins et énergie réticulaire

> [!abstract] Born-Haber, rayons critiques, acier
> **Agrégation de chimie** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Cristallographie et diffraction]] (n3)
- [[Thermodynamique chimique et équilibres]] (n2)

**Concours :** leçon « Solides cristallins » (L.C. 18), « Synthèses inorganiques » (L.C. 05), « Classification périodique » (L.C. 17) ; composition de chimie. La géométrie et la diffraction (réseau réciproque, Bragg) sont dans [[Cristallographie et diffraction]] ; cette fiche traite la **chimie** des structures.

## 1. Cours
**Quatre types de cristaux.** Métalliques (électrons délocalisés : cfc, hc, cc, compacité $0{,}74$, $0{,}74$, $0{,}68$) ; ioniques (alternance de cations et d'anions, énergie de réseau élevée, durs et cassants, conducteurs fondus) ; covalents (diamant, silicium : réseau tridimensionnel de liaisons, compacité $\pi\sqrt3/16=0{,}34$) ; moléculaires (liaisons faibles, bas point de fusion).
**Structures ioniques de type $\mathrm{MX}$** (maille cubique de côté $a$) :
- **CsCl** (cubique simple, coordinence $8$:$8$, contact selon la grande diagonale : $a\sqrt3=2(r_++r_-)$) ;
- **NaCl** (cfc d'anions, cations dans les **sites octaédriques**, coordinence $6$:$6$, $Z=4$ ; contact le long de l'arête : $a=2(r_++r_-)$) ;
- **ZnS blende** (cfc d'anions, cations dans la moitié des sites **tétraédriques**, coordinence $4$:$4$, $Z=4$).
**Rapport critique.** Le cation tient dans un site si $r_+/r_-$ dépasse une valeur minimale (contact anion-anion) : $r_+/r_-\ge\sqrt3-1=0{,}732$ (cubique), $\ge\sqrt2-1=0{,}414$ (octaédrique), $\ge\sqrt{3/2}-1=0{,}225$ (tétraédrique).
**Énergie réticulaire.** $U$ (ou $\Delta_{\rm ret}H$) : $\mathrm{M^+(g)+X^-(g)\to MX(s)}$. **Cycle de Born–Haber** : $\Delta_fH=\Delta_{\rm sub}H(\mathrm M)+\tfrac12D(\mathrm X_2)+E_i(\mathrm M)+E_{ea}(\mathrm X)+U$. **Born–Landé** : $U=-\dfrac{N_A\,M\,z^+z^-e^2}{4\pi\varepsilon_0r_0}\Big(1-\dfrac1n\Big)$, avec $M$ la constante de Madelung ($1{,}748$ NaCl, $1{,}763$ CsCl, $1{,}638$ ZnS) et $n\approx8$ l'exposant de répulsion.
**Alliages.** Substitution (rayons voisins) ou **insertion** (petit atome dans les sites interstitiels d'un métal) : acier = $\mathrm C$ dans $\mathrm{Fe}$.

## 2. Exercices
>[!question]+ **Ex. 1 — ★ classique : NaCl**
>$a=564$ pm. Masse volumique ($M=58{,}44$ g/mol), rayons des ions sachant $r(\mathrm{Na^+})=102$ pm, coordinences, compacité.

>[!success]- Solution
>$Z=4$ unités formulaires : $\rho=4M/(N_Aa^3)=2{,}16$ g/cm³. Contact cation-anion : $a=2(r_++r_-)=2(102+181)=566$ pm (écart $0{,}4\%$ avec $564$). Coordinence $6$ (octaèdre). Compacité $=\dfrac{4\cdot\tfrac43\pi(r_+^3+r_-^3)}{a^3}=0{,}65$.

>[!question]+ **Ex. 2 — ★★ astucieux : énergie réticulaire de NaCl**
>Données (kJ/mol) : $\Delta_fH(\mathrm{NaCl})=-411$, $\Delta_{\rm sub}H(\mathrm{Na})=107$, $D(\mathrm{Cl_2})=244$, $E_i(\mathrm{Na})=496$, $E_{ea}(\mathrm{Cl})=-349$. (a) Cycle de Born–Haber. (b) Comparer avec Born–Landé ($M=1{,}7476$, $r_0=282$ pm, $n=8$). (c) Pourquoi $\mathrm{NaCl_2}$ n'existe-t-il pas ?

>[!success]- Solution
>(a) $U=-411-107-122-496+349=-787$ kJ/mol. (b) Born–Landé : $U=-N_AM e^2(1-1/n)/4\pi\varepsilon_0r_0=-753$ kJ/mol : écart de $4{,}3\%$ (modèle ionique pur, sans termes de van der Waals ni de point zéro). (c) La formation de $\mathrm{Na^{2+}}$ exige $E_{i2}=4\,562$ kJ/mol (ionisation d'une couche interne), tandis que le gain d'énergie réticulaire ne dépasse pas $\sim3\,000$ kJ/mol pour $\mathrm{NaCl_2}$ ; en revanche $\mathrm{MgCl_2}$ est stable ($E_{i1}+E_{i2}=2\,188$ kJ/mol, $U\approx-2\,526$ kJ/mol). **L'énergie réticulaire croît comme $z^+z^-/r_0$** et compense l'ionisation successive.

>[!question]+ **Ex. 3 — ★★★ problème : rapports critiques**
>Démontrer $r_+/r_-\ge0{,}414$ pour la coordinence $6$ et $\ge0{,}732$ pour la coordinence $8$. Discuter $\mathrm{CsCl}$ ($r_+=167$, $r_-=181$ pm), $\mathrm{NaCl}$ ($102/181$), $\mathrm{ZnS}$ ($74/184$).

>[!success]- Solution
>Dans un site octaédrique (coin de la cfc d'anions de côté $a_f$), la limite correspond au contact anions-anions le long d'une diagonale de face : $4r_-=a_f\sqrt2$ ($a_f=2\sqrt2\,r_-$) et le cation touche les anions le long de l'arête : $a_f=2(r_++r_-)$. D'où $r_++r_-=\sqrt2\,r_-$ : $r_+/r_-=\sqrt2-1=0{,}414$. Pour CsCl (cubique simple d'anions de côté $a$), le contact anion-anion est $a=2r_-$ et le cation au centre : $a\sqrt3=2(r_++r_-)$, soit $r_+/r_-=\sqrt3-1=0{,}732$. Application : $\mathrm{CsCl}$ : $0{,}92>0{,}732$ (coordinence $8$) ; $\mathrm{NaCl}$ : $0{,}56\in[0{,}414;0{,}732]$ (coordinence $6$) ; $\mathrm{ZnS}$ : $0{,}40\in[0{,}225;0{,}414]$ (coordinence $4$). La règle est **empirique** (la covalence de $\mathrm{ZnS}$ et la polarisabilité l'enrichissent) mais elle prédit correctement la majorité des cas.

>[!question]+ **Ex. 4 — ★★★ docteur : le carbone dans le fer**
>Le fer $\gamma$ (austénite, cfc, $R_{\rm Fe}=128$ pm) dissout jusqu'à $2{,}14\%$ massique de C ; le fer $\alpha$ (ferrite, cc, $R_{\rm Fe}=124$ pm) seulement $0{,}02\%$. Rayon de C : $77$ pm. Analyser par les sites interstitiels et la proportion de sites occupés.

>[!success]- Solution
>Sites octaédriques : cfc, rayon maximal $0{,}414R=53$ pm ; cc, $0{,}155R=19$ pm (le site tétraédrique du cc est plus grand, $0{,}291R=36$ pm, mais le carbone s'insère dans l'octaédrique, qui ne touche que **deux** atomes de fer voisins et se déforme facilement : maille quadratique). Le carbone ($77$ pm) est **trop gros** dans les deux cas ; l'écart est de $24$ pm dans la cfc et de $58$ pm dans le cc : la distorsion est bien moindre dans $\gamma$, d'où une solubilité environ $100$ fois plus grande. À $2{,}14\%$ massique, $n_{\rm C}/n_{\rm Fe}=\dfrac{2{,}14/12{,}01}{97{,}86/55{,}85}=0{,}102$ ; la cfc a un site octaédrique par atome de fer : **$10\%$ des sites sont occupés**. Conséquences industrielles : la trempe de l'austénite piège le carbone en insertion dans une maille quadratique déformée (**martensite**, très dure) ; à refroidissement lent le carbone précipite en cémentite $\mathrm{Fe_3C}$.

## Pièges et attendus
- Préciser $Z$ (atomes par maille) **avant** de calculer une masse volumique ou une compacité.
- Les rayons ioniques dépendent de la coordinence (Shannon) : ne pas mélanger les tables.
- Un modèle de contact $a=2(r_++r_-)$ **suppose** un contact cation-anion ; si le contact est anion-anion (cation trop petit), il faut le préciser.

Liens : [[Cristallographie et diffraction]] · [[Groupe ponctuel]] · [[Orbitales et liaison chimique]] · [[Électrons dans les solides]] · [[Thermodynamique chimique et équilibres]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours O]] — Chimie pour l'agrégation
