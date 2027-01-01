---
title: "Cinétique électrochimique et corrosion"
type: notion
domaine: "Agrégation de chimie"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Oxydoréduction et diagrammes potentiel-pH]]"
  - "[[Cinétique chimique]]"
related: []
sources: []
paths:
  - "[[Parcours O]]"
tags:
  - encyclopedie
  - notion
---

# Cinétique électrochimique et corrosion

> [!abstract] Butler-Volmer, Tafel, Evans, protection
> **Agrégation de chimie** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Oxydoréduction et diagrammes potentiel-pH]] (n2)
- [[Cinétique chimique]] (n2)

**Concours :** leçons « Cinétique électrochimique » (L.C. 29), « Corrosion humide des métaux » (L.C. 26), « Conversion réciproque d'énergie » (L.C. 27), « Capteurs électrochimiques » (L.C. 11) ; composition de chimie.

## 1. Cours
**Courbes $i$–$E$.** L'intensité traversant une électrode est le **bilan** des courants anodique et cathodique : $i=i_a+i_c$ ($i_a>0$, $i_c<0$ par convention). À l'équilibre les deux sont égaux et opposés : courant d'échange $i_0$. La **surtension** $\eta=E-E_{\rm eq}$.
**Butler–Volmer** (transfert de charge seul) :
$$i=i_0\Big[\exp\!\Big(\frac{\alpha_aF\eta}{RT}\Big)-\exp\!\Big(-\frac{\alpha_cF\eta}{RT}\Big)\Big],\qquad \alpha_a+\alpha_c=n\ (\text{ou }1\text{ pour une étape}).$$
Pour $|\eta|\gg RT/F$ on obtient la **loi de Tafel** : $\eta=\pm b\log(|i|/i_0)$ avec $b=\dfrac{RT\ln10}{\alpha F}=\dfrac{0{,}059}{\alpha}$ V/décade ($0{,}118$ V/décade pour $\alpha=\tfrac12$). Un système est **rapide** si $i_0$ est grand (couple $\mathrm{Fe^{3+}/Fe^{2+}}$, $\mathrm{Ag^+/Ag}$), **lent** si $i_0$ est petit ($\mathrm{O_2/H_2O}$, $\mathrm{H^+/H_2}$ sur le plomb ou le zinc).
**Transport de matière.** Par diffusion dans la couche de Nernst d'épaisseur $\delta$ : $|i_{\rm lim}|=\dfrac{nFDC^*}\delta S$ (palier). Un palier de diffusion se reconnaît à sa dépendance en agitation ($\delta\propto\Omega^{-1/2}$ à l'électrode tournante : Levich).
**Corrosion.** Un métal en contact avec un électrolyte est le siège de deux réactions couplées (oxydation du métal, réduction de $\mathrm{O_2}$ ou de $\mathrm H^+$) : au **potentiel mixte** $E_{\rm corr}$, $\sum i_a=-\sum i_c=i_{\rm corr}$ (**diagramme d'Evans**). Vitesse : $m/(St)=i_{\rm corr}M/nF$. **Protection** : peinture/revêtement, passivation, **anode sacrificielle** (couple galvanique avec un métal moins noble : $\mathrm{Zn}$, $\mathrm{Mg}$, $\mathrm{Al}$), **courant imposé**.

## 2. Exercices
>[!question]+ **Ex. 1 — ★ classique : pente de Tafel**
>$\alpha=0{,}5$, $T=298$ K, $i_0=10^{-3}$ A/cm². Calculer la pente de Tafel et la surtension nécessaire pour $i=0{,}1$ A/cm² dans le sens anodique.

>[!success]- Solution
>$b=2{,}303\,RT/\alpha F=0{,}118$ V/décade. $i/i_0=100$ (deux décades) : $\eta=0{,}237$ V. Si le courant d'échange est $10^6$ fois plus faible ($10^{-9}$ A/cm²), il faut $\eta=0{,}118\times8=0{,}95$ V : c'est la surtension énorme du dégagement de $\mathrm{O_2}$ sur certaines électrodes, exploitée dans les accumulateurs au plomb (le dégagement de $\mathrm{H_2}$ sur plomb est lent, ce qui permet la charge sans électrolyse de l'eau).

>[!question]+ **Ex. 2 — ★★ astucieux : la corrosion limitée par le dioxygène**
>Eau aérée ($[\mathrm{O_2}]=0{,}26$ mmol/L, $D=2\times10^{-9}$ m²/s), couche de diffusion $\delta=100\ \mu$m. Courant limite de réduction de $\mathrm{O_2}$ ($4$ électrons) et vitesse de corrosion maximale du fer.

>[!success]- Solution
>$|i_{\rm lim}|=4FDC/\delta=4\times96\,485\times2\times10^{-9}\times0{,}26/10^{-4}=2{,}0\ \mathrm{A/m^2}=0{,}20$ mA/cm² (avec $C=0{,}26$ mol/m³). Si ce courant sert intégralement à oxyder le fer ($\mathrm{Fe\to Fe^{2+}}$, $n=2$), la vitesse est $iM/nF=5{,}8\times10^{-8}$ g cm$^{-2}$ s$^{-1}$, soit $1{,}8$ g cm$^{-2}$ an$^{-1}$ ou, avec $\rho=7{,}87$ g/cm³, $\approx2{,}3$ mm/an : c'est une **borne supérieure** (couche de diffusion mince). Les mesures donnent $0{,}1$–$0{,}5$ mm/an, car les couches d'oxyde et de rouille épaississent la couche de diffusion. Conséquence : en eau aérée la corrosion d'un acier est contrôlée par l'**apport d'oxygène**, d'où une corrosion accélérée par l'agitation et plus forte près de la ligne de flottaison (aération différentielle).

>[!question]+ **Ex. 3 — ★★★ problème : diagramme d'Evans**
>Branche anodique $\mathrm{Fe\to Fe^{2+}+2e^-}$ : $E=-0{,}60+0{,}060\log(i/i_{0a})$, $i_{0a}=10^{-6}$ A/cm² ; branche cathodique $\mathrm{2H^++2e^-\to H_2}$ en milieu acide : $E=-0{,}177-0{,}120\log(|i|/i_{0c})$, $i_{0c}=10^{-9}$ A/cm². Déterminer $E_{\rm corr}$ et $i_{\rm corr}$, puis la vitesse de corrosion.

>[!success]- Solution
>Au point mixte, $i_a=|i_c|=i_{\rm corr}$. Posons $x=\log i_{\rm corr}$ : $-0{,}60+0{,}060(x+6)=-0{,}177-0{,}120(x+9)$, soit $0{,}18x=-1{,}017$ et $x=-5{,}65$ : $i_{\rm corr}=2{,}2\times10^{-6}$ A/cm² ; $E_{\rm corr}=-0{,}60+0{,}060\times0{,}35=-0{,}579$ V. Vitesse : $iM/nF=2{,}2\times10^{-6}\times55{,}85/(2\times96\,485)=6{,}4\times10^{-10}$ g cm$^{-2}$ s$^{-1}$, soit $0{,}026$ mm/an. Remarque : $E_{\rm corr}$ n'est **ni** le potentiel d'équilibre du fer ni celui de $\mathrm{H^+/H_2}$ : c'est un potentiel mixte, plus proche du potentiel d'équilibre de la branche à plus faible pente de Tafel (ici l'anodique, $b_a<b_c$).

>[!question]+ **Ex. 4 — ★★★ docteur : protection d'un pipeline par anode sacrificielle**
>Surface nue de $100$ m² ; une densité de courant de protection $10$ mA/m² est nécessaire. Masse de zinc ($M=65{,}4$ g/mol, rendement $100\%$) pour $20$ ans ? Pourquoi un revêtement diminue-t-il fortement le coût ?

>[!success]- Solution
>$I=0{,}010\times100=1{,}0$ A. $m=ItM/nF=1{,}0\times20\times3{,}156\times10^7\times65{,}4/(2\times96\,485)=2{,}1\times10^5$ g, soit $\approx214$ kg (en pratique $20$ à $30\%$ de plus : le rendement de l'alliage de zinc est de $\sim90\%$ et on garde une marge). Un revêtement (par exemple époxy) qui laisse seulement $1\%$ de la surface nue divise le courant, donc la masse d'anode, par $100$. Le principe : on **abaisse le potentiel** du métal (zone cathodique du diagramme d'Evans : $i_a$ du fer devient négligeable). Le zinc fournit le courant par dissolution ($E^\circ(\mathrm{Zn^{2+}/Zn})=-0{,}76$ V $<E_{\rm corr}$ du fer). Alternative : **courant imposé** avec une anode inerte et un redresseur.

## Pièges et attendus
- Courbe $i$–$E$ : l'axe des $i$ est signé ; préciser la convention (anodique $>0$) et si l'on trace $\log|i|$.
- Ne pas confondre $E_{\rm eq}$ (thermodynamique), $E_{\rm corr}$ (cinétique, mixte) et $E_{\rm imposé}$.
- Les surtensions (activation, diffusion, ohmique $R_\Omega i$) s'ajoutent dans la tension d'une cellule : $U=\Delta E_{\rm eq}+\sum|\eta|+R i$.

Liens : [[Oxydoréduction et diagrammes potentiel-pH]] · [[Cinétique chimique]] · [[Phénomènes de transport]] · [[Équation de la chaleur]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours O]] — Chimie pour l'agrégation
