---
title: "Gaz réels, machines et bilans thermiques"
type: notion
domaine: "Agrégation de physique"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Thermodynamique]]"
related:
  - "[[Transitions de phase]]"
sources:
  - "[[Aggregation Physique-Chimie/LP/L.P. 11 - T0 - Gaz réels, gaz parfait|L.P. 11 - T0 - Gaz réels, gaz parfait]]"
  - "[[Aggregation Physique-Chimie/LP/L.P. 14 -T0 - Machines thermiques réelles|L.P. 14 -T0 - Machines thermiques réelles]]"
  - "[[Aggregation Physique-Chimie/LP/L.P. 17 - T0 - Rayonnement d’équilibre thermique. Corps noir|L.P. 17 - T0 - Rayonnement d’équilibre thermique. Corps]]"
  - "[[Aggregation Physique-Chimie/LP/L.P. 19 - T0 - Bilans thermiques ; flux conductifs, convectifs et radiatifs|L.P. 19 - T0 - Bilans thermiques ; flux conductifs, con]]"
paths:
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - notion
---

# Gaz réels, machines et bilans thermiques

> [!abstract] Van der Waals, Joule-Thomson, Curzon-Ahlborn, corps noir
> **Agrégation de physique** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Thermodynamique]] (n1)

## Contenu déjà rédigé

- [[Aggregation Physique-Chimie/LP/L.P. 11 - T0 - Gaz réels, gaz parfait|L.P. 11 - T0 - Gaz réels, gaz parfait]]
- [[Aggregation Physique-Chimie/LP/L.P. 14 -T0 - Machines thermiques réelles|L.P. 14 -T0 - Machines thermiques réelles]]
- [[Aggregation Physique-Chimie/LP/L.P. 17 - T0 - Rayonnement d’équilibre thermique. Corps noir|L.P. 17 - T0 - Rayonnement d’équilibre thermique. Corps]]
- [[Aggregation Physique-Chimie/LP/L.P. 19 - T0 - Bilans thermiques ; flux conductifs, convectifs et radiatifs|L.P. 19 - T0 - Bilans thermiques ; flux conductifs, con]]

**Concours :** leçons « Gaz réels, gaz parfait », « Transitions de phase », « Machines thermiques », « Rayonnement thermique », « Bilans thermiques », « Détente de Joule–Thomson » ; composition de physique. Base : [[Thermodynamique]].

## 1. Cours : gaz de van der Waals
$$\Big(P+\frac{a}{V_m^2}\Big)(V_m-b)=RT.$$
Le terme $b$ est un volume exclu (répulsion à courte portée), $a$ la cohésion (attraction). Le point critique est un point d'inflexion à tangente horizontale : $V_c=3b$, $T_c=\dfrac{8a}{27Rb}$, $P_c=\dfrac{a}{27b^2}$, $Z_c=P_cV_c/RT_c=\tfrac38$ ; en variables réduites, l'équation devient universelle (**loi des états correspondants**). Sous $T_c$ la partie à $\partial P/\partial V>0$ est instable et on la remplace par le palier de Maxwell (aires égales), voir [[Transitions de phase]].
Énergie interne $U=C_VT-a/V_m$ ; **température de Boyle** $T_B=a/Rb$.
**Détente de Joule–Thomson** (isenthalpique) : $\mu_{JT}=(\partial T/\partial P)_H=\dfrac{1}{C_P}\Big[T\Big(\frac{\partial V}{\partial T}\Big)_P-V\Big]$. Pour van der Waals dilué, $\mu_{JT}\simeq\dfrac1{C_P}\Big(\dfrac{2a}{RT}-b\Big)$ : refroidissement ($\mu>0$) en dessous de la **température d'inversion** $T_i=2a/Rb$ (liquéfaction de Linde).

## 2. Cours : machines et rayonnement
- **Carnot** : $\eta=1-T_f/T_c$ ; **réfrigérateur** $\mathrm{COP}=T_f/(T_c-T_f)$ ; **pompe à chaleur** $\mathrm{COP}=T_c/(T_c-T_f)$. Toute irréversibilité diminue ces valeurs (second principe, $S_{\rm créée}\ge0$).
- **Curzon–Ahlborn** (machine endoréversible, puissance maximale) : $\eta=1-\sqrt{T_f/T_c}$, indépendant des détails.
- **Corps noir** : loi de Planck $u_\nu\,d\nu=\dfrac{8\pi h\nu^3}{c^3}\dfrac{d\nu}{e^{h\nu/k_BT}-1}$ ; exitance $M=\sigma T^4$ ($\sigma=5{,}670\times10^{-8}$ W m$^{-2}$K$^{-4}$) ; loi de Wien $\lambda_{\max}T=2\,898\ \mu\text{m}\cdot\text{K}$. Le gaz de photons ($U=aVT^4$, $P=u/3$) est le cas limite des phonons ([[Phonons et capacités thermiques]]).

## 3. Exercices
>[!question]+ **Ex. 1 — ★ classique : le CO₂**
>$T_c=304{,}1$ K, $P_c=73{,}8$ bar. Déduire $a$, $b$ de van der Waals, puis $T_B$. Que prévoit le modèle pour $Z_c$ ?

>[!success]- Solution
>$b=RT_c/8P_c=42{,}8$ cm³/mol, $a=27R^2T_c^2/64P_c=0{,}366$ Pa m⁶/mol². $T_B=a/Rb=1\,026$ K. Le modèle prédit $Z_c=0{,}375$ alors que les fluides réels donnent $0{,}27$–$0{,}29$ (CO₂ : $0{,}274$) : vdW est **qualitatif** (il capture la transition liquide-gaz, pas les valeurs).

>[!question]+ **Ex. 2 — ★★ astucieux : liquéfier l'azote**
>Pour $\mathrm{N_2}$ ($a=0{,}137$ Pa m⁶/mol², $b=3{,}87\times10^{-5}$ m³/mol, $C_P=29{,}1$ J/mol/K) : $\mu_{JT}$ à $300$ K, $T_i$. Pourquoi ne peut-on pas liquéfier l'hélium de la même façon à $300$ K ?

>[!success]- Solution
>$\mu=(2a/RT-b)/C_P=0{,}24$ K/bar : une détente de $100$ bar refroidit d'environ $24$ K (valeur modeste, on utilise un échangeur à contre-courant qui l'amplifie à chaque cycle). Van der Waals donne $T_i=2a/Rb=852$ K (la valeur mesurée est $621$ K, bon accord d'ordre de grandeur). Pour l'hélium $a$ est minuscule ($3{,}4\times10^{-3}$) et $T_i\approx40$ K : détendu depuis $300$ K, il **s'échauffe** ($\mu<0$). Il faut le prérefroidir sous $T_i$ (azote liquide puis hydrogène), d'où la liquéfaction de Kamerlingh Onnes (1908) bien plus tardive.

>[!question]+ **Ex. 3 — ★★★ problème : température de la Terre**
>Éclairement solaire $S=1\,361$ W/m², albédo $A=0{,}30$. (a) Calculer la température d'équilibre sans atmosphère. (b) Estimer la température du Soleil à partir de $S$ et des rayons. (c) Effet de serre : modèle à une couche.

>[!success]- Solution
>(a) Bilan : puissance absorbée $\pi R^2(1-A)S$ = puissance émise $4\pi R^2\sigma T^4$, donc $T=\big[S(1-A)/4\sigma\big]^{1/4}=254{,}6$ K ($-18\,^\circ$C), contre $288$ K mesurés : écart de $33$ K dû à l'effet de serre. (b) Le flux à la surface du Soleil est $S(d/R_\odot)^2=6{,}29\times10^7$ W/m², donc $T_\odot=(F/\sigma)^{1/4}=5\,772$ K, $\lambda_{\max}=502$ nm (visible, jaune-vert), valeur remarquablement proche de la température effective admise. (c) Une couche d'émissivité infrarouge $\varepsilon$ (transparente au visible) : surface $\sigma T_s^4=\tfrac14(1-A)S+\varepsilon\sigma T_a^4$ ; couche $\varepsilon\sigma T_s^4=2\varepsilon\sigma T_a^4$ (elle émet des deux côtés), donc $T_a^4=T_s^4/2$ et $T_s^4=\dfrac{2}{2-\varepsilon}T_e^4$. Pour $\varepsilon=1$ : $T_s=2^{1/4}T_e=303$ K (trop chaud) ; $T_s=288$ K correspond à $\varepsilon=0{,}78$. Le modèle est schématique (ni convection ni nuages) mais il montre **pourquoi** une couche absorbante en infrarouge réchauffe la surface.

>[!question]+ **Ex. 4 — ★★★ docteur : Curzon–Ahlborn et pompe à chaleur**
>(a) Une centrale à $T_c=600$ K, $T_f=300$ K : $\eta_{\rm Carnot}$ et $\eta_{CA}$. (b) Établir $\eta_{CA}$. (c) Une pompe à chaleur reliant $0\,^\circ$C et $20\,^\circ$C a un COP réversible de combien ? Que dire d'un COP mesuré de $4$ ?

>[!success]- Solution
>(a) $\eta_C=0{,}50$ ; $\eta_{CA}=1-\sqrt{1/2}=0{,}293$, beaucoup plus proche de la valeur de centrales réelles ($\sim0{,}3$–$0{,}4$). (b) L'engin est réversible entre deux températures de **travail** $T_1<T_c$ et $T_2>T_f$, les échanges avec les vraies sources étant conductifs : $q_1=\alpha(T_c-T_1)$, $q_2=\alpha(T_2-T_f)$, avec $q_1/T_1=q_2/T_2$. Posons $\theta=T_2/T_1=q_2/q_1$ ; l'élimination donne $T_1=(T_f+\theta T_c)/2\theta$ et $q_1=\alpha(\theta T_c-T_f)/2\theta$, d'où la puissance $\mathcal P=q_1-q_2=\dfrac\alpha2\Big[T_c+T_f-\theta T_c-\dfrac{T_f}{\theta}\Big]$. Elle est maximale pour $\theta^2=T_f/T_c$, et le rendement vaut alors $\eta=1-\theta=1-\sqrt{T_f/T_c}$. (c) $\mathrm{COP}_{\rm rév}=T_c/(T_c-T_f)=293{,}15/20=14{,}7$ ; un COP de $4$ correspond à un rendement exergétique de $27\%$, ce qui est typique ; il décroît lorsque l'écart de température augmente. **Chauffer par effet Joule** ($\mathrm{COP}=1$) détruit l'exergie : le travail perdu $T_0S_{\rm créée}$ est considérable.

## Pièges et attendus
- Au point critique $\Delta h_{\rm vap}\to0$ et $\kappa_T\to\infty$ (opalescence critique).
- $\mu_{JT}$ n'est pas lié à $\mu$ chimique ; ne pas confondre Joule–Thomson (détente **isenthalpique** à travers un étranglement) et Joule–Gay-Lussac (**isoénergétique** dans le vide).
- Bien définir le système ouvert en régime permanent : $\Delta h+\Delta e_c=w_u+q$.

Liens : [[Thermodynamique]] · [[Transitions de phase]] · [[Ensembles statistiques]] · [[Phonons et capacités thermiques]] · [[Mécanique des fluides]]

## Pour continuer

- (fin de branche)

## Notions liées

- [[Transitions de phase]]

## Parcours

- [[Parcours N]] — Physique pour l'agrégation
