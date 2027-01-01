---
title: "Noyaux et particules"
type: notion
domaine: "Agrégation de physique"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Potentiels carrés, effet tunnel et WKB]]"
related:
  - "[[Atome d'hydrogène, structure fine et effet Zeeman]]"
  - "[[Théories de jauge]]"
sources: []
paths:
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - notion
---

# Noyaux et particules

> [!abstract] Weizsäcker, fission, fusion, pic de Gamow
> **Agrégation de physique** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Potentiels carrés, effet tunnel et WKB]] (n3)

**Concours :** leçons « Structure nucléaire », « Radioactivité », « Fission, fusion », « Particules élémentaires », « Interaction rayonnement-matière » ; composition de physique (annexe : physique atomique et subatomique).

## 1. Cours : énergie de liaison
Notation ${}^A_ZX$ ($N=A-Z$). Le défaut de masse donne $B=[Zm_p+Nm_n-m(A,Z)]c^2$. **Formule de Weizsäcker** (goutte liquide) :
$$B=a_VA-a_SA^{2/3}-a_C\frac{Z(Z-1)}{A^{1/3}}-a_A\frac{(A-2Z)^2}{A}+\delta,$$
avec $a_V\approx15{,}75$, $a_S\approx17{,}8$, $a_C\approx0{,}711$, $a_A\approx23{,}7$ MeV, $\delta=\pm11{,}2/\sqrt A$ (noyaux pair–pair / impair–impair), $0$ sinon. Le maximum de $B/A$ ($\approx8{,}8$ MeV) est atteint vers le fer-nickel : la **fusion** libère de l'énergie en deçà, la **fission** au-delà. Les **nombres magiques** ($2,8,20,28,50,82,126$) demandent le modèle en couches (potentiel moyen + fort couplage spin-orbite, voir [[Atome d'hydrogène, structure fine et effet Zeeman]]).
**Radioactivité** : $N(t)=N_0e^{-\lambda t}$, $t_{1/2}=\ln2/\lambda$ ; $\alpha$ (barrière coulombienne, voir [[Potentiels carrés, effet tunnel et WKB]]), $\beta^\pm$ (interaction faible, neutrino), $\gamma$ (désexcitation). Filiation : équilibre séculaire si $\lambda_1\ll\lambda_2$ (activités égales).
**Particules** : leptons ($e,\mu,\tau$ et neutrinos), quarks ($u,d,c,s,t,b$), bosons de jauge ($\gamma,W^\pm,Z,g$) et Higgs ; les interactions fondamentales correspondent aux groupes de jauge $U(1)\times SU(2)\times SU(3)$ (voir [[Théories de jauge]]).

## 2. Exercices
>[!question]+ **Ex. 1 — ★ classique : courbe d'Aston**
>Évaluer $B/A$ avec Weizsäcker pour ${}^{56}$Fe, ${}^{238}$U, ${}^{16}$O, ${}^4$He. Commenter.

>[!success]- Solution
>$B/A=8{,}85$ (Fe, mesuré $8{,}79$), $7{,}62$ (U, mesuré $7{,}57$), $7{,}87$ (O, mesuré $7{,}98$), $5{,}71$ (He, mesuré $7{,}07$). La formule est excellente pour $A\gtrsim30$ mais échoue pour les noyaux très légers (effet de couche, ${}^4$He « doublement magique », effets de surface non décrits). Elle interprète la courbe : la surface (terme $A^{-1/3}$) pénalise les légers ; la répulsion coulombienne ($\propto Z^2/A^{4/3}$) les lourds.

>[!question]+ **Ex. 2 — ★★ astucieux : pourquoi $\sim200$ MeV par fission ?**
>Estimer l'énergie libérée par la fission symétrique ${}^{236}\mathrm U\to2\,{}^{118}\mathrm{Pd}$ (sans neutrons). Comparer à la combustion du carbone ($4$ eV par atome).

>[!success]- Solution
>$Q=2B({}^{118}\mathrm{Pd})-B({}^{236}\mathrm U)\approx188$ MeV avec Weizsäcker (la vraie fission donne $\approx200$ MeV dont $\sim170$ en énergie cinétique des fragments, répulsion coulombienne). Par nucléon : $\Delta(B/A)\approx0{,}8$ MeV sur $236$ nucléons. Rapport à la chimie : $2\times10^8/4\approx5\times10^7$ ; à masse égale, $1$ kg d'uranium 235 libère $\approx8\times10^{13}$ J, soit $\sim2{,}7$ millions de fois plus que $1$ kg de charbon.

>[!question]+ **Ex. 3 — ★★★ problème : la réaction D–T**
>${}^2\mathrm H+{}^3\mathrm H\to{}^4\mathrm{He}+n$. Calculer $Q$ avec $m_D=2{,}014102$ u, $m_T=3{,}016049$ u, $m_{He}=4{,}002603$ u, $m_n=1{,}008665$ u ; l'énergie de chaque produit.

>[!success]- Solution
>$Q=\Delta m\,c^2=0{,}018884\ \text{u}\times931{,}494=17{,}59$ MeV. Les réactifs étant presque au repos, les impulsions sont opposées : $T\propto1/m$, donc $T_n=\dfrac{m_{He}}{m_{He}+m_n}Q=14{,}05$ MeV et $T_{He}=\dfrac{m_n}{m_{He}+m_n}Q=3{,}54$ MeV (calcul non relativiste suffisant, erreur $<0{,}5\%$). Le neutron emporte $80\%$ : il faut un manteau qui le ralentit, régénère le tritium (${}^6\mathrm{Li}+n$) et récupère la chaleur.

>[!question]+ **Ex. 4 — ★★★ docteur : le pic de Gamow dans le Soleil**
>Au cœur solaire $T=1{,}5\times10^7$ K ($k_BT=1{,}29$ keV) : (a) comparer l'énergie thermique à la barrière coulombienne $p+p$ ; (b) trouver l'énergie la plus efficace pour la fusion ; (c) pourquoi la durée de vie du Soleil est-elle de $10^{10}$ ans ?

>[!success]- Solution
>(a) Barrière $\approx e^2/4\pi\varepsilon_0R\approx0{,}6$ MeV avec $R\approx2{,}4$ fm : $\sim500\,k_BT$. Classiquement la fusion serait impossible ; il faut l'effet tunnel. (b) La probabilité de réaction $\propto e^{-E/k_BT}\,e^{-\sqrt{E_G/E}}$ ($E_G=2\mu c^2(\pi\alpha Z_1Z_2)^2=493$ keV pour $p+p$) est maximale en $E_0=(\sqrt{E_G}\,k_BT/2)^{2/3}=5{,}9$ keV, soit $4{,}6\,k_BT$ : des protons de la **queue** de Maxwell (probabilité $e^{-4{,}6}\approx10^{-2}$ de dépasser) qui franchissent la barrière avec la probabilité de Gamow. (c) La première étape $p+p\to d+e^++\nu$ nécessite une interaction **faible** (transformation $p\to n$), de section efficace infime ($\sim10^{-33}$ barn) : la combustion est très lente, ce qui rend le Soleil stable pendant $\sim10^{10}$ ans. La dépendance en température ($\propto T^4$ pour $pp$, $T^{16}$–$T^{20}$ pour le cycle CNO) assure son autorégulation.

## Pièges et attendus
- Nommer l'interaction responsable de chaque désintégration et les lois de conservation (charge, nombre baryonique, nombres leptoniques).
- Masse atomique vs masse nucléaire : tenir compte des électrons (et du positron) dans le bilan de $\beta^+$.
- $B>0$ ne veut pas dire stable : comparer aux voies de désintégration ($\alpha$, fission spontanée, $\beta$).

Liens : [[Potentiels carrés, effet tunnel et WKB]] · [[Atome d'hydrogène, structure fine et effet Zeeman]] · [[Théories de jauge]] · [[Statistique quantique]] · [[Relativité restreinte]]

## Pour continuer

- (fin de branche)

## Notions liées

- [[Atome d'hydrogène, structure fine et effet Zeeman]]
- [[Théories de jauge]]

## Parcours

- [[Parcours N]] — Physique pour l'agrégation
