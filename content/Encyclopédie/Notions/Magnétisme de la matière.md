---
title: "Magnétisme de la matière"
type: notion
domaine: "Agrégation de physique"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Ensembles statistiques]]"
  - "[[Atome d'hydrogène, structure fine et effet Zeeman]]"
related:
  - "[[Transitions de phase]]"
sources: []
paths:
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - notion
---

# Magnétisme de la matière

> [!abstract] Curie, Weiss, Bohr-van Leeuwen
> **Agrégation de physique** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Ensembles statistiques]] (n3)
- [[Atome d'hydrogène, structure fine et effet Zeeman]] (n3)

**Concours :** leçons « Milieux magnétiques », « Paramagnétisme, ferromagnétisme : approximation du champ moyen », « Phénomènes d'hystérésis », « Transitions de phase » ; composition de physique (annexe : physique du solide, physique statistique).

## 1. Cours : moments et susceptibilités
Aimantation $\vec M$, susceptibilité $\chi=\mu_0M/B$ (SI, sans dimension). Un moment atomique est $\vec\mu=-g_J\mu_B\vec J/\hbar$ avec $g_J$ de Landé (voir [[Atome d'hydrogène, structure fine et effet Zeeman]]).
- **Diamagnétisme** (Langevin) : $\chi=-\dfrac{\mu_0 N Ze^2\langle r^2\rangle}{6m}<0$, faible ($\sim10^{-5}$), indépendant de $T$ ; dû à la précession de Larmor (loi de Lenz).
- **Paramagnétisme** (atomes à couche incomplète, règles de Hund) : $M=Ng_J\mu_BJ\,B_J(x)$, $x=g_J\mu_BJB/k_BT$ où $B_J$ est la fonction de Brillouin. À faible champ, **loi de Curie** :
$$\chi=\frac{C}{T},\qquad C=\frac{\mu_0Ng_J^2\mu_B^2J(J+1)}{3k_B}=\frac{\mu_0N\mu_B^2p_{\rm eff}^2}{3k_B},\ \ p_{\rm eff}=g_J\sqrt{J(J+1)}.$$
- **Paramagnétisme de Pauli** (électrons de conduction) : indépendant de $T$, $\chi\sim\mu_0\mu_B^2g(E_F)$.
- **Ferromagnétisme** (Weiss) : champ moléculaire $B_m=\lambda M$ (en réalité l'interaction d'échange, de nature quantique/électrostatique). On trouve $\chi=C/(T-T_C)$ avec $T_C=\lambda C$ : au-dessous de $T_C$ une aimantation spontanée apparaît.
**Mean-field en pratique** (spin $\tfrac12$, $z$ voisins, couplage $J$ : $H=-J\sum\sigma_i\sigma_j$) : $m=\tanh(T_Cm/T)$, $k_BT_C=zJ$. Voisinage de $T_C$ : $m\simeq\sqrt{3(1-T/T_C)}$ (exposant $\beta=\tfrac12$), $\chi\propto(T-T_C)^{-1}$ ($\gamma=1$), voir [[Transitions de phase]].
- **Domaines et hystérésis** : l'énergie dipolaire favorise des domaines (parois de Bloch) ; cycle $B(H)$ de surface égale à l'énergie dissipée par cycle ; doux (faible $H_c$) / durs.

## 2. Exercices
>[!question]+ **Ex. 1 — ★ classique : moments effectifs**
>Calculer $p_{\rm eff}$ de $\mathrm{Fe^{3+}}$ ($3d^5$) et de $\mathrm{Dy^{3+}}$ ($4f^9$). Quelle constante de Curie molaire (cgs) en découle pour $\mathrm{Fe^{3+}}$ ?

>[!success]- Solution
>$\mathrm{Fe^{3+}}$ : $L=0,\ S=\tfrac52,\ J=\tfrac52,\ g=2$, $p=2\sqrt{\tfrac52\cdot\tfrac72}=5{,}92$, et $C_{\rm cgs}=p^2/8=4{,}38\ \text{cm}^3\text{K/mol}$. $\mathrm{Dy^{3+}}$ : $S=\tfrac52,\ L=5,\ J=\tfrac{15}2,\ g_J=\tfrac43$, $p=\tfrac43\sqrt{\tfrac{15}2\cdot\tfrac{17}2}=10{,}65$. Pour les terres rares la valeur de $J$ pur est la bonne (couplage spin-orbite $\gg$ champ cristallin), alors que pour les métaux de transition $3d$ le champ cristallin « gèle » $L$ et c'est $p=2\sqrt{S(S+1)}$ qui convient (**quenching** de $L$).

>[!question]+ **Ex. 2 — ★★ astucieux : refroidir par désaimantation adiabatique**
>(a) Polarisation d'un spin $\tfrac12$ ($g=2$) à $1$ T et $2$ K. (b) Montrer qu'une désaimantation **isentropique** refroidit un paramagnétique idéal.

>[!success]- Solution
>(a) $\langle\sigma_z\rangle=\tanh(\mu_BB/k_BT)=\tanh(0{,}336)=0{,}324$ à $2$ K, contre $0{,}0034$ à $300$ K. (b) L'entropie d'un paramagnétique idéal ne dépend que de $B/T$ (la fonction de partition est une fonction de $\mu_BB/k_BT$). Une désaimantation à $S$ constant impose $B/T=$ cte, donc $T_f=T_iB_f/B_i$ : en divisant $B$ par $100$ on divise $T$ par $100$. Limite : le champ **interne** des moments voisins ($B_{\rm int}\sim$ mT) remplace $B_f$, d'où $T_{\min}\sim$ mK pour les sels paramagnétiques, $\mu$K pour la désaimantation nucléaire. C'est le principe de la réfrigération magnétique (cryogénie).

>[!question]+ **Ex. 3 — ★★★ problème : champ moyen et exposants**
>Pour $m=\tanh(T_Cm/T)$, déterminer $T_C$, montrer que $m\simeq\sqrt{3(1-T/T_C)}$ et que $\chi\propto1/(T-T_C)$ pour $T>T_C$. Comparer au modèle d'Ising $2$D exact.

>[!success]- Solution
>Pour $m$ petit : $m=xm-(xm)^3/3$ avec $x=T_C/T$, soit $m=0$ ou $m^2=3(x-1)/x^3$ : la solution non nulle n'existe que si $x>1$, i.e. $T<T_C$, et $m^2\simeq3(1-T/T_C)$ près de $T_C$. Avec un champ $h$ : $m=\tanh(xm+h/k_BT)\Rightarrow m(1-x)\simeq h/k_BT$, d'où $\chi=\dfrac{1}{k_B(T-T_C)}$. Le champ moyen donne donc $\beta=\tfrac12$ et $\gamma=1$. Pour l'Ising $2$D de réseau carré ($z=4$), la solution exacte d'Onsager donne $k_BT_C=2{,}269J$ au lieu de $4J$, avec $\beta=\tfrac18,\ \gamma=\tfrac74$ ; en $1$D il n'y a **aucune** transition ($T_C=0$) alors que le champ moyen en prédit une. Le champ moyen **surestime** $T_C$, d'autant plus que la dimension est petite (il devient exact au-dessus de la dimension critique supérieure $d=4$).

>[!question]+ **Ex. 4 — ★★★ docteur : théorème de Bohr–van Leeuwen**
>Montrer que la mécanique statistique **classique** ne prévoit ni diamagnétisme ni paramagnétisme. Où faut-il la quantification ?

>[!success]- Solution
>Pour des charges $q$ dans $\vec B=\nabla\times\vec A$ : $H=\sum_i\frac{(\vec p_i-q\vec A(\vec r_i))^2}{2m}+U$. La fonction de partition classique $Z=\int\prod d^3r_id^3p_i\,e^{-\beta H}$ : à $\vec r_i$ fixés, le changement de variable $\vec p_i\to\vec p_i+q\vec A(\vec r_i)$ (jacobien $1$, intégrale sur tout $\mathbb R^3$) fait disparaître $\vec A$. Donc $Z(B)=Z(0)$ et $M=k_BT\,\partial\ln Z/\partial B=0$. Le magnétisme est un effet **quantique** : le diamagnétisme de Landau (quantification des orbites en niveaux de Landau $\hbar\omega_c(n+\tfrac12)$) et le paramagnétisme de spin n'ont pas d'analogue classique. Le « diamagnétisme de Langevin » du cours repose sur un moment orbital **fixé** par la structure atomique (donc quantique en réalité). C'est un exemple remarquable de théorème où l'hypothèse « classique » est inconsistante avec un phénomène macroscopique.

## Pièges et attendus
- Distinguer **échange** (électrostatique + Pauli, $\sim$ eV, produit l'ordre) et **dipolaire** (magnétique, $\sim10^{-4}$ eV, anisotropie, domaines).
- Ne pas écrire $\chi=C/T$ en dessous de $T_C$ ; citer le **ferrimagnétisme** (ferrites) et l'**antiferromagnétisme** ($T_N$, $\chi=C/(T+\theta)$).
- Unité : $\chi$ SI sans dimension, mais attention aux $\chi_{\rm cgs}$ molaires dans les tables ($4\pi$).

Liens : [[Transitions de phase]] · [[Ensembles statistiques]] · [[Électrons dans les solides]] · [[Systèmes à deux niveaux et résonance]] · [[Atome d'hydrogène, structure fine et effet Zeeman]]

## Pour continuer

- (fin de branche)

## Notions liées

- [[Transitions de phase]]

## Parcours

- [[Parcours N]] — Physique pour l'agrégation
