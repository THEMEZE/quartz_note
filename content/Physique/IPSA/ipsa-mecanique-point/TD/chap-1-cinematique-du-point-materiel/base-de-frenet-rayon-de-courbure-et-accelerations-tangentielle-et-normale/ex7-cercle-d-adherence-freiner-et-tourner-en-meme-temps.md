---
title: "Exercice 7 — Cercle d'adhérence : freiner et tourner en même temps"
tags:
  - td
  - chap-1-cinematique-du-point-materiel
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/index|⬅ Retour]] · <a href="/pdfs/td3_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td3_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

### Exercice 7. Cercle d'adhérence : freiner et tourner en même temps *(facultatif)*

*Difficulté ●●●●○ · ⏱ 40 min · Type : Entraînement / Application technique*

Une voiture roule sur une route horizontale. Les seules forces horizontales qu'elle subit sont les forces de
frottement des pneus sur le sol, dont la norme est bornée par l'**adhérence** : $F\le\mu\,mg$ où $\mu$ est le
coefficient d'adhérence (admis ici ; sa justification relève de la dynamique). D'après la deuxième loi de Newton, la
norme de l'accélération est donc limitée :
$$\|\vec a\|=\sqrt{a_T^2+a_N^2}\le\mu g.$$
Dans le plan $(a_N,a_T)$, les accélérations réalisables sont donc à l'intérieur du **cercle d'adhérence** de rayon
$\mu g$ : tout ce qu'on utilise pour tourner ($a_N=v^2/R$) n'est plus disponible pour freiner ($a_T<0$) ou accélérer
($a_T>0$). On prendra $g=9{,}81\ \mathrm{m\,s^{-2}}$ et $\mu=0{,}8$ (route sèche), sauf mention contraire.

> [!question]- 🪝 Accroche
> **Freiner ou tourner : il faut choisir ?**
>
> *Durée de l'introduction : 3 à 5 min, avant de lire l'énoncé*
>
> *Sur route mouillée, on vous conseille de ne pas freiner dans un virage mais avant. Pourquoi ? Si un virage consomme déjà « presque toute » l'adhérence disponible, combien de décélération reste-t-il pour freiner ? Peut-on freiner dans un virage sans sortir de la route ?*
>
> **Idée clé : l'adhérence est un budget partagé entre $a_T$ et $a_N$.** Elle limite la norme totale de l'accélération, pas chaque composante : $a_T^2+a_N^2\le(\mu g)^2$. Un virage pris à la limite ($a_N=\mu g$) ne laisse **aucun** budget pour freiner.


> [!abstract]- 🧠 À savoir avant
> **Composantes tangentielle et normale**
>
> $\vec a=a_T\,\vec\tau+a_N\,\vec n$, $a_T=\dot v$, $a_N=v^2/R$, $\|\vec a\|^2=a_T^2+a_N^2$.
>
> **Mouvement rectiligne uniformément varié**
>
> $v=v_0+a_Tt$, $d=v_0t+\tfrac12a_Tt^2$, $v^2=v_0^2+2a_Td$.
>
> **Rayon de courbure d'une parabole**
>
> $R(x)=\dfrac{(1+4k^2x^2)^{3/2}}{2k}$ pour $y=kx^2$ (exercice 2).


> [!info]- 🎯 Ce que tu sauras faire
> **Utiliser la décomposition de Frenet pour résoudre un problème d'ingénierie**
>
> Traduire une contrainte physique (adhérence) en inégalité sur les composantes $a_T$ et $a_N$, en déduire les vitesses limites en virage, les décélérations possibles en courbe et un profil de vitesse maximale le long d'une trajectoire de courbure variable.


> [!tip]- 📖 Rappel de cours
> **Cercle d'adhérence**
>
> $a_T^2+a_N^2\le(\mu g)^2$ avec $a_N=v^2/R$. En virage stationnaire ($a_T=0$) : $v_{\max}=\sqrt{\mu gR}$. En ligne droite ($a_N=0$) : $a_T\ge-\mu g$, soit une distance de freinage $d=\dfrac{v^2}{2\mu g}$. En virage, la décélération possible est $|a_T|\le\sqrt{(\mu g)^2-v^4/R^2}$.


> [!note]- 🧮 Outils mathématiques
> **Inéquation du disque**
>
> $a_T^2\le(\mu g)^2-a_N^2$, soit $|a_T|\le\sqrt{(\mu g)^2-a_N^2}$ : valable si $a_N\le\mu g$.
>
> **Racine quatrième**
>
> $v_0^4\le R^2\left[(\mu g)^2-b^2\right]$ conduit à $v_0\le\left(R^2\left[(\mu g)^2-b^2\right]\right)^{1/4}$.
>
> **Mouvement rectiligne uniformément décéléré**
>
> $d=\dfrac{v_0^2}{2|a_T|}$ et $t=\dfrac{v_0}{|a_T|}$.


**q1.** **1/ Virage stationnaire et freinage droit.**


(a) Une voiture roule à vitesse constante sur un arc de cercle de rayon $R$. Établir la vitesse maximale $v_{\max}$ en fonction de $\mu$, $g$ et $R$. Application numérique pour $R=50\ \mathrm m$ et $\mu=0{,}8\ ;\ 0{,}5\ ;\ 0{,}1$.

(b) En ligne droite, établir la distance de freinage $d$ en fonction de $v_0$, $\mu$ et $g$. Calculer $d$ pour $v_0=90\ \mathrm{km/h}$ sur route sèche ($\mu=0{,}8$) et sur verglas ($\mu=0{,}1$).

> [!tip]- 💡 Coup de pouce
> (a) $a_T=0$ : $a_N=v^2/R\le\mu g$. (b) $a_N=0$ : $|a_T|\le\mu g$ ; utiliser le mouvement uniformément décéléré.


**q2.** **2/ Freiner dans un virage.** La voiture parcourt maintenant un arc de cercle de rayon $R=50\ \mathrm m$ ($\mu=0{,}8$) en freinant.


(a) Établir la décélération maximale $b_{\max}(v)$ possible à la vitesse $v$. Calculer $b_{\max}$ pour $v=15\ \mathrm{m/s}$ et pour $v=19\ \mathrm{m/s}$. Commenter.

(b) Le conducteur freine avec une décélération constante $b=4\ \mathrm{m\,s^{-2}}$ dès l'entrée dans le virage. Quelle est la vitesse d'entrée maximale $v_0$ pour que la voiture ne sorte pas du disque d'adhérence ? Que se passe-t-il ensuite ?

(c) Représenter l'évolution de $(a_N,a_T)$ dans le plan du disque d'adhérence.

> [!tip]- 💡 Coup de pouce
> $b^2+a_N^2\le(\mu g)^2$ avec $a_N=v^2/R$. Pour (d), c'est à $t=0$ que $a_N$ est maximale (la vitesse décroît), donc la condition la plus contraignante est à l'entrée.


**q3.** **3/ Trajectoire de courbure variable.** Une voiture parcourt à la limite d'adhérence la parabole $y=kx^2$ avec $k=0{,}01\ \mathrm m^{-1}$ (rayon de courbure au sommet $R_0=50\ \mathrm m$), avec $\mu=0{,}8$.


(a) Exprimer la vitesse maximale $v_{\max}(x)$ qui peut être tenue en chaque point si la vitesse était constante, et la calculer au sommet ($x=0$) puis en $x=50\ \mathrm m$.

(b) En déduire où le conducteur doit freiner et où il peut accélérer.

> [!tip]- 💡 Coup de pouce
> $R(x)=\dfrac{(1+4k^2x^2)^{3/2}}{2k}$ ; $v_{\max}(x)=\sqrt{\mu gR(x)}$.


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex1-base-de-frenet-demonstrations-de-cours-et-applications|Exercice 1 — Base de Frenet : démonstrations de cours et applications]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex2-mouvement-curviligne-uniforme-cercle-parabole-applications|Exercice 2 — Mouvement curviligne uniforme : cercle, parabole, applications]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex3-circuit-de-monaco-courbure-et-acceleration-a-vitesse-constante|Exercice 3 — Circuit de Monaco : courbure et accélération à vitesse constante]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex4-abscisse-curviligne-et-rayon-de-courbure-d-une-trajectoire-parabolique|Exercice 4 — Abscisse curviligne et rayon de courbure d'une trajectoire parabolique]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex5-cycloide-point-d-une-roue-qui-roule-sans-glisser|Exercice 5 — Cycloïde : point d'une roue qui roule sans glisser]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex6-raccordement-routier-en-clothoide-courbure-variable-et-jerk|Exercice 6 — Raccordement routier en clothoïde (courbure variable et « jerk »)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex8-tir-parabolique-vu-dans-la-base-de-frenet|Exercice 8 — Tir parabolique vu dans la base de Frenet]]

