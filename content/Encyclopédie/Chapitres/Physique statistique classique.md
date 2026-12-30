---
title: "Physique statistique classique"
type: chapitre
domaine: "Thermodynamique et physique statistique"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Entropie]]"
  - "[[Probabilités]]"
related: []
sources:
  - "[[Aggregation Physique-Chimie/LP/L.P. 16 - T0 - Facteur de Boltzmann|L.P. 16 - T0 - Facteur de Boltzmann]]"
paths:
  - "[[Parcours A]]"
  - "[[Parcours D]]"
tags:
  - encyclopedie
  - chapitre
---

# Physique statistique classique

> [!abstract] Microétats, facteur de Boltzmann
> **Thermodynamique et physique statistique** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Entropie]] (n2)
- [[Probabilités]] (n2)

## Contenu déjà rédigé

- [[Aggregation Physique-Chimie/LP/L.P. 16 - T0 - Facteur de Boltzmann|L.P. 16 - T0 - Facteur de Boltzmann]]

Mesure sur l'espace des phases : $d\Gamma=\dfrac{d^{3N}q\,d^{3N}p}{h^{3N}N!}$.

## 1. Du microcanonique au canonique
Un système faiblement couplé à un grand réservoir : la probabilité d'un micro-état $x$ d'énergie $E=H(x)$ vérifie $\rho(x)\propto\Omega_R(E_{tot}-E)$. Or $\ln\Omega_R(E_{tot}-E)\approx\ln\Omega_R(E_{tot})-\beta E$, avec $\beta=\partial_E\ln\Omega_R=1/k_BT$. Donc $\rho\propto e^{-\beta H}$ (approximation valable à la limite du grand réservoir).

## 2. Fonction de partition
$Z=\int e^{-\beta H}d\Gamma$, $F=-k_BT\ln Z$.
>[!tip]+ $\langle E\rangle=-\partial_\beta\ln Z$ et $\mathrm{Var}\,E=\partial_\beta^2\ln Z=k_BT^2C_V$.
>*Démonstration.* Dériver $Z$ sous l'intégrale (supposée convergente), puis $\partial_T=-(k_BT^2)^{-1}\partial_\beta$. $\square$

Fluctuation relative $\sim1/\sqrt N$ pour $C_V$ extensif.

## 3. Équipartition généralisée
>[!tip]+ $\langle x_i\,\partial_jH\rangle=\delta_{ij}k_BT$ si $e^{-\beta H}$ s'annule au bord.
>*Démonstration.* $\int x_i\,\partial_jH\,e^{-\beta H}=-\beta^{-1}\int x_i\,\partial_je^{-\beta H}=\beta^{-1}\delta_{ij}\int e^{-\beta H}$. $\square$

## 4. Gaz parfait monoatomique
$Z=\dfrac1{N!}\Big(\dfrac V{\lambda^3}\Big)^N$, $\lambda=\dfrac h{\sqrt{2\pi mk_BT}}$. D'où $P=Nk_BT/V$ et (Sackur–Tetrode, $N$ grand)
$$S=Nk_B\Big[\ln\frac V{N\lambda^3}+\frac52\Big].$$
>[!example]- Argon, 298,15 K, 1 bar
>La formule donne $S\approx154{,}8$ J·K⁻¹·mol⁻¹, en accord avec la valeur calorimétrique tabulée.

## 5. Validité
Il faut $N\lambda^3/V\ll1$ ; sinon [[Statistique quantique]].

Suite : [[Transitions de phase]]

## Pour continuer

- [[Ensembles statistiques]]
- [[Phénomènes de transport]]

## Parcours

- [[Parcours A]] — Physique générale
- [[Parcours D]] — De la thermodynamique aux gaz quantiques
