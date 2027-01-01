---
title: "Complexes et organométallique"
type: notion
domaine: "Agrégation de chimie"
niveau: 4
niveau_label: "Master 2"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Orbitales et liaison chimique]]"
  - "[[Précipitation et complexation]]"
  - "[[Cinétique homogène et catalyse]]"
related: []
sources: []
paths:
  - "[[Parcours O]]"
tags:
  - encyclopedie
  - notion
---

# Complexes et organométallique

> [!abstract] Champ cristallin, 18 électrons, Wilkinson
> **Agrégation de chimie** · niveau 4 (Master 2) · statut : rédigé (à relire)

## Prérequis

- [[Orbitales et liaison chimique]] (n3)
- [[Précipitation et complexation]] (n2)
- [[Cinétique homogène et catalyse]] (n3)

**Concours :** leçons « Chimie et couleur » (L.C. 01), « Cinétique et catalyse » (L.C. 08), « Synthèses inorganiques » (L.C. 05) ; composition de chimie. Pour la docteur : un thème fréquent de **dossier de recherche** (catalyse, matériaux). Prérequis : [[Orbitales et liaison chimique]], [[Groupe ponctuel]].

## 1. Cours
**Champ cristallin octaédrique.** Les cinq orbitales $d$ se scindent en $t_{2g}$ ($d_{xy},d_{xz},d_{yz}$, énergie $-0{,}4\Delta_o$) et $e_g$ ($d_{z^2},d_{x^2-y^2}$, $+0{,}6\Delta_o$). Le remplissage dépend de la comparaison entre $\Delta_o$ et l'énergie d'appariement $P$ : **faible champ** (haut spin, $\Delta_o<P$) ou **fort champ** (bas spin). Énergie de stabilisation $\mathrm{CFSE}=(-0{,}4n_{t_{2g}}+0{,}6n_{e_g})\Delta_o+(\text{termes en }P)$. **Série spectrochimique** : $\mathrm{I^-<Br^-<Cl^-<F^-<OH^-<H_2O<NH_3<en<CN^-<CO}$ ($\Delta_o$ croît avec la rétrodonation $\pi$). Pour un métal donné, $\Delta_o$ augmente avec le degré d'oxydation et de la ligne $3d\to4d\to5d$.
**Magnétisme.** Moment de spin pur : $\mu=\sqrt{n(n+2)}\,\mu_B$ ($n$ électrons célibataires) : $1{,}73;\ 2{,}83;\ 3{,}87;\ 4{,}90;\ 5{,}92$ pour $n=1,\dots,5$ (voir [[Magnétisme de la matière]]). **Couleur** : transitions $d$–$d$ d'énergie $\Delta_o$ ; $\Delta_o=hcN_A/\lambda$. **Jahn–Teller** : une configuration électronique dégénérée (haut spin $d^4$, $d^9$, bas spin $d^7$) se déforme (allongement axial du cuivre(II)).
**Géométries** : octaédrique (6), tétraédrique (4, $\Delta_t=\tfrac49\Delta_o$ donc toujours haut spin), plan carré ($d^8$ fort champ : $\mathrm{Pt^{II},Pd^{II},Rh^I,Ir^I}$).
**Règle des 18 électrons.** Pour un complexe organométallique stable (carbonyles, $\eta^n$-aromatiques) : $n(\mathrm M)+\sum$ électrons donnés $=18$ (méthode neutre : $\mathrm{CO},\mathrm{PR_3}$ : $2$ ; $\mathrm H,\mathrm{Cl},\mathrm{CH_3}$ : $1$ ; $\eta^5$-$\mathrm{C_5H_5}$ : $5$ ; $\eta^2$-alcène : $2$). Les complexes **$d^8$** ($16$ électrons, plan carré) sont réactifs par **addition oxydante**.
**Étapes élémentaires d'un cycle catalytique** : dissociation/association de ligand, **addition oxydante** (OA : $\mathrm M^n\to\mathrm M^{n+2}$, $+2$ électrons), **élimination réductrice** (ER), **insertion migratoire** (alkyle/hydrure sur $\mathrm{CO}$ ou alcène), **$\beta$-élimination d'hydrure**.

## 2. Exercices
>[!question]+ **Ex. 1 — ★ classique : fer(II) haut spin et bas spin**
>$\mathrm{[Fe(H_2O)_6]^{2+}}$ est paramagnétique avec $\mu=4{,}9\ \mu_B$, $\mathrm{[Fe(CN)_6]^{4-}}$ est diamagnétique. Expliquer ; énergies de stabilisation.

>[!success]- Solution
>$\mathrm{Fe^{2+}}$ : $d^6$. Avec $\mathrm{H_2O}$ (champ faible, $\Delta_o\approx10\,400$ cm$^{-1}<P\approx17\,600$ cm$^{-1}$) : $t_{2g}^4e_g^2$, $4$ électrons célibataires, $\mu=\sqrt{24}=4{,}90\,\mu_B$, $\mathrm{CFSE}=-0{,}4\Delta_o$. Avec $\mathrm{CN^-}$ (champ fort, $\Delta_o\approx33\,000$ cm$^{-1}>P$) : $t_{2g}^6$, tous appariés, **diamagnétique**, $\mathrm{CFSE}=-2{,}4\Delta_o+2P$. Le fort champ vient de la **rétrodonation** des $t_{2g}$ pleines vers les $\pi^*$ du cyanure. Le complexe bas spin est aussi **inerte** (substitution lente), propriété cinétique distincte de la stabilité thermodynamique.

>[!question]+ **Ex. 2 — ★★ astucieux : couleur et $\Delta_o$**
>$\mathrm{[Ti(H_2O)_6]^{3+}}$ ($d^1$) absorbe à $500$ nm. Déduire $\Delta_o$ en kJ/mol ; couleur observée ; pourquoi $\mathrm{[Sc(H_2O)_6]^{3+}}$ et $\mathrm{[Zn(H_2O)_6]^{2+}}$ sont-ils incolores ?

>[!success]- Solution
>$\Delta_o=hcN_A/\lambda=239$ kJ/mol ($20\,000$ cm$^{-1}$). Une absorption dans le vert-bleu ($500$ nm) laisse passer rouge et violet : la solution est **violette**. $\mathrm{Sc^{3+}}$ ($d^0$) n'a pas d'électron $d$ à promouvoir, $\mathrm{Zn^{2+}}$ ($d^{10}$) n'a plus de case vide : aucune transition $d$–$d$ n'est possible, d'où l'absence de couleur. Les transitions $d$–$d$ sont de plus **interdites par Laporte** dans un complexe centrosymétrique ($\varepsilon\sim1$–$100$), ce qui explique des couleurs pâles (contre $\varepsilon\sim10^4$ pour un transfert de charge, comme $\mathrm{MnO_4^-}$).

>[!question]+ **Ex. 3 — ★★★ problème : règle des 18 électrons**
>Compter les électrons de $\mathrm{Cr(CO)_6}$, $\mathrm{Fe(CO)_5}$, $\mathrm{Ni(CO)_4}$, $\mathrm{Mn_2(CO)_{10}}$, $\mathrm{Fe(\eta^5\text{-}C_5H_5)_2}$, $\mathrm{V(CO)_6}$ et $\mathrm{RhCl(PPh_3)_3}$. Que prévoit-on pour $\mathrm{V(CO)_6}$ ?

>[!success]- Solution
>$\mathrm{Cr(CO)_6}$ : $6+12=18$ ; $\mathrm{Fe(CO)_5}$ : $8+10=18$ (bipyramide trigonale) ; $\mathrm{Ni(CO)_4}$ : $10+8=18$ (tétraèdre, **toxique**, volatil, procédé Mond de purification du nickel) ; $\mathrm{Mn_2(CO)_{10}}$ : $7+10+1$ (liaison $\mathrm{Mn{-}Mn}$) $=18$ ; ferrocène : $8+2\times5=18$ ; $\mathrm{V(CO)_6}$ : $5+12=17$ ; $\mathrm{RhCl(PPh_3)_3}$ : $9+1+6=16$ ($d^8$, plan carré). $\mathrm{V(CO)_6}$ est un radical **à $17$ électrons**, paramagnétique, qui se réduit aisément en $[\mathrm{V(CO)_6}]^-$ (18 e$^-$) et qui ne dimérise pas (encombrement). Le complexe de Wilkinson, à $16$ électrons, est coordinativement insaturé : c'est ce qui le rend réactif.

>[!question]+ **Ex. 4 — ★★★ docteur : cycle d'hydrogénation de Wilkinson**
>Décrire le cycle $\mathrm{RhCl(PPh_3)_3}+\mathrm{H_2}+\text{alcène}\to\text{alcane}$ en précisant, pour chaque intermédiaire, le nombre d'électrons, l'état d'oxydation et la géométrie. Quelle étape est limitante ? Comment obtenir une hydrogénation **énantiosélective** ?

>[!success]- Solution
>(1) **Dissociation** d'une $\mathrm{PPh_3}$ de $\mathrm{RhCl(PPh_3)_3}$ ($16\,e^-$, $\mathrm{Rh^I}$, $d^8$) : $\mathrm{RhCl(PPh_3)_2}$ ($14\,e^-$) ; (2) **addition oxydante** de $\mathrm{H_2}$ : $\mathrm{RhH_2Cl(PPh_3)_2}$ ($16\,e^-$, $\mathrm{Rh^{III}}$, $d^6$) ; (3) coordination de l'alcène : $18\,e^-$, octaédrique ; (4) **insertion migratoire** de l'alcène dans $\mathrm{Rh{-}H}$ : alkyle-hydrure $16\,e^-$ ; (5) **élimination réductrice** de l'alcane, qui régénère $\mathrm{Rh^I}$ ($14\,e^-$) ; recoordination de $\mathrm{PPh_3}$. Étape limitante : selon les conditions, l'insertion migratoire de l'alcène (dépendante de sa substitution : l'éthylène réagit le plus vite, les alcènes tri-substitués peu). La **stéréochimie** : les deux H sont additionnés du **même côté** (syn). Version énantiosélective : remplacer $\mathrm{PPh_3}$ par une **diphosphine chirale** (DIPAMP, BINAP, Knowles et Noyori, prix Nobel 2001) ; l'induction vient de la différence d'énergie des deux diastéréoisomères du complexe alcène-substrat, l'espèce la **moins abondante** étant souvent la plus réactive (principe de Curtin–Hammett, voir [[Mécanismes et sélectivité en chimie organique]]). Application industrielle : synthèse de la L-DOPA (Monsanto).

## Pièges et attendus
- Le comptage des électrons est convention-dépendante (neutre / ionique) : choisir une méthode et s'y tenir.
- $\Delta_o$ **ne** se déduit **pas** de la charge seule : la nature du ligand compte de façon décisive.
- La règle des $18$ électrons est **indicative** pour les métaux de transition à gauche et pour les complexes plans carrés ($16$ e$^-$ stables).

Liens : [[Orbitales et liaison chimique]] · [[Cinétique homogène et catalyse]] · [[Groupe ponctuel]] · [[Spectroscopie infrarouge FTIR]] · [[Mécanismes et sélectivité en chimie organique]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours O]] — Chimie pour l'agrégation
