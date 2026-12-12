---
title: "Exercice 1 — Coordonnées cartésiennes et polaires"
tags:
  - td
  - chap-1-cinematique-du-point-materiel
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/index|⬅ Retour]] · <a href="/pdfs/td2_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td2_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td2_PhV111_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td2_PhV111_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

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


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Rendre les coordonnées polaires familières avant la cinématique**
>
> Exercice court, à faire en début de séance : il installe l'idée qu'un cercle centré en $O$ est « $r=$ cte » et qu'une demi-droite issue de $O$ est « $\theta=$ cte ». La question (d) prépare l'exercice 2 : un mouvement circulaire uniforme est simplement $r=$ cte et $\theta=\omega t$.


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


> [!success]- ✅ Correction
> $x=r\cos\theta$, $y=r\sin\theta$ ; $r=\sqrt{x^2+y^2}$, $\cos\theta=x/r$, $\sin\theta=y/r$ (soit $\tan\theta=y/x$ avec une discussion sur le quadrant).


> [!example]- 📝 Solution détaillée
> **(a) Polaire vers cartésien**
>
> Dans le triangle rectangle formé par $O$, la projection de $M$ sur $Ox$ et $M$, l'hypoténuse vaut $r$ et l'angle en $O$ vaut $\theta$ :
> $$\boxed{x=r\cos\theta,\qquad y=r\sin\theta}.$$
>
> **(a) Cartésien vers polaire**
>
> Par Pythagore, puis en divisant :
> $$\boxed{r=\sqrt{x^2+y^2}},\qquad \cos\theta=\frac xr,\qquad \sin\theta=\frac yr,\qquad \tan\theta=\frac yx\ (x\neq0).$$
> Pour déterminer $\theta$, on regarde le signe de $x$ et de $y$ (quadrant). Exemple : $M(-1,1)$ a pour coordonnées polaires $r=\sqrt2$ et $\theta=3\pi/4$, alors que $\arctan(-1)=-\pi/4$. Pour $M=O$, $r=0$ et $\theta$ est indéterminé.


**q2.** - [(b)] Une courbe a pour équation cartésienne $x^2+y^2=4$. De quelle courbe s'agit-il ? Quelle est son équation en coordonnées polaires ?
- [(c)] Une courbe a pour équation cartésienne $x=y$. De quelle courbe s'agit-il ? Quelle est son équation en coordonnées polaires ?

> [!tip]- 💡 Coup de pouce
> Remplacez $x$ et $y$ par $r\cos\theta$ et $r\sin\theta$ et simplifiez. Pour (c), que se passe-t-il quand $r=0$ ?


> [!success]- ✅ Correction
> (b) Cercle de centre $O$ et de rayon $2$ : $r=2$. (c) Droite passant par $O$, de pente $1$ : $\theta=\pi/4\ [\pi]$.


> [!example]- 📝 Solution détaillée
> **(b) Cercle**
>
> $x^2+y^2=r^2(\cos^2\theta+\sin^2\theta)=r^2$, donc l'équation devient $r^2=4$, soit $\boxed{r=2}$ (avec $r\geq0$), $\theta$ quelconque. C'est un **cercle de centre $O$ et de rayon $2$**.
>
> **(c) Droite**
>
> $x=y\iff r\cos\theta=r\sin\theta\iff r(\cos\theta-\sin\theta)=0$. Soit $r=0$ (l'origine, qui appartient à la droite), soit $\tan\theta=1$, c'est-à-dire
> $$\boxed{\theta=\frac\pi4\ [\pi]}.$$
> C'est la **droite passant par $O$ de pente $1$**, première bissectrice des axes : la demi-droite $\theta=\pi/4$ ($r>0$) dans le premier quadrant, et la demi-droite $\theta=5\pi/4$ ($r>0$) dans le troisième. On peut aussi écrire $\theta=\pi/4$ en autorisant $r<0$.
>
> **Bilan comparatif**
>
> Le cercle centré en $O$ est « $r=$ constante » ($\theta$ libre) ; la droite passant par $O$ est « $\theta=$ constante » ($r$ libre). Les rôles sont symétriques.


**q3.** (d) En coordonnées polaires, $M$ a pour équations horaires $r(t)=3$ et $\theta(t)=\dfrac\pi6\,t$ (unités S.I.). Quelle est sa trajectoire ? Déterminer les équations horaires de $M$ en coordonnées cartésiennes.

> [!tip]- 💡 Coup de pouce
> $r$ est constant : quelle courbe obtient-on ? Reportez ensuite $r$ et $\theta(t)$ dans $x=r\cos\theta$ et $y=r\sin\theta$.


> [!success]- ✅ Correction
> Cercle de centre $O$ et de rayon $3$ m, parcouru à vitesse angulaire constante $\omega=\pi/6$ rad/s (période $12$ s). $x(t)=3\cos(\pi t/6)$ et $y(t)=3\sin(\pi t/6)$.


> [!example]- 📝 Solution détaillée
> **(d) Trajectoire**
>
> La distance à l'origine reste égale à $3$ m : la trajectoire est le **cercle de centre $O$ et de rayon $3$ m**. L'angle $\theta(t)=\frac\pi6 t$ croît linéairement : le cercle est parcouru à vitesse angulaire constante $\omega=\pi/6$ rad/s, dans le sens trigonométrique, avec la période $T=2\pi/\omega=12$ s.
>
> **(d) Équations horaires cartésiennes**
>
> $$\boxed{x(t)=3\cos\!\left(\frac{\pi t}{6}\right)},\qquad \boxed{y(t)=3\sin\!\left(\frac{\pi t}{6}\right)}.$$
> Vérification : $x^2+y^2=9$. Quelques positions : $t=0$ en $(3,0)$ ; $t=3$ s en $(0,3)$ ; $t=6$ s en $(-3,0)$ ; $t=12$ s de retour en $(3,0)$. On retrouve exactement la structure de l'exercice du TD1 sur le mouvement circulaire en base cartésienne, mais écrite ici en deux lignes en polaire : $r=3$, $\theta=\omega t$.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Mathématiques**
>
> Nombres complexes (module, argument), changement de variables dans une intégrale double ($\mathrm dA=r\,\mathrm dr\,\mathrm d\theta$), équations de courbes.
>
> **Navigation et géographie**
>
> Un pilote ou un marin repère une position par son **cap** (angle) et sa **distance** : c'est un système polaire. La latitude et la longitude sont l'analogue sur la sphère.
>
> **Radar, sonar, robotique**
>
> Un radar mesure naturellement une distance et un angle de visée ; un robot aspirateur à capteur laser mesure son environnement en polaire avant de le convertir en carte cartésienne.
>
> **Électromagnétisme**
>
> Le champ d'un fil rectiligne infini a une symétrie de rotation autour du fil : il ne dépend que de la distance $r$ au fil. Même idée : on choisit le système de coordonnées qui épouse la symétrie.


> [!warning]- 🪤 Écueils classiques
> **Utiliser $\theta=\arctan(y/x)$ sans regarder le quadrant**
>
> La fonction $\arctan$ renvoie un angle dans $]-\pi/2,\pi/2[$. Pour $M(-1,1)$, $\arctan(-1)=-\pi/4$ alors que $\theta=3\pi/4$ : il faut ajouter $\pi$ quand $x<0$.
>
> **Croire que $x=y$ impose $\theta=\pi/4$ pour tout point**
>
> La droite $x=y$ contient aussi les points du troisième quadrant ($\theta=5\pi/4$ avec $r>0$). On écrit donc $\theta=\pi/4\ [\pi]$, ou $\theta=\pi/4$ avec $r$ de signe quelconque.


> [!tip]- 🎙️ Conseils d'animation
> **Faire deviner avant de calculer**
>
> Pour (b) et (c), demander d'abord « quelle quantité reste constante sur la courbe ? » : la distance à $O$ pour le cercle, l'angle pour la droite passant par $O$. L'équation polaire se lit alors sans calcul.


> [!success]- 🏁 Bilan pédagogique
> **Un cercle : $r=$ cte. Une droite par $O$ : $\theta=$ cte.**
>
> Les formules $x=r\cos\theta$, $y=r\sin\theta$, $r=\sqrt{x^2+y^2}$ permettent de passer d'un système à l'autre. Une courbe simple dans un système peut être compliquée dans l'autre : on choisit les coordonnées polaires quand le problème a une symétrie de rotation autour d'un point. Un mouvement circulaire uniforme s'écrit $r=R$, $\theta=\omega t$.


> [!question]- 🔭 Aller plus loin — Licence : Autres courbes en polaire
> Tracer les courbes d'équation polaire $r=\theta$ (spirale d'Archimède), $r=2\cos\theta$ (que représente-t-elle en cartésien ? multiplier par $r$ : $x^2+y^2=2x$, un cercle de centre $(1,0)$ passant par $O$) et $r=a(1+\cos\theta)$ (cardioïde, exercice 3).


> [!question]- 🔭 Aller plus loin — Master : Élément d'aire et intégrales en polaire
> L'élément d'aire en polaire est $\mathrm dA=r\,\mathrm dr\,\mathrm d\theta$ (le facteur $r$ est le jacobien du changement de variables). L'aire d'un disque de rayon $R$ se calcule en une ligne : $\displaystyle\int_0^{2\pi}\!\!\int_0^R r\,\mathrm dr\,\mathrm d\theta=\pi R^2$. Refaire le calcul en cartésien et constater la différence de difficulté.


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex1-mouvement-a-2-dimensions|Exercice 1 — Mouvement à 2 dimensions]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex5-le-poisson-archer-expert-en-balistique|Exercice 5 — Le poisson-archer, expert en balistique]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex6-parabole-de-s-rete-et-tir-sur-une-pente|Exercice 6 — Parabole de sûreté et tir sur une pente]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex9-derivee-d-un-vecteur-unitaire-tournant|Exercice 9 — Dérivée d'un vecteur unitaire tournant]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex10-planeur-en-ascendance-trajectoire-helicoidale|Exercice 10 — Planeur en ascendance : trajectoire hélicoïdale]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex11-la-valve-du-velo-cycloide-d-une-roue-qui-roule|Exercice 11 — La valve du vélo : cycloïde d'une roue qui roule]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex3-cardioide|Exercice 3 — Cardioïde]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex5-perle-sur-une-tige-tournante|Exercice 5 — Perle sur une tige tournante]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex6-spirale-equiangulaire-trajectoire-d-approche-d-un-faucon|Exercice 6 — Spirale équiangulaire (trajectoire d'approche d'un faucon)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex7-courbe-de-poursuite-les-trois-drones|Exercice 7 — Courbe de poursuite : les trois drones]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex8-ellipse-de-kepler-loi-des-aires-et-hodographe|Exercice 8 — Ellipse de Kepler, loi des aires et hodographe]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-3-travail-energie-cinetique-energie-potentielle-energie-mecanique/travail-et-energie/ex5-bille-sur-une-sphere-angle-de-decollage|Exercice 5 — (*) Bille sur une sphère : angle de décollage]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-5-cinematique-et-dynamique-dans-des-referentiels-non-galileens/composition-du-mouvement-et-changement-de-referentiels/ex3-vitesse-et-acceleration-en-coordonnees-polaires|Exercice 3 — Vitesse et accélération en coordonnées polaires]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex2-mouvement-circulaire-en-base-polaire|Exercice 2 — Mouvement circulaire en base polaire]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex5-voiture-sur-une-bosse|Exercice 5 — Voiture sur une bosse]]

