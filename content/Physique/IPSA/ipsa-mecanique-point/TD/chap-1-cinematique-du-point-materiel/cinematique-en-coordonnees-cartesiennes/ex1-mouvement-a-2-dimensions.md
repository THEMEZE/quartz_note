---
title: "Exercice 1 — Mouvement à 2 dimensions"
tags:
  - td
  - chap-1-cinematique-du-point-materiel
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/index|⬅ Retour]] · <a href="/pdfs/td1_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td1_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

### Exercice 1. Mouvement à 2 dimensions

*⭐ Indispensable · Difficulté ●●○○○ · ⏱ 35 min · Type : Cours actif / Application*

Un point matériel $M$ se déplace dans le plan $xOy$. Son vecteur position $\overrightarrow{OM}$
suit la loi horaire :
$$\overrightarrow{OM}(t) = a\,t\,\vec{u}_x - b\,t^2\,\vec{u}_y \qquad \text{avec } a,\, b \text{ constantes}.$$

> [!question]- 🪝 Accroche
> **Deux mouvements simples, une trajectoire courbe**
>
> *Durée de l'introduction : 3 à 5 min, avant de lire l'énoncé*
>
> *Une balle roule hors d'une table : pourquoi sa trajectoire est-elle courbe, alors qu'à l'horizontale rien ne la ralentit ni ne l'accélère, et qu'à la verticale elle tombe tout droit ? Peut-on **prédire la forme de la courbe** sans jamais la dessiner, uniquement à partir de deux formules simples ?*
>
> **Idée clé : principe d'indépendance des mouvements (Galilée).** On repère un point par ses **coordonnées**, et chaque coordonnée évolue comme un mouvement rectiligne indépendant des autres. Dans une base fixe, vitesse et accélération s'obtiennent en **dérivant composante par composante** :
> $$\vec v=\dot x\,\vec u_x+\dot y\,\vec u_y,\qquad \vec a=\ddot x\,\vec u_x+\ddot y\,\vec u_y.$$
> Trois réflexes à installer : (1) $x(t),y(t)$ sont les **équations horaires** (elles contiennent le temps), $y(x)$ est la **trajectoire** (elle ne le contient plus) ; (2) le vecteur vitesse est **toujours tangent à la trajectoire** ; (3) on contrôle un résultat par l'**analyse dimensionnelle**.


> [!abstract]- 🧠 À savoir avant
> **Vecteurs position, vitesse, accélération en coordonnées cartésiennes**
>
> En base cartésienne $(\vec{u}_x,\vec{u}_y)$ fixe, le vecteur position s'écrit $\overrightarrow{OM}(t) = x(t)\,\vec{u}_x + y(t)\,\vec{u}_y$.
> Les vecteurs vitesse et accélération s'obtiennent par dérivation temporelle directe des coordonnées, puisque la base est fixe :
> $$\vec{v}(t) = \frac{\mathrm{d}\overrightarrow{OM}}{\mathrm{d}t} = \dot x\,\vec{u}_x + \dot y\,\vec{u}_y, \qquad \vec{a}(t) = \frac{\mathrm{d}\vec v}{\mathrm{d}t} = \ddot x\,\vec{u}_x + \ddot y\,\vec{u}_y.$$
> Les normes se calculent par $\|\vec v\| = \sqrt{\dot x^2+\dot y^2}$ et $\|\vec a\| = \sqrt{\ddot x^2+\ddot y^2}$.


> [!info]- 🎯 Ce que tu sauras faire
> **Analyser un mouvement à partir de sa loi horaire**
>
> Savoir extraire équations horaires, équation de trajectoire, vecteurs vitesse et accélération à partir de $\overrightarrow{OM}(t)$, et savoir caractériser qualitativement le mouvement suivant chaque axe (uniforme, uniformément varié).


> [!tip]- 📖 Rappel de cours
> **Dimensions et analyse dimensionnelle**
>
> Pour vérifier l'homogénéité d'une loi horaire, chaque terme doit avoir la dimension d'une longueur. Si $t$ est en secondes, un coefficient multipliant $t$ à la puissance $n$ doit avoir la dimension $\mathrm{L}\cdot\mathrm{T}^{-n}$.


> [!note]- 🧮 Outils mathématiques
> **Dérivée d'une puissance**
>
> $\dfrac{\mathrm d}{\mathrm dt}\,t^n=n\,t^{n-1}$, donc $(at)'=a$ et $(-bt^2)'=-2bt$. Chaque dérivation temporelle « retire » une puissance de $t$ et divise l'unité par une seconde.
>
> **Courbe paramétrée et élimination du paramètre**
>
> Le couple $(x(t),y(t))$ est une **courbe paramétrée** de paramètre $t$. Pour obtenir $y(x)$ : isoler $t=x/a$ dans $x(t)$, puis substituer dans $y(t)$. Le vecteur $(\dot x,\dot y)$ est le **vecteur tangent** à la courbe, et sa pente est $\dfrac{\mathrm dy}{\mathrm dx}=\dfrac{\dot y}{\dot x}$ (dérivée d'une fonction composée).
>
> **Norme euclidienne (Pythagore) et analyse dimensionnelle**
>
> $\|\vec v\|=\sqrt{\dot x^2+\dot y^2}$. Pour retrouver l'unité d'un coefficient, on écrit que chaque terme d'une somme a la même dimension : $[at]=\mathrm L\Rightarrow[a]=\mathrm{L\,T^{-1}}$.


**q1.** Équations horaires et trajectoire de $M$.


(a) Quelles sont les dimensions des constantes $a$ et $b$ ?

(b) Donner l'expression des équations horaires $x(t)$ et $y(t)$ de $M$.

(c) Déterminer l'équation de la trajectoire $y(x)$ de $M$. De quelle courbe s'agit-il ?

(d) Représenter graphiquement la trajectoire de $M$, en prenant $a = 4\times10^{-2}$ S.I. et $b = 8\times10^{-2}$ S.I.

(e) Préciser sur le graphique la position de $M$ aux instants $t_0=0$ s, $t_1=0{,}1$ s, $t_2=0{,}2$ s, $t_3=0{,}3$ s, $t_4=0{,}4$ s, $t_5=0{,}5$ s, $t_{10}=1$ s.

(f) Que peut-on dire du mouvement de $M$ suivant $Ox$ ? suivant $Oy$ ?

> [!tip]- 💡 Coup de pouce
> Pour la trajectoire, isolez $t$ dans $x(t)$ et substituez dans $y(t)$. Pour la nature du mouvement sur chaque axe, regardez si la coordonnée est linéaire ou quadratique en $t$.


**q2.** Vitesse et accélération de $M$.


(a) Rappeler l'expression du vecteur vitesse $\vec v$ et de la norme $\|\vec v\|$ en coordonnées cartésiennes, et les appliquer au cas présent.

(b) Rappeler l'expression du vecteur accélération $\vec a$ et de la norme $\|\vec a\|$ en coordonnées cartésiennes, et les appliquer au cas présent.

(c) Représenter sur le graphique la vitesse $\vec v$ et l'accélération $\vec a$ de $M$ à différents instants $t$ (choisir une échelle adéquate).

> [!tip]- 💡 Coup de pouce
> La base cartésienne étant fixe, il suffit de dériver composante par composante.


**q3.** Application : une mouette vole à une hauteur de 20 m au-dessus de la mer, en vol horizontal, à la vitesse de 36 km/h, lorsqu'elle laisse tomber un poisson.


(a) Faire un schéma en définissant un repère adapté.

(b) Calculer le temps nécessaire au poisson pour atteindre la surface de l'eau.

(c) Déterminer l'équation de la trajectoire.

> [!tip]- 💡 Coup de pouce
> Le poisson a, à l'instant où il est lâché, la même vitesse horizontale que la mouette et une vitesse verticale nulle : c'est un cas particulier du mouvement étudié en question 1, avec $a=v_0$ et $2b=g$.


**q4.** (*) Entraînement : refaire l'exercice pour $a=0$ et commenter.

> [!tip]- 💡 Coup de pouce
> Que devient $x(t)$ si $a=0$ ? Quelle est alors la trajectoire géométrique du point ?


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex2-balle-de-golf-mouvement-de-projectile|Exercice 2 — Balle de golf (mouvement de projectile)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex5-le-poisson-archer-expert-en-balistique|Exercice 5 — Le poisson-archer, expert en balistique]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex8-mouvement-circulaire-en-base-cartesienne|Exercice 8 — Mouvement circulaire en base cartésienne]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex10-planeur-en-ascendance-trajectoire-helicoidale|Exercice 10 — Planeur en ascendance : trajectoire hélicoïdale]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex11-la-valve-du-velo-cycloide-d-une-roue-qui-roule|Exercice 11 — La valve du vélo : cycloïde d'une roue qui roule]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex12-equations-horaires-2d-ou-3d|Exercice 12 — (*) Équations horaires 2D ou 3D]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex2-mouvement-circulaire-en-base-polaire|Exercice 2 — Mouvement circulaire en base polaire]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex3-cardioide|Exercice 3 — Cardioïde]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex4-mouvement-helicoidal-extension-en-3d|Exercice 4 — Mouvement hélicoïdal (extension en 3D)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex5-perle-sur-une-tige-tournante|Exercice 5 — Perle sur une tige tournante]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex6-spirale-equiangulaire-trajectoire-d-approche-d-un-faucon|Exercice 6 — Spirale équiangulaire (trajectoire d'approche d'un faucon)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex7-courbe-de-poursuite-les-trois-drones|Exercice 7 — Courbe de poursuite : les trois drones]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex8-ellipse-de-kepler-loi-des-aires-et-hodographe|Exercice 8 — Ellipse de Kepler, loi des aires et hodographe]] · [[physique/IPSA/ipsa-mecanique-point/Mini-Projet/application-a-la-propulsion-spatiale/mini-projet-phv111-conservation-de-la-quantite-de-mouvement-et-equation-de-tsiolkovski/ex2-seance-1-exploitation-de-la-chronophotographie-vitesses-forces-lois-de-newton|Exercice 2 — Séance 1 -- Exploitation de la chronophotographie : vitesses, forces, lois de Newton]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex6-parabole-de-s-rete-et-tir-sur-une-pente|Exercice 6 — Parabole de sûreté et tir sur une pente]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex9-derivee-d-un-vecteur-unitaire-tournant|Exercice 9 — Dérivée d'un vecteur unitaire tournant]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex1-coordonnees-cartesiennes-et-polaires|Exercice 1 — Coordonnées cartésiennes et polaires]]

