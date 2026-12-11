---
title: "Exercice 3 — Circuit de Monaco : courbure et accélération à vitesse constante"
tags:
  - td
  - chap-1-cinematique-du-point-materiel
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/index|⬅ Retour]] · <a href="/pdfs/td3_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td3_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

### Exercice 3. Circuit de Monaco : courbure et accélération à vitesse constante *(facultatif)*

*Difficulté ●●○○○ · ⏱ 25 min · Type : Lecture de document / Raisonnement qualitatif*

On s'intéresse aux voitures qui roulent sur le circuit de Monaco, représenté sur le plan fourni (figure du TD).
Lors d'une phase de test, une automobile parcourt le circuit avec une vitesse de norme $\|\vec v\|$
**constante**. On considère la norme de l'accélération $a=\|\vec a\|$ de l'automobile aux virages 9 (Tunnel), 15 et
16 (Rascasse), notée respectivement $a_9$, $a_{15}$ et $a_{16}$.

> [!question]- 🪝 Accroche
> **Pourquoi ralentir à la Rascasse ?**
>
> *Durée de l'introduction : 3 à 5 min, avant de lire l'énoncé*
>
> *Sur un circuit, les pilotes freinent avant les virages serrés et accélèrent à la sortie. Mais l'exercice demande : **si la vitesse ne change pas**, laquelle des trois courbes est la plus « dure » pour la voiture ? Et pour les passagers ?*
>
> **Idée clé : $a=v^2/R$ à $v$ fixé.** Seul $R$ varie d'un virage à l'autre. Un virage serré est une portion de trajectoire proche d'un petit cercle ; un virage large, proche d'un grand cercle. L'accélération « se lit » donc sur le dessin.


> [!abstract]- 🧠 À savoir avant
> **Accélération à vitesse constante**
>
> Si $v=$ cte : $a=a_N=\dfrac{v^2}R$ où $R$ est le rayon de courbure de la trajectoire au point considéré.
>
> **Cercle osculateur**
>
> Cercle tangent à la trajectoire en $M$, de centre $C=M+R\,\vec n$ (côté concave) et de rayon $R$ : celui qui s'ajuste le mieux à la courbe localement.


> [!info]- 🎯 Ce que tu sauras faire
> **Lire un rayon de courbure sur un plan et en déduire l'accélération**
>
> Savoir qu'à vitesse constante l'accélération est inversement proportionnelle au rayon de courbure, tracer qualitativement un cercle osculateur sur un plan et classer des accélérations sans calcul.


> [!tip]- 📖 Rappel de cours
> **Accélération et courbure**
>
> À vitesse constante, $a=\dfrac{v^2}R$ : le virage le plus **serré** (plus petit $R$) est celui où l'accélération est la plus **grande**. Une portion droite donne $a=0$.


> [!note]- 🧮 Outils mathématiques
> **Proportionnalité inverse**
>
> $a\propto1/R$ à $v$ constant : si $R$ double, $a$ est divisée par $2$ ; si $R$ est divisé par $4$, $a$ est multipliée par $4$.
>
> **Ordres de grandeur d'un rayon sur plan**
>
> Si l'échelle est $1\ \mathrm{cm}\leftrightarrow50\ \mathrm m$ et que le cercle osculateur mesure $2\ \mathrm{cm}$ de rayon, $R=100\ \mathrm m$.


**q1.** Laquelle des affirmations suivantes est vraie ?


(a) $a_9=a_{15}=a_{16}=0$

(b) $a_9=a_{15}=a_{16}=k$, $k$ constante non nulle

(c) $a_9<a_{15}<a_{16}$

(d) $a_9<a_{16}<a_{15}$

(e) $a_{15}<a_9<a_{16}$

(f) $a_{15}<a_{16}<a_9$

(g) $a_{16}<a_9<a_{15}$

(h) $a_{16}<a_{15}<a_9$

> [!tip]- 💡 Coup de pouce
> La vitesse est constante en norme. Que devient alors $\dot v$ ? Quelle composante de l'accélération reste ? De quelle grandeur géométrique dépend-elle ?


**q2.** Justifier votre réponse.

> [!tip]- 💡 Coup de pouce
> Écrivez $\vec a$ dans la base de Frenet en annulant le terme tangentiel. Reliez ensuite le rayon de courbure à la forme de la trajectoire : une courbe serrée est-elle proche d'un petit ou d'un grand cercle ?


**q3.** Tracer approximativement, sur le circuit de Monaco, les cercles osculateurs aux points 9 (Tunnel), 15 et 16 (Rascasse) de la trajectoire.

> [!tip]- 💡 Coup de pouce
> En chaque point : tracez la tangente, puis la normale côté concave ; cherchez le cercle tangent à la trajectoire qui la suit le mieux sur un petit arc.


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex1-base-de-frenet-demonstrations-de-cours-et-applications|Exercice 1 — Base de Frenet : démonstrations de cours et applications]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex2-mouvement-curviligne-uniforme-cercle-parabole-applications|Exercice 2 — Mouvement curviligne uniforme : cercle, parabole, applications]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex4-abscisse-curviligne-et-rayon-de-courbure-d-une-trajectoire-parabolique|Exercice 4 — Abscisse curviligne et rayon de courbure d'une trajectoire parabolique]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex5-cycloide-point-d-une-roue-qui-roule-sans-glisser|Exercice 5 — Cycloïde : point d'une roue qui roule sans glisser]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex6-raccordement-routier-en-clothoide-courbure-variable-et-jerk|Exercice 6 — Raccordement routier en clothoïde (courbure variable et « jerk »)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex7-cercle-d-adherence-freiner-et-tourner-en-meme-temps|Exercice 7 — Cercle d'adhérence : freiner et tourner en même temps]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex8-tir-parabolique-vu-dans-la-base-de-frenet|Exercice 8 — Tir parabolique vu dans la base de Frenet]]

