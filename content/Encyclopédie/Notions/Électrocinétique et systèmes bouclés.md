---
title: "Électrocinétique et systèmes bouclés"
type: notion
domaine: "Agrégation de physique"
niveau: 2
niveau_label: "Licence (L2–L3)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Oscillateurs]]"
  - "[[Système différentiel linéaire]]"
related:
  - "[[Analyse de Fourier]]"
sources: []
paths:
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - notion
---

# Électrocinétique et systèmes bouclés

> [!abstract] Fonctions de transfert, ALI, stabilité, Wien, Van der Pol
> **Agrégation de physique** · niveau 2 (Licence (L2–L3)) · statut : rédigé (à relire)

## Prérequis

- [[Oscillateurs]] (n1)
- [[Système différentiel linéaire]] (n2)

**Concours :** composition de physique, problème, montage « Rétroaction et oscillation », « Oscillateurs ; portraits de phase et non-linéarité ». Niveau CPGE + licence.

## 1. Cours : l'essentiel
**Fonction de transfert.** En régime sinusoïdal $\underline H(j\omega)=\underline s/\underline e$. Ordre 2 : $\underline H=\dfrac{H_0}{1+j\,x/Q-x^2}$, $x=\omega/\omega_0$ ([[Oscillateurs]]). Le diagramme de Bode trace $20\log|\underline H|$ et $\arg\underline H$ en fonction de $\log\omega$.

**ALI idéal en régime linéaire** (rétroaction sur l'entrée inverseuse) : $V_+=V_-$, courants d'entrée nuls.
- Inverseur : $s/e=-R_2/R_1$ ; non inverseur : $1+R_2/R_1$ ; intégrateur : $-1/(jRC\omega)$.
- Rétroaction sur $V_+$ : le fonctionnement devient non linéaire (saturation $\pm V_{sat}$), c'est le comparateur à hystérésis (trigger).

**Système bouclé.** Chaîne directe $A$, retour $B$ : $\underline H=\dfrac{A}{1+AB}$. Il est stable ssi tous les pôles ont une partie réelle $<0$.
>[!tip]+ Routh–Hurwitz, ordre 3. $p^3+a_2p^2+a_1p+a_0$ est stable ssi $a_2,a_1,a_0>0$ et $a_2a_1>a_0$.
>*Idée.* Au seuil, deux racines imaginaires pures $\pm j\Omega$ : en les injectant, $-\Omega^3+a_1\Omega=0$ et $-a_2\Omega^2+a_0=0$, d'où $a_0=a_2a_1$.

**Oscillateur.** Condition de Barkhausen : $\underline A\,\underline B=1$ à la fréquence d'oscillation (module 1, phase nulle). Au **démarrage**, il faut $|AB|>1$ ; l'amplitude se stabilise par une non-linéarité (saturation), qui ramène le gain moyen à 1.

## 2. Exercices
>[!question]+ **Ex. 1 — ★ classique : résonance du RLC série (sortie sur $C$)**
>$\underline H=\dfrac1{1-x^2+jx/Q}$. Montrer qu'il y a résonance en tension ssi $Q>1/\sqrt2$, à $\omega_r=\omega_0\sqrt{1-\tfrac1{2Q^2}}$, et que le gain maximal vaut $Q/\sqrt{1-1/4Q^2}$.

>[!success]- Solution
>$|\underline H|^{-2}=(1-u)^2+u/Q^2$ avec $u=x^2$. Dérivée en $u$ : $-2(1-u)+1/Q^2=0$, soit $u=1-\tfrac1{2Q^2}$, acceptable ssi $u>0$. Valeur du minimum : $\tfrac1{4Q^4}+\tfrac1{Q^2}\big(1-\tfrac1{2Q^2}\big)=\tfrac1{Q^2}-\tfrac1{4Q^4}$, d'où le gain. Pour $Q\gg1$, $\omega_r\simeq\omega_0$ et $G_{max}\simeq Q$.

>[!question]+ **Ex. 2 — ★★ astucieux : oscillateur à pont de Wien**
>Un amplificateur non inverseur de gain réel $A$ est rebouclé par un filtre $R$–$C$ série en tête et $R\parallel C$ à la masse. (a) Calculer $\underline B$. (b) Fréquence et condition d'oscillation. (c) Équation différentielle de $s(t)$ ; que se passe-t-il pour $A>3$ ?

>[!success]- Solution
>(a) $Z_1=R+\tfrac1{jC\omega}$, $Z_2=\tfrac R{1+jRC\omega}$, $\dfrac{Z_1}{Z_2}=\dfrac{(1+jx)^2}{jx}=2+j\Big(x-\dfrac1x\Big)$ avec $x=RC\omega$, donc $\underline B=\dfrac{Z_2}{Z_1+Z_2}=\dfrac1{3+j(x-1/x)}$.
>(b) $AB=1$ exige $x=1$ (partie imaginaire nulle) et $A=3$ : $f_0=\dfrac1{2\pi RC}$.
>(c) $s=AV_+=A\,Bs$ donne $\big(3-A+j(x-1/x)\big)\underline s=0$. En multipliant par $jx=RC\,p$ : $(RC)^2\ddot s+(3-A)RC\,\dot s+s=0$. Pour $A>3$ le coefficient d'amortissement est négatif : l'amplitude croît exponentiellement jusqu'à la saturation. Pour $A<3$, elle s'éteint.

>[!question]+ **Ex. 3 — ★★★ problème : saturation, Van der Pol**
>On modélise la saturation par $\ddot u-\varepsilon(1-u^2)\dot u+u=0$ ($0<\varepsilon\ll1$, temps réduit $\omega_0t$). Par la méthode de moyennage, trouver l'amplitude du cycle limite et la correction de période.

>[!success]- Solution
>Poser $u=a(\tau)\cos(\tau+\varphi)$, $\dot u\simeq-a\sin(\tau+\varphi)$. En moyennant sur une période, $\dfrac{da}{d\tau}=\dfrac{\varepsilon a}{2}\Big(1-\dfrac{a^2}{4}\Big)$ : $a=0$ est instable et $a_\infty=2$ stable (cycle limite, atteint quelle que soit la condition initiale non nulle). Au second ordre, $\omega=1-\varepsilon^2/16$ (admis, vérifié numériquement) : la période vaut $2\pi(1+\varepsilon^2/16)$. L'amplitude ne dépend pas de $\varepsilon$ : elle est fixée par la non-linéarité, non par le gain de démarrage.

>[!question]+ **Ex. 4 — ★★★ docteur : seuil d'instabilité d'une boucle à trois étages**
>Une chaîne directe $A=K/(1+\tau p)^3$ est bouclée par un retour unitaire. Trouver $K_c$, la fréquence d'oscillation au seuil, et la marge de gain en dB pour $K=4$.

>[!success]- Solution
>Dénominateur : $(1+\tau p)^3+K=\tau^3p^3+3\tau^2p^2+3\tau p+1+K$. Routh : $3\tau^2\cdot3\tau>\tau^3(1+K)$, soit $K<8$. Au seuil $p=j\Omega$ : $-\tau^3\Omega^3+3\tau\Omega=0$, $\Omega=\sqrt3/\tau$. Marge de gain pour $K=4$ : $20\log_{10}(8/4)=6$ dB. Le système en boucle fermée devient donc oscillant si l'on double le gain.

## 3. Pièges et attendus
- Dire sur quelle entrée est la rétroaction : $V_-$ (linéaire) ou $V_+$ (saturé).
- Le critère de Barkhausen est une condition de **fonctionnement établi**, pas de démarrage.
- À l'oral : justifier la linéarité (domaine de tension), tracer le Bode, **mesurer** $f_0$ et la marge.

[[Oscillateurs]] · [[Système différentiel linéaire]] · [[Stabilité des équilibres]] · [[Analyse de Fourier]]

## Pour continuer

- (fin de branche)

## Notions liées

- [[Analyse de Fourier]]

## Parcours

- [[Parcours N]] — Physique pour l'agrégation
