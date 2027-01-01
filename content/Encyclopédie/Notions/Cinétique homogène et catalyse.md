---
title: "Cinétique homogène et catalyse"
type: notion
domaine: "Agrégation de chimie"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Cinétique chimique]]"
  - "[[Thermodynamique chimique et équilibres]]"
related: []
sources: []
paths:
  - "[[Parcours O]]"
tags:
  - encyclopedie
  - notion
---

# Cinétique homogène et catalyse

> [!abstract] Ordres, AEQS, Michaelis-Menten, Lindemann
> **Agrégation de chimie** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Cinétique chimique]] (n2)
- [[Thermodynamique chimique et équilibres]] (n2)

**Concours :** leçons « Cinétique homogène » (L.C. 22), « Cinétique et catalyse » (L.C. 08), « Optimisation d'un procédé » (L.C. 25) ; composition de chimie. Fiche générale : [[Cinétique chimique]].

## 1. Cours
**Vitesse** $v=\dfrac1V\dfrac{d\xi}{dt}$ ; loi de vitesse $v=k\prod[A_i]^{p_i}$ (ordres $p_i$ **expérimentaux**, ordre global $=\sum p_i$, égaux aux coefficients seulement pour un acte élémentaire).
**Intégration.** Ordre $0$ : $[A]=[A]_0-kt$ ; ordre $1$ : $\ln[A]=\ln[A]_0-kt$, $t_{1/2}=\ln2/k$ ; ordre $2$ ($A\to$) : $1/[A]=1/[A]_0+kt$, $t_{1/2}=1/k[A]_0$. Méthodes : intégrale, temps de demi-réaction, vitesses initiales, **dégénérescence de l'ordre** (excès d'un réactif).
**Arrhenius.** $k=A\exp(-E_a/RT)$, $\ln k$ linéaire en $1/T$ de pente $-E_a/R$. Règle usuelle : $E_a\approx54$ kJ/mol correspond à un doublement de $k$ par $10$ K vers $300$ K.
**Mécanismes.** Actes élémentaires (molécularité $1$, $2$), **approximation de l'état quasi stationnaire** (AEQS) pour un intermédiaire réactif ($d[I]/dt\approx0$), **étape cinétiquement déterminante** (limitante), pré-équilibre rapide. **Réactions consécutives** $A\xrightarrow{k_1}B\xrightarrow{k_2}C$ : $[B]=[A]_0\dfrac{k_1}{k_2-k_1}(e^{-k_1t}-e^{-k_2t})$, maximum en $t_m=\dfrac{\ln(k_1/k_2)}{k_1-k_2}$.
**Catalyse.** Un catalyseur offre un chemin de plus faible énergie d'activation, ne modifie ni $K^\circ$ ni $\Delta_rG^\circ$ (il accélère l'aller **et** le retour), est régénéré. Homogène / hétérogène (adsorption, Langmuir) / enzymatique.
**Michaelis–Menten** : $E+S\rightleftharpoons ES\xrightarrow{k_2}E+P$ ; en AEQS $v=\dfrac{V_{\max}[S]}{K_M+[S]}$, $V_{\max}=k_2[E]_0$, $K_M=\dfrac{k_{-1}+k_2}{k_1}$ ; Lineweaver–Burk : $\dfrac1v=\dfrac1{V_{\max}}+\dfrac{K_M}{V_{\max}}\dfrac1{[S]}$.

## 2. Exercices
>[!question]+ **Ex. 1 — ★ classique : ordre et énergie d'activation**
>Pour $\mathrm A\to$ produits à $300$ K, $[\mathrm A]$ passe de $1{,}00$ à $0{,}50$ mol/L en $20$ min, puis à $0{,}25$ mol/L après $40$ min au total. Ordre, $k$ ? À $310$ K la constante est doublée : $E_a$ ?

>[!success]- Solution
>Les temps de demi-réaction successifs sont égaux ($20$ min) : **ordre 1**, $k=\ln2/20=0{,}0347\ \text{min}^{-1}$. $E_a=\dfrac{R\ln(k_2/k_1)}{1/T_1-1/T_2}=\dfrac{8{,}314\times\ln2}{1/300-1/310}=53{,}6$ kJ/mol. (Pour un ordre $2$, les demi-temps successifs doubleraient ; pour un ordre $0$ ils diminueraient de moitié.)

>[!question]+ **Ex. 2 — ★★ astucieux : le maximum de l'intermédiaire**
>$A\to B\to C$ avec $k_1=0{,}10$ min$^{-1}$, $k_2=0{,}020$ min$^{-1}$. Quand $[B]$ est-il maximal, et vaut-il combien ? Que devient $t_m$ si $k_2\gg k_1$ ?

>[!success]- Solution
>$t_m=\ln5/0{,}080=20{,}1$ min ; $[B]_{\max}/[A]_0=(k_1/k_2)^{k_2/(k_2-k_1)}=5^{-1/4}=0{,}669$. Si $k_2\gg k_1$, $B$ est consommé aussitôt que formé : $[B]\approx\dfrac{k_1}{k_2}[A]$ (**AEQS** valable pour $t\gg1/k_2$), $[B]_{\max}\sim k_1/k_2\ll1$, et la cinétique de $C$ est celle de la première étape (limitante). Si $k_1\gg k_2$ : $A$ disparaît avant que $B$ ne se transforme, et la vitesse globale d'apparition de $C$ est $k_2$ (limitante).

>[!question]+ **Ex. 3 — ★★★ problème : Michaelis–Menten**
>Dériver la loi en AEQS. Données : $V_{\max}=100$, $K_M=2{,}0$ (unités arbitraires) : $v$ pour $[S]=0{,}5;\,1;\,2;\,5;\,10$. Montrer comment lire $K_M$ et $V_{\max}$ sur le graphe $1/v$ en fonction de $1/[S]$. Effet d'un inhibiteur compétitif.

>[!success]- Solution
>AEQS : $d[ES]/dt=k_1[E][S]-(k_{-1}+k_2)[ES]=0$, avec $[E]=[E]_0-[ES]$ : $[ES]=\dfrac{[E]_0[S]}{K_M+[S]}$ puis $v=k_2[ES]$. Valeurs : $v=20{,}0;\ 33{,}3;\ 50{,}0;\ 71{,}4;\ 83{,}3$. Le graphe $1/v$ en fonction de $1/[S]$ est une droite d'ordonnée à l'origine $1/V_{\max}=0{,}010$ et de pente $K_M/V_{\max}=0{,}020$ ; l'abscisse à l'origine vaut $-1/K_M$. Aux faibles $[S]$ ($[S]\ll K_M$) la cinétique est d'ordre $1$ ; aux fortes $[S]$ elle est d'ordre $0$ (saturation de l'enzyme). Inhibition **compétitive** (l'inhibiteur $I$ se lie à $E$, $K_I=[E][I]/[EI]$) : $K_M^{\rm app}=K_M(1+[I]/K_I)$ et $V_{\max}$ inchangé (on peut toujours saturer en augmentant $[S]$).

>[!question]+ **Ex. 4 — ★★★ docteur : Lindemann–Hinshelwood**
>Une réaction unimoléculaire en phase gazeuse $A\to P$ est d'ordre $1$ à haute pression et d'ordre $2$ à basse pression. Expliquer par le mécanisme $A+M\underset{k_{-1}}{\overset{k_1}\rightleftharpoons}A^*+M$, $A^*\xrightarrow{k_2}P$.

>[!success]- Solution
>AEQS sur $A^*$ : $[A^*]=\dfrac{k_1[A][M]}{k_{-1}[M]+k_2}$ donc $v=k_2[A^*]=\dfrac{k_1k_2[M]}{k_{-1}[M]+k_2}[A]$. **Haute pression** ($k_{-1}[M]\gg k_2$) : $v=\dfrac{k_1k_2}{k_{-1}}[A]$, ordre $1$, la désactivation collisionnelle est rapide et $A^*$ en pré-équilibre. **Basse pression** ($k_{-1}[M]\ll k_2$) : $v=k_1[A][M]$, ordre $2$, la collision d'activation est limitante. Le modèle prédit une transition à une pression $P_{1/2}\sim k_2/k_{-1}$ mais la constante effective **à haute pression** est mal reproduite : la vraie variation est plus lente, ce qui a conduit à la théorie RRKM (dépendance de $k_2$ avec l'énergie de $A^*$). Idée générale : un ordre apparent **change avec les conditions**, signe d'un mécanisme en plusieurs étapes.

## Pièges et attendus
- L'ordre n'est **pas** lu sur l'équation stœchiométrique ; justifier par une méthode (intégrale, temps de demi-réaction, vitesses initiales).
- Un catalyseur **ne déplace pas** l'équilibre ; il peut changer la **sélectivité** (voir [[Mécanismes et sélectivité en chimie organique]]).
- AEQS : donner la **condition** ($k_{\rm consommation}\gg k_{\rm formation}$), pas seulement l'égalité $d[I]/dt=0$.

Liens : [[Cinétique chimique]] · [[Thermodynamique chimique et équilibres]] · [[Complexes et organométallique]] · [[Système différentiel linéaire]]

## Pour continuer

- [[Complexes et organométallique]]
- [[Mécanismes et sélectivité en chimie organique]]

## Parcours

- [[Parcours O]] — Chimie pour l'agrégation
