---
title: "Base de Frenet, rayon de courbure et accélérations tangentielle et normale"
tags:
  - td
  - chap-1-cinematique-du-point-materiel
---

[[physique/IPSA/ipsa-mecanique-point/index|⬅ Mécanique du point — IPSA]]

> [!info] ℹ️ Chap. 1 — Cinématique du point matériel
> Séance 3


<a href="/pdfs/td3_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td3_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

> [!question]- 🪝 Accroche
> **Pourquoi la voiture vous pousse-t-elle vers l'extérieur ?**
>
> *Durée de l'introduction : 5 min, avant le mini-cours*
>
> *Une voiture roule à $72$ km/h sur une route droite, puis entre dans un virage serré sans changer de vitesse. Son compteur n'a pas bougé : pourtant les passagers sont plaqués contre la portière. Qu'est-ce qui a changé, puisque la **vitesse** (la norme) est la même ? Et dans quelle direction pointe l'accélération ?*
>
> **Idée clé : la direction de $\vec v$ change aussi.** L'accélération a deux sources : la variation de la norme de la vitesse ($a_T=\dot v$, le long de la trajectoire) et la rotation du vecteur vitesse ($a_N=v^2/R$, vers le centre du virage). Plus la route est courbée ($R$ petit), plus l'accélération normale est grande, **même à vitesse constante**. Le rayon de courbure $R$ est une propriété de la **route** ; la vitesse $v$ est celle du **mobile**.

> [!abstract]- 🧠 À savoir avant
> **Cinématique cartésienne et polaire (TD1, TD2)**
>
> Savoir dériver une loi horaire pour obtenir $\vec v$ et $\vec a$ en cartésien, calculer une norme, éliminer le temps pour obtenir une trajectoire. En polaire : $\vec v=\dot r\,\vec u_r+r\dot\theta\,\vec u_\theta$ et $\vec a=(\ddot r-r\dot\theta^2)\,\vec u_r+(r\ddot\theta+2\dot r\dot\theta)\,\vec u_\theta$. Mouvement circulaire uniforme : $\vec a=-R\omega^2\,\vec u_r$.
>
> **Dérivée d'un vecteur unitaire tournant**
>
> Si $\vec e(\alpha)=\cos\alpha\,\vec\imath+\sin\alpha\,\vec\jmath$ alors $\dfrac{\mathrm d\vec e}{\mathrm d\alpha}=-\sin\alpha\,\vec\imath+\cos\alpha\,\vec\jmath$ est le vecteur obtenu par rotation de $+\pi/2$, et $\dfrac{\mathrm d\vec e}{\mathrm dt}=\dot\alpha\,\dfrac{\mathrm d\vec e}{\mathrm d\alpha}$ (dérivée composée).
>
> **Produits scalaire et vectoriel dans le plan**
>
> $\vec A\cdot\vec B=A_xB_x+A_yB_y$ ; $\vec A\wedge\vec B=(A_xB_y-A_yB_x)\,\vec k$, de norme $|A_xB_y-A_yB_x|=AB\,|\sin\varphi|$. Orthogonalité : $\vec A\cdot\vec B=0$. Colinéarité : $\vec A\wedge\vec B=\vec0$.
>
> **Dérivation, développements limités, calcul intégral**
>
> Dérivée de $y(x)$ et de $y(x(t))$, $\dfrac{\mathrm d}{\mathrm dt}\sqrt{u}=\dfrac{\dot u}{2\sqrt u}$, DL de $\cos u$ et $\sin u$ à l'ordre 3, primitive de $\sqrt{1+u^2}$, et formules de duplication ($1-\cos\varphi=2\sin^2\frac\varphi2$, $\sin\varphi=2\sin\frac\varphi2\cos\frac\varphi2$).
>
> **Ordres de grandeur**
>
> $g=9{,}81\ \mathrm{m\,s^{-2}}$ ; $36\ \mathrm{km/h}=10\ \mathrm{m/s}$ ; accélération normale d'une voiture dans un virage $\sim3$ à $8\ \mathrm{m\,s^{-2}}$ ; limite d'un pilote de chasse $\sim9g$.

> [!info]- 🎯 Ce que tu sauras faire
> **Décomposer le mouvement dans la base de Frenet**
>
> Écrire $\vec v=v\,\vec\tau$ et $\vec a=\dfrac{\mathrm dv}{\mathrm dt}\,\vec\tau+\dfrac{v^2}{R}\,\vec n$, savoir ce que représente chaque terme (changement de **norme** de la vitesse, changement de **direction**) et construire la base en un point quelconque d'une trajectoire dessinée.
>
> **Calculer un rayon de courbure par la méthode adaptée**
>
> Choisir entre $R=\dfrac{v^3}{\|\vec v\wedge\vec a\|}$ (paramétrique), $R=\dfrac{(1+y'^2)^{3/2}}{|y''|}$ (courbe $y(x)$) et $R=\dfrac{(r^2+r'^2)^{3/2}}{|r^2+2r'^2-rr''|}$ (polaire), ou $R=v^2/a_N$ quand $a_N$ est déjà connue.
>
> **Construire le cercle osculateur et lire la physique sur un tracé**
>
> Placer le centre de courbure du côté concave, tracer le cercle osculateur et en déduire sans calcul où l'accélération normale est grande (virage serré) ou petite (virage large), à vitesse donnée.
>
> **Compétences transversales**
>
> Faire un schéma soigné (trajectoire, $\vec v$, $\vec a$, $\vec\tau$, $\vec n$, cercle osculateur), **valider** chaque résultat (cas limites, homogénéité, $a^2=a_T^2+a_N^2$), relier la cinématique à des situations réelles (route, circuit, avion, satellite) et utiliser Python pour tracer trajectoires et cercles osculateurs.

> [!tip]- 📖 Rappel de cours
> **Résumé en trois formules**
>
> $$\vec v=v\,\vec\tau,\qquad\vec a=\frac{\mathrm dv}{\mathrm dt}\,\vec\tau+\frac{v^2}R\,\vec n,\qquad R=\frac{v^3}{\|\vec v\wedge\vec a\|}.$$
>
> **Exemples de lecture rapide**
>
> Cercle uniforme : $a_T=0$, $a_N=v^2/R_0=R_0\omega^2$. Trajectoire rectiligne : $a_N=0$. Mouvement uniforme sur une courbe quelconque : $\vec a=\dfrac{v^2}{R(s)}\,\vec n$, grande là où la courbe est serrée.

> [!note]- 🧮 Outils mathématiques
> **Dérivée d'un vecteur de norme constante**
>
> Si $\|\vec e\|=1$ alors $\vec e\cdot\dfrac{\mathrm d\vec e}{\mathrm dt}=0$ (dériver $\vec e\cdot\vec e=1$) : la dérivée d'un vecteur unitaire lui est perpendiculaire. C'est pourquoi $\dfrac{\mathrm d\vec\tau}{\mathrm ds}\parallel\vec n$.
>
> **Produit vectoriel et aire du parallélogramme**
>
> $\|\vec v\wedge\vec a\|=v\,a\,|\sin\varphi|$ où $\varphi$ est l'angle entre $\vec v$ et $\vec a$ : c'est $v\,a_N$. Dans le plan : $\|\vec v\wedge\vec a\|=|v_xa_y-v_ya_x|$.
>
> **Courbe $y(x)$ comme courbe paramétrée**
>
> Avec $x$ pour paramètre, $\dot x=1$, $\ddot x=0$, $\dot y=y'$, $\ddot y=y''$ : on retrouve $R=\dfrac{(1+y'^2)^{3/2}}{|y''|}$. Le rayon de courbure ne dépend **pas** de la paramétrisation (c'est une propriété de la courbe).
>
> **Primitive de $\sqrt{1+u^2}$**
>
> $\displaystyle\int\sqrt{1+u^2}\,\mathrm du=\dfrac12\left(u\sqrt{1+u^2}+\operatorname{arsinh}u\right)$, avec $\operatorname{arsinh}u=\ln\left(u+\sqrt{1+u^2}\right)$. Elle sert pour la longueur d'un arc de parabole (exercice 4).
>
> **Longueur d'un arc**
>
> $L=\displaystyle\int\|\vec v\|\,\mathrm dt=\int\sqrt{\dot x^2+\dot y^2}\,\mathrm dt=\int\sqrt{1+y'^2}\,\mathrm dx$.
>
> **Décomposition d'un vecteur sur deux axes orthogonaux**
>
> $a_T=\vec a\cdot\vec\tau$ et $a_N=\vec a\cdot\vec n$ : projections orthogonales. $a^2=a_T^2+a_N^2$ (Pythagore) permet de calculer l'une des deux composantes quand on connaît l'autre.


## Exercices

- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex1-base-de-frenet-demonstrations-de-cours-et-applications|Exercice 1 — Base de Frenet : démonstrations de cours et applications]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex2-mouvement-curviligne-uniforme-cercle-parabole-applications|Exercice 2 — Mouvement curviligne uniforme : cercle, parabole, applications]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex3-circuit-de-monaco-courbure-et-acceleration-a-vitesse-constante|Exercice 3 — Circuit de Monaco : courbure et accélération à vitesse constante]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex4-abscisse-curviligne-et-rayon-de-courbure-d-une-trajectoire-parabolique|Exercice 4 — Abscisse curviligne et rayon de courbure d'une trajectoire parabolique]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex5-cycloide-point-d-une-roue-qui-roule-sans-glisser|Exercice 5 — Cycloïde : point d'une roue qui roule sans glisser]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex6-raccordement-routier-en-clothoide-courbure-variable-et-jerk|Exercice 6 — Raccordement routier en clothoïde (courbure variable et « jerk »)]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex7-cercle-d-adherence-freiner-et-tourner-en-meme-temps|Exercice 7 — Cercle d'adhérence : freiner et tourner en même temps]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex8-tir-parabolique-vu-dans-la-base-de-frenet|Exercice 8 — Tir parabolique vu dans la base de Frenet]]
