---
title: "Exercice 8 — Mouvement circulaire en base cartésienne"
tags:
  - td
  - chap-1-cinematique-du-point-materiel
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/index|⬅ Retour]] · <a href="/pdfs/td1_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td1_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

### Exercice 8. Mouvement circulaire en base cartésienne

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 35 min · Type : Application*

Un point matériel $M$ se déplace dans un plan muni d'un repère cartésien $(O,\vec\imath,\vec\jmath)$.
Son rayon vecteur $\vec r$ s'écrit en fonction du temps :
$$\vec r(t) = R\cos(\omega t)\,\vec\imath + R\sin(\omega t)\,\vec\jmath \qquad \text{avec } R,\,\omega \text{ constantes}.$$

> [!question]- 🪝 Accroche
> **Accélérer sans aller plus vite**
>
> *Durée de l'introduction : 3 à 5 min, avant de lire l'énoncé*
>
> *Un manège tourne à vitesse constante. Vous sentez pourtant une « force » qui vous plaque vers l'extérieur. **Peut-on accélérer sans jamais aller plus vite ?** Et la Lune, qui tourne autour de la Terre à vitesse constante : est-elle ou non accélérée ?*
>
> **Idée clé : l'accélération change le vecteur vitesse, pas forcément sa norme.** La vitesse est un vecteur : si sa **direction** change, il y a accélération, même à norme constante. Pour un mouvement circulaire uniforme de rayon $R$ et de vitesse angulaire $\omega$ :
> $$\|\vec v\|=R\omega,\qquad \vec a=-\omega^2\,\vec r,\qquad \|\vec a\|=R\omega^2=\frac{v^2}{R}.$$
> L'accélération est **centripète** (dirigée vers le centre), perpendiculaire à $\vec v$ : elle ne fait que **courber** la trajectoire. Seule une composante **tangentielle** de l'accélération modifie la norme de la vitesse.


> [!abstract]- 🧠 À savoir avant
> **Dérivation en base cartésienne fixe**
>
> La base $(\vec\imath,\vec\jmath)$ étant fixe (indépendante du temps), la dérivation d'un vecteur exprimé dans cette base se fait composante par composante, sans terme supplémentaire lié à la rotation de la base elle-même — contrairement à ce qui se passera en base polaire, étudiée plus tard dans le cours.


> [!info]- 🎯 Ce que tu sauras faire
> **Retrouver le mouvement circulaire uniforme par le calcul cartésien**
>
> Savoir montrer, à partir des seules équations horaires cartésiennes, qu'un mouvement est circulaire et uniforme, et interpréter physiquement le fait que l'accélération puisse être non nulle alors que la norme de la vitesse est constante (accélération purement centripète).


> [!tip]- 📖 Rappel de cours
> **Identité trigonométrique fondamentale**
>
> Pour tout $\theta$, $\cos^2\theta + \sin^2\theta = 1$. C'est cette identité qui permet de retrouver l'équation d'un cercle à partir des équations horaires paramétriques, et de simplifier les normes de $\vec v$ et $\vec a$ dans cet exercice.


> [!note]- 🧮 Outils mathématiques
> **Identité fondamentale : $\cos^2\theta+\sin^2\theta=1$**
>
> Elle permet d'éliminer $t$ : $x^2+y^2=R^2$ (cercle), et de simplifier les normes : $\|\vec v\|^2=R^2\omega^2(\sin^2+\cos^2)=R^2\omega^2$.
>
> **Dérivées de $\cos(\omega t)$ et $\sin(\omega t)$ (dérivée composée)**
>
> $\dfrac{\mathrm d}{\mathrm dt}\cos(\omega t)=-\omega\sin(\omega t)$ et $\dfrac{\mathrm d}{\mathrm dt}\sin(\omega t)=\omega\cos(\omega t)$. Chaque dérivation multiplie par $\omega$ et fait « avancer » la phase de $\pi/2$ : $-\sin(\omega t)=\cos(\omega t+\tfrac\pi2)$.
>
> **Décalage de $\pi/2$ : $\cos(x+\tfrac\pi2)=-\sin x$ et $\sin(x+\tfrac\pi2)=\cos x$**
>
> Le vecteur $\vec v$ est le vecteur $\vec r$ tourné de $+90^\circ$ et multiplié par $\omega$ ; $\vec a$ est $\vec r$ tourné de $180^\circ$ (donc opposé) et multiplié par $\omega^2$.
>
> **Radian, période et vitesse angulaire**
>
> Un angle en radians vaut $\theta=\text{arc}/R$ ; un tour complet fait $2\pi$. D'où $\omega=2\pi/T=2\pi f$ et $v=R\omega$. Le radian est sans dimension, ce qui impose $[\omega]=\mathrm T^{-1}$.
>
> **Produit scalaire et orthogonalité**
>
> $\vec v\cdot\vec r=-R^2\omega\sin\cos+R^2\omega\sin\cos=0$ : la vitesse est perpendiculaire au rayon. Plus généralement, si $\|\vec v\|$ est constante, $\vec v\cdot\vec a=\tfrac12\dfrac{\mathrm d}{\mathrm dt}\|\vec v\|^2=0$.
>
> **Notation complexe (ouverture)**
>
> On peut écrire $x+iy=R\,e^{i\omega t}$. Dériver revient à multiplier par $i\omega$ (rotation de $90^\circ$ et facteur $\omega$) : on retrouve $\vec v$ et $\vec a=-\omega^2\vec r$ en une ligne.


**q1.** Équations horaires et trajectoire de $M$.


(a) Donner la dimension des constantes $R$ et $\omega$.

(b) Donner l'expression des équations horaires $x(t)$ et $y(t)$ de $M$.

(c) Déterminer l'équation de la trajectoire de $M$ (indication : calculer puis relier $x^2$ et $y^2$). De quelle courbe s'agit-il ?

(d) Représenter graphiquement la trajectoire de $M$, en prenant $R=4\times10^{-2}$ S.I. et $\omega=\pi/6$ S.I.

(e) Préciser sur le graphique la position de $M$ aux instants $t_0=0$ s, $t_1=1$ s, ..., $t_6=6$ s.

(f) Que peut-on dire du mouvement de $M$ ?

> [!tip]- 💡 Coup de pouce
> Utilisez $\cos^2+\sin^2=1$ pour éliminer $t$ entre $x(t)$ et $y(t)$.


**q2.** Vitesse et accélération de $M$.


(a) Déterminer l'expression du vecteur vitesse $\vec v$ de $M$ et de sa norme $\vert \vec v\vert$.

(b) Déterminer l'expression du vecteur accélération $\vec a$ de $M$ et de sa norme $\vert\vec a\vert$.

(c) Représenter sur le graphique la vitesse $\vec v$ et l'accélération $\vec a$ de $M$ aux instants $t_1$ et $t_3$ (échelle adéquate).

(d) En un point de la trajectoire, représenter la base cartésienne $(\vec u_x,\vec u_y)$ et faire apparaître les composantes de $\vec v$ et $\vec a$.

(e) Donner la définition d'un mouvement uniforme. Le mouvement de $M$ peut-il être uniforme si son accélération est non nulle ?

> [!tip]- 💡 Coup de pouce
> Dérivez composante par composante ; pour la norme, ressortez le facteur commun $R\omega$ (ou $R\omega^2$) avant d'utiliser $\cos^2+\sin^2=1$.


**q3.** Application : le mouvement de révolution de la Lune autour de la Terre s'accomplit en 28 jours sur une trajectoire assimilée à un cercle, parcourue de façon uniforme.


(a) Quelle est la vitesse angulaire du mouvement de révolution de la Lune ?

(b) Quelle serait la vitesse angulaire si soudainement la vitesse (linéaire) était réduite de moitié et si le rayon de l'orbite quadruplait ?

> [!tip]- 💡 Coup de pouce
> Utilisez $\omega = v/R$ (issu de $v=R\omega$, question 2a) pour la question (b).


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex1-mouvement-a-2-dimensions|Exercice 1 — Mouvement à 2 dimensions]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex2-balle-de-golf-mouvement-de-projectile|Exercice 2 — Balle de golf (mouvement de projectile)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex5-le-poisson-archer-expert-en-balistique|Exercice 5 — Le poisson-archer, expert en balistique]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex10-planeur-en-ascendance-trajectoire-helicoidale|Exercice 10 — Planeur en ascendance : trajectoire hélicoïdale]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex11-la-valve-du-velo-cycloide-d-une-roue-qui-roule|Exercice 11 — La valve du vélo : cycloïde d'une roue qui roule]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex12-equations-horaires-2d-ou-3d|Exercice 12 — (*) Équations horaires 2D ou 3D]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex2-mouvement-circulaire-en-base-polaire|Exercice 2 — Mouvement circulaire en base polaire]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex3-cardioide|Exercice 3 — Cardioïde]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex4-mouvement-helicoidal-extension-en-3d|Exercice 4 — Mouvement hélicoïdal (extension en 3D)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex5-perle-sur-une-tige-tournante|Exercice 5 — Perle sur une tige tournante]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex6-spirale-equiangulaire-trajectoire-d-approche-d-un-faucon|Exercice 6 — Spirale équiangulaire (trajectoire d'approche d'un faucon)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex7-courbe-de-poursuite-les-trois-drones|Exercice 7 — Courbe de poursuite : les trois drones]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex8-ellipse-de-kepler-loi-des-aires-et-hodographe|Exercice 8 — Ellipse de Kepler, loi des aires et hodographe]] · [[physique/IPSA/ipsa-mecanique-point/Mini-Projet/application-a-la-propulsion-spatiale/mini-projet-phv111-conservation-de-la-quantite-de-mouvement-et-equation-de-tsiolkovski/ex2-seance-1-exploitation-de-la-chronophotographie-vitesses-forces-lois-de-newton|Exercice 2 — Séance 1 -- Exploitation de la chronophotographie : vitesses, forces, lois de Newton]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex8-pendule-conique|Exercice 8 — Pendule conique]]

