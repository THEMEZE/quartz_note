---
title: "Exercice 4 — Le dilemme du feu orange"
tags:
  - td
  - chap-1-cinematique-du-point-materiel
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/index|⬅ Retour]] · <a href="/pdfs/td1_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td1_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

### Exercice 4. Le dilemme du feu orange *(facultatif)*

*Difficulté ●●●○○ · ⏱ 40 min · Type : Modélisation / Exercice non guidé*

Une voiture roule en ligne droite à la vitesse constante $v_0=50~\mathrm{km/h}$ (limitation en ville) lorsque le feu
situé devant elle passe à l'orange. On choisit l'axe $Ox$ le long de la route, orienté dans le sens de la marche, l'origine $O$ à
la position de la voiture à cet instant, qui est aussi l'origine des temps. La ligne d'arrêt du feu est à l'abscisse $x=D$. Le feu reste orange pendant $\tau=3{,}0~\mathrm{s}$,
puis passe au rouge.

Le conducteur a deux options :


- **freiner** : pendant un temps de réaction $t_r=1{,}0~\mathrm{s}$ la vitesse reste égale à $v_0$, puis la voiture décélère de manière uniforme, avec une décélération $a=3{,}0~\mathrm{m\,s^{-2}}$ (freinage confortable), jusqu'à l'arrêt. Il doit s'immobiliser **avant** la ligne d'arrêt ($x\le D$) ;
- **passer** : maintenir sa vitesse $v_0$ et franchir la ligne d'arrêt **avant** le passage au rouge, c'est-à-dire à un instant $t\le\tau$.


On modélise la voiture par un point matériel.

> [!question]- 🪝 Accroche
> **Freiner ou passer : existe-t-il une distance où l'on ne peut pas bien faire ?**
>
> *Durée de l'introduction : 5 min, avant de lire l'énoncé*
>
> *Vous roulez à 50 km/h, le feu passe à l'orange à **44 m** de la ligne d'arrêt. Vous freinez ? Vous passez ? Existe-t-il une distance où, **quoi que vous fassiez**, vous êtes en faute (ou en danger) ? Et pourquoi les feux orange durent-ils plus longtemps sur les routes rapides ?*
>
> **Idée clé : un mouvement par phases se traite phase par phase, avec raccord.** Phase 1 : vitesse constante pendant le temps de réaction. Phase 2 : décélération constante jusqu'à l'arrêt. La distance parcourue est l'**aire sous la courbe $v(t)$**. Ensuite, la question « peut-on ? » devient une **inégalité** sur une distance :
> $$\text{arrêt possible}\iff D\ge d_f,\qquad\text{passage possible}\iff D\le v_0\tau .$$
> Quand $d_f>v_0\tau$, un intervalle de $D$ ne vérifie aucune des deux conditions : c'est la **zone de dilemme**.


> [!abstract]- 🧠 À savoir avant
> **Mouvement par phases : raccorder les lois horaires**
>
> Quand l'accélération change brusquement à l'instant $t_1$, on écrit une loi horaire par phase, et on **raccorde** : la position et la vitesse à la fin de la phase 1 sont les conditions initiales de la phase 2. Pour une phase d'accélération constante $a_x$ commençant en $t_1$ avec $x_1$ et $v_1$ :
> $$v(t)=v_1+a_x\,(t-t_1),\qquad x(t)=x_1+v_1\,(t-t_1)+\tfrac12\,a_x\,(t-t_1)^2 .$$
>
> **Vitesse, distance parcourue et aire sous la courbe $v(t)$**
>
> La distance parcourue entre $t_a$ et $t_b$ est l'aire algébrique sous la courbe $v(t)$ : $\displaystyle\Delta x=\int_{t_a}^{t_b}v(t)\,\mathrm dt$. Pour un graphe fait de segments de droite, c'est une somme d'aires de rectangles, de triangles et de trapèzes.


> [!info]- 🎯 Ce que tu sauras faire
> **Modéliser une décision à partir d'un mouvement par phases**
>
> Savoir traduire une situation concrète en deux phases (vitesse constante puis décélération constante), écrire la loi horaire de chaque phase, en déduire une distance d'arrêt, puis transformer une question de société (« peut-on s'arrêter ? peut-on passer ? ») en **inégalités** sur la distance $D$ ; interpréter ensuite le résultat littéral (dépendance en $v_0$, $t_r$, $a$, $\tau$).


> [!tip]- 📖 Rappel de cours
> **Distance d'arrêt = distance de réaction + distance de freinage**
>
> Pour une décélération constante $a$ et un temps de réaction $t_r$ :
> $$d_{\rm arrêt}=\underbrace{v_0\,t_r}_{\text{réaction}}+\underbrace{\frac{v_0^2}{2a}}_{\text{freinage}},\qquad t_{\rm arrêt}=t_r+\frac{v_0}{a}.$$
> La distance de réaction est proportionnelle à $v_0$ ; la distance de freinage est proportionnelle à $v_0^2$ : doubler la vitesse **quadruple** la distance de freinage.


> [!note]- 🧮 Outils mathématiques
> **Conversion $\mathrm{km/h}\leftrightarrow\mathrm{m/s}$**
>
> $1~\mathrm{km/h}=\dfrac1{3{,}6}~\mathrm{m/s}$. Mémoriser : $36~\mathrm{km/h}=10~\mathrm{m/s}$, $50~\mathrm{km/h}\approx13{,}9~\mathrm{m/s}$, $90~\mathrm{km/h}=25~\mathrm{m/s}$, $130~\mathrm{km/h}\approx36~\mathrm{m/s}$.
>
> **Aires usuelles sous une courbe**
>
> Rectangle : base $\times$ hauteur. Triangle : $\tfrac12\times$ base $\times$ hauteur. Trapèze : $\tfrac12(b_1+b_2)\times h$. Le freinage à $a$ constante donne un triangle d'aire $\tfrac12 v_0\cdot\dfrac{v_0}{a}=\dfrac{v_0^2}{2a}$.
>
> **Étudier le signe d'un produit pour résoudre une inégalité**
>
> $\Delta=v_0\Big(\dfrac{v_0}{2a}-(\tau-t_r)\Big)$ est un produit de deux facteurs ; $v_0>0$, donc le signe de $\Delta$ est celui de $\dfrac{v_0}{2a}-(\tau-t_r)$, qui s'annule en $v_0=2a\,(\tau-t_r)$.
>
> **Vérifier une expression littérale par ses dimensions**
>
> $v_0t_r$ : (m/s)$\times$s = m ; $\dfrac{v_0^2}{2a}$ : $\dfrac{(\mathrm{m/s})^2}{\mathrm{m/s^2}}$ = m. Toute somme de distances doit être homogène à une longueur : si ce n'est pas le cas, une erreur s'est glissée.


**q1.** - [(a)] Écrire, pour chacune des deux phases du freinage (réaction puis décélération), la vitesse $v(t)$ et l'abscisse $x(t)$ de la voiture.
- [(b)] Déterminer l'instant $t_s$ de l'arrêt et la distance totale $d_f$ parcourue depuis l'apparition de l'orange. Faire l'application numérique et distinguer distance de réaction et distance de freinage.
- [(c)] Tracer $v(t)$ et retrouver $d_f$ comme l'aire sous la courbe.

> [!tip]- 💡 Coup de pouce
> Il y a deux lois horaires, à raccorder en $t=t_r$. La seconde est une loi à accélération constante $-a$ dont les conditions initiales sont la position et la vitesse atteintes à la fin de la phase de réaction. Convertissez $v_0$ en m/s avant tout calcul.


**q2.** - [(d)] Exprimer, en fonction de $d_f$, $v_0$ et $\tau$, la condition sur $D$ pour que le conducteur puisse s'arrêter, puis la condition pour qu'il puisse passer.
- [(e)] En déduire l'existence d'une « zone de dilemme », donner sa largeur $\Delta$ en fonction de $v_0$, $t_r$, $a$ et $\tau$, et la calculer numériquement.
- [(f)] Pour quelles vitesses $v_0$ la zone de dilemme existe-t-elle ? Donner le seuil littéral et numérique (en km/h).

> [!tip]- 💡 Coup de pouce
> Pour passer, il faut atteindre la ligne $x=D$ au plus tard à $t=\tau$ : à vitesse constante, $x(\tau)=v_0\tau$ doit être au moins égal à $D$. Une zone de dilemme est un intervalle de $D$ qui ne vérifie aucune des deux conditions.


**q3.** - [(g)] Quelle durée minimale $\tau_{\min}$ l'orange doit-il avoir pour qu'il n'existe aucune zone de dilemme ? Calculer $\tau_{\min}$ pour des vitesses de $30$, $50$, $70$ et $90$ km/h.
- [(h)] Commenter : pourquoi la durée de l'orange est-elle plus longue sur les routes rapides ? Que dire de la valeur $\tau=3$ s à 50 km/h ?

> [!tip]- 💡 Coup de pouce
> Il n'y a pas de dilemme si $d_f\le v_0\tau$. Isolez $\tau$.


**q4.** (*) Entraînement : un conducteur qui décide de passer **accélère** avec $a_{\rm acc}=2{,}0~\mathrm{m\,s^{-2}}$ pendant tout l'orange. Quelle est la nouvelle condition de passage ? La zone de dilemme subsiste-t-elle ? À quelle vitesse franchit-il alors la ligne au plus tard, et qu'en penser ?

> [!tip]- 💡 Coup de pouce
> Entre $0$ et $\tau$, la voiture suit un MRUA de vitesse initiale $v_0$ : $x(\tau)=v_0\tau+\tfrac12a_{\rm acc}\tau^2$.


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex3-course-automobile-rattrapage-de-deux-mobiles|Exercice 3 — Course automobile : rattrapage de deux mobiles]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex7-balle-rebondissante-et-paradoxe-de-zenon|Exercice 7 — Balle rebondissante et paradoxe de Zénon]]

