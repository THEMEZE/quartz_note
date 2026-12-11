---
title: "Exercice 2 — Mouvement curviligne uniforme : cercle, parabole, applications"
tags:
  - td
  - chap-1-cinematique-du-point-materiel
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/index|⬅ Retour]] · <a href="/pdfs/td3_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td3_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

### Exercice 2. Mouvement curviligne uniforme : cercle, parabole, applications

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 40 min · Type : Cours actif / Application directe*

Un point matériel $M$ suit une trajectoire plane avec une vitesse $\vec v$ dont la **norme** $\|\vec v\|=v$ est
**constante**. On étudie ce mouvement pour une trajectoire circulaire, puis pour une trajectoire parabolique, et on
l'applique à des situations réelles (voiture, satellite, voltige aérienne).

> [!question]- 🪝 Accroche
> **Aller vite sans accélérer ?**
>
> *Durée de l'introduction : 3 à 5 min, avant de lire l'énoncé*
>
> *Le compteur d'une voiture reste bloqué à $72$ km/h pendant un virage. Le conducteur a-t-il « accéléré » ? Et dans un virage deux fois plus serré, à la même vitesse, l'accélération est-elle la même ?*
>
> **Idée clé : à vitesse constante, tout est dans la courbure.** $\vec a=\dfrac{v^2}R\,\vec n$ : l'accélération est perpendiculaire à la vitesse et inversement proportionnelle au rayon de courbure. Virage deux fois plus serré : accélération deux fois plus grande.


> [!abstract]- 🧠 À savoir avant
> **Base de Frenet et accélération**
>
> $\vec v=v\,\vec\tau$, $\vec a=\dfrac{\mathrm dv}{\mathrm dt}\,\vec\tau+\dfrac{v^2}R\,\vec n$, $R=\dfrac{(1+y'^2)^{3/2}}{|y''|}$ pour $y(x)$. Centre de courbure : $C=M+R\,\vec n$.
>
> **Mouvement circulaire**
>
> Cercle de rayon $R$, vitesse angulaire $\omega=\dot\theta$, période $T=2\pi/\omega$, $v=R\omega$, $\vec a=-R\omega^2\,\vec u_r$ en polaire.
>
> **Conversions d'unités**
>
> $1\ \mathrm{km/h}=\dfrac1{3{,}6}\ \mathrm{m/s}$ ; $1\ \mathrm{min}=60\ \mathrm s$ ; $1\ \mathrm{km}=10^3\ \mathrm m$.


> [!info]- 🎯 Ce que tu sauras faire
> **Relier les grandeurs du mouvement circulaire à la base de Frenet**
>
> Identifier $\vec\tau=\vec u_\theta$ et $\vec n=-\vec u_r$, retrouver $a=v^2/R=R\omega^2$, calculer le rayon de courbure d'une parabole, tracer des cercles osculateurs et placer l'accélération, appliquer à des ordres de grandeur réels.


> [!tip]- 📖 Rappel de cours
> **Mouvement uniforme sur une courbe**
>
> Si $v=$ cte : $\vec a=\dfrac{v^2}{R(s)}\,\vec n$. L'accélération est toujours normale, dirigée vers le centre de courbure, d'autant plus grande que $R$ est petit. Cercle : $R=R_0$ et $a=v^2/R_0=R_0\omega^2$ constante en norme.


> [!note]- 🧮 Outils mathématiques
> **Rayon de courbure d'une parabole**
>
> $y=kx^2$, $y'=2kx$, $y''=2k$ : $R(x)=\dfrac{(1+4k^2x^2)^{3/2}}{2k}$. Minimal en $x=0$.
>
> **Position du centre de courbure**
>
> $C=M+R\,\vec n$ avec $\vec n$ unitaire vers la concavité. Pour $y=x^2$ en $x=1$ : $\vec\tau=\dfrac{(1,2)}{\sqrt5}$, $\vec n=\dfrac{(-2,1)}{\sqrt5}$ (la parabole est concave vers le haut), $R=\dfrac{5\sqrt5}2$ : $C=(1,1)+\dfrac{5\sqrt5}2\cdot\dfrac{(-2,1)}{\sqrt5}=(-4;\ 3{,}5)$.
>
> **Relation période, rayon, vitesse**
>
> $v=\dfrac{2\pi r}T$, $a=\dfrac{v^2}r=\dfrac{4\pi^2r}{T^2}$.


**q1.** **1/ Mouvement circulaire uniforme.**


(a) Rappeler les grandeurs géométriques et cinématiques qui caractérisent le mouvement circulaire uniforme et les relations entre elles.

(b) Mettre les expressions obtenues en relation avec les expressions de la vitesse et de l'accélération dans la base de Frenet.

(c) Représenter la trajectoire sur un graphique et préciser, en différents points, la vitesse, l'accélération et la base de Frenet.

> [!tip]- 💡 Coup de pouce
> Pour (a), pensez à $R$, $\omega$, $T$, $f$, $v$, $a$. Pour (b), identifiez $\vec\tau$ et $\vec n$ dans la base polaire.


**q2.** **2/ Mouvement parabolique.** Le point $M$ décrit la parabole d'équation $y(x)=kx^2$ avec $k=1\ \mathrm{m^{-1}}$, à vitesse $v$ de norme constante.


(a) Calculer le rayon de courbure $R$, puis l'accélération $\vec a$ en $x=0$, puis en $x=1\ \mathrm m$.

(b) Représenter la trajectoire sur un graphique.

(c) Tracer sur la trajectoire les cercles osculateurs correspondant aux points $x=0$ et $x=1\ \mathrm m$, et représenter le vecteur accélération $\vec a$ en ces points.

> [!tip]- 💡 Coup de pouce
> Utilisez $R=\dfrac{(1+y'^2)^{3/2}}{|y''|}$ avec $y'=2kx$ et $y''=2k$. Puis $a=v^2/R$, dirigée selon $\vec n$ (vers le haut, côté concave). Pour le centre : $C=M+R\,\vec n$.


**q3.** **3/ (*) Applications.**


(a) Une voiture se déplace à la vitesse constante de $72\ \mathrm{km/h}$ sur une trajectoire de $100\ \mathrm m$ de rayon. Quelle est son accélération ?

(b) Un satellite est en orbite circulaire, à $640\ \mathrm{km}$ de la surface de la Terre, avec une période de $98{,}0$ minutes. Son mouvement étant circulaire uniforme, déterminer la vitesse du satellite. On donne le rayon de la Terre $R_T=6{,}37\times10^6\ \mathrm m$.

(c) La figure de couverture représente les voltiges d'avions acrobatiques. Représenter sur la figure les cercles osculateurs des trajectoires des trois avions aux points où se trouvent les trois avions.

> [!tip]- 💡 Coup de pouce
> (a) $a=v^2/R$ avec $v$ en $\mathrm{m/s}$. (b) $r=R_T+h$ puis $v=2\pi r/T$ avec $T$ en secondes. (c) Pour chaque avion : tangent à la trajectoire, centre du côté concave.


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex1-base-de-frenet-demonstrations-de-cours-et-applications|Exercice 1 — Base de Frenet : démonstrations de cours et applications]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex3-circuit-de-monaco-courbure-et-acceleration-a-vitesse-constante|Exercice 3 — Circuit de Monaco : courbure et accélération à vitesse constante]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex4-abscisse-curviligne-et-rayon-de-courbure-d-une-trajectoire-parabolique|Exercice 4 — Abscisse curviligne et rayon de courbure d'une trajectoire parabolique]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex5-cycloide-point-d-une-roue-qui-roule-sans-glisser|Exercice 5 — Cycloïde : point d'une roue qui roule sans glisser]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex6-raccordement-routier-en-clothoide-courbure-variable-et-jerk|Exercice 6 — Raccordement routier en clothoïde (courbure variable et « jerk »)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex7-cercle-d-adherence-freiner-et-tourner-en-meme-temps|Exercice 7 — Cercle d'adhérence : freiner et tourner en même temps]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex8-tir-parabolique-vu-dans-la-base-de-frenet|Exercice 8 — Tir parabolique vu dans la base de Frenet]]

