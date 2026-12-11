---
title: "Exercice 1 — Coordonnées cartésiennes et polaires"
tags:
  - td
  - chap-1-cinematique-du-point-materiel
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/index|⬅ Retour]] · <a href="/pdfs/td2_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td2_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

### Exercice 1. Coordonnées cartésiennes et polaires

*⭐ Indispensable · Difficulté ●●○○○ · ⏱ 20 min · Type : Cours actif / Fondamental*

On se place dans un plan muni d'un repère cartésien $Oxy$. Un point $M$ du plan peut être repéré soit par
ses coordonnées cartésiennes $(x,y)$, soit par ses **coordonnées polaires** $(r,\theta)$ : $r=OM$ est la
distance de $M$ à l'origine et $\theta$ est l'angle orienté entre l'axe $Ox$ et le vecteur $\overrightarrow{OM}$.

> [!question]- 🪝 Accroche
> **Quel système de coordonnées choisir ?**
>
> *Durée de l'introduction : 3 à 5 min, avant de lire l'énoncé*
>
> *Pour décrire un cercle de rayon 2, on écrit $x^2+y^2=4$ : c'est une équation à résoudre. Mais un radar, lui, repère un avion par sa **distance** et son **direction**, pas par « tant de kilomètres vers l'est et tant vers le nord ». Peut-on décrire ce même cercle en **quatre caractères** ? Et une droite passant par l'origine ?*
>
> **Idée clé : on choisit les coordonnées adaptées à la symétrie du problème.** Un point se repère par $(x,y)$ ou par $(r,\theta)$ avec
> $$x=r\cos\theta,\qquad y=r\sin\theta,\qquad r=\sqrt{x^2+y^2}.$$
> Pour un problème à symétrie de rotation autour de $O$, $r$ et $\theta$ sont plus naturels : un **cercle centré en $O$** est « $r=$ cte » et une **demi-droite issue de $O$** est « $\theta=$ cte ». C'est ce qui rendra le mouvement circulaire presque trivial dès l'exercice suivant.


> [!abstract]- 🧠 À savoir avant
> **Trigonométrie du cercle**
>
> Pour un point du cercle trigonométrique d'angle $\theta$, l'abscisse est $\cos\theta$ et l'ordonnée est $\sin\theta$. Théorème de Pythagore : $\cos^2\theta+\sin^2\theta=1$. Les angles sont définis modulo $2\pi$.


> [!info]- 🎯 Ce que tu sauras faire
> **Passer d'un système de coordonnées à l'autre**
>
> Savoir écrire sans hésiter les formules de passage cartésien $\leftrightarrow$ polaire, traduire l'équation d'une courbe dans l'autre système, et **choisir le système adapté** à la symétrie du problème.


> [!tip]- 📖 Rappel de cours
> **Coordonnées polaires**
>
> $$x=r\cos\theta,\qquad y=r\sin\theta,\qquad r=\sqrt{x^2+y^2}.$$
> L'angle se déduit de $\cos\theta=x/r$ et $\sin\theta=y/r$ (et non du seul $\tan\theta=y/x$, qui ne distingue pas $\theta$ de $\theta+\pi$). L'origine $O$ ($r=0$) n'a pas d'angle défini.


> [!note]- 🧮 Outils mathématiques
> **Pythagore et projections**
>
> Le triangle rectangle de côtés $x$, $y$ et d'hypoténuse $r$ donne $r^2=x^2+y^2$, $\cos\theta=x/r$, $\sin\theta=y/r$. Passer de $(r,\theta)$ à $(x,y)$ revient à **projeter** sur les axes.
>
> **Réciproque de la tangente et quadrant**
>
> $\tan\theta=y/x$ se réécrit $\theta=\arctan(y/x)$ **seulement si** $x>0$. Pour les autres quadrants : $\theta=\arctan(y/x)+\pi$ si $x<0$. Les calculatrices et logiciels proposent la fonction $\operatorname{atan2}(y,x)$ qui gère automatiquement ce cas.
>
> **Périodicité et valeurs remarquables**
>
> $\theta$ est défini modulo $2\pi$. À connaître : $\cos$ et $\sin$ en $0,\ \tfrac\pi6,\ \tfrac\pi4,\ \tfrac\pi3,\ \tfrac\pi2$. Conversion $\pi/6$ rad $=30^\circ$.
>
> **Équation d'une droite par l'origine**
>
> $y=mx$ avec $m=\tan\theta_0$ : en polaire, $\tan\theta=\tan\theta_0$ soit $\theta=\theta_0\ [\pi]$. La pente est la tangente de l'angle.
>
> **Nombres complexes : module et argument**
>
> Avec $z=x+iy=r\,e^{i\theta}$, on a $r=|z|$ et $\theta=\arg z$ : les coordonnées polaires sont la forme trigonométrique d'un complexe. Un cercle centré en $O$ est $|z|=R$.


**q1.** (a) Rappeler les formules de passage entre coordonnées cartésiennes et coordonnées polaires.

> [!tip]- 💡 Coup de pouce
> Faites un schéma : le point $M$, ses projections sur $Ox$ et $Oy$, et le triangle rectangle de côtés $x$ et $y$.


**q2.** - [(b)] Une courbe a pour équation cartésienne $x^2+y^2=4$. De quelle courbe s'agit-il ? Quelle est son équation en coordonnées polaires ?
- [(c)] Une courbe a pour équation cartésienne $x=y$. De quelle courbe s'agit-il ? Quelle est son équation en coordonnées polaires ?

> [!tip]- 💡 Coup de pouce
> Remplacez $x$ et $y$ par $r\cos\theta$ et $r\sin\theta$ et simplifiez. Pour (c), que se passe-t-il quand $r=0$ ?


**q3.** (d) En coordonnées polaires, $M$ a pour équations horaires $r(t)=3$ et $\theta(t)=\dfrac\pi6\,t$ (unités S.I.). Quelle est sa trajectoire ? Déterminer les équations horaires de $M$ en coordonnées cartésiennes.

> [!tip]- 💡 Coup de pouce
> $r$ est constant : quelle courbe obtient-on ? Reportez ensuite $r$ et $\theta(t)$ dans $x=r\cos\theta$ et $y=r\sin\theta$.


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex1-mouvement-a-2-dimensions|Exercice 1 — Mouvement à 2 dimensions]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex5-le-poisson-archer-expert-en-balistique|Exercice 5 — Le poisson-archer, expert en balistique]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex6-parabole-de-s-rete-et-tir-sur-une-pente|Exercice 6 — Parabole de sûreté et tir sur une pente]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex9-derivee-d-un-vecteur-unitaire-tournant|Exercice 9 — Dérivée d'un vecteur unitaire tournant]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex10-planeur-en-ascendance-trajectoire-helicoidale|Exercice 10 — Planeur en ascendance : trajectoire hélicoïdale]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex11-la-valve-du-velo-cycloide-d-une-roue-qui-roule|Exercice 11 — La valve du vélo : cycloïde d'une roue qui roule]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex3-cardioide|Exercice 3 — Cardioïde]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex5-perle-sur-une-tige-tournante|Exercice 5 — Perle sur une tige tournante]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex6-spirale-equiangulaire-trajectoire-d-approche-d-un-faucon|Exercice 6 — Spirale équiangulaire (trajectoire d'approche d'un faucon)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex7-courbe-de-poursuite-les-trois-drones|Exercice 7 — Courbe de poursuite : les trois drones]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex8-ellipse-de-kepler-loi-des-aires-et-hodographe|Exercice 8 — Ellipse de Kepler, loi des aires et hodographe]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-3-travail-energie-cinetique-energie-potentielle-energie-mecanique/travail-et-energie/ex5-bille-sur-une-sphere-angle-de-decollage|Exercice 5 — (*) Bille sur une sphère : angle de décollage]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-5-cinematique-et-dynamique-dans-des-referentiels-non-galileens/composition-du-mouvement-et-changement-de-referentiels/ex3-vitesse-et-acceleration-en-coordonnees-polaires|Exercice 3 — Vitesse et accélération en coordonnées polaires]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex2-mouvement-circulaire-en-base-polaire|Exercice 2 — Mouvement circulaire en base polaire]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex5-voiture-sur-une-bosse|Exercice 5 — Voiture sur une bosse]]

