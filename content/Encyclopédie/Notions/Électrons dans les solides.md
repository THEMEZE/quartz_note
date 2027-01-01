---
title: "Électrons dans les solides"
type: notion
domaine: "Agrégation de physique"
niveau: 4
niveau_label: "Master 2"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Statistique quantique]]"
  - "[[Cristallographie et diffraction]]"
related:
  - "[[Milieux matériels, conducteurs et plasmas]]"
sources: []
paths:
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - notion
---

# Électrons dans les solides

> [!abstract] Drude-Sommerfeld, bandes, semi-conducteurs
> **Agrégation de physique** · niveau 4 (Master 2) · statut : rédigé (à relire)

## Prérequis

- [[Statistique quantique]] (n4)
- [[Cristallographie et diffraction]] (n3)

**Concours :** leçons « Conduction électrique dans les solides », « Modèle de Drude–Sommerfeld », « Bandes d'énergie », « Semi-conducteurs », « Effet Hall » ; composition de physique (annexe : physique du solide). Ordres de grandeur du cuivre à connaître.

## 1. Cours : Drude puis Sommerfeld
**Drude** : électrons libres de densité $n$, temps de collision $\tau$ : $m\dot{\vec v}=-e\vec E-m\vec v/\tau$, d'où $\sigma_0=ne^2\tau/m$ (voir [[Milieux matériels, conducteurs et plasmas]] pour $\sigma(\omega)$). **Effet Hall** : $R_H=-1/ne$ (signe des porteurs).
**Sommerfeld** : les électrons suivent la statistique de Fermi–Dirac ([[Statistique quantique]]). À $T=0$ on remplit les états jusqu'à $k_F=(3\pi^2n)^{1/3}$, $E_F=\hbar^2k_F^2/2m$, $v_F=\hbar k_F/m$. Seule une fraction $\sim T/T_F$ des électrons est thermiquement excitée :
$$C_V=\gamma T,\qquad \gamma=\frac{\pi^2}{2}\frac{R}{T_F}\ \text{(par mole)}.$$
La conductivité reste $ne^2\tau/m$ mais $\tau$ est lié au libre parcours $\ell=v_F\tau$ (et non à $v_{\rm th}$). La loi de Wiedemann–Franz $\kappa/\sigma T=\pi^2k_B^2/3e^2$ ($L=2{,}44\times10^{-8}\ \text{W}\,\Omega\,\text{K}^{-2}$) résulte du même modèle.

## 2. Cours : bandes
Théorème de Bloch : dans un potentiel périodique, $\psi_{n\vec k}=e^{i\vec k\cdot\vec r}u_{n\vec k}(\vec r)$, avec $\vec k$ défini modulo $\vec G$ (première zone de Brillouin). Les niveaux se regroupent en **bandes** séparées par des **gaps** ; un solide est **métal** si la dernière bande occupée est partiellement remplie, **isolant** ou **semi-conducteur** si les bandes sont pleines ou vides (gap $E_g$ : $\gtrsim 5$ eV isolant, $\lesssim 3$ eV semi-conducteur).
**Liaisons fortes** (une orbitale par site, saut $-t$ entre voisins) : $E(k)=\varepsilon_0-2t\cos ka$, largeur de bande $4t$. Au bas de la bande $m^*=\hbar^2/2ta^2$ ; la vitesse de groupe est $v=\tfrac1\hbar dE/dk=(2ta/\hbar)\sin ka$ et s'annule en bord de zone (réflexion de Bragg). Un champ $F$ fait dériver $k$ : $\hbar\dot k=F$ (oscillations de Bloch).
**Semi-conducteurs.** Statistique de Boltzmann pour les porteurs : $np=n_i^2=N_cN_v\,e^{-E_g/k_BT}$ (**loi d'action de masse**) ; semi-conducteur dopé : $n\approx N_d$, $p=n_i^2/N_d$. La **jonction p–n** crée un champ interne et un courant $I=I_s(e^{eV/k_BT}-1)$.

## 3. Exercices
>[!question]+ **Ex. 1 — ★ classique : le cuivre**
>$n=8{,}49\times10^{28}\ \text{m}^{-3}$ et $\sigma=5{,}96\times10^7\ \text{S/m}$ à $300$ K. Calculer $E_F$, $T_F$, $v_F$, $\tau$ et le libre parcours moyen. Valeur de $R_H$ ?

>[!success]- Solution
>$k_F=1{,}36\times10^{10}\ \text{m}^{-1}$, $E_F=7{,}04$ eV, $T_F=8{,}2\times10^4$ K, $v_F=1{,}57\times10^6$ m/s (soit $c/190$). $\tau=m\sigma/ne^2=25$ fs et $\ell=v_F\tau=39$ nm, soit une centaine de distances interatomiques : les électrons ne « heurtent » pas les ions un à un, c'est la périodicité parfaite qui est transparente (Bloch) et la résistance vient des phonons et des défauts. $R_H=-1/ne=-7{,}4\times10^{-11}\ \text{m}^3/\text{C}$.

>[!question]+ **Ex. 2 — ★★ astucieux : la capacité thermique électronique**
>Estimer $\gamma$ du cuivre et expliquer pourquoi la contribution électronique ne vaut pas $\tfrac32R$ (Drude classique).

>[!success]- Solution
>Argument : seuls les électrons dans une tranche $k_BT$ sous $E_F$ peuvent changer d'état : leur nombre est $\sim N\,T/T_F$ et chacun gagne $\sim k_BT$, donc $U\propto NkT^2/T_F$ et $C\sim Nk\,T/T_F$. Le calcul de Sommerfeld donne $\gamma=\pi^2R/2T_F=0{,}50$ mJ·mol$^{-1}$K$^{-2}$ ; la valeur mesurée est $0{,}69$ : le rapport $m^*/m\approx1{,}4$ traduit l'interaction électron-phonon et électron-électron. À $300$ K, $C_{\rm el}\approx 0{,}15$ J/mol/K contre $24{,}9$ pour les vibrations : la contribution est $\sim1\%$ et n'apparaît qu'à très basse température ($C/T=\gamma+\beta T^2$, droite dont l'ordonnée à l'origine donne $\gamma$). Le paradoxe de Drude (pas de contribution de $\tfrac32R$) est ainsi levé par Pauli.

>[!question]+ **Ex. 3 — ★★★ problème : liaisons fortes**
>Établir $E(k)=\varepsilon_0-2t\cos ka$ pour une chaîne de $N$ sites. Discuter le remplissage à un électron par site, puis à deux (spin). Calculer la masse effective, et la densité d'états au bas de la bande.

>[!success]- Solution
>Posons $|k\rangle=N^{-1/2}\sum_ne^{ikna}|n\rangle$, avec $H|n\rangle=\varepsilon_0|n\rangle-t(|n+1\rangle+|n-1\rangle)$. Alors $H|k\rangle=(\varepsilon_0-t\,e^{ika}-t\,e^{-ika})|k\rangle$, d'où $E(k)$. Il y a $N$ valeurs de $k$ dans la zone $]-\pi/a,\pi/a]$, donc $N$ orbitales, $2N$ états avec le spin. **Un électron par site** : bande à moitié remplie, $k_F=\pi/2a$, métal. **Deux par site** : bande pleine, isolant (de bande). Pour $E\approx\varepsilon_0-2t+ta^2k^2$ on lit $m^*=\hbar^2/2ta^2$ : plus le saut $t$ est grand, plus la masse est faible. La densité d'états par site, $g(E)=\dfrac{1}{\pi\sqrt{4t^2-(E-\varepsilon_0)^2}}$ (par spin), **diverge** aux bords (singularité de van Hove en 1D). Remarque : un métal à demi-remplissage peut devenir isolant par interactions (Mott) ou par dimérisation (Peierls).

>[!question]+ **Ex. 4 — ★★★ docteur : silicium dopé**
>$E_g=1{,}12$ eV, $N_c=2{,}8\times10^{19}$ et $N_v=1{,}04\times10^{19}\ \text{cm}^{-3}$ à $300$ K. (a) Calculer $n_i$. (b) Pour un dopage $N_d=10^{16}\ \text{cm}^{-3}$ : $n$, $p$ et position du niveau de Fermi par rapport au niveau intrinsèque. (c) Que se passe-t-il à très haute température ?

>[!success]- Solution
>(a) $n_i=\sqrt{N_cN_v}\,e^{-E_g/2k_BT}=6{,}7\times10^{9}\ \text{cm}^{-3}$ (la valeur de référence $\sim1\times10^{10}$ dépend des paramètres choisis). (b) $n\approx N_d=10^{16}$, $p=n_i^2/n=4{,}5\times10^{3}\ \text{cm}^{-3}$ : douze ordres de grandeur d'asymétrie. $E_F-E_i=k_BT\ln(n/n_i)=0{,}368$ eV, soit un niveau de Fermi à $0{,}19$ eV du bas de la bande de conduction. (c) Quand $n_i\gtrsim N_d$ le semi-conducteur redevient **intrinsèque** (le dopage est noyé) ; le courant de saturation d'une jonction $I_s\propto n_i^2$ augmente exponentiellement, ce qui limite la température de fonctionnement du silicium ($\sim150\,^\circ$C) et motive les semi-conducteurs à grand gap (SiC, GaN).

## Pièges et attendus
- $E_F\gg k_BT$ pour un métal : la distribution est quasi une marche ; ne **jamais** utiliser Boltzmann pour les électrons d'un métal.
- Une bande pleine **ne conduit pas** (symétrie $k\to-k$), une bande presque pleine conduit par des **trous**.
- Savoir interpréter la masse effective (courbure de la bande) et le signe de $R_H$.

Liens : [[Statistique quantique]] · [[Cristallographie et diffraction]] · [[Phonons et capacités thermiques]] · [[Milieux matériels, conducteurs et plasmas]] · [[Magnétisme de la matière]]

## Pour continuer

- (fin de branche)

## Notions liées

- [[Milieux matériels, conducteurs et plasmas]]

## Parcours

- [[Parcours N]] — Physique pour l'agrégation
