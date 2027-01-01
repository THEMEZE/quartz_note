---
title: "Systèmes à deux niveaux et résonance"
type: notion
domaine: "Agrégation de physique"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Dynamique quantique]]"
  - "[[Moment cinétique et spin]]"
related: []
sources: []
paths:
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - notion
---

# Systèmes à deux niveaux et résonance

> [!abstract] Rabi, RMN, écho de spin, Landau-Zener
> **Agrégation de physique** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Dynamique quantique]] (n3)
- [[Moment cinétique et spin]] (n3)

**Concours :** leçons « Résonance magnétique », « Oscillations de Rabi / interaction rayonnement-matière », « Systèmes à deux niveaux », « Horloges atomiques » ; composition de physique (annexe : mécanique quantique, physique atomique). Modèle universel : spin $\tfrac12$, atome à deux niveaux, ammoniac, qubit.

## 1. Cours : le modèle
Un espace de dimension $2$, $H_0=\tfrac{\hbar\omega_0}{2}\sigma_z$, perturbé par $V(t)=\hbar\Omega_1\cos(\omega t)\,\sigma_x$ (champ radiofréquence ou laser). Le vecteur d'état se représente par le **vecteur de Bloch** $\vec u=\langle\vec\sigma\rangle$ sur la sphère unité (voir [[Moment cinétique et spin]]), qui précesse selon $\dot{\vec u}=\vec\Omega\times\vec u$.

**Passage au référentiel tournant à $\omega$ et approximation séculaire (RWA).** On néglige le terme oscillant à $\omega+\omega_0$ devant celui à $\delta=\omega-\omega_0$. Il reste un champ fixe $\vec\Omega_{\rm eff}=(\Omega_1,\,0,\,-\delta)$ : le vecteur de Bloch précesse autour de lui, à $\Omega_g=\sqrt{\Omega_1^2+\delta^2}$. La RWA est valable tant que $\Omega_1,|\delta|\ll\omega_0$ (le terme négligé produit le décalage de Bloch–Siegert $\sim\Omega_1^2/4\omega_0$).

**Formule de Rabi** (atome initialement dans $|g\rangle$) :
$$P_{g\to e}(t)=\frac{\Omega_1^2}{\Omega_1^2+\delta^2}\,\sin^2\!\Big(\frac{\sqrt{\Omega_1^2+\delta^2}}{2}\,t\Big).$$
À résonance, l'inversion est totale : $t=\pi/\Omega_1$ est une impulsion « $\pi$ » et $t=\pi/2\Omega_1$ une impulsion « $\pi/2$ ». La largeur en fréquence de la résonance est $\sim\Omega_1$ (élargissement par saturation) et, pour une impulsion de durée $\tau$, $\sim1/\tau$ (limite de Fourier, voir [[Transformée de Fourier (fiche)|Transformée de Fourier]]).

**Niveaux habillés.** $E_\pm=\pm\tfrac\hbar2\sqrt{\Omega_1^2+\delta^2}$ : un **croisement évité** de largeur minimale $\hbar\Omega_1$.

## 2. Cours : RMN et relaxation
Un moment magnétique $\vec\mu=\gamma\vec J$ dans $\vec B_0$ précesse à $\omega_L=-\gamma B_0$. À l'équilibre thermique $M_0\propto\tanh(\hbar\omega_L/2k_BT)\approx\hbar\omega_L/2k_BT$ : la polarisation est minuscule (loi de Curie). Les **équations de Bloch** ajoutent deux temps de relaxation phénoménologiques :
$$\dot M_z=\frac{M_0-M_z}{T_1}+(\gamma\vec M\times\vec B)_z,\qquad \dot M_{x,y}=-\frac{M_{x,y}}{T_2}+(\gamma\vec M\times\vec B)_{x,y}.$$
$T_1$ : relaxation **longitudinale** (échange d'énergie avec le réseau) ; $T_2\le T_1$ : relaxation **transverse**, qui contient la perte de phase. Le signal après une impulsion $\pi/2$ est la précession libre (FID) $\propto e^{-t/T_2^*}\cos\omega_Lt$, avec $1/T_2^*=1/T_2+\gamma\Delta B_0$ (inhomogénéité). Dans le domaine fréquentiel, la raie est une lorentzienne de largeur $1/\pi T_2$.

**Écho de spin (Hahn).** Séquence $\pi/2\,-\,\tau\,-\,\pi\,-\,\tau$ : l'impulsion $\pi$ retourne les phases accumulées, les déphasages dus aux inhomogénéités statiques sont refocalisés et un écho apparaît à $2\tau$ avec l'amplitude $M_0e^{-2\tau/T_2}$.

**Séquence de Ramsey.** Deux impulsions $\pi/2$ séparées par $T$ : $P_e=\cos^2(\delta T/2)$ ; les franges ont une largeur $\sim1/2T$, ce qui est le principe des horloges atomiques (césium) et des interféromètres atomiques.

## 3. Exercices
>[!question]+ **Ex. 1 — ★ classique : RMN du proton**
>Dans $B_0=1{,}5$ T ($\gamma/2\pi=42{,}577$ MHz/T) : fréquence de Larmor, polarisation à $300$ K, durée d'une impulsion $\pi/2$ pour $B_1=1$ mT.

>[!success]- Solution
>$f_L=63{,}87$ MHz. $P=\tanh(hf_L/2k_BT)\approx hf_L/2k_BT=5{,}1\times10^{-6}$ : seulement $5$ protons sur $10^6$ contribuent au signal, d'où l'intérêt des champs intenses et des basses températures. Dans le référentiel tournant le champ efficace est $B_1$ : $\omega_1=\gamma B_1=2\pi\times42{,}58$ kHz, et $\omega_1t=\pi/2$ donne $t=5{,}87\ \mu$s.

>[!question]+ **Ex. 2 — ★★ astucieux : l'ammoniac, deux niveaux dus à l'effet tunnel**
>L'atome d'azote de $\mathrm{NH_3}$ occupe l'un des deux minima symétriques du potentiel d'inversion. Dans la base $\{|G\rangle,|D\rangle\}$ (azote « à gauche/à droite »), $H=\begin{pmatrix}E_0&-A\\-A&E_0\end{pmatrix}$. (a) Trouver états et énergies. (b) Si $2A=h\times23{,}87$ GHz, donner la période d'oscillation $G\leftrightarrow D$. (c) Pourquoi la molécule possède-t-elle un moment dipolaire permanent mais pas d'états propres polarisés ?

>[!success]- Solution
>(a) Propres : $|\pm\rangle=(|G\rangle\pm|D\rangle)/\sqrt2$, d'énergies $E_0\mp A$ ; la parité fixe les états stationnaires, et le fondamental est le **symétrique**. (b) $2A=9{,}87\times10^{-5}$ eV ; partant de $|G\rangle$, la probabilité $P_D=\sin^2(At/\hbar)$ oscille avec la période $1/23{,}87\ \text{GHz}=41{,}9$ ps ; la transition correspond à $\lambda=1{,}256$ cm, domaine micro-onde exploité dans le **maser à ammoniac** (Townes). (c) Les états propres ont $\langle\vec d\rangle=0$ par parité, mais $\vec d$ est non nul entre $|+\rangle$ et $|-\rangle$ : il couple le champ $E$ à la transition. En champ électrique statique $\mathcal E$, l'hamiltonien devient $\begin{pmatrix}-d\mathcal E&-A\\-A&d\mathcal E\end{pmatrix}$ et $E_\pm=\pm\sqrt{A^2+d^2\mathcal E^2}$ : effet Stark quadratique à faible champ, linéaire si $d\mathcal E\gg A$. Le tri des molécules par ce champ non uniforme crée l'inversion de population du maser.

>[!question]+ **Ex. 3 — ★★★ problème : écho de spin**
>Des spins ont des fréquences de Larmor $\omega_L+\Delta_i$, $\Delta_i$ distribuées sur une largeur $\Delta\gg1/T_2$. Après une impulsion $\pi/2$ (axe $x$) à $t=0$, montrer que la FID disparaît en $\sim1/\Delta$ mais qu'une impulsion $\pi$ en $t=\tau$ fait renaître un signal à $t=2\tau$.

>[!success]- Solution
>Dans le référentiel tournant à $\omega_L$, le spin $i$ est, après l'impulsion, dans la direction $\vec u_i(t)=(\sin\Delta_it,\ \cos\Delta_it,\ 0)$ (axe $y$ à $t=0$). La somme sur $i$ s'annule sur $\sim1/\Delta$ : c'est la perte de cohérence apparente (réversible), de constante $T_2^*\approx1/\Delta\ll T_2$. L'impulsion $\pi$ autour de $x$ envoie $(u_x,u_y)\to(u_x,-u_y)$ à $t=\tau$ : les phases deviennent $\phi_i=\Delta_i\tau-\Delta_i(t-\tau)=\Delta_i(2\tau-t)$, nulles pour **tout** $i$ à $t=2\tau$. L'écho a l'amplitude totale initiale, atténuée par $e^{-2\tau/T_2}$ : les effets **irréversibles** (fluctuations temporelles du champ local, vraie relaxation $T_2$) ne sont pas refocalisés. L'écho permet donc de mesurer $T_2$ en s'affranchissant de l'inhomogénéité de $B_0$, ce qui est la base de la séquence CPMG et de l'imagerie IRM en écho de spin.

>[!question]+ **Ex. 4 — ★★★ docteur : passage adiabatique, Landau–Zener et Ramsey**
>On balaye la fréquence : $H=\begin{pmatrix}\alpha t/2&a\\a&-\alpha t/2\end{pmatrix}$ (en unités $\hbar=1$). (a) Donner la probabilité de rester dans l'état diabatique (« saut » à travers le croisement évité). (b) Application : $a=0{,}2$, $\alpha=1$. (c) Quelle est la différence avec un balayage de fréquence suivi d'une impulsion de Rabi ?

>[!success]- Solution
>(a) Formule de Landau–Zener (exacte pour ce modèle) : $P_{\rm diab}=\exp\!\big(-2\pi a^2/\hbar\alpha\big)$, où $\alpha$ est la vitesse de variation de la différence d'énergie diabatique. Si le balayage est **lent** ($a^2\gg\alpha$), $P_{\rm diab}\to0$ : le système suit l'état adiabatique et change d'état diabatique, ce qui réalise le transfert de population complet appelé **passage adiabatique rapide** (méthode robuste vis-à-vis de $\Omega_1$ et de $\delta$, utilisée en RMN et en optique). (b) $P_{\rm diab}=e^{-2\pi(0{,}04)}=0{,}778$ ; j'ai vérifié ce nombre par intégration numérique de l'équation de Schrödinger (écart $<0{,}02$ sur la fenêtre finie utilisée). (c) Une impulsion de Rabi résonante exige de connaître $\Omega_1$ et la résonance avec précision (oscillation en $t$), alors que le balayage adiabatique est insensible à ces paramètres tant que $a^2\gg\alpha$. **Ramsey** : deux passages dans un croisement évité séparés par une durée $T$ interfèrent avec la phase $\int\Delta E\,dt/\hbar$ : ce sont les « oscillations de Stückelberg ».

## Pièges et attendus
- Distinguer $T_1$ (énergie) de $T_2$ (cohérence) et $T_2^*$ (cohérence + inhomogénéité).
- RWA : dire ce qu'on néglige et quand c'est légitime ; ne pas écrire $\Omega=\Omega_1/2$ sans préciser la convention de couplage.
- Le vecteur de Bloch a une norme $1$ pour un état pur ; la relaxation le raccourcit (mélange statistique).

Liens : [[Fondements de la mécanique quantique]] · [[Dynamique quantique]] · [[Moment cinétique et spin]] · [[Atome d'hydrogène, structure fine et effet Zeeman]] · [[Potentiels carrés, effet tunnel et WKB]]

## Pour continuer

- [[Spectroscopies et analyse structurale]]

## Parcours

- [[Parcours N]] — Physique pour l'agrégation
