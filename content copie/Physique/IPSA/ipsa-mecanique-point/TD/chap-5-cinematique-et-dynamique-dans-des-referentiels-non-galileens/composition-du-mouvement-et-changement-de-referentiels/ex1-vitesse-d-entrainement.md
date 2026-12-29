---
title: "Exercice 1 — Vitesse d'entraînement"
tags:
  - td
  - chap-5-cinematique-et-dynamique-dans-des-referentiels-non-galileens
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-5-cinematique-et-dynamique-dans-des-referentiels-non-galileens/composition-du-mouvement-et-changement-de-referentiels/index|⬅ Retour]] · <a href="/pdfs/td7_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td7_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td7_PhV111_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td7_PhV111_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 1. Vitesse d'entraînement

*⭐ Indispensable · Difficulté ●●○○○ · ⏱ 20 min · Type : Cours actif / Application directe*

Les coordonnées d'une particule $M$ dans un référentiel $\mathcal R$ muni du repère $(O,\vec i,\vec j,\vec k)$ sont $x(t)=t^2-4t+1$, $y(t)=-2t^4$, $z(t)=3t^2$. Dans un second référentiel $\mathcal R'$ muni du repère $(O',\vec i,\vec j,\vec k)$ (mêmes vecteurs de base), elles valent $x'(t)=t^2+t+2$, $y'(t)=-2t^4+5$, $z'(t)=3t^2-7$ (unités SI).

> [!question]- 🪝 Accroche
> **Une balle lâchée dans un train qui roule**
>
> *Durée de l'introduction : 3 min*
>
> *Dans un train qui roule à vitesse constante, une balle tombe-t-elle au pied du lanceur ? Et si le train freine ?*
>
> **Idée clé : deux référentiels en translation rectiligne uniforme sont équivalents** pour la mécanique newtonienne.


> [!abstract]- 🧠 À savoir avant
> **Relation de Chasles**
>
> $\overrightarrow{OM}=\overrightarrow{OO'}+\overrightarrow{O'M}$.
>
> **Dérivée d'un vecteur**
>
> Si la base $(\vec i,\vec j,\vec k)$ est la même (et fixe dans $\mathcal R$) pour les deux repères, la dérivation se fait composante par composante : $\vec v=\dot x\,\vec i+\dot y\,\vec j+\dot z\,\vec k$.
>
> **Composition des vitesses et accélérations**
>
> $\vec v_a=\vec v_r+\vec v_e$ ; $\vec a_a=\vec a_r+\vec a_e+\vec a_c$.


> [!info]- 🎯 Ce que tu sauras faire
> **Déterminer le mouvement de $\mathcal R'$ par rapport à $\mathcal R$**
>
> Savoir retrouver $\overrightarrow{OO'}(t)$ à partir de deux jeux de coordonnées d'un même point, en déduire $\vec v_e$, et conclure sur la nature du référentiel (translation rectiligne uniforme).
>
> **Comparer accélérations dans deux référentiels**
>
> Savoir que l'accélération est la même dans deux référentiels en translation rectiligne uniforme l'un par rapport à l'autre (invariance galiléenne).


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Un exercice « d'échauffement » qui pose le vocabulaire**
>
> Premier contact avec $\vec v_e$ (vitesse d'entraînement) et $\vec a_e$. Insister sur le fait que $\mathcal R'$ ne tourne pas ($\vec i,\vec j,\vec k$ communs) : le mouvement de $\mathcal R'$ se réduit à celui de l'origine $O'$. On met en évidence l'**invariance galiléenne** de l'accélération, qui sera perdue dès qu'il y aura une rotation (ex. 3 et 4).


> [!tip]- 📖 Rappel de cours
> **Translation de $\mathcal R'$ par rapport à $\mathcal R$**
>
> Si $\mathcal R'$ garde les mêmes directions d'axes, $\vec\Omega=\vec0$ : $\vec v_e=\vec v_{O'/\mathcal R}=\dfrac{\mathrm d\overrightarrow{OO'}}{\mathrm dt}$, $\vec a_e=\vec a_{O'/\mathcal R}$, $\vec a_c=\vec0$. Si de plus $\vec v_{O'}$ est constante, $\mathcal R'$ est galiléen quand $\mathcal R$ l'est.


> [!note]- 🧮 Outils mathématiques
> **Dérivation de polynômes**
>
> $\dfrac{\mathrm d}{\mathrm dt}(t^n)=nt^{n-1}$.


**q1.** - [(a)] Déterminer la vitesse d'entraînement de $\mathcal R'$ par rapport à $\mathcal R$.
- [(b)] Déterminer les accélérations dans les deux repères. Conclusion.

> [!tip]- 💡 Coup de pouce
> Utiliser $\overrightarrow{OM}=\overrightarrow{OO'}+\overrightarrow{O'M}$ pour exprimer $\overrightarrow{OO'}$, puis dériver. Pour (b), dériver deux fois chaque jeu de coordonnées.


> [!success]- ✅ Correction
> (a) $\overrightarrow{OO'}=(-5t-1)\vec i-5\vec j+7\vec k$ ; $\vec v_e=-5\vec i$ (constante). (b) $\vec a=\vec a'=2\vec i-24t^2\vec j+6\vec k$ ; $\mathcal R'$ est en translation rectiligne uniforme : l'accélération est invariante.


> [!example]- 📝 Solution détaillée
> **(a) Vitesse d'entraînement**
>
> Les deux repères ont les mêmes vecteurs de base : $\mathcal R'$ est en **translation** par rapport à $\mathcal R$ ($\vec\Omega=\vec0$), donc $\vec v_e=\dfrac{\mathrm d\overrightarrow{OO'}}{\mathrm dt}$. Or
> $$\overrightarrow{OO'}=\overrightarrow{OM}-\overrightarrow{O'M}=(x-x')\vec i+(y-y')\vec j+(z-z')\vec k,$$
> avec $x-x'=(t^2-4t+1)-(t^2+t+2)=-5t-1$, $y-y'=-2t^4-(-2t^4+5)=-5$, $z-z'=3t^2-(3t^2-7)=7$. Donc
> $$\overrightarrow{OO'}=(-5t-1)\vec i-5\vec j+7\vec k\ \Rightarrow\ \boxed{\vec v_e=-5\,\vec i}\ \ ({\rm m\cdot s^{-1}}).$$
> Vérification par composition : $\vec v_a=(2t-4)\vec i-8t^3\vec j+6t\vec k$, $\vec v_r=(2t+1)\vec i-8t^3\vec j+6t\vec k$ ; $\vec v_a-\vec v_r=-5\vec i$ $\surd$.
>
> **(b) Accélérations et conclusion**
>
> $\vec a_a=\ddot x\,\vec i+\ddot y\,\vec j+\ddot z\,\vec k=2\vec i-24t^2\vec j+6\vec k$ et $\vec a_r=\ddot x'\vec i+\ddot y'\vec j+\ddot z'\vec k=2\vec i-24t^2\vec j+6\vec k$.
> Donc $\vec a_a=\vec a_r$ : en effet $\vec a_e=\dfrac{\mathrm d\vec v_e}{\mathrm dt}=\vec0$ et $\vec a_c=\vec0$ ($\vec\Omega=\vec0$).
> **Conclusion** : $\mathcal R'$ est en **translation rectiligne uniforme** (vitesse $-5\vec i$) par rapport à $\mathcal R$ ; si $\mathcal R$ est galiléen, $\mathcal R'$ l'est aussi, et l'accélération (donc le principe fondamental) est **invariante**.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Relativité**
>
> Transformation de Galilée vs de Lorentz ; principe de relativité d'Einstein.


> [!warning]- 🪤 Écueils classiques
> **Chercher $\vec v_e$ en dérivant $\overrightarrow{O'M}$**
>
> Le terme à dériver est $\overrightarrow{OO'}$ (mouvement de l'origine), pas $\overrightarrow{O'M}$ (qui donne $\vec v_r$).
>
> **Se tromper de signe sur $\overrightarrow{OO'}$**
>
> $\overrightarrow{OO'}=\overrightarrow{OM}-\overrightarrow{O'M}$ : différence **(non primée) $-$ (primée)**. Les coordonnées de $\overrightarrow{OO'}$ sont donc $x-x'$, etc.
>
> **Oublier de conclure**
>
> La question (b) demande une **conclusion** : l'accélération est la même dans $\mathcal R$ et $\mathcal R'$ parce que $\vec v_e$ est constante.


> [!tip]- 🎙️ Conseils d'animation
> **Relier au vécu**
>
> Un train qui roule à vitesse constante : une balle lâchée tombe verticalement dans le train comme dans un ascenseur à l'arrêt. C'est le principe de relativité de Galilée.
>
> **Variante**
>
> Demander ce qui change si $x'(t)=t^2+t^2+2$ (accélération de $\mathcal R'$).


> [!success]- 🏁 Bilan pédagogique
> **Résultat**
>
> $\overrightarrow{OO'}=(-5t-1)\vec i-5\,\vec j+7\,\vec k$, $\vec v_e=-5\,\vec i$ (constante), $\vec a_e=\vec0$ : $\mathcal R'$ est en translation rectiligne uniforme par rapport à $\mathcal R$ ; $\vec a_a=\vec a_r=2\vec i-24t^2\vec j+6\vec k$.


> [!question]- 🔭 Aller plus loin — CPGE : Principe de relativité
> Vérifier que le principe fondamental $m\vec a=\vec F$ a la même forme dans $\mathcal R$ et $\mathcal R'$ ; que devient la quantité de mouvement ? l'énergie cinétique ($E_c'=E_c+\ldots$) ?


> [!question]- 🔭 Aller plus loin — Licence : Transformation de Galilée
> Écrire la transformation $x'=x-Vt$, $t'=t$ et vérifier que les lois de la mécanique newtonienne sont invariantes ; discuter pourquoi elle est incompatible avec l'électromagnétisme (Lorentz).


> [!question]- 🔭 Aller plus loin — Master : Groupe de Galilée
> Dénombrer les 10 paramètres du groupe de Galilée (3 translations d'espace, 1 de temps, 3 rotations, 3 boosts) et lien avec les lois de conservation (Noether).


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-5-cinematique-et-dynamique-dans-des-referentiels-non-galileens/composition-du-mouvement-et-changement-de-referentiels/ex2-traversee-d-une-riviere|Exercice 2 — Traversée d'une rivière]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-5-cinematique-et-dynamique-dans-des-referentiels-non-galileens/composition-du-mouvement-et-changement-de-referentiels/ex3-vitesse-et-acceleration-en-coordonnees-polaires|Exercice 3 — Vitesse et accélération en coordonnées polaires]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-5-cinematique-et-dynamique-dans-des-referentiels-non-galileens/composition-du-mouvement-et-changement-de-referentiels/ex4-mouvement-sur-un-manege|Exercice 4 — Mouvement sur un manège]]

