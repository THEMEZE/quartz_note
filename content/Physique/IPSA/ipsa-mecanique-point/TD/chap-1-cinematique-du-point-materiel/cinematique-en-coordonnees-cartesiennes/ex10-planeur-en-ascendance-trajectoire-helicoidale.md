---
title: "Exercice 10 — Planeur en ascendance : trajectoire hélicoïdale"
tags:
  - td
  - chap-1-cinematique-du-point-materiel
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/index|⬅ Retour]] · <a href="/pdfs/td1_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td1_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

### Exercice 10. Planeur en ascendance : trajectoire hélicoïdale *(facultatif)*

*Difficulté ●●●○○ · ⏱ 45 min · Type : Application / Approfondissement*

Un planeur spirale dans une ascendance thermique. Dans le référentiel terrestre, supposé galiléen, muni d'un repère cartésien $Oxyz$ avec $Oz$ vertical ascendant, on modélise son mouvement par les équations horaires
$$x(t)=R\cos(\omega t),\qquad y(t)=R\sin(\omega t),\qquad z(t)=z_0+v_z\,t,$$
avec $R=50$ m, $\omega=0{,}20~\mathrm{rad\,s^{-1}}$, $v_z=1{,}5~\mathrm{m\,s^{-1}}$ (taux de montée) et $z_0=600$ m. Le planeur est assimilé à un point matériel $M$. On prendra $g=9{,}81~\mathrm{m\,s^{-2}}$.

> [!question]- 🪝 Accroche
> **Spirale ascendante : plus ou moins courbée qu'un cercle ?**
>
> *Durée de l'introduction : 5 min, avant de lire l'énoncé*
>
> *Un planeur monte en spirale dans un thermique : vu de dessus, il décrit un cercle de $50$ m de rayon. **Sa trajectoire réelle est-elle plus ou moins courbée** que ce cercle ? Sa vitesse est-elle plus grande que celle de la projection ? Et si on lâche un objet, où tombe-t-il ?*
>
> **Idée clé : composer un mouvement circulaire uniforme et un mouvement rectiligne uniforme.** Les composantes du vecteur vitesse sont $(-R\omega\sin\omega t,\ R\omega\cos\omega t,\ v_z)$ : la partie horizontale tourne sans changer de norme, la partie verticale est constante. La norme est donc constante,
> $$\|\vec v\|=\sqrt{R^2\omega^2+v_z^2},$$
> et l'accélération vient uniquement de la rotation du vecteur vitesse horizontal :
> $$\vec a=-\omega^2(x\,\vec u_x+y\,\vec u_y),\qquad\|\vec a\|=R\omega^2 .$$


> [!abstract]- 🧠 À savoir avant
> **Vecteurs position, vitesse, accélération en coordonnées cartésiennes**
>
> $\vec v=\dot x\,\vec u_x+\dot y\,\vec u_y+\dot z\,\vec u_z$ et $\vec a=\ddot x\,\vec u_x+\ddot y\,\vec u_y+\ddot z\,\vec u_z$. Les normes se calculent par la racine de la somme des carrés des composantes.
>
> **Longueur d'un arc de trajectoire**
>
> La distance parcourue entre $t_1$ et $t_2$ est $\ell=\displaystyle\int_{t_1}^{t_2}\|\vec v\|\,\mathrm dt$. Pour une vitesse de norme constante, $\ell=\|\vec v\|\,(t_2-t_1)$.
>
> **Accélération normale et rayon de courbure**
>
> Si $\vec a\perp\vec v$ à un instant donné, l'accélération est purement normale et $\|\vec a\|=\dfrac{v^2}{\rho}$, où $\rho$ est le rayon de courbure de la trajectoire.


> [!info]- 🎯 Ce que tu sauras faire
> **Passer du 2D au 3D en cartésien et exploiter une symétrie**
>
> Savoir calculer $\vec v$ et $\vec a$ pour un mouvement hélicoïdal, montrer que la norme de la vitesse est constante, que l'accélération est orthogonale à la vitesse, en déduire le rayon de courbure de l'hélice, caractériser la géométrie (pas, angle de montée), puis réinvestir un tir de projectile quand un objet se détache du mobile.


> [!tip]- 📖 Rappel de cours
> **Hélice circulaire**
>
> Les équations $x=R\cos\omega t$, $y=R\sin\omega t$, $z=z_0+v_zt$ décrivent une hélice sur un cylindre d'axe $Oz$ et de rayon $R$. Le **pas** est la hauteur gagnée en un tour : $p=\dfrac{2\pi v_z}{\omega}$. Le vecteur vitesse fait avec le plan horizontal un angle constant $\gamma$ tel que $\tan\gamma=\dfrac{v_z}{R\omega}$.


> [!note]- 🧮 Outils mathématiques
> **Identité $\cos^2+\sin^2=1$**
>
> Elle donne $\|\vec v\|^2=R^2\omega^2(\sin^2\omega t+\cos^2\omega t)+v_z^2=R^2\omega^2+v_z^2$ sans dépendance en $t$.
>
> **Produit scalaire en 3D**
>
> $\vec v\cdot\vec a=v_xa_x+v_ya_y+v_za_z$. Ici : $R^2\omega^3(\sin\omega t\cos\omega t-\cos\omega t\sin\omega t)+0=0$.
>
> **Longueur d'arc et tour complet**
>
> Un tour complet dure $T=2\pi/\omega$. La longueur d'une spire est $\ell=\|\vec v\|\,T=\sqrt{(2\pi R)^2+p^2}$ (théorème de Pythagore sur le développement du cylindre : base $2\pi R$, hauteur $p$).
>
> **Résolution d'une équation du second degré en $t$**
>
> $-\tfrac12gt^2+v_zt+z_0=0\Rightarrow t=\dfrac{v_z+\sqrt{v_z^2+2gz_0}}{g}$ (on garde la racine positive).
>
> **Arctangente pour un angle de pente**
>
> Pour $\tan\gamma=\dfrac{v_z}{R\omega}$, on a $\gamma=\arctan\dfrac{v_z}{R\omega}$ ; pour un angle faible, $\gamma\approx\dfrac{v_z}{R\omega}$ en radians.


**q1.** - [(a)] Déterminer le vecteur vitesse $\vec v$ et sa norme. Que remarque-t-on ?
- [(b)] Déterminer le vecteur accélération $\vec a$ et sa norme. Calculer $\vec v\cdot\vec a$. Que conclut-on sur le mouvement ?
- [(c)] Calculer numériquement $\|\vec v\|$ et $\|\vec a\|$.

> [!tip]- 💡 Coup de pouce
> Dérivez chaque coordonnée : le terme $z_0$ disparaît et $v_z$ est constante. Pour la norme, utilisez $\cos^2+\sin^2=1$. Pour le produit scalaire, développez composante par composante.


**q2.** - [(d)] Déterminer le pas $p$ de l'hélice, l'angle $\gamma$ que fait la vitesse avec l'horizontale, et la longueur d'une spire. Application numérique.
- [(e)] Calculer le rayon de courbure $\rho$ de la trajectoire. Le comparer à $R$ et commenter.
- [(f)] Déterminer l'équation de la projection de la trajectoire dans le plan $Oxz$. De quelle courbe s'agit-il ?

> [!tip]- 💡 Coup de pouce
> Un tour dure $T=2\pi/\omega$ ; le pas est la hauteur gagnée pendant $T$. Pour $\rho$, utilisez $a=v^2/\rho$ car $\vec a\perp\vec v$. Pour (f), éliminez $t$ entre $x(t)$ et $z(t)$ en écrivant $\omega t=\omega(z-z_0)/v_z$.


**q3.** - [(g)] À $t=0$, le planeur est en $M_0=(R,0,z_0)$ et le pilote lâche un objet (sans vitesse relative par rapport au planeur). Déterminer la durée de chute jusqu'au sol ($z=0$) et le point d'impact. On néglige les frottements de l'air.
- [(h)] À quelle distance de l'axe $Oz$ l'objet touche-t-il le sol ? Que vaut la norme de sa vitesse à l'impact ?

> [!tip]- 💡 Coup de pouce
> L'objet quitte $M_0$ avec la vitesse $\vec v(0)=(0,\ R\omega,\ v_z)$, puis il est soumis à la seule pesanteur : $\vec a=-g\,\vec u_z$. Écrivez ses équations horaires, puis résolvez $z=0$. La norme de la vitesse à l'impact se trouve par la conservation de l'énergie mécanique.


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex1-mouvement-a-2-dimensions|Exercice 1 — Mouvement à 2 dimensions]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex2-balle-de-golf-mouvement-de-projectile|Exercice 2 — Balle de golf (mouvement de projectile)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex5-le-poisson-archer-expert-en-balistique|Exercice 5 — Le poisson-archer, expert en balistique]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex8-mouvement-circulaire-en-base-cartesienne|Exercice 8 — Mouvement circulaire en base cartésienne]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex11-la-valve-du-velo-cycloide-d-une-roue-qui-roule|Exercice 11 — La valve du vélo : cycloïde d'une roue qui roule]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex12-equations-horaires-2d-ou-3d|Exercice 12 — (*) Équations horaires 2D ou 3D]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex2-mouvement-circulaire-en-base-polaire|Exercice 2 — Mouvement circulaire en base polaire]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex3-cardioide|Exercice 3 — Cardioïde]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex4-mouvement-helicoidal-extension-en-3d|Exercice 4 — Mouvement hélicoïdal (extension en 3D)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex5-perle-sur-une-tige-tournante|Exercice 5 — Perle sur une tige tournante]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex6-spirale-equiangulaire-trajectoire-d-approche-d-un-faucon|Exercice 6 — Spirale équiangulaire (trajectoire d'approche d'un faucon)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex7-courbe-de-poursuite-les-trois-drones|Exercice 7 — Courbe de poursuite : les trois drones]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex8-ellipse-de-kepler-loi-des-aires-et-hodographe|Exercice 8 — Ellipse de Kepler, loi des aires et hodographe]] · [[physique/IPSA/ipsa-mecanique-point/Mini-Projet/application-a-la-propulsion-spatiale/mini-projet-phv111-conservation-de-la-quantite-de-mouvement-et-equation-de-tsiolkovski/ex2-seance-1-exploitation-de-la-chronophotographie-vitesses-forces-lois-de-newton|Exercice 2 — Séance 1 -- Exploitation de la chronophotographie : vitesses, forces, lois de Newton]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex6-parabole-de-s-rete-et-tir-sur-une-pente|Exercice 6 — Parabole de sûreté et tir sur une pente]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex9-derivee-d-un-vecteur-unitaire-tournant|Exercice 9 — Dérivée d'un vecteur unitaire tournant]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex1-coordonnees-cartesiennes-et-polaires|Exercice 1 — Coordonnées cartésiennes et polaires]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex7-balle-rebondissante-et-paradoxe-de-zenon|Exercice 7 — Balle rebondissante et paradoxe de Zénon]]

