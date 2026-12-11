---
title: "Cinématique en coordonnées cartésiennes"
tags:
  - td
  - chap-1-cinematique-du-point-materiel
---

[[physique/IPSA/ipsa-mecanique-point/index|⬅ Mécanique du point — IPSA]]

> [!info] ℹ️ Chap. 1 — Cinématique du point matériel
> Séance 1


<a href="/pdfs/td1_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td1_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

> [!question]- 🪝 Accroche
> **Une balle, une voiture, une valve de vélo : un seul outil ?**
>
> *Durée de l'introduction : 5 à 8 min, avant les exercices*
>
> *Comment **décrire avec les mêmes équations** une balle de golf lancée sur la Lune, deux voitures qui se rattrapent, un ballon qui rebondit, un planeur qui spirale et la valve de votre vélo ? Quels sont les **trois gestes mathématiques** qui permettent de tout faire : dériver, intégrer, éliminer le temps ?*
>
> **Idée clé : la cinématique, c'est trois outils.**
>
>
> - **Dériver** : de la position à la vitesse puis à l'accélération, $\vec v=\dfrac{\mathrm d\overrightarrow{OM}}{\mathrm dt}$ et $\vec a=\dfrac{\mathrm d\vec v}{\mathrm dt}$.
> - **Intégrer avec les conditions initiales** : de l'accélération à la vitesse puis à la position, $\vec v=\vec v_0+\int\vec a\,\mathrm dt$.
> - **Éliminer le temps** : de la loi horaire à l'équation de la trajectoire $y(x)$.
>
>
> Avec ces trois gestes, on traite tous les mouvements du TD : uniforme ($\vec a=\vec0$), accélération constante (projectile, voiture), circulaire ($\vec a=-\omega^2\vec r$), hélicoïdal (somme d'un circulaire et d'un uniforme), cycloïde. La suite du cours (dynamique) consistera à **déduire $\vec a$ des forces**, puis à appliquer ces trois gestes.

> [!abstract]- 🧠 À savoir avant
> **Dérivation et primitives usuelles**
>
> Dériver un polynôme, $\sin$, $\cos$, $\mathrm e^{at}$, une fonction composée ($\dfrac{\mathrm d}{\mathrm dt}f(\theta(t))=\dot\theta\,f'(\theta)$) ; retrouver une primitive avec une constante d'intégration fixée par une condition initiale. Notations : $\dot x=\dfrac{\mathrm dx}{\mathrm dt}$ et $\ddot x=\dfrac{\mathrm d^2x}{\mathrm dt^2}$.
>
> **Calcul vectoriel dans le plan et dans l'espace**
>
> Composantes d'un vecteur dans une base orthonormée $(\vec u_x,\vec u_y,\vec u_z)$, norme $\|\vec A\|=\sqrt{A_x^2+A_y^2+A_z^2}$, somme de vecteurs, produit scalaire $\vec A\cdot\vec B=A_xB_x+A_yB_y+A_zB_z$ (orthogonalité si nul), produit vectoriel (règle de la main droite). Un vecteur se dérive composante par composante **quand la base est fixe**.
>
> **Trigonométrie**
>
> Cercle trigonométrique, valeurs remarquables ($0,\ \pi/6,\ \pi/4,\ \pi/3,\ \pi/2$), $\cos^2+\sin^2=1$, formules d'addition et de duplication ($\sin2a=2\sin a\cos a$), formules de l'angle moitié ($1-\cos a=2\sin^2\dfrac a2$), décalages de $\pi/2$ et de $\pi$, passage radian $\leftrightarrow$ degré. Vérifier le mode de la calculatrice.
>
> **Équations algébriques**
>
> Résolution d'une équation du second degré (discriminant, deux racines, racine double), d'un système de deux équations à deux inconnues, élimination d'un paramètre entre deux relations (c'est ce qui donne une équation de trajectoire).
>
> **Fonctions et courbes**
>
> Allure de la droite, de la parabole, du cercle, de la sinusoïde. Lecture d'un graphe : pente $\leftrightarrow$ dérivée, aire sous la courbe $\leftrightarrow$ intégrale. Tracer une courbe point par point à partir d'un tableau de valeurs.
>
> **Unités, dimensions et chiffres significatifs**
>
> Unités du système international, analyse dimensionnelle ($[v]=\mathrm{L\,T^{-1}}$, $[a]=\mathrm{L\,T^{-2}}$), conversions ($1~\mathrm{km/h}=1/3{,}6~\mathrm{m/s}$), ordres de grandeur usuels, écriture scientifique, nombre de chiffres significatifs d'un résultat numérique.
>
> **Notions de référentiel, repère, trajectoire**
>
> Un **référentiel** est un solide de référence muni d'une horloge ; un **repère** est un système d'axes lié à ce référentiel. La trajectoire dépend du référentiel (elle est rectiligne dans le référentiel du wagon, parabolique dans celui du quai, pour un objet qui tombe).

> [!info]- 🎯 Ce que tu sauras faire
> **Décrire un mouvement : position, vitesse, accélération**
>
> Savoir écrire et dériver un vecteur position en coordonnées cartésiennes, en déduire $\vec v$ et $\vec a$, calculer leurs normes, et reconnaître la nature du mouvement (uniforme, uniformément varié, circulaire, hélicoïdal).
>
> **Établir des équations horaires par intégration**
>
> Savoir intégrer une accélération connue, fixer les constantes d'intégration grâce aux conditions initiales (position et vitesse à $t=0$), et obtenir ainsi $v(t)$ et $x(t)$. Cas centraux : accélération nulle, accélération constante, accélération centripète.
>
> **Étudier une trajectoire**
>
> Savoir éliminer le temps entre les équations horaires pour obtenir l'équation $y(x)$ de la trajectoire, la reconnaître (droite, parabole, cercle, hélice, cycloïde), la tracer, et placer sur le graphique les vecteurs vitesse et accélération.
>
> **Modéliser et résoudre un problème concret**
>
> Savoir traduire une situation (course, tir, rebond, freinage) en lois horaires, poser une condition de rencontre ou d'arrivée, résoudre l'équation obtenue, discuter les solutions physiquement acceptables, et passer d'un résultat littéral à une application numérique.
>
> **Valider et interpréter un résultat**
>
> Savoir vérifier l'homogénéité d'une formule, tester des cas limites, comparer à un ordre de grandeur, commenter un résultat (« la portée est $6$ fois plus grande sur la Lune », « la vitesse maximale vaut $2V$ au sommet de la roue »).
>
> **Compétences transversales**
>
> Faire un schéma propre avec repère et vecteurs, rédiger un raisonnement en étapes numérotées, manipuler les formules trigonométriques sans erreur de signe, utiliser Python pour tracer une trajectoire (ouverture).

> [!tip]- 📖 Rappel de cours
> **Vecteurs position, vitesse, accélération en cartésien**
>
> Dans un repère cartésien fixe $(O,\vec u_x,\vec u_y,\vec u_z)$ :
> $$\overrightarrow{OM}=x\,\vec u_x+y\,\vec u_y+z\,\vec u_z,\qquad\vec v=\frac{\mathrm d\overrightarrow{OM}}{\mathrm dt}=\dot x\,\vec u_x+\dot y\,\vec u_y+\dot z\,\vec u_z,\qquad\vec a=\frac{\mathrm d\vec v}{\mathrm dt}=\ddot x\,\vec u_x+\ddot y\,\vec u_y+\ddot z\,\vec u_z .$$
> Les normes sont $v=\sqrt{\dot x^2+\dot y^2+\dot z^2}$ et $a=\sqrt{\ddot x^2+\ddot y^2+\ddot z^2}$. Le vecteur vitesse est **tangent** à la trajectoire.
>
> **Intégration avec conditions initiales**
>
> Connaissant $\vec a(t)$, on a
> $$\vec v(t)=\vec v_0+\int_0^t\vec a(t')\,\mathrm dt',\qquad\overrightarrow{OM}(t)=\overrightarrow{OM}_0+\int_0^t\vec v(t')\,\mathrm dt'.$$
> Chaque intégration fait apparaître une constante, fixée par une condition initiale : sans conditions initiales, le mouvement n'est pas déterminé.
>
> **Trois mouvements de référence**
>
> **Mouvement rectiligne uniforme** ($\vec a=\vec0$) : $\overrightarrow{OM}=\overrightarrow{OM}_0+\vec v_0t$.
>
> **Accélération constante** ($\vec a=\vec a_0$) : $\vec v=\vec v_0+\vec a_0t$, $\overrightarrow{OM}=\overrightarrow{OM}_0+\vec v_0t+\tfrac12\vec a_0t^2$ ; la trajectoire est une **parabole** (ou une droite si $\vec v_0\parallel\vec a_0$). Cas du projectile : $\vec a_0=-g\,\vec u_z$.
>
> **Mouvement circulaire uniforme** ($x=R\cos\omega t$, $y=R\sin\omega t$) : $v=R\omega$ constante, $\vec a=-\omega^2\overrightarrow{OM}$, de norme $R\omega^2$, dirigée vers le centre.
>
> **Méthode d'étude d'un mouvement**
>
> (1) Faire un schéma, choisir le repère (origine, axes, sens) et l'origine des temps. (2) Écrire les équations horaires $x(t),y(t),z(t)$. (3) Éliminer $t$ pour obtenir la trajectoire. (4) Dériver pour obtenir $\vec v$ et $\vec a$, en calculer les normes. (5) Interpréter : nature du mouvement, instants et positions remarquables (vitesse nulle, vitesse extrémale, rencontre), cas limites. (6) Vérifier les dimensions et les ordres de grandeur.
>
> **Dérivée d'un vecteur unitaire tournant**
>
> Pour $\vec u=\cos\theta\,\vec\imath+\sin\theta\,\vec\jmath$ et $\vec v=-\sin\theta\,\vec\imath+\cos\theta\,\vec\jmath$ : $\dfrac{\mathrm d\vec u}{\mathrm d\theta}=\vec v$ et $\dfrac{\mathrm d\vec v}{\mathrm d\theta}=-\vec u$. Si $\theta$ dépend du temps, $\dfrac{\mathrm d\vec u}{\mathrm dt}=\dot\theta\,\vec v$ (dérivée composée).
>
> **Ordres de grandeur**
>
> $g\approx9{,}81~\mathrm{m\,s^{-2}}$ ; marche $\approx1~\mathrm{m/s}$ ; vélo $\approx5$--$10~\mathrm{m/s}$ ; voiture en ville $14~\mathrm{m/s}$ ($50$ km/h) ; autoroute $36~\mathrm{m/s}$ ($130$ km/h) ; son dans l'air $\approx340~\mathrm{m/s}$ ; accélération d'une voiture $\approx3$ à $5~\mathrm{m\,s^{-2}}$ ; freinage d'urgence $\approx7~\mathrm{m\,s^{-2}}$ ; temps de réaction d'un conducteur $\approx1~\mathrm{s}$.

> [!note]- 🧮 Outils mathématiques
> **Tableau de dérivées et de primitives**
>
> $(t^n)'=nt^{n-1}$, $(\sin\omega t)'=\omega\cos\omega t$, $(\cos\omega t)'=-\omega\sin\omega t$, $(\mathrm e^{at})'=a\,\mathrm e^{at}$ ; primitives : $\int t^n\,\mathrm dt=\dfrac{t^{n+1}}{n+1}$, $\int\cos\omega t\,\mathrm dt=\dfrac{\sin\omega t}{\omega}$, $\int\sin\omega t\,\mathrm dt=-\dfrac{\cos\omega t}\omega$.
>
> **Dérivée d'une fonction composée**
>
> $\dfrac{\mathrm d}{\mathrm dt}f(u(t))=u'(t)\,f'(u(t))$ : pour $\cos(2t^2)$, la dérivée est $-4t\sin(2t^2)$ ; pour $\vec u(\theta(t))$, $\dot{\vec u}=\dot\theta\,\dfrac{\mathrm d\vec u}{\mathrm d\theta}$.
>
> **Formules trigonométriques**
>
> $\cos^2a+\sin^2a=1$, $\sin2a=2\sin a\cos a$, $\cos2a=\cos^2a-\sin^2a$, $1-\cos a=2\sin^2\dfrac a2$, $\sin(a\pm b)=\sin a\cos b\pm\cos a\sin b$, $\sin(\pi-a)=\sin a$, $\dfrac1{\cos^2a}=1+\tan^2a$.
>
> **Équation du second degré**
>
> $At^2+Bt+C=0$ : $\Delta=B^2-4AC$, $t=\dfrac{-B\pm\sqrt\Delta}{2A}$ si $\Delta\ge0$. Somme des racines $-B/A$, produit $C/A$. Les racines sont des abscisses d'intersection de deux courbes.
>
> **Norme et produit scalaire**
>
> $\|\vec A\|^2=\vec A\cdot\vec A$, $\dfrac{\mathrm d\|\vec v\|^2}{\mathrm dt}=2\,\vec v\cdot\vec a$ : une vitesse de norme constante a une accélération orthogonale à la vitesse. Deux vecteurs sont orthogonaux si $\vec A\cdot\vec B=0$.
>
> **Développements limités d'ordre 1 et petits angles**
>
> Pour $\varepsilon\ll1$ : $\sin\varepsilon\approx\varepsilon$, $\cos\varepsilon\approx1$, $\sqrt{1+\varepsilon}\approx1+\varepsilon/2$, $(1+\varepsilon)^n\approx1+n\varepsilon$. Utiles pour étudier des cas limites et pour la dérivée géométrique d'un vecteur unitaire tournant.
>
> **Suites et séries géométriques**
>
> $\sum_{k=0}^{\infty}q^k=\dfrac1{1-q}$ pour $|q|<1$ : une somme infinie de durées positives peut être finie (balle qui rebondit).
>
> **Aire sous la courbe et intégrale**
>
> Un déplacement est l'aire algébrique sous la courbe $v(t)$ ; une variation de vitesse est l'aire sous la courbe $a(t)$. Aires de référence : rectangle, triangle, trapèze.


## Exercices

- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex1-mouvement-a-2-dimensions|Exercice 1 — Mouvement à 2 dimensions]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex2-balle-de-golf-mouvement-de-projectile|Exercice 2 — Balle de golf (mouvement de projectile)]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex3-course-automobile-rattrapage-de-deux-mobiles|Exercice 3 — Course automobile : rattrapage de deux mobiles]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex4-le-dilemme-du-feu-orange|Exercice 4 — Le dilemme du feu orange]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex5-le-poisson-archer-expert-en-balistique|Exercice 5 — Le poisson-archer, expert en balistique]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex6-parabole-de-s-rete-et-tir-sur-une-pente|Exercice 6 — Parabole de sûreté et tir sur une pente]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex7-balle-rebondissante-et-paradoxe-de-zenon|Exercice 7 — Balle rebondissante et paradoxe de Zénon]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex8-mouvement-circulaire-en-base-cartesienne|Exercice 8 — Mouvement circulaire en base cartésienne]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex9-derivee-d-un-vecteur-unitaire-tournant|Exercice 9 — Dérivée d'un vecteur unitaire tournant]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex10-planeur-en-ascendance-trajectoire-helicoidale|Exercice 10 — Planeur en ascendance : trajectoire hélicoïdale]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex11-la-valve-du-velo-cycloide-d-une-roue-qui-roule|Exercice 11 — La valve du vélo : cycloïde d'une roue qui roule]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex12-equations-horaires-2d-ou-3d|Exercice 12 — (*) Équations horaires 2D ou 3D]]
