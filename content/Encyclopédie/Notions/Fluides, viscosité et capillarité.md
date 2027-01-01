---
title: "Fluides, viscosité et capillarité"
type: notion
domaine: "Agrégation de physique"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Mécanique des fluides]]"
related: []
sources:
  - "[[Aggregation Physique-Chimie/LP/L.P. 08 - F1 - Notion de viscosité d'un fuide. Écoulements visqueux|L.P. 08 - F1 - Notion de viscosité d'un fuide. Écouleme]]"
  - "[[Aggregation Physique-Chimie/LP/L.P. 09 - F2 - Modèle de l'écoulement parfait d'un fluide|L.P. 09 - F2 - Modèle de l'écoulement parfait d'un flui]]"
  - "[[Aggregation Physique-Chimie/LP/L.P. 10 - F3 - Phénomènes interfaciaux impliquant des fuides|L.P. 10 - F3 - Phénomènes interfaciaux impliquant des f]]"
paths:
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - notion
---

# Fluides, viscosité et capillarité

> [!abstract] Poiseuille, Stokes, Bernoulli, Laplace, couche limite
> **Agrégation de physique** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Mécanique des fluides]] (n3)

## Contenu déjà rédigé

- [[Aggregation Physique-Chimie/LP/L.P. 08 - F1 - Notion de viscosité d'un fuide. Écoulements visqueux|L.P. 08 - F1 - Notion de viscosité d'un fuide. Écouleme]]
- [[Aggregation Physique-Chimie/LP/L.P. 09 - F2 - Modèle de l'écoulement parfait d'un fluide|L.P. 09 - F2 - Modèle de l'écoulement parfait d'un flui]]
- [[Aggregation Physique-Chimie/LP/L.P. 10 - F3 - Phénomènes interfaciaux impliquant des fuides|L.P. 10 - F3 - Phénomènes interfaciaux impliquant des f]]

**Concours :** leçons « Fluide newtonien : viscosité », « Écoulements parfaits », « Écoulements à faible Reynolds », « Couche limite », « Phénomènes capillaires » ; composition de physique. Base : [[Mécanique des fluides]].

## 1. Cours
**Équation de Navier–Stokes** (fluide newtonien incompressible) : $\rho(\partial_t\vec v+\vec v\cdot\nabla\vec v)=-\nabla P+\eta\Delta\vec v+\rho\vec g$, avec $\nabla\cdot\vec v=0$. Le **nombre de Reynolds** $\mathrm{Re}=\rho VL/\eta=VL/\nu$ compare l'inertie à la viscosité : $\mathrm{Re}\ll1$ écoulement rampant (Stokes, linéaire, réversible), $\mathrm{Re}\gg1$ écoulement quasi parfait sauf dans la **couche limite** d'épaisseur $\delta\sim L/\sqrt{\mathrm{Re}}$.
**Écoulement parfait** ($\eta=0$) : **Bernoulli** $P+\tfrac12\rho v^2+\rho gz=$ cte le long d'une ligne de courant (régime permanent) ; Torricelli $v=\sqrt{2gh}$.
**Poiseuille** (tube de rayon $r$, longueur $L$) : profil parabolique, $Q=\dfrac{\pi r^4\Delta P}{8\eta L}$ (loi en $r^4$) ; stable tant que $\mathrm{Re}\lesssim2\,000$.
**Stokes** : force sur une sphère $F=6\pi\eta rv$ ; vitesse limite $v=\dfrac{2r^2(\rho_s-\rho_f)g}{9\eta}$, valable pour $\mathrm{Re}\ll1$.
**Capillarité** : tension superficielle $\gamma$ (énergie par unité de surface, N/m). **Laplace** : $\Delta P=\gamma(1/R_1+1/R_2)$ (goutte : $2\gamma/R$ ; bulle de savon, deux interfaces : $4\gamma/R$). **Jurin** : $h=\dfrac{2\gamma\cos\theta}{\rho gr}$ ; longueur capillaire $\ell_c=\sqrt{\gamma/\rho g}\approx2{,}7$ mm pour l'eau ($\gamma=72{,}8$ mN/m).

## 2. Exercices
>[!question]+ **Ex. 1 — ★ classique : Poiseuille**
>Eau ($\eta=1{,}0$ mPa·s) dans un tube $r=1$ mm, $L=1$ m, $\Delta P=10^3$ Pa. Débit, vitesse moyenne, nombre de Reynolds ; que devient le débit si le rayon est divisé par deux ?

>[!success]- Solution
>$Q=\pi r^4\Delta P/8\eta L=3{,}93\times10^{-7}\ \text{m}^3/\text{s}=0{,}39$ mL/s ; $\bar v=Q/\pi r^2=0{,}125$ m/s, $\mathrm{Re}=\rho\bar v(2r)/\eta=250$ : laminaire. Si $r\to r/2$, $Q\to Q/16$ : à pression fixée, un petit rétrécissement réduit fortement le débit (sténose artérielle, résistance hydraulique $R=8\eta L/\pi r^4$ analogue d'une résistance électrique).

>[!question]+ **Ex. 2 — ★★ astucieux : bille dans le glycérol**
>Bille d'acier ($r=1$ mm, $\rho_s=7\,800$ kg/m³) dans le glycérol ($\eta=1{,}4$ Pa·s, $\rho=1\,260$ kg/m³). Vitesse limite, vérification de l'hypothèse, application à la mesure de $\eta$.

>[!success]- Solution
>$v=2r^2(\rho_s-\rho)g/9\eta=1{,}02$ cm/s. Ensuite $\mathrm{Re}=\rho v(2r)/\eta=0{,}018\ll1$ : l'hypothèse est vérifiée (Oseen donne une correction en $1+\tfrac3{16}\mathrm{Re}\approx0{,}3\%$). Réciproquement, mesurer $v$ (viscosimètre à chute de bille) donne $\eta$ ; il faut corriger les **parois** (Faxén : $1-2{,}1\,r/R$ pour un cylindre de rayon $R$). Le temps de relaxation $\tau=m/6\pi\eta r\approx1$ ms est très court devant la durée de chute : le régime permanent est atteint presque instantanément.

>[!question]+ **Ex. 3 — ★★★ problème : capillarité**
>(a) Hauteur de montée de l'eau dans un tube de $0{,}5$ mm de rayon (mouillage total). (b) Surpression dans une bulle de savon ($\gamma=25$ mN/m, $R=1$ mm). (c) Établir la loi de Laplace par un bilan d'énergie.

>[!success]- Solution
>(a) $h=2\gamma/\rho gr=29{,}7$ mm. Le résultat suppose $r\ll\ell_c$ (ménisque sphérique). (b) Deux interfaces : $\Delta P=4\gamma/R=100$ Pa. (c) Pour une goutte, un rayon qui varie de $dR$ fait varier l'énergie de surface de $\gamma\,d(4\pi R^2)=8\pi\gamma R\,dR$ ; le travail des forces de pression est $\Delta P\,4\pi R^2\,dR$ ; l'équilibre impose $\Delta P=2\gamma/R$. Pour une interface quelconque, $2/R\to1/R_1+1/R_2$ (courbure moyenne). Conséquence : une petite bulle se vide dans une grosse (mûrissement d'Ostwald), et deux bulles de rayons différents reliées par un tube évoluent vers la disparition de la plus petite.

>[!question]+ **Ex. 4 — ★★★ docteur : vidange et couche limite**
>(a) Un réservoir de section $A$ se vide par un orifice de section $a$ ; temps de vidange complet depuis la hauteur $h_0=1$ m pour $A/a=100$. (b) Épaisseur de la couche limite sur une plaque de $1$ m dans de l'air à $10$ m/s ($\nu=1{,}5\times10^{-5}\ \text{m}^2/\text{s}$). (c) Pourquoi le résultat de d'Alembert (« traînée nulle ») est-il un paradoxe ?

>[!success]- Solution
>(a) Bernoulli quasi stationnaire : $v=\sqrt{2gh}$ et $A\dot h=-a\sqrt{2gh}$, soit $\sqrt h=\sqrt{h_0}-\tfrac a{2A}\sqrt{2g}\,t$ et $T=\dfrac Aa\sqrt{\dfrac{2h_0}g}=100\times0{,}452=45$ s (la vitesse en sortie est de $4{,}4$ m/s au départ ; une contraction de veine, $C_c\approx0{,}6$, rallonge de $\sim1/0{,}6$). (b) $\mathrm{Re}=VL/\nu=6{,}7\times10^5$ ; $\delta\sim L/\sqrt{\mathrm{Re}}=1{,}2$ mm (Blasius laminaire : $\delta\approx5L/\sqrt{\mathrm{Re}}\approx6$ mm en bord de fuite) ; avec $\mathrm{Re}>5\times10^5$ la couche limite devient turbulente avant la fin de la plaque, et s'épaissit alors plus vite. (c) Pour un écoulement parfait stationnaire autour d'un corps, le travail des forces de pression est nul et la traînée l'est aussi : en réalité la viscosité, même très faible, impose l'adhérence à la paroi, crée une couche limite qui peut se **décoller** et produit la traînée de forme. La limite $\eta\to0$ est **singulière** (le terme d'ordre le plus élevé, $\eta\Delta\vec v$, disparaît), ce qui est l'illustration classique de la méthode des développements asymptotiques raccordés (Prandtl).

## Pièges et attendus
- Bernoulli suppose écoulement parfait, incompressible, stationnaire, le long d'une ligne de courant ; ne pas l'appliquer à travers une couche limite ni un ressaut.
- La viscosité est de la **diffusion de quantité de mouvement** ($\nu$ en m²/s) : temps de diffusion $L^2/\nu$.
- Pour la capillarité préciser l'angle de contact et comparer à $\ell_c$.

Liens : [[Mécanique des fluides]] · [[Gaz réels, machines et bilans thermiques]] · [[Oscillateurs]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours N]] — Physique pour l'agrégation
