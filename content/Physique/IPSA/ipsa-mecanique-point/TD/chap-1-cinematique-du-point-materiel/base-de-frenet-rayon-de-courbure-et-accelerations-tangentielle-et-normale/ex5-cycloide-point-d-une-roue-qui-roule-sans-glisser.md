---
title: "Exercice 5 — Cycloïde : point d'une roue qui roule sans glisser"
tags:
  - td
  - chap-1-cinematique-du-point-materiel
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/index|⬅ Retour]] · <a href="/pdfs/td3_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td3_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

### Exercice 5. Cycloïde : point d'une roue qui roule sans glisser *(facultatif)*

*Difficulté ●●●●○ · ⏱ 45 min · Type : Entraînement / Problème de synthèse*

Une roue de rayon $R_0$ roule **sans glisser** sur l'axe horizontal $Ox$. Son centre $C$ se déplace à
la vitesse constante $\vec V=R_0\omega\,\vec u_x$ ; la roue tourne (dans le sens horaire) à la vitesse angulaire
constante $\omega>0$. On étudie le mouvement d'un point $M$ de la jante (par exemple une valve ou un caillou
coincé dans la bande de roulement). À $t=0$, $M$ est en contact avec le sol, en $O$. On note $\varphi=\omega t$ l'angle
dont la roue a tourné. La trajectoire de $M$ est appelée **cycloïde**.

> [!question]- 🪝 Accroche
> **Un point de la roue est immobile**
>
> *Durée de l'introduction : 3 à 5 min, avant de lire l'énoncé*
>
> *Un cycliste roule à $36$ km/h. Quelle est la vitesse, par rapport au sol, du point de la roue qui touche le sol ? Et du point tout en haut ? Quelle est la forme de la trajectoire d'une valve de chambre à air ? Y a-t-il un moment où elle revient en arrière ?*
>
> **Idée clé : composer translation et rotation.** Dans le référentiel du sol, la position de $M$ est $\overrightarrow{OC}+\overrightarrow{CM}$ : le centre avance, la jante tourne autour du centre. Résultat : la cycloïde. À chaque instant, la roue tourne autour du point de contact $I$ qui est immobile : la vitesse de $M$ est perpendiculaire à $IM$.


> [!abstract]- 🧠 À savoir avant
> **Roulement sans glissement**
>
> Le point de la roue en contact avec le sol a une vitesse nulle (dans le référentiel du sol) : le centre avance de $R_0\varphi$ quand la roue tourne de $\varphi$ ($x_C=R_0\omega t$).
>
> **Base de Frenet**
>
> $\vec a=a_T\,\vec\tau+a_N\,\vec n$, $a_T=\dfrac{\vec a\cdot\vec v}v$, $a_N=\sqrt{a^2-a_T^2}$, $R=\dfrac{v^2}{a_N}$.
>
> **Formules d'angle moitié**
>
> $1-\cos\varphi=2\sin^2\dfrac\varphi2$, $1+\cos\varphi=2\cos^2\dfrac\varphi2$, $\sin\varphi=2\sin\dfrac\varphi2\cos\dfrac\varphi2$.


> [!info]- 🎯 Ce que tu sauras faire
> **Étudier une courbe non triviale avec toute la machinerie de Frenet**
>
> Établir les équations paramétriques de la cycloïde, calculer $\vec v$, $\vec a$, $a_T$, $a_N$, $R$ et la longueur d'une arche, interpréter le point de rebroussement, et relier le résultat à la géométrie du roulement (centre instantané de rotation).


> [!tip]- 📖 Rappel de cours
> **Cycloïde**
>
> $$x=R_0(\varphi-\sin\varphi),\qquad y=R_0(1-\cos\varphi),\qquad\varphi=\omega t.$$
> La vitesse du point de contact est nulle ; le point du haut de la roue va à $2R_0\omega$. La roue tourne à chaque instant autour du point de contact $I$ (centre instantané de rotation) : $\|\vec v\|=\omega\,IM$ et $\vec v\perp\overrightarrow{IM}$.


> [!note]- 🧮 Outils mathématiques
> **Composition de mouvements**
>
> $\overrightarrow{OM}=\overrightarrow{OC}+\overrightarrow{CM}$ avec $\overrightarrow{OC}=(R_0\omega t,R_0)$ et $\overrightarrow{CM}=R_0(-\sin\varphi,-\cos\varphi)$ pour une roue qui tourne dans le sens horaire avec $M$ au bas à $t=0$.
>
> **Angle moitié**
>
> $\sqrt{2(1-\cos\varphi)}=2\sin\dfrac\varphi2$ (pour $\varphi\in[0,2\pi]$) ; $\sin\varphi=2\sin\dfrac\varphi2\cos\dfrac\varphi2$.
>
> **Intégrale de $\sin(\varphi/2)$**
>
> $\displaystyle\int_0^{2\pi}\sin\dfrac\varphi2\,\mathrm d\varphi=\left[-2\cos\dfrac\varphi2\right]_0^{2\pi}=4$.
>
> **Centre instantané de rotation**
>
> Pour un solide plan en mouvement, il existe en général un point $I$ de vitesse nulle (à l'instant considéré) : la vitesse de tout autre point est $\vec v=\vec\Omega\wedge\overrightarrow{IM}$, de norme $\Omega\,IM$, perpendiculaire à $IM$.


**q1.** **1/ Équations de la trajectoire.**


(a) Justifier que $x_C(t)=R_0\omega t$ pour le centre de la roue. Établir les équations horaires $x(t)$ et $y(t)$ de $M$.

(b) Tracer l'arche de cycloïde ($0\le\varphi\le2\pi$) en plaçant les points $\varphi=0,\ \frac\pi2,\ \pi,\ \frac{3\pi}2,\ 2\pi$.

> [!tip]- 💡 Coup de pouce
> $\overrightarrow{OM}=\overrightarrow{OC}+\overrightarrow{CM}$ avec $\overrightarrow{CM}=R_0(-\sin\varphi,-\cos\varphi)$ : à $t=0$ le point est en bas de la roue ($\overrightarrow{CM}=-R_0\vec u_y$) et la roue tourne dans le sens horaire.


**q2.** **2/ Cinématique.**


(a) Calculer $\vec v$ et sa norme. Montrer que $v=2R_0\omega\left|\sin\frac\varphi2\right|$ et que le vecteur tangent est $\vec\tau=\left(\sin\frac\varphi2\ ;\ \cos\frac\varphi2\right)$. Montrer que la droite d'action de $\vec v$ passe par le point le plus haut de la roue.

(b) Calculer $\vec a$ et sa norme. Que remarque-t-on ? Où est dirigée l'accélération ?

(c) Calculer $a_T$, $a_N$ et le rayon de courbure $R$. Vérifier que la normale passe par le point de contact $I$ et que $R=2\,IM$.

(d) Valeurs particulières : sommet ($\varphi=\pi$) et contact ($\varphi\to0$). Commenter.

> [!tip]- 💡 Coup de pouce
> Dérivez $x(t)$ et $y(t)$. Utilisez les angles moitié : $1-\cos\varphi=2\sin^2\frac\varphi2$. Pour (e), $a_T=\vec a\cdot\vec v/v$ puis $a_N=\sqrt{a^2-a_T^2}$ et $R=v^2/a_N$.


**q3.** **3/ Longueur et application numérique.**


(a) Calculer la longueur $L$ d'une arche. Vérifier $R=\left|\dfrac{\mathrm ds}{\mathrm d\alpha}\right|$ avec $\alpha$ l'angle de la tangente avec $Ox$.

(b) Application. Une roue de vélo de rayon $R_0=0{,}35\ \mathrm m$ roule à $36\ \mathrm{km/h}$. Calculer $\omega$, la vitesse et l'accélération du point haut, la période de rotation, la longueur d'une arche et l'accélération (en unités de $g$) d'un caillou sur la jante.

> [!tip]- 💡 Coup de pouce
> $L=\int_0^{2\pi/\omega}v\,\mathrm dt$ avec $v=2R_0\omega\sin\frac{\omega t}2$. Pour $\alpha$ : $\vec\tau=(\sin\frac\varphi2,\cos\frac\varphi2)=(\cos\alpha,\sin\alpha)$ donne $\alpha=\frac\pi2-\frac\varphi2$.


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex1-base-de-frenet-demonstrations-de-cours-et-applications|Exercice 1 — Base de Frenet : démonstrations de cours et applications]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex2-mouvement-curviligne-uniforme-cercle-parabole-applications|Exercice 2 — Mouvement curviligne uniforme : cercle, parabole, applications]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex3-circuit-de-monaco-courbure-et-acceleration-a-vitesse-constante|Exercice 3 — Circuit de Monaco : courbure et accélération à vitesse constante]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex4-abscisse-curviligne-et-rayon-de-courbure-d-une-trajectoire-parabolique|Exercice 4 — Abscisse curviligne et rayon de courbure d'une trajectoire parabolique]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex6-raccordement-routier-en-clothoide-courbure-variable-et-jerk|Exercice 6 — Raccordement routier en clothoïde (courbure variable et « jerk »)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex7-cercle-d-adherence-freiner-et-tourner-en-meme-temps|Exercice 7 — Cercle d'adhérence : freiner et tourner en même temps]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex8-tir-parabolique-vu-dans-la-base-de-frenet|Exercice 8 — Tir parabolique vu dans la base de Frenet]]

