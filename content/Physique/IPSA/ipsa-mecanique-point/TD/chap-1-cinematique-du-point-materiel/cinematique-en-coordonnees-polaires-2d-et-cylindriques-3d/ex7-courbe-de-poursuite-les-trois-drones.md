---
title: "Exercice 7 — Courbe de poursuite : les trois drones"
tags:
  - td
  - chap-1-cinematique-du-point-materiel
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/index|⬅ Retour]] · <a href="/pdfs/td2_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td2_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

### Exercice 7. Courbe de poursuite : les trois drones *(facultatif)*

*Difficulté ●●●●● · ⏱ 45 min · Type : Approfondissement / Problème de synthèse*

Trois drones $A_1$, $A_2$, $A_3$ sont initialement placés aux sommets d'un triangle équilatéral dont le centre
$O$ est à la distance $R$ de chaque sommet. À $t=0$, chaque drone $A_i$ vole à la **vitesse constante en norme** $v$
en visant en permanence le drone suivant ($A_1\to A_2\to A_3\to A_1$) : son vecteur vitesse est toujours dirigé
vers la position actuelle de sa cible. On généralise ensuite à $n$ mobiles aux sommets d'un polygone régulier à
$n$ côtés.

> [!question]- 🪝 Accroche
> **Trois drones, une seule règle : viser son voisin**
>
> *Durée de l'introduction : 3 à 5 min, avant de lire l'énoncé*
>
> *Trois drones, aux sommets d'un triangle équilatéral, volent à la même vitesse constante en visant chacun celui qui est à sa gauche. Le triangle va-t-il rester équilatéral ? Va-t-il se contracter ? Les drones vont-ils se rencontrer ? Combien de tours feront-ils avant ?*
>
> **Idée clé : la symétrie réduit le problème.** Par symétrie de rotation d'angle $2\pi/n$, le polygone reste régulier et ses $n$ sommets décrivent la même courbe, aux mêmes distances $r(t)$ de $O$. Il suffit d'étudier **un** mobile en polaire : l'angle entre $\vec v$ et le rayon est constant, donc $\dot r$ et $r\dot\theta$ sont proportionnels à $v$.


> [!abstract]- 🧠 À savoir avant
> **Polygone régulier**
>
> Les $n$ sommets d'un polygone régulier de centre $O$ sont à la même distance $r$ de $O$, les angles au centre valent $2\pi/n$ et l'angle intérieur en un sommet vaut $\pi-2\pi/n$ ; le rayon $OA_i$ est la bissectrice de cet angle.
>
> **Vitesse en base polaire**
>
> $\vec v=\dot r\,\vec u_r+r\dot\theta\,\vec u_\theta$, $\|\vec v\|^2=\dot r^2+r^2\dot\theta^2$ ; $\vec a=(\ddot r-r\dot\theta^2)\,\vec u_r+(r\ddot\theta+2\dot r\dot\theta)\,\vec u_\theta$.
>
> **Séparation des variables**
>
> $\dfrac{\mathrm dr}{\mathrm d\theta}=-r\tan\alpha$ s'intègre en $\ln r=-\theta\tan\alpha+$ cte.


> [!info]- 🎯 Ce que tu sauras faire
> **Utiliser la symétrie pour réduire un problème à $N$ corps à un problème à un corps**
>
> Exploiter une symétrie (rotation d'angle $2\pi/n$) pour ramener un mouvement collectif à un mouvement polaire de **un seul** mobile ; traduire « $\vec v$ dirigé vers la cible » en deux équations scalaires $\dot r$ et $r\dot\theta$ ; en déduire la trajectoire, la durée de rencontre, la longueur parcourue et l'accélération.


> [!tip]- 📖 Rappel de cours
> **Mouvement d'un point visant une cible mobile**
>
> Si $\vec v=v\,\vec e$ avec $\vec e$ le vecteur unitaire dirigé vers la cible, la vitesse est de norme constante $v$ mais change de direction : $\vec a\perp\vec v$ et $\|\vec a\|=v^2/\rho$. La trajectoire est appelée **courbe de poursuite**.


> [!note]- 🧮 Outils mathématiques
> **Géométrie du polygone régulier**
>
> Angle entre le côté $A_iA_{i+1}$ et le rayon $A_iO$ : $\dfrac12\left(\pi-\dfrac{2\pi}n\right)=\dfrac\pi2-\dfrac\pi n$. Pour $n=3$ : $30^\circ$ ; pour $n=4$ : $45^\circ$ ; pour $n=6$ : $60^\circ$.
>
> **Complément à $\pi/2$**
>
> $\cos\left(\dfrac\pi2-x\right)=\sin x$ et $\sin\left(\dfrac\pi2-x\right)=\cos x$.
>
> **Équation différentielle $\dot y=-\lambda$ et $\dot\theta=\mu/r$**
>
> Si $\dot r=-\lambda$ (constante), alors $r=R-\lambda t$ ; si de plus $\dot\theta=\mu/r$, alors $\theta=-\dfrac\mu\lambda\ln\left(1-\dfrac t T\right)$ avec $T=R/\lambda$.
>
> **Rayon de courbure à vitesse constante**
>
> $\rho=\dfrac{v^2}{\|\vec a\|}$ car $\vec a\perp\vec v$ (toute l'accélération est normale).


**q1.** (a) Pourquoi, par symétrie, le triangle reste-t-il équilatéral et son centre $O$ reste-t-il fixe ? En déduire qu'il suffit d'étudier le mouvement de $A_1$ en coordonnées polaires $(r,\theta)$ de centre $O$.

(b) Déterminer l'angle entre le vecteur vitesse de $A_1$ et le rayon $A_1O$ (faire un schéma). En déduire $\dot r$ et $r\dot\theta$ en fonction de $v$.

> [!tip]- 💡 Coup de pouce
> Dans un triangle équilatéral, le rayon $A_1O$ est la bissectrice de l'angle en $A_1$. La vitesse de $A_1$ est dirigée selon $\overrightarrow{A_1A_2}$.


**q2.** (a) Déterminer $r(t)$ et la durée $T$ au bout de laquelle les drones se rencontrent en $O$. Exprimer $T$ en fonction du côté $d$ du triangle initial.

(b) Déterminer $\theta(t)$. Combien de tours effectue chaque drone avant la rencontre ?

(c) Établir l'équation polaire $r(\theta)$ de la trajectoire et la nommer. Calculer la longueur $L$ parcourue par chaque drone.

> [!tip]- 💡 Coup de pouce
> $\dot r$ est constant : intégrez directement. Pour $\theta(t)$, reportez $r(t)$ dans $\dot\theta=\dfrac{v}{2r}$ et intégrez ; attention au comportement de $r\to0$. Pour $r(\theta)$, éliminez $t$ ou calculez $\dfrac{\mathrm dr}{\mathrm d\theta}=\dfrac{\dot r}{\dot\theta}$.


**q3.** (a) Calculer l'accélération $\vec a$ d'un drone dans la base polaire, sa norme et vérifier $\vec a\perp\vec v$. En déduire le rayon de courbure $\rho(r)$.

(b) **Généralisation à $n$ mobiles** (polygone régulier à $n$ côtés). Établir $\dot r$, $r\dot\theta$, $T$, $L$ et $\rho$ en fonction de $n$, $R$ et $v$. Vérifier les cas limites $n=2$ et $n\to\infty$.

(c) Application numérique : trois drones aux sommets d'un triangle équilatéral de côté $d=60$ m, $v=10$ m/s. Calculer $R$, $T$, $L$, le rayon de courbure initial et l'accélération initiale.

> [!tip]- 💡 Coup de pouce
> Dérivez $\dot r=-v\sin(\pi/n)$ et $r\dot\theta=v\cos(\pi/n)$ : $\ddot r=0$, $\dot\theta=\dfrac{v\cos(\pi/n)}r$ puis $\ddot\theta=-\dfrac{v\cos(\pi/n)\,\dot r}{r^2}$. Pour $n$ quelconque, l'angle entre $\vec v$ et $\vec u_r$ vaut $\pi-\left(\dfrac\pi2-\dfrac\pi n\right)$ (vitesse vers $O$).


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex1-coordonnees-cartesiennes-et-polaires|Exercice 1 — Coordonnées cartésiennes et polaires]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex3-cardioide|Exercice 3 — Cardioïde]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex5-perle-sur-une-tige-tournante|Exercice 5 — Perle sur une tige tournante]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex6-spirale-equiangulaire-trajectoire-d-approche-d-un-faucon|Exercice 6 — Spirale équiangulaire (trajectoire d'approche d'un faucon)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex8-ellipse-de-kepler-loi-des-aires-et-hodographe|Exercice 8 — Ellipse de Kepler, loi des aires et hodographe]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-3-travail-energie-cinetique-energie-potentielle-energie-mecanique/travail-et-energie/ex5-bille-sur-une-sphere-angle-de-decollage|Exercice 5 — (*) Bille sur une sphère : angle de décollage]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-5-cinematique-et-dynamique-dans-des-referentiels-non-galileens/composition-du-mouvement-et-changement-de-referentiels/ex3-vitesse-et-acceleration-en-coordonnees-polaires|Exercice 3 — Vitesse et accélération en coordonnées polaires]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex9-derivee-d-un-vecteur-unitaire-tournant|Exercice 9 — Dérivée d'un vecteur unitaire tournant]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex2-mouvement-circulaire-en-base-polaire|Exercice 2 — Mouvement circulaire en base polaire]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex5-voiture-sur-une-bosse|Exercice 5 — Voiture sur une bosse]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex1-mouvement-a-2-dimensions|Exercice 1 — Mouvement à 2 dimensions]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex2-balle-de-golf-mouvement-de-projectile|Exercice 2 — Balle de golf (mouvement de projectile)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex5-le-poisson-archer-expert-en-balistique|Exercice 5 — Le poisson-archer, expert en balistique]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex8-mouvement-circulaire-en-base-cartesienne|Exercice 8 — Mouvement circulaire en base cartésienne]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex10-planeur-en-ascendance-trajectoire-helicoidale|Exercice 10 — Planeur en ascendance : trajectoire hélicoïdale]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex11-la-valve-du-velo-cycloide-d-une-roue-qui-roule|Exercice 11 — La valve du vélo : cycloïde d'une roue qui roule]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex12-equations-horaires-2d-ou-3d|Exercice 12 — (*) Équations horaires 2D ou 3D]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex4-mouvement-helicoidal-extension-en-3d|Exercice 4 — Mouvement hélicoïdal (extension en 3D)]] · [[physique/IPSA/ipsa-mecanique-point/Mini-Projet/application-a-la-propulsion-spatiale/mini-projet-phv111-conservation-de-la-quantite-de-mouvement-et-equation-de-tsiolkovski/ex2-seance-1-exploitation-de-la-chronophotographie-vitesses-forces-lois-de-newton|Exercice 2 — Séance 1 -- Exploitation de la chronophotographie : vitesses, forces, lois de Newton]]

