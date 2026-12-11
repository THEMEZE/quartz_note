---
title: "Exercice 5 — Le poisson-archer, expert en balistique"
tags:
  - td
  - chap-1-cinematique-du-point-materiel
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/index|⬅ Retour]] · <a href="/pdfs/td1_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td1_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

### Exercice 5. Le poisson-archer, expert en balistique *(facultatif)*

*Difficulté ●●●○○ · ⏱ 30 min · Type : Entraînement / Exercice non guidé*

Après avoir repéré un insecte posé sur une branche au-dessus de l'eau, le poisson-archer s'oriente et
projette un jet d'eau afin de l'atteindre et de le faire tomber.

Le poisson voit sa cible à une distance $d$, selon un axe incliné faisant un angle $\varphi$ avec
l'horizontale. Cependant, pour que la trajectoire du jet d'eau passe par l'insecte, la goutte d'eau
doit être lancée sous un angle $\alpha$ différent de l'angle de visée $\varphi$.

On néglige les frottements de l'air et la réfraction de la lumière à l'interface eau-air, et on
assimile la goutte à un point matériel en chute libre.

> [!question]- 🪝 Accroche
> **Viser n'est pas tirer : l'astuce du poisson-archer**
>
> *Durée de l'introduction : 3 à 5 min, avant de lire l'énoncé*
>
> *Un poisson-archer repère un insecte sur une branche. S'il crache **droit vers lui**, la goutte passe-t-elle au-dessus ou en dessous ? Et la distance à la cible ou la vitesse du jet changent-elles l'angle de tir, comme on le croit souvent ? Réponse à deviner avant de calculer.*
>
> **Idée clé : au sommet de la trajectoire, la composante verticale de la vitesse est nulle.** Pour un projectile en chute libre :
> $$v_x=v_0\cos\alpha\ (\text{constante}),\qquad v_y=v_0\sin\alpha-gt,\qquad v_y=0\ \Rightarrow\ t_S=\frac{v_0\sin\alpha}{g}.$$
> Au sommet, la vitesse n'est **pas nulle** : il reste $v_0\cos\alpha$. Deux voies mènent à la même hauteur : la cinématique ($v_y=0$) ou la conservation de l'énergie mécanique $E_m=\tfrac12mv^2+mgy$. Le **rapport** entre ordonnée et abscisse du sommet élimine $v_0$ et $g$ et donne une condition purement géométrique sur l'angle.


> [!abstract]- 🧠 À savoir avant
> **Mouvement d'un projectile en chute libre**
>
> Un point lancé de l'origine avec la vitesse $v_0$ sous l'angle $\alpha$ par rapport à l'horizontale, soumis uniquement à son poids ($\vec a=-g\,\vec u_y$), a pour équations horaires
> $$x(t)=v_0\cos\alpha\;t,\qquad y(t)=v_0\sin\alpha\;t-\tfrac12 g\,t^2,$$
> et pour composantes de vitesse $v_x=v_0\cos\alpha$ (constante) et $v_y=v_0\sin\alpha-g\,t$.
>
> **Sommet de la trajectoire**
>
> Le sommet est le point où la composante verticale de la vitesse s'annule : $v_y=0$. À cet instant la vitesse est purement horizontale, de norme $v_0\cos\alpha$.


> [!info]- 🎯 Ce que tu sauras faire
> **Exploiter une condition géométrique sur la trajectoire**
>
> Savoir traduire « la cible est au sommet de la trajectoire » en une condition sur la vitesse ($v_y=0$), en déduire les coordonnées du sommet, puis une relation entre l'angle de tir $\alpha$ et l'angle de visée $\varphi$ **indépendante de la vitesse initiale et de la distance**.


> [!tip]- 📖 Rappel de cours
> **Théorème de l'énergie mécanique**
>
> Pour un point matériel de masse $m$ soumis à des forces conservatives (énergie potentielle $E_p$) et à des forces non conservatives de puissance $\mathcal P_{nc}$ :
> $$\frac{\mathrm{d}E_m}{\mathrm{d}t}=\mathcal P_{nc},\qquad E_m=E_c+E_p .$$
> En l'absence de forces non conservatives, $E_m$ est constante. Pour la chute libre : $E_m=\tfrac12 m v^2+m g y$.


> [!note]- 🧮 Outils mathématiques
> **Tangente : $\tan\alpha=\sin\alpha/\cos\alpha$ et arctangente**
>
> Le rapport $y_S/x_S=\dfrac{\sin\alpha}{2\cos\alpha}$ se lit $\tfrac12\tan\alpha$. L'angle se retrouve par $\alpha=\arctan(2\tan\varphi)$ : $\tan$ est une pente, $\arctan$ la fonction réciproque (à vérifier sur la calculatrice en degrés).
>
> **Formule de duplication $\sin(2x)=2\sin x\cos x$**
>
> L'abscisse du sommet $x_S=\dfrac{v_0^2\sin\alpha\cos\alpha}{g}=\dfrac{v_0^2\sin(2\alpha)}{2g}$ vaut exactement la moitié de la portée $\dfrac{v_0^2\sin(2\alpha)}{g}$ : le sommet est à mi-portée par symétrie de la parabole, car $\sin(\pi-2\alpha)=\sin2\alpha$.
>
> **Propriété géométrique de la parabole**
>
> Pour $y=kx(2x_S-x)$, la pente de la tangente à l'origine est $2kx_S$, et la pente de la corde origine-sommet est $kx_S$ : **la tangente a une pente double**. D'où $\tan\alpha=2\tan\varphi$, qui est une propriété connue d'Archimède.
>
> **Extremum : dérivée nulle**
>
> Le sommet est le maximum de $y(t)$ : $\dot y=v_y=0$. Même idée que pour tout extremum d'une fonction dérivable.
>
> **Intégrale et travail : le lien avec l'énergie**
>
> Le travail d'une force est $W=\displaystyle\int\vec F\cdot\mathrm d\vec r$ (aire sous la courbe $F(x)$). Pour le poids, $W=-mg\,\Delta y$, d'où l'énergie potentielle $E_p=mgy$, **primitive** (au signe près) de la force. Le théorème de l'énergie cinétique résume : $\Delta E_c=W$.
>
> **Raisonner sur un rapport**
>
> Diviser deux équations (ici $y_S$ par $x_S$) élimine les inconnues communes ($v_0$, $g$). C'est une technique générale pour montrer qu'un résultat est **indépendant** de certains paramètres.


**q1.** Si $\varphi=36^\circ$ et $d=0{,}900$ m, quel est l'angle de lancement $\alpha$ nécessaire pour que la goutte d'eau atteigne l'insecte **au sommet de sa trajectoire** ?

> [!tip]- 💡 Coup de pouce
> Prenez l'origine au point de départ de la goutte. Au sommet, que vaut la composante verticale de la vitesse ? Exprimez l'abscisse et l'ordonnée du sommet en fonction de $v_0$ et $\alpha$, puis écrivez que le sommet coïncide avec la position $(d\cos\varphi,\,d\sin\varphi)$ de l'insecte. Vous pouvez aussi utiliser le théorème de l'énergie mécanique pour la hauteur.


**q2.** (*) Entraînement : que se passe-t-il si le poisson tire directement vers l'insecte ($\alpha=\varphi$) avec la même vitesse $v_0$ ? Au niveau de l'insecte, la goutte passe-t-elle au-dessus ou en dessous ?

> [!tip]- 💡 Coup de pouce
> Calculez l'ordonnée $y(t)$ de la goutte à l'instant où son abscisse vaut $x_c=d\cos\varphi$.


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex1-mouvement-a-2-dimensions|Exercice 1 — Mouvement à 2 dimensions]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex2-balle-de-golf-mouvement-de-projectile|Exercice 2 — Balle de golf (mouvement de projectile)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex8-mouvement-circulaire-en-base-cartesienne|Exercice 8 — Mouvement circulaire en base cartésienne]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex10-planeur-en-ascendance-trajectoire-helicoidale|Exercice 10 — Planeur en ascendance : trajectoire hélicoïdale]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex11-la-valve-du-velo-cycloide-d-une-roue-qui-roule|Exercice 11 — La valve du vélo : cycloïde d'une roue qui roule]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex12-equations-horaires-2d-ou-3d|Exercice 12 — (*) Équations horaires 2D ou 3D]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex2-mouvement-circulaire-en-base-polaire|Exercice 2 — Mouvement circulaire en base polaire]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex3-cardioide|Exercice 3 — Cardioïde]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex4-mouvement-helicoidal-extension-en-3d|Exercice 4 — Mouvement hélicoïdal (extension en 3D)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex5-perle-sur-une-tige-tournante|Exercice 5 — Perle sur une tige tournante]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex6-spirale-equiangulaire-trajectoire-d-approche-d-un-faucon|Exercice 6 — Spirale équiangulaire (trajectoire d'approche d'un faucon)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex7-courbe-de-poursuite-les-trois-drones|Exercice 7 — Courbe de poursuite : les trois drones]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex8-ellipse-de-kepler-loi-des-aires-et-hodographe|Exercice 8 — Ellipse de Kepler, loi des aires et hodographe]] · [[physique/IPSA/ipsa-mecanique-point/Mini-Projet/application-a-la-propulsion-spatiale/mini-projet-phv111-conservation-de-la-quantite-de-mouvement-et-equation-de-tsiolkovski/ex2-seance-1-exploitation-de-la-chronophotographie-vitesses-forces-lois-de-newton|Exercice 2 — Séance 1 -- Exploitation de la chronophotographie : vitesses, forces, lois de Newton]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex6-parabole-de-s-rete-et-tir-sur-une-pente|Exercice 6 — Parabole de sûreté et tir sur une pente]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex9-derivee-d-un-vecteur-unitaire-tournant|Exercice 9 — Dérivée d'un vecteur unitaire tournant]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex1-coordonnees-cartesiennes-et-polaires|Exercice 1 — Coordonnées cartésiennes et polaires]]

