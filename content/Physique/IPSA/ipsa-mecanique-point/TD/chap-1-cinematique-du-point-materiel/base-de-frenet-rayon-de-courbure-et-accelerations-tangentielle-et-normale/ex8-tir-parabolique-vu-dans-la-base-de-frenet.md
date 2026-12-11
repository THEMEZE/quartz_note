---
title: "Exercice 8 — Tir parabolique vu dans la base de Frenet"
tags:
  - td
  - chap-1-cinematique-du-point-materiel
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/index|⬅ Retour]] · <a href="/pdfs/td3_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td3_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

### Exercice 8. Tir parabolique vu dans la base de Frenet

*Difficulté ●●●○○ · ⏱ 35 min · Type : Entraînement / Application*

Un projectile est lancé du sol, à l'instant $t=0$, depuis l'origine $O$, avec une vitesse de norme $v_0$ faisant l'angle
$\alpha_0$ avec l'horizontale $Ox$ (l'axe $Oy$ est vertical vers le haut). Il n'est soumis qu'à la pesanteur : son
accélération est le vecteur constant $\vec a=-g\,\vec u_y$ (résistance de l'air négligée). On étudie ce mouvement
dans la base de Frenet.

> [!question]- 🪝 Accroche
> **Au sommet d'un lancer, que vaut l'accélération ?**
>
> *Durée de l'introduction : 3 à 5 min, avant de lire l'énoncé*
>
> *Une balle monte puis redescend : à son sommet, sa vitesse verticale est nulle. A-t-elle une accélération nulle ? Est-elle plus ou moins courbée en haut qu'au départ ? À quel moment la balle va-t-elle le plus lentement ?*
>
> **Idée clé : l'accélération $\vec g$ est constante mais se projette différemment sur la tangente et la normale à chaque instant.** Au sommet, $\vec v\perp\vec g$ : toute l'accélération est normale, la trajectoire est la plus courbée. En montée, $\vec g$ a une composante opposée à $\vec v$ ($a_T<0$) ; en descente, de même sens ($a_T>0$).


> [!abstract]- 🧠 À savoir avant
> **Mouvement dans un champ de pesanteur uniforme**
>
> $x=v_0\cos\alpha_0\,t$, $y=v_0\sin\alpha_0\,t-\tfrac12gt^2$ ; $\vec v=(v_0\cos\alpha_0\ ;\ v_0\sin\alpha_0-gt)$.
>
> **Composantes tangentielle et normale**
>
> $a_T=\dfrac{\vec a\cdot\vec v}v$, $a_N=\dfrac{|a_xv_y-a_yv_x|}v$, $R=\dfrac{v^2}{a_N}$.
>
> **Angle de la vitesse avec l'horizontale**
>
> On note $\varphi(t)$ l'angle (signé) de $\vec v$ avec $Ox$ : $\tan\varphi=\dfrac{v_y}{v_x}$. Au départ $\varphi=\alpha_0$, au sommet $\varphi=0$, à l'arrivée $\varphi=-\alpha_0$.


> [!info]- 🎯 Ce que tu sauras faire
> **Lire la décomposition $a_T$, $a_N$ sur un mouvement connu**
>
> Projeter l'accélération constante $\vec g$ sur $\vec\tau$ et $\vec n$, comprendre pourquoi $a_T$ et $a_N$ varient alors que $\vec a$ est constant, calculer le rayon de courbure en tout point et identifier où il est minimal.


> [!tip]- 📖 Rappel de cours
> **Projection de $\vec g$ sur la base de Frenet**
>
> Si $\varphi$ est l'angle de $\vec v$ avec l'horizontale, $\vec\tau=(\cos\varphi,\sin\varphi)$ et $\vec n=(-\sin\varphi,\cos\varphi)$. En prenant $\vec n=(\sin\varphi,-\cos\varphi)$ vers le bas (côté concave, perpendiculaire à $\vec\tau$), $\vec g=-g\,\vec u_y$ donne $a_T=\vec g\cdot\vec\tau=-g\sin\varphi$ et $a_N=\vec g\cdot\vec n=+g\cos\varphi\ge0$.


> [!note]- 🧮 Outils mathématiques
> **Projection d'un vecteur constant sur une base tournante**
>
> $\vec g=-g\,\vec u_y$ ; avec $\vec\tau=(\cos\varphi,\sin\varphi)$ et $\vec n=(\sin\varphi,-\cos\varphi)$ (vers le bas, côté concave) : $\vec g\cdot\vec\tau=-g\sin\varphi$ et $\vec g\cdot\vec n=g\cos\varphi$.
>
> **Relation $v\cos\varphi=v_x$**
>
> $v_x=v\cos\varphi$ est conservé donc $v=\dfrac{v_x}{\cos\varphi}$ et $\cos\varphi=\dfrac{v_x}v$, $\sin\varphi=\dfrac{v_y}v$.
>
> **Instants remarquables**
>
> Sommet : $t_s=\dfrac{v_0\sin\alpha_0}g$ ; durée totale : $2t_s$ ; portée : $\dfrac{v_0^2\sin2\alpha_0}g$.


**q1.** **1/ Composantes de l'accélération.**


(a) Écrire $\vec v(t)$ et $v(t)$. Exprimer l'angle $\varphi(t)$ de $\vec v$ avec l'horizontale.

(b) Calculer $a_T(t)$ et $a_N(t)$. En quels instants $a_T=0$ ? Comment varie $a_T$ ? Que vaut $a_N$ au sommet ? Vérifier $a_T^2+a_N^2=g^2$.

(c) Interpréter physiquement le signe de $a_T$ en montée et en descente.

> [!tip]- 💡 Coup de pouce
> $\vec a=(0;-g)$, $\vec v=(v_x;v_y)$ avec $v_x=v_0\cos\alpha_0$, $v_y=v_0\sin\alpha_0-gt$. Utilisez $a_T=\vec a\cdot\vec v/v$ et $a_N=|a_xv_y-a_yv_x|/v$.


**q2.** **2/ Rayon de courbure.**


(a) Établir $R(t)=\dfrac{v^3}{g\,v_x}$ puis $R=\dfrac{v_x^2}{g\cos^3\varphi}$. En déduire le rayon de courbure minimal $R_{\min}$ et son lieu.

(b) Application. $v_0=20\ \mathrm{m/s}$, $\alpha_0=60^\circ$, $g=9{,}81\ \mathrm{m\,s^{-2}}$ : calculer $t_s$, $R_{\min}$, $R(0)$, les instants où $a_T=-a_N$ (angle de $45^\circ$) et la durée totale du vol.

(c) Représenter la trajectoire, $\vec v$, $\vec\tau$, $\vec n$, $a_T\vec\tau$ et $a_N\vec n$ à $t=0{,}75\ \mathrm s$, $t_s$ et $2{,}78\ \mathrm s$, ainsi que le cercle osculateur au sommet.

> [!tip]- 💡 Coup de pouce
> $R=\dfrac{v^2}{a_N}$ avec $a_N=\dfrac{g\,v_x}v$. Puis $v=\dfrac{v_x}{\cos\varphi}$. Pour (e), $a_T=-a_N\iff\tan\varphi=\pm1$ (en valeur absolue $|a_T|=a_N$).


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex1-base-de-frenet-demonstrations-de-cours-et-applications|Exercice 1 — Base de Frenet : démonstrations de cours et applications]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex2-mouvement-curviligne-uniforme-cercle-parabole-applications|Exercice 2 — Mouvement curviligne uniforme : cercle, parabole, applications]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex3-circuit-de-monaco-courbure-et-acceleration-a-vitesse-constante|Exercice 3 — Circuit de Monaco : courbure et accélération à vitesse constante]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex4-abscisse-curviligne-et-rayon-de-courbure-d-une-trajectoire-parabolique|Exercice 4 — Abscisse curviligne et rayon de courbure d'une trajectoire parabolique]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex5-cycloide-point-d-une-roue-qui-roule-sans-glisser|Exercice 5 — Cycloïde : point d'une roue qui roule sans glisser]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex6-raccordement-routier-en-clothoide-courbure-variable-et-jerk|Exercice 6 — Raccordement routier en clothoïde (courbure variable et « jerk »)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex7-cercle-d-adherence-freiner-et-tourner-en-meme-temps|Exercice 7 — Cercle d'adhérence : freiner et tourner en même temps]]

