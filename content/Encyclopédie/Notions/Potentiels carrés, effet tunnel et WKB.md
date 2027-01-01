---
title: "Potentiels carrés, effet tunnel et WKB"
type: notion
domaine: "Agrégation de physique"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Fondements de la mécanique quantique]]"
related: []
sources: []
paths:
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - notion
---

# Potentiels carrés, effet tunnel et WKB

> [!abstract] Barrières, WKB, Gamow, STM
> **Agrégation de physique** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Fondements de la mécanique quantique]] (n2)

**Concours :** leçons « Mécanique quantique : puits et barrières », « Effet tunnel », « Approximation semi-classique », « Radioactivité α ». Programme : mécanique quantique à une dimension, WKB, applications (STM, désintégration $\alpha$).

## 1. Cours : potentiels constants par morceaux
Équation stationnaire $-\tfrac{\hbar^2}{2m}\psi''+V\psi=E\psi$. À une discontinuité **finie** de $V$, $\psi$ et $\psi'$ sont continus ; pour $V=-g\delta(x)$ ou $+g\delta(x)$, $\psi'$ saute de $\mp 2mg\psi(0)/\hbar^2$.
- **Puits infini** de largeur $a$ : $E_n=n^2\pi^2\hbar^2/2ma^2$.
- **Puits fini** (profondeur $V_0$, largeur $a$) : états pairs $k\tan(ka/2)=\kappa$, impairs $-k\cot(ka/2)=\kappa$, avec $k^2+\kappa^2=2mV_0/\hbar^2$. Il existe **toujours** au moins un état lié (pair) en 1D, et leur nombre est $\lceil\sqrt{2mV_0a^2}/\pi\hbar\rceil$.
- **Marche** $V_0$ avec $E>V_0$ : $R=\Big(\dfrac{k_1-k_2}{k_1+k_2}\Big)^2$, $T=1-R=\dfrac{4k_1k_2}{(k_1+k_2)^2}$ : il y a réflexion partielle sans analogue classique.
- **Barrière** $V_0$, largeur $a$, $E<V_0$ ($\kappa=\sqrt{2m(V_0-E)}/\hbar$) :
$$T=\Big[1+\frac{V_0^2\sinh^2\kappa a}{4E(V_0-E)}\Big]^{-1}\ \xrightarrow{\ \kappa a\gg1\ }\ \frac{16E(V_0-E)}{V_0^2}\,e^{-2\kappa a}.$$
Pour $E>V_0$ : $\sinh\to\sin$ et $T=1$ aux **résonances** $k'a=n\pi$ (Ramsauer–Townsend, Fabry–Perot).
- **Conservation** : le courant de probabilité $j=\tfrac{\hbar}{m}\mathrm{Im}(\psi^*\psi')$ est constant, d'où $R+T=1$.

## 2. Cours : WKB
Posons $\psi=\exp(iS/\hbar)$ et développons en $\hbar$ : à l'ordre le plus bas $S'=p(x)=\sqrt{2m(E-V)}$ ; à l'ordre suivant l'amplitude suit $|\psi|^2\propto1/p$ (probabilité de présence $\propto$ temps passé). Validité : $|\hbar\,p'/p^2|\ll1$ (variation lente de la longueur d'onde de de Broglie), donc **pas** près des points de rebroussement.
- **Raccordement** aux points de rebroussement (fonctions d'Airy) : déphasage $\pi/4$ à chaque point, soit la condition de **Bohr–Sommerfeld**
$$\oint p\,dx=\Big(n+\tfrac12\Big)h,\qquad n=0,1,2,\dots$$
(avec une paroi dure, le terme $\tfrac12$ est remplacé par $\tfrac14$ par paroi dure rencontrée).
- **Effet tunnel** : $T\simeq\exp\Big(-\dfrac{2}{\hbar}\displaystyle\int_{x_1}^{x_2}\sqrt{2m(V-E)}\,dx\Big)$.
Exacte pour l'oscillateur harmonique ($E_n=(n+\tfrac12)\hbar\omega$) et pour le potentiel de Coulomb radial (avec la correction de Langer).

## 3. Exercices
>[!question]+ **Ex. 1 — ★ classique : la marche**
>Un électron d'énergie $E=5$ eV arrive sur une marche de hauteur $V_0=3$ eV. Calculer $R$ et $T$. Que devient $T$ si l'électron arrive de l'autre côté (de la zone haute vers la zone basse) ?

>[!success]- Solution
>$k_2/k_1=\sqrt{1-V_0/E}=\sqrt{0{,}4}$ ; $R=\big(\tfrac{1-0{,}632}{1+0{,}632}\big)^2=0{,}0507$, $T=0{,}949$. De l'autre côté, la formule $T=4k_1k_2/(k_1+k_2)^2$ est **symétrique** : le même $T$ (réciprocité). Il y a réflexion quantique ($5\%$) même sur une marche « descendante ».

>[!question]+ **Ex. 2 — ★★ astucieux : microscope à effet tunnel**
>Une pointe à $d$ de la surface, travail de sortie $\phi=4{,}5$ eV. (a) Calculer la longueur de décroissance. (b) De quel facteur varie le courant si $d$ augmente de $1$ Å ? (c) Un électron de $1$ eV rencontre une barrière de $2$ eV, $0{,}5$ nm : calculer $T$ exact et approché.

>[!success]- Solution
>(a) $\kappa=\sqrt{2m\phi}/\hbar=1{,}087\ \text{Å}^{-1}$, longueur $1/\kappa=0{,}92$ Å. (b) $I\propto e^{-2\kappa d}$ : facteur $e^{2{,}17}=8{,}8$ par angström ; une variation de hauteur de $0{,}1$ Å modifie ainsi le courant de $\sim24\%$, ce qui explique la **résolution verticale picométrique** du STM. (c) $\kappa=5{,}12\ \text{nm}^{-1}$ donc $\kappa a=2{,}56$ ; $T=2{,}35\times10^{-2}$ avec la formule complète, $2{,}38\times10^{-2}$ avec l'approximation $\kappa a\gg1$ : erreur $1{,}2\%$.

>[!question]+ **Ex. 3 — ★★★ problème : Bohr–Sommerfeld pour $V=\lambda|x|$**
>Montrer que $E_n=\Big[\dfrac{3\pi\hbar\lambda(n+\frac12)}{4\sqrt{2m}}\Big]^{2/3}$, et comparer aux niveaux exacts (zéros de la fonction d'Airy).

>[!success]- Solution
>Points de rebroussement $\pm E/\lambda$. $\oint p\,dx=4\int_0^{E/\lambda}\sqrt{2m(E-\lambda x)}\,dx=\tfrac83\sqrt{2m}\,E^{3/2}/\lambda=(n+\tfrac12)\,2\pi\hbar$, d'où $E_n$. En unités $\hbar=m=\lambda=1$ : $E_n=[3\pi(n+\tfrac12)/(4\sqrt2)]^{2/3}$, soit $0{,}885$ et $1{,}842$ pour $n=0,1$. Les niveaux exacts valent $E=-a_k'\,(\hbar^2\lambda^2/2m)^{1/3}$ (états pairs, zéros de $\mathrm{Ai}'$) et $-a_k(\dots)^{1/3}$ (impairs, zéros de $\mathrm{Ai}$) : $0{,}809$ et $1{,}856$. L'erreur est de $9\%$ pour le fondamental et de $0{,}8\%$ dès $n=1$ : WKB est **excellent pour $n$ grand** et correct dès les premiers niveaux. J'ai vérifié ces nombres en diagonalisant l'hamiltonien discrétisé.

>[!question]+ **Ex. 4 — ★★★ docteur : désintégration $\alpha$ de l'uranium 238 (Gamow)**
>Modéliser la particule $\alpha$ ($Z=2$, $E_\alpha=4{,}27$ MeV) dans le noyau fille ($Z=90$, $R=1{,}2(234^{1/3}+4^{1/3})=9{,}3$ fm) comme traversant la barrière coulombienne. Estimer la demi-vie.

>[!success]- Solution
>La barrière $V=2Ze^2/4\pi\varepsilon_0r$ ($Z=90$) s'annule au point de sortie $R_t=2\cdot90\cdot1{,}44/4{,}27=60{,}7$ fm. Avec $x=R/R_t=0{,}153$ :
>$$\exp(-G),\qquad G=4\eta\Big[\arccos\sqrt x-\sqrt{x(1-x)}\Big],\quad \eta=\frac{2Z\alpha c}{v}=27{,}4,$$
>soit $G=88{,}7$, donc $T=2{,}9\times10^{-39}$. La fréquence d'assaut $f=v/2R\approx7{,}7\times10^{20}\ \text{s}^{-1}$ donne $\lambda=fT=2{,}2\times10^{-18}\ \text{s}^{-1}$ et $t_{1/2}\approx10^{10}$ ans, contre $4{,}47\times10^9$ ans mesurés : **un facteur 2 sur 39 ordres de grandeur de probabilité**. La loi de Geiger–Nuttall en découle : $\ln t_{1/2}$ varie presque linéairement avec $Z/\sqrt{E_\alpha}$. Une variation de $E_\alpha$ de $10\%$ change la demi-vie de plusieurs ordres de grandeur.

## Pièges et attendus
- Dans une barrière, $\psi$ est **réelle** décroissante, mais le courant n'est pas nul : il faut une onde réfléchie ET une onde transmise.
- WKB échoue aux points de rebroussement : utiliser le raccordement (Airy), pas une simple somme d'exponentielles.
- Gamow ne donne que l'ordre de grandeur de $t_{1/2}$ ; la dépendance en $E_\alpha$ est, elle, bien reproduite.

Liens : [[Fondements de la mécanique quantique]] · [[Dynamique quantique]] · [[Atome d'hydrogène, structure fine et effet Zeeman]] · [[Systèmes à deux niveaux et résonance]]

## Pour continuer

- [[Noyaux et particules]]

## Parcours

- [[Parcours N]] — Physique pour l'agrégation
