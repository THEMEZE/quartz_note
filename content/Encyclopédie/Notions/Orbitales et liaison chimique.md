---
title: "Orbitales et liaison chimique"
type: notion
domaine: "Agrégation de chimie"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Atomistique, périodicité et géométrie des molécules]]"
  - "[[Orbitales moléculaires (Hückel)]]"
related:
  - "[[Groupe ponctuel]]"
sources: []
paths:
  - "[[Parcours O]]"
tags:
  - encyclopedie
  - notion
---

# Orbitales et liaison chimique

> [!abstract] LCAO, O2, CO, Hückel, frontières, Woodward-Hoffmann
> **Agrégation de chimie** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Atomistique, périodicité et géométrie des molécules]] (n3)
- [[Orbitales moléculaires (Hückel)]] (n3)

**Concours :** leçons « Liaisons chimiques » (L.C. 15), « Classification périodique » (L.C. 17), « Du macroscopique au microscopique dans les synthèses organiques » (L.C. 10), « Chimie et couleur » (L.C. 01) ; composition de chimie. Compléments : [[Orbitales moléculaires (Hückel)]], [[Groupe ponctuel]], [[Vibrations moléculaires]].

## 1. Cours
**CLOA.** Une orbitale moléculaire est une combinaison d'orbitales atomiques, $\psi=c_1\phi_1+c_2\phi_2$. Pour deux orbitales de même énergie $\alpha$ d'intégrale de résonance $\beta<0$ (négligeant le recouvrement) : $E_\pm=\alpha\pm\beta$ ($\beta<0$ : le « + » est liant). Pour deux orbitales d'énergies différentes, l'interaction **abaisse** la plus basse et **élève** la plus haute de $\dfrac{|H_{12}|^2}{|E_1-E_2|}$ au second ordre : plus les niveaux sont proches, plus l'interaction est forte ; deux électrons dans une orbitale liante stabilisent, quatre électrons dans deux niveaux se **repoussent**.
**Diatomiques homonucléaires de la période 2.** Ordre $\sigma_{2s},\sigma^*_{2s},\sigma_{2p},\pi_{2p},\pi^*_{2p},\sigma^*_{2p}$ pour $\mathrm{O_2,F_2}$ ; **inversion** $\pi_{2p}<\sigma_{2p}$ pour $\mathrm{B_2,C_2,N_2}$ (mélange $s$–$p$). Ordre de liaison $\mathrm{OL}=\tfrac12(n_{\rm liants}-n_{\rm antiliants})$ : $\mathrm{N_2}$ : $3$ ; $\mathrm{O_2}$ : $2$ ; $\mathrm{F_2}$ : $1$ ; $\mathrm{Ne_2}$ : $0$.
**Hétéronucléaires et fragments.** L'orbitale liante ressemble à l'atome le plus **électronégatif**, l'antiliante à l'autre. Les molécules polyatomiques ($\mathrm{H_2O}$, $\mathrm{CH_4}$, $\mathrm{NH_3}$) se construisent par **orbitales de fragments** et symétrie (voir [[Groupe ponctuel]]).
**Hückel.** Pour un système $\pi$ conjugué : $E_j=\alpha+x_j\beta$ avec $x_j$ valeurs propres de la matrice d'adjacence. **Énergie de délocalisation** $=E_\pi-n\,E_{\rm éthène}$ ; règle de $4n+2$ ($4n+2$ électrons $\pi$ pour un cycle : aromatique ; $4n$ : antiaromatique).
**Orbitales frontières** (Fukui) : la réactivité est gouvernée par la HO (plus haute occupée) du nucléophile et la BV (plus basse vacante) de l'électrophile, **de symétrie compatible et d'énergies proches**. **Règles de Woodward–Hoffmann** : une cycloaddition thermique est permise si $4n+2$ électrons sont mis en jeu de façon suprafaciale.

## 2. Exercices
>[!question]+ **Ex. 1 — ★ classique : diagrammes d'O₂**
>Construire la configuration de $\mathrm{O_2}$, $\mathrm{O_2^+}$, $\mathrm{O_2^-}$, $\mathrm{O_2^{2-}}$ ; ordre de liaison, magnétisme ; relier aux longueurs ($121,\ 112,\ 134,\ 149$ pm).

>[!success]- Solution
>$\mathrm{O_2}$ ($12$ électrons de valence) : $\sigma_{2s}^2\sigma_{2s}^{*2}\sigma_{2p}^2\pi_{2p}^4\pi_{2p}^{*2}$ ; deux électrons **célibataires** dans les $\pi^*$ dégénérées (règle de Hund) : **paramagnétique** (état fondamental triplet $^3\Sigma_g^-$, observé par l'attraction de $\mathrm{O_2}$ liquide par un aimant), $\mathrm{OL}=\tfrac12(8-4)=2$, $121$ pm. $\mathrm{O_2^+}$ : $\mathrm{OL}=2{,}5$, $112$ pm, paramagnétique ($1$ électron célibataire). $\mathrm{O_2^-}$ (superoxyde) : $\mathrm{OL}=1{,}5$, $134$ pm. $\mathrm{O_2^{2-}}$ (peroxyde) : $\mathrm{OL}=1$, $149$ pm, diamagnétique. Plus l'ordre de liaison est élevé, plus la liaison est courte et forte. La théorie de Lewis, qui écrit $\mathrm{O{=}O}$ sans électron célibataire, **échoue** : c'est la preuve phare de la théorie des orbitales moléculaires.

>[!question]+ **Ex. 2 — ★★ astucieux : Hückel et aromaticité**
>Calculer par Hückel les niveaux de l'allyle, du butadiène, du benzène et du cyclobutadiène ; énergie $\pi$ et délocalisation.

>[!success]- Solution
>Valeurs propres $x_j$ de la matrice d'adjacence ($E=\alpha+x\beta$) : allyle $\sqrt2,0,-\sqrt2$ ; butadiène $1{,}618;\ 0{,}618;\ -0{,}618;\ -1{,}618$ ; benzène $2,1,1,-1,-1,-2$ ; cyclobutadiène $2,0,0,-2$. Énergies $\pi$ (en $\beta$, électrons au plus bas niveaux, hors $\alpha$) : butadiène $2(1{,}618+0{,}618)=4{,}472$, soit $0{,}472\beta$ de plus que deux éthènes isolés ($4\beta$) ; benzène $2(2+1+1)=8$ contre $6$ pour trois éthènes : délocalisation $2\beta$ (énergie « de résonance » $\approx150$ kJ/mol). **Cyclobutadiène** : $2(2+0)=4\beta$, **aucun** gain par rapport à deux doubles liaisons, et les deux niveaux non liants dégénérés contiennent chacun un électron : triplet (instable, antiaromatique) ; la molécule se déforme (rectangle). Règle $4n+2$ : $6$ électrons (benzène) stables, $4$ électrons non.

>[!question]+ **Ex. 3 — ★★★ problème : la liaison dans CO et ses conséquences**
>Établir le diagramme de $\mathrm{CO}$ ($10$ électrons de valence). Pourquoi la HO est-elle un doublet sur C ? Conséquence pour la coordination aux métaux.

>[!success]- Solution
>Isoélectronique de $\mathrm{N_2}$ : $\sigma_{2s}^2\sigma_{2s}^{*2}\pi_{2p}^4\sigma_{2p}^2$, $\mathrm{OL}=3$. L'oxygène, plus électronégatif, a des niveaux plus bas : la **HO ($\sigma$, doublet non liant) est centrée sur le carbone**, de même que la **BV ($\pi^*$)**. D'où la coordination **par le carbone** ($\mathrm{M{-}C{\equiv}O}$) avec donation $\sigma$ (HO de CO $\to$ orbitale vide du métal) et **rétrodonation** $\pi$ (orbitale $d$ pleine du métal $\to\pi^*$ de CO). La rétrodonation affaiblit $\mathrm{C{\equiv}O}$ : $\nu(\mathrm{CO})$ passe de $2\,143$ cm$^{-1}$ (libre) à $\sim2\,000$ cm$^{-1}$ dans $\mathrm{Cr(CO)_6}$ et $1\,860$ cm$^{-1}$ dans $[\mathrm{V(CO)_6}]^-$ (voir [[Spectroscopie infrarouge FTIR]]). Le moment dipolaire de $\mathrm{CO}$ est faible ($0{,}11$ D) bien que $\mathrm O$ soit électronégatif, car la HO polarise la densité du côté C : un résultat que la théorie de Lewis n'explique pas.

>[!question]+ **Ex. 4 — ★★★ docteur : orbitales frontières, Diels–Alder, Woodward–Hoffmann**
>(a) Pourquoi la cycloaddition $[4+2]$ butadiène + éthène est-elle thermique et $[2+2]$ de deux éthènes ne l'est-elle pas ? (b) Pourquoi un diène riche en électrons réagit-il vite avec un diénophile pauvre ?

>[!success]- Solution
>(a) $[4+2]$ : HO du diène (butadiène, $\psi_2$, symétrie : un plan nodal) et BV du diénophile ($\pi^*$) ont même symétrie face à face (deux recouvrements de même signe) : interaction **permise** ($6$ électrons, $4n+2$). $[2+2]$ : la HO de l'un ($\pi$) rencontre la BV de l'autre ($\pi^*$) avec des signes opposés d'un côté : recouvrement net nul : **interdit** thermiquement, **permis** photochimiquement (promotion d'un électron : la HO devient une BV-like). (b) La vitesse croît quand $\Delta E=E_{\rm BV(dién.)}-E_{\rm HO(diène)}$ diminue : un groupe donneur (alkyle, $\mathrm{OR}$) élève la HO du diène, un groupe attracteur ($\mathrm{C{=}O}$, $\mathrm{CN}$) abaisse la BV du diénophile. Régiosélectivité : les plus gros coefficients de la HO et de la BV se rejoignent ; sélectivité **endo** par interactions orbitalaires secondaires. Ces règles viennent du calcul de perturbation $\Delta E\simeq\dfrac{|\langle{\rm HO}|V|{\rm BV}\rangle|^2}{E_{\rm HO}-E_{\rm BV}}$ du cours.

## Pièges et attendus
- $\beta<0$ : l'orbitale **liante** est en $\alpha+\beta$ (en dessous de $\alpha$) : attention aux signes dans les énergies de délocalisation.
- Distinguer **Lewis** (formalisme local, pratique) et **orbitales moléculaires** (délocalisation, spectres, couleurs).
- Les orbitales frontières sont un argument **perturbatif** : applicables pour comparer, pas pour prédire des énergies absolues.

Liens : [[Orbitales moléculaires (Hückel)]] · [[Groupe ponctuel]] · [[Complexes et organométallique]] · [[Mécanismes et sélectivité en chimie organique]] · [[Atome d'hydrogène, structure fine et effet Zeeman]]

## Pour continuer

- [[Complexes et organométallique]]
- [[Mécanismes et sélectivité en chimie organique]]

## Notions liées

- [[Groupe ponctuel]]

## Parcours

- [[Parcours O]] — Chimie pour l'agrégation
