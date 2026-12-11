---
title: "Exercice 2 — Balle de golf (mouvement de projectile)"
tags:
  - td
  - chap-1-cinematique-du-point-materiel
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/index|⬅ Retour]] · <a href="/pdfs/td1_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td1_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

### Exercice 2. Balle de golf (mouvement de projectile)

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 35 min · Type : Application*

On se place dans le référentiel terrestre, supposé galiléen, d'intensité de pesanteur $g=9{,}81$ S.I.,
muni d'un repère cartésien $Oxz$ (le mouvement se faisant dans le plan vertical, $y(t)=0$ à tout instant).
Les équations horaires d'une balle de golf lancée à $t=0$ avec la vitesse initiale $\vec v_0$ faisant un
angle $\alpha$ avec l'horizontale sont :
$$x(t) = v_0\cos(\alpha)\,t, \qquad y(t)=0, \qquad z(t) = -\frac{1}{2}g\,t^2 + v_0\sin(\alpha)\,t.$$

> [!question]- 🪝 Accroche
> **Pourquoi frappe-t-on une balle de golf à 45° (ou pas) ?**
>
> *Durée de l'introduction : 5 min, avant de lire l'énoncé*
>
> *Sur la Lune, en 1971, un astronaute a frappé une balle de golf. Sans refaire aucun calcul de trajectoire, saurez-vous dire **combien de fois plus loin** elle ira que sur Terre ? Et pourquoi existe-t-il **deux angles** de tir pour atteindre le même trou ?*
>
> **Idée clé : accélération constante non colinéaire à la vitesse initiale.** Avec $\vec a=-g\,\vec u_z$ constante, on intègre deux fois en tenant compte des **conditions initiales** :
> $$\vec v(t)=\int_0^t \vec a\,\mathrm dt'+\vec v_0,\qquad \overrightarrow{OM}(t)=\int_0^t \vec v\,\mathrm dt'+\overrightarrow{OM}_0 .$$
> Conséquences : la composante **perpendiculaire** à $\vec a$ ($v_x$) est constante ; la composante **parallèle** à $\vec a$ ($v_z$) varie linéairement ; la trajectoire est une parabole. Les deux grandeurs utiles du tir (flèche et portée) sont **proportionnelles à $1/g$** : c'est ce qui permet de répondre à la question lunaire sans calcul.


> [!abstract]- 🧠 À savoir avant
> **Mouvement de chute libre avec vitesse initiale**
>
> Un projectile soumis uniquement à la pesanteur (on néglige les frottements de l'air) subit une accélération constante $\vec a = -g\,\vec u_z$. Ses équations horaires s'obtiennent par double intégration de $\vec a$, en tenant compte des conditions initiales de position et de vitesse. C'est l'exercice précédent (TD1, ex.1), avec ici une vitesse initiale non nulle et inclinée.


> [!info]- 🎯 Ce que tu sauras faire
> **Étudier complètement un mouvement de projectile**
>
> Savoir déterminer l'équation de trajectoire, la portée et la flèche d'un tir, discuter l'angle optimal, et transposer un résultat d'un champ de pesanteur à un autre (application lunaire).


> [!tip]- 📖 Rappel de cours
> **Portée et flèche d'un tir parabolique**
>
> Pour un tir sans frottement lancé depuis le sol ($z(0)=0$) avec une vitesse $v_0$ à l'angle $\alpha$ dans un champ de pesanteur uniforme $g$, on retiendra les résultats génériques :
> $$h_{max} = \frac{v_0^2\sin^2\alpha}{2g} \quad(\text{flèche}), \qquad d = \frac{v_0^2\sin(2\alpha)}{g} \quad(\text{portée}).$$
> Ces deux grandeurs sont proportionnelles à $1/g$ à $v_0$ et $\alpha$ fixés : un même tir va environ 6 fois plus loin sur la Lune que sur Terre.


> [!note]- 🧮 Outils mathématiques
> **Formule de duplication : $\sin(2x)=2\sin x\cos x$**
>
> Elle transforme le produit $v_0^2\sin\alpha\cos\alpha/g$ en $\dfrac{v_0^2\sin(2\alpha)}{g}$ et rend la portée maximale visible d'un coup d'œil : $\sin(2\alpha)\le1$, avec égalité pour $2\alpha=\pi/2$, soit $\alpha=45^\circ$.
>
> **Symétries du sinus : $\sin(\pi-x)=\sin x$ et $\sin(\pi/2-x)=\cos x$**
>
> Pour $\alpha'=\pi/2-\alpha$ : $\sin(2\alpha')=\sin(\pi-2\alpha)=\sin(2\alpha)$. **Deux angles complémentaires donnent la même portée** : tir tendu et tir en cloche. Sur le cercle trigonométrique, $x$ et $\pi-x$ ont le même sinus (symétrie par rapport à l'axe vertical).
>
> **Relations entre $\sin$, $\cos$, $\tan$**
>
> $\tan\alpha=\dfrac{\sin\alpha}{\cos\alpha}$ et $\dfrac1{\cos^2\alpha}=1+\tan^2\alpha$. On peut donc écrire la trajectoire sous la forme $z=x\tan\alpha-\dfrac{g\,(1+\tan^2\alpha)}{2v_0^2}\,x^2$, pratique pour chercher les angles qui atteignent un point donné (équation du second degré en $\tan\alpha$).
>
> **L'intégrale comme opération inverse de la dérivation**
>
> Définition : $\displaystyle\int_0^t f(t')\,\mathrm dt'=F(t)-F(0)$ où $F'=f$ ; géométriquement, c'est l'**aire algébrique sous la courbe** de $f$. Ici : l'aire sous la courbe $a(t)=-g$ donne $v_z(t)-v_z(0)=-gt$, puis l'aire sous $v_z(t)$ donne $z(t)$. La **constante d'intégration** est fixée par la condition initiale.
>
> **Factorisation et racines d'un polynôme**
>
> $z(t)=t\left(v_0\sin\alpha-\tfrac12 gt\right)=0$ : un produit est nul si un de ses facteurs l'est, d'où les deux instants $t=0$ (lancer) et $t_d=2v_0\sin\alpha/g$ (retombée).


**q1.** - [(a)] Déterminer l'équation de la trajectoire de la balle et la représenter sur un graphique.
- [(b)] Déterminer l'expression du vecteur vitesse $\vec v$ de la balle. Représenter $\vec v_0$ et l'angle $\alpha$ sur le graphique.
- [(c)] Comment évolue la vitesse suivant $Ox$ ? suivant $Oz$ ?

> [!tip]- 💡 Coup de pouce
> Isolez $t$ dans $x(t)$ et reportez dans $z(t)$, comme dans l'exercice précédent.


**q2.** - [(d)] Donner l'expression de l'altitude maximale $h$ atteinte par la balle (la flèche) et de la portée horizontale $d$ du tir.
- [(e)] Pour quelle valeur de $\alpha$ la portée est-elle maximale ?
- [(f)] Montrer qu'une même portée peut être atteinte pour deux valeurs différentes de $\alpha$.

> [!tip]- 💡 Coup de pouce
> La flèche est atteinte quand $v_z=0$ ; la portée correspond au second instant où $z=0$ (l'autre que $t=0$).


**q3.** - [(g)] Une balle de golf tapée avec une vitesse oblique retombe à une distance $d_T=340$ m du joueur, sur Terre. À quelle distance $d_L$ du joueur retomberait une balle tapée dans les mêmes conditions de lancement, mais sur la Lune, où $g_L=1{,}6$ m/s² ?

> [!tip]- 💡 Coup de pouce
> "Mêmes conditions de lancement" signifie même $v_0$ et même $\alpha$. Utilisez l'expression de la portée $d=v_0^2\sin(2\alpha)/g$ pour comparer directement les deux situations sans recalculer $v_0$ ni $\alpha$.


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex1-mouvement-a-2-dimensions|Exercice 1 — Mouvement à 2 dimensions]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex5-le-poisson-archer-expert-en-balistique|Exercice 5 — Le poisson-archer, expert en balistique]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex8-mouvement-circulaire-en-base-cartesienne|Exercice 8 — Mouvement circulaire en base cartésienne]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex10-planeur-en-ascendance-trajectoire-helicoidale|Exercice 10 — Planeur en ascendance : trajectoire hélicoïdale]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex11-la-valve-du-velo-cycloide-d-une-roue-qui-roule|Exercice 11 — La valve du vélo : cycloïde d'une roue qui roule]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex12-equations-horaires-2d-ou-3d|Exercice 12 — (*) Équations horaires 2D ou 3D]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex2-mouvement-circulaire-en-base-polaire|Exercice 2 — Mouvement circulaire en base polaire]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex3-cardioide|Exercice 3 — Cardioïde]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex4-mouvement-helicoidal-extension-en-3d|Exercice 4 — Mouvement hélicoïdal (extension en 3D)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex5-perle-sur-une-tige-tournante|Exercice 5 — Perle sur une tige tournante]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex6-spirale-equiangulaire-trajectoire-d-approche-d-un-faucon|Exercice 6 — Spirale équiangulaire (trajectoire d'approche d'un faucon)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex7-courbe-de-poursuite-les-trois-drones|Exercice 7 — Courbe de poursuite : les trois drones]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex8-ellipse-de-kepler-loi-des-aires-et-hodographe|Exercice 8 — Ellipse de Kepler, loi des aires et hodographe]] · [[physique/IPSA/ipsa-mecanique-point/Mini-Projet/application-a-la-propulsion-spatiale/mini-projet-phv111-conservation-de-la-quantite-de-mouvement-et-equation-de-tsiolkovski/ex2-seance-1-exploitation-de-la-chronophotographie-vitesses-forces-lois-de-newton|Exercice 2 — Séance 1 -- Exploitation de la chronophotographie : vitesses, forces, lois de Newton]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex6-parabole-de-s-rete-et-tir-sur-une-pente|Exercice 6 — Parabole de sûreté et tir sur une pente]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex7-balle-rebondissante-et-paradoxe-de-zenon|Exercice 7 — Balle rebondissante et paradoxe de Zénon]]

