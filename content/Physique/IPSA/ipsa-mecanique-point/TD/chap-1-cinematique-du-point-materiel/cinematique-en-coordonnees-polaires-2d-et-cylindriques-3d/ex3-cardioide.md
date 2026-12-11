---
title: "Exercice 3 — Cardioïde"
tags:
  - td
  - chap-1-cinematique-du-point-materiel
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/index|⬅ Retour]] · <a href="/pdfs/td2_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td2_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

### Exercice 3. Cardioïde *(facultatif)*

*Difficulté ●●●●○ · ⏱ 35 min · Type : Entraînement / Approfondissement*

Dans le plan $Oxy$, on considère le déplacement d'un mobile assimilé à un point $M$ le long d'une courbe
d'équation polaire
$$r(\theta)=a\,(1+\cos\theta),$$
appelée **cardioïde** (courbe « en forme de cœur »).

> [!question]- 🪝 Accroche
> **Où va-t-on le plus vite sur un cœur ?**
>
> *Durée de l'introduction : 3 à 5 min, avant de lire l'énoncé*
>
> *Un point parcourt une courbe en forme de cœur, en tournant autour de l'origine à vitesse angulaire constante. Va-t-il à vitesse constante ? Où va-t-il le plus vite : au creux du cœur ou à sa pointe ? Est-ce qu'il s'arrête quelque part ? Faites votre pari avant de calculer.*
>
> **Idée clé : sur une courbe polaire dont $r$ varie, la vitesse a deux composantes perpendiculaires.**
> $$\vec v=\dot r\,\vec u_r+r\dot\theta\,\vec u_\theta,\qquad\|\vec v\|=\sqrt{\dot r^2+r^2\dot\theta^2}.$$
> Si $\theta(t)$ est donné, on trouve $r(t)=r(\theta(t))$ puis $\dot r=r'(\theta)\,\dot\theta$. Une identité trigonométrique (duplication) transforme ensuite la racine en une expression simple.


> [!abstract]- 🧠 À savoir avant
> **Vitesse en base polaire**
>
> En base polaire, $\overrightarrow{OM}=r\,\vec u_r$ donne $\vec v=\dot r\,\vec u_r+r\dot\theta\,\vec u_\theta$, avec $\|\vec v\|^2=\dot r^2+r^2\dot\theta^2$. Ici $r$ varie avec le temps, donc la composante radiale $\dot r$ n'est plus nulle.
>
> **Formules trigonométriques de duplication**
>
> $\cos(2x)=2\cos^2x-1$ et $\sin(2x)=2\sin x\cos x$. En posant $x=\theta/2$ : $1+\cos\theta=2\cos^2(\theta/2)$.


> [!info]- 🎯 Ce que tu sauras faire
> **Étudier un mouvement le long d'une courbe polaire**
>
> Savoir tracer une courbe $r(\theta)$ point par point, en déduire $r(t)$ quand $\theta(t)$ est connu, calculer $\vec v$ avec ses deux composantes, simplifier la norme grâce à une identité trigonométrique et localiser le maximum de vitesse.


> [!tip]- 📖 Rappel de cours
> **Mouvement le long d'une courbe $r(	heta)$**
>
> Si $\theta(t)$ est connu, on obtient $r(t)=r(\theta(t))$ puis $\dot r=r'(\theta)\,\dot\theta$ (règle de la chaîne). Les deux composantes de la vitesse, radiale $\dot r$ et orthoradiale $r\dot\theta$, sont orthogonales : $\|\vec v\|=\sqrt{\dot r^2+r^2\dot\theta^2}$.


> [!note]- 🧮 Outils mathématiques
> **Formule de duplication : $\cos(2x)=2\cos^2x-1$**
>
> Avec $x=\theta/2$ : $1+\cos\theta=2\cos^2(\theta/2)$. Le calcul $\sin^2\theta+(1+\cos\theta)^2=2+2\cos\theta=4\cos^2(\theta/2)$ en découle.
>
> **Formule de duplication du sinus : $\sin(2x)=2\sin x\cos x$ et symétries**
>
> $\sin\theta=2\sin(\theta/2)\cos(\theta/2)$. Symétries utiles : $\cos(\pi-x)=-\cos x$ et $\sin(\pi-x)=\sin x$ (la cardioïde est symétrique par rapport à $Ox$ : $r(-\theta)=r(\theta)$ et $r(2\pi-\theta)=r(\theta)$).
>
> **Racine d'un carré et valeur absolue**
>
> $\sqrt{u^2}=|u|$. Ici $\sqrt{4\cos^2(\theta/2)}=2|\cos(\theta/2)|$, nul pour $\theta=\pi$ et maximal pour $\theta=0\ [2\pi]$.
>
> **Dérivée composée**
>
> $\dfrac{\mathrm d}{\mathrm dt}\cos(\omega t)=-\omega\sin(\omega t)$, donc $\dot r=-a\omega\sin(\omega t)$.
>
> **Tracé d'une courbe polaire par points**
>
> On dresse un tableau $\theta\mapsto r(\theta)$, on convertit chaque point en cartésien par $x=r\cos\theta$, $y=r\sin\theta$ et on relie. Une valeur $r=0$ donne l'origine.
>
> **Longueur d'une courbe par intégration**
>
> La longueur parcourue est $\displaystyle L=\int\|\vec v\|\,\mathrm dt$ : c'est l'aire sous la courbe $\|\vec v\|(t)$, comme pour une distance parcourue.


**q1.** Étude de la courbe.


(a) Quelle est la dimension de $a$ ?

(b) Choisir une valeur pour $a$ et représenter la cardioïde en plaçant les points correspondant à $\theta=0$, $\theta=\dfrac\pi3$, $\theta=\dfrac\pi2$, $\theta=\dfrac{2\pi}3$, $\theta=\pi$, $\theta=\dfrac{4\pi}3$, $\theta=2\pi$.

(c) Représenter la base polaire $(\vec u_r,\vec u_\theta)$ en un point $P$ de la cardioïde, correspondant à $\theta=\dfrac\pi3$.

> [!tip]- 💡 Coup de pouce
> $r$ est une distance. Pour placer un point, calculez $r(\theta)$, puis $x=r\cos\theta$ et $y=r\sin\theta$. En $P$, $\vec u_r$ est dirigé selon $\overrightarrow{OP}$ et $\vec u_\theta$ en est la rotation de $+90^\circ$.


**q2.** La courbe est parcourue avec une vitesse angulaire $\dot\theta=\omega$ constante, avec $\theta(0)=0$.


(a) Déterminer l'expression de $\theta(t)$ et en déduire $r(t)$.

(b) Déterminer l'expression du vecteur vitesse $\vec v$ de $M$ dans la base $(\vec u_r,\vec u_\theta)$ et calculer sa norme.

(c) Représenter la vitesse du mobile lorsqu'il se situe au point $P$.

(d) En quel point de la trajectoire la vitesse de $M$ est-elle maximale ?

> [!tip]- 💡 Coup de pouce
> Intégrez $\dot\theta=\omega$. Pour la vitesse, utilisez $\vec v=\dot r\,\vec u_r+r\dot\theta\,\vec u_\theta$ avec $\dot r=-a\omega\sin\omega t$. Pour simplifier la norme, développez $\sin^2+(1+\cos)^2$.


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex1-coordonnees-cartesiennes-et-polaires|Exercice 1 — Coordonnées cartésiennes et polaires]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex5-perle-sur-une-tige-tournante|Exercice 5 — Perle sur une tige tournante]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex6-spirale-equiangulaire-trajectoire-d-approche-d-un-faucon|Exercice 6 — Spirale équiangulaire (trajectoire d'approche d'un faucon)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex7-courbe-de-poursuite-les-trois-drones|Exercice 7 — Courbe de poursuite : les trois drones]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex8-ellipse-de-kepler-loi-des-aires-et-hodographe|Exercice 8 — Ellipse de Kepler, loi des aires et hodographe]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-3-travail-energie-cinetique-energie-potentielle-energie-mecanique/travail-et-energie/ex5-bille-sur-une-sphere-angle-de-decollage|Exercice 5 — (*) Bille sur une sphère : angle de décollage]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-5-cinematique-et-dynamique-dans-des-referentiels-non-galileens/composition-du-mouvement-et-changement-de-referentiels/ex3-vitesse-et-acceleration-en-coordonnees-polaires|Exercice 3 — Vitesse et accélération en coordonnées polaires]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex9-derivee-d-un-vecteur-unitaire-tournant|Exercice 9 — Dérivée d'un vecteur unitaire tournant]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex2-mouvement-circulaire-en-base-polaire|Exercice 2 — Mouvement circulaire en base polaire]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex5-voiture-sur-une-bosse|Exercice 5 — Voiture sur une bosse]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex1-mouvement-a-2-dimensions|Exercice 1 — Mouvement à 2 dimensions]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex2-balle-de-golf-mouvement-de-projectile|Exercice 2 — Balle de golf (mouvement de projectile)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex5-le-poisson-archer-expert-en-balistique|Exercice 5 — Le poisson-archer, expert en balistique]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex8-mouvement-circulaire-en-base-cartesienne|Exercice 8 — Mouvement circulaire en base cartésienne]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex10-planeur-en-ascendance-trajectoire-helicoidale|Exercice 10 — Planeur en ascendance : trajectoire hélicoïdale]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex11-la-valve-du-velo-cycloide-d-une-roue-qui-roule|Exercice 11 — La valve du vélo : cycloïde d'une roue qui roule]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex12-equations-horaires-2d-ou-3d|Exercice 12 — (*) Équations horaires 2D ou 3D]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex4-mouvement-helicoidal-extension-en-3d|Exercice 4 — Mouvement hélicoïdal (extension en 3D)]] · [[physique/IPSA/ipsa-mecanique-point/Mini-Projet/application-a-la-propulsion-spatiale/mini-projet-phv111-conservation-de-la-quantite-de-mouvement-et-equation-de-tsiolkovski/ex2-seance-1-exploitation-de-la-chronophotographie-vitesses-forces-lois-de-newton|Exercice 2 — Séance 1 -- Exploitation de la chronophotographie : vitesses, forces, lois de Newton]]

