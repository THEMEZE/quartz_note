---
title: "Exercice 2 — Mouvement curviligne uniforme : cercle, parabole, applications"
tags:
  - td
  - chap-1-cinematique-du-point-materiel
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/index|⬅ Retour]] · <a href="/pdfs/td3_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td3_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td3_PhV111_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td3_PhV111_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 2. Mouvement curviligne uniforme : cercle, parabole, applications

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 40 min · Type : Cours actif / Application directe*

Un point matériel $M$ suit une trajectoire plane avec une vitesse $\vec v$ dont la **norme** $\|\vec v\|=v$ est
**constante**. On étudie ce mouvement pour une trajectoire circulaire, puis pour une trajectoire parabolique, et on
l'applique à des situations réelles (voiture, satellite, voltige aérienne).

> [!question]- 🪝 Accroche
> **Aller vite sans accélérer ?**
>
> *Durée de l'introduction : 3 à 5 min, avant de lire l'énoncé*
>
> *Le compteur d'une voiture reste bloqué à $72$ km/h pendant un virage. Le conducteur a-t-il « accéléré » ? Et dans un virage deux fois plus serré, à la même vitesse, l'accélération est-elle la même ?*
>
> **Idée clé : à vitesse constante, tout est dans la courbure.** $\vec a=\dfrac{v^2}R\,\vec n$ : l'accélération est perpendiculaire à la vitesse et inversement proportionnelle au rayon de courbure. Virage deux fois plus serré : accélération deux fois plus grande.


> [!abstract]- 🧠 À savoir avant
> **Base de Frenet et accélération**
>
> $\vec v=v\,\vec\tau$, $\vec a=\dfrac{\mathrm dv}{\mathrm dt}\,\vec\tau+\dfrac{v^2}R\,\vec n$, $R=\dfrac{(1+y'^2)^{3/2}}{|y''|}$ pour $y(x)$. Centre de courbure : $C=M+R\,\vec n$.
>
> **Mouvement circulaire**
>
> Cercle de rayon $R$, vitesse angulaire $\omega=\dot\theta$, période $T=2\pi/\omega$, $v=R\omega$, $\vec a=-R\omega^2\,\vec u_r$ en polaire.
>
> **Conversions d'unités**
>
> $1\ \mathrm{km/h}=\dfrac1{3{,}6}\ \mathrm{m/s}$ ; $1\ \mathrm{min}=60\ \mathrm s$ ; $1\ \mathrm{km}=10^3\ \mathrm m$.


> [!info]- 🎯 Ce que tu sauras faire
> **Relier les grandeurs du mouvement circulaire à la base de Frenet**
>
> Identifier $\vec\tau=\vec u_\theta$ et $\vec n=-\vec u_r$, retrouver $a=v^2/R=R\omega^2$, calculer le rayon de courbure d'une parabole, tracer des cercles osculateurs et placer l'accélération, appliquer à des ordres de grandeur réels.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Consolider la formule $a_N=v^2/R$ sur deux exemples contrastés**
>
> Le cercle est le cas où $R$ est constant (tout est simple) ; la parabole est un cas où $R$ varie : même à vitesse constante, $\|\vec a\|$ varie le long de la trajectoire. Les cercles osculateurs sont l'objet central : demander un tracé **précis** (compas) pour que les étudiants voient l'accélération maximale au sommet. Les applications numériques fixent les ordres de grandeur ($0{,}4\,g$ pour une voiture, $8\ \mathrm{m\,s^{-2}}$ pour un satellite).


> [!tip]- 📖 Rappel de cours
> **Mouvement uniforme sur une courbe**
>
> Si $v=$ cte : $\vec a=\dfrac{v^2}{R(s)}\,\vec n$. L'accélération est toujours normale, dirigée vers le centre de courbure, d'autant plus grande que $R$ est petit. Cercle : $R=R_0$ et $a=v^2/R_0=R_0\omega^2$ constante en norme.


> [!note]- 🧮 Outils mathématiques
> **Rayon de courbure d'une parabole**
>
> $y=kx^2$, $y'=2kx$, $y''=2k$ : $R(x)=\dfrac{(1+4k^2x^2)^{3/2}}{2k}$. Minimal en $x=0$.
>
> **Position du centre de courbure**
>
> $C=M+R\,\vec n$ avec $\vec n$ unitaire vers la concavité. Pour $y=x^2$ en $x=1$ : $\vec\tau=\dfrac{(1,2)}{\sqrt5}$, $\vec n=\dfrac{(-2,1)}{\sqrt5}$ (la parabole est concave vers le haut), $R=\dfrac{5\sqrt5}2$ : $C=(1,1)+\dfrac{5\sqrt5}2\cdot\dfrac{(-2,1)}{\sqrt5}=(-4;\ 3{,}5)$.
>
> **Relation période, rayon, vitesse**
>
> $v=\dfrac{2\pi r}T$, $a=\dfrac{v^2}r=\dfrac{4\pi^2r}{T^2}$.


**q1.** **1/ Mouvement circulaire uniforme.**


(a) Rappeler les grandeurs géométriques et cinématiques qui caractérisent le mouvement circulaire uniforme et les relations entre elles.

(b) Mettre les expressions obtenues en relation avec les expressions de la vitesse et de l'accélération dans la base de Frenet.

(c) Représenter la trajectoire sur un graphique et préciser, en différents points, la vitesse, l'accélération et la base de Frenet.

> [!tip]- 💡 Coup de pouce
> Pour (a), pensez à $R$, $\omega$, $T$, $f$, $v$, $a$. Pour (b), identifiez $\vec\tau$ et $\vec n$ dans la base polaire.


> [!success]- ✅ Correction
> (a) $R$, $\omega=\dot\theta$, $T=2\pi/\omega$, $f=1/T$, $v=R\omega$, $a=R\omega^2=v^2/R$, $s=R\theta=R\omega t$. (b) $\vec\tau=\vec u_\theta$, $\vec n=-\vec u_r$, $\vec v=R\omega\,\vec\tau$, $\vec a=\dfrac{v^2}R\,\vec n$. (c) $\vec v$ tangent, $\vec a$ vers le centre.


> [!example]- 📝 Solution détaillée
> **(a) Grandeurs caractéristiques**
>
> **Géométriques** : rayon $R$, centre $O$, angle $\theta$, abscisse curviligne $s=R\theta$ (arc parcouru). **Cinématiques** : vitesse angulaire $\omega=\dot\theta$ constante, période $T=\dfrac{2\pi}\omega$, fréquence $f=\dfrac1T=\dfrac\omega{2\pi}$, vitesse $v=R\omega$, accélération $a=R\omega^2=\dfrac{v^2}R=v\omega$. Relations : $\theta=\omega t$, $s=vt$, $v=\dfrac{2\pi R}T$.
>
> **(b) Lien avec la base de Frenet**
>
> En polaire, $\vec v=R\omega\,\vec u_\theta$ et $\vec a=-R\omega^2\,\vec u_r$. Comparons avec Frenet : $\vec\tau=\vec u_\theta$ (sens du mouvement pour $\omega>0$), $\vec n=-\vec u_r$ (vers le centre). Alors
> $$\vec v=v\,\vec\tau,\qquad\vec a=\frac{v^2}R\,\vec n,\qquad\dot v=0.$$
> La base de Frenet s'identifie à $(\vec u_\theta,-\vec u_r)$ : **elle tourne avec le mobile à la vitesse $\omega$**. Le rayon de courbure est le rayon du cercle : $R=R_0$ en tout point.
>
> **(c) Représentation**
>
> On dessine le cercle de centre $O$ et on place, aux points $\theta=0,\ \pi/2,\ \pi,\ 3\pi/2$, le vecteur $\vec v$ tangent au cercle (dans le sens trigonométrique pour $\omega>0$), le vecteur $\vec a$ dirigé de $M$ vers $O$ (même direction que $\vec n$), $\vec\tau$ et $\vec n$ unitaires. Les vecteurs $\vec v$ et $\vec a$ ont **même norme en tout point** ($R\omega$ et $R\omega^2$) mais **changent de direction**. Le centre de courbure est $O$ pour tous les points.


**q2.** **2/ Mouvement parabolique.** Le point $M$ décrit la parabole d'équation $y(x)=kx^2$ avec $k=1\ \mathrm{m^{-1}}$, à vitesse $v$ de norme constante.


(a) Calculer le rayon de courbure $R$, puis l'accélération $\vec a$ en $x=0$, puis en $x=1\ \mathrm m$.

(b) Représenter la trajectoire sur un graphique.

(c) Tracer sur la trajectoire les cercles osculateurs correspondant aux points $x=0$ et $x=1\ \mathrm m$, et représenter le vecteur accélération $\vec a$ en ces points.

> [!tip]- 💡 Coup de pouce
> Utilisez $R=\dfrac{(1+y'^2)^{3/2}}{|y''|}$ avec $y'=2kx$ et $y''=2k$. Puis $a=v^2/R$, dirigée selon $\vec n$ (vers le haut, côté concave). Pour le centre : $C=M+R\,\vec n$.


> [!success]- ✅ Correction
> $R(x)=\dfrac{(1+4k^2x^2)^{3/2}}{2k}$ ; $R(0)=0{,}5$ m, $a(0)=2v^2$ (vertical vers le haut) ; $R(1)=\dfrac{5\sqrt5}2\approx5{,}59$ m, $a(1)=\dfrac{2v^2}{5\sqrt5}\approx0{,}179\,v^2$, dirigée selon $\vec n=\dfrac{(-2,1)}{\sqrt5}$.


> [!example]- 📝 Solution détaillée
> **(a) Rayon de courbure et accélération**
>
> $y'=2kx$, $y''=2k$ :
> $$\boxed{R(x)=\frac{\left(1+4k^2x^2\right)^{3/2}}{2k}}.$$
> En $x=0$ : $R=\dfrac1{2k}=0{,}5\ \mathrm m$ et, $v$ étant constante, $a=\dfrac{v^2}R=2kv^2=2v^2$ ; $\vec a=2v^2\,\vec u_y$ (vers le haut, vers le centre $C_0=(0;0{,}5)$).
>
> En $x=1\ \mathrm m$ : $y'=2$, $R=\dfrac{5^{3/2}}2=\dfrac{5\sqrt5}2\approx5{,}59\ \mathrm m$, donc $a=\dfrac{v^2}R=\dfrac{2v^2}{5\sqrt5}\approx0{,}179\,v^2$. La direction de $\vec a$ est $\vec n$ : $\vec\tau=\dfrac{(1,2)}{\sqrt5}$, $\vec n=\dfrac{(-2,1)}{\sqrt5}$, soit $\vec a=a\,\vec n\approx v^2\,(-0{,}16;\ 0{,}08)$.
>
> **Rapport :** $\dfrac{a(0)}{a(1)}=\dfrac{R(1)}{R(0)}=5\sqrt5\approx11{,}2$ : l'accélération est plus de **dix fois plus grande** au sommet qu'en $x=1$, à vitesse égale.
>
> **(b) Trajectoire**
>
> Parabole de sommet $O$, d'axe $Oy$, ouverte vers le haut, passant par $(\pm1;1)$, $(\pm2;4)$. Elle est parcourue à vitesse de norme constante : le mobile « va plus vite horizontalement » au sommet et plus vite verticalement sur les bras.
>
> **(c) Cercles osculateurs**
>
> Pour $x=0$ : cercle de rayon $0{,}5$ centré en $(0;0{,}5)$ : il est tangent à la parabole en $O$ et reste **à l'intérieur** d'elle près du sommet (la parabole s'élargit plus vite que le cercle). Pour $x=1$ : centre $C_1=M+R\,\vec n=(1;1)+\dfrac{5\sqrt5}2\cdot\dfrac{(-2,1)}{\sqrt5}=(-4;\ 3{,}5)$ et rayon $5{,}59\ \mathrm m$ : un grand cercle de faible courbure. Le vecteur $\vec a$ est porté par la droite $MC$ en chaque point, dirigé vers le centre : court en $x=1$, long en $x=0$.


**q3.** **3/ (*) Applications.**


(a) Une voiture se déplace à la vitesse constante de $72\ \mathrm{km/h}$ sur une trajectoire de $100\ \mathrm m$ de rayon. Quelle est son accélération ?

(b) Un satellite est en orbite circulaire, à $640\ \mathrm{km}$ de la surface de la Terre, avec une période de $98{,}0$ minutes. Son mouvement étant circulaire uniforme, déterminer la vitesse du satellite. On donne le rayon de la Terre $R_T=6{,}37\times10^6\ \mathrm m$.

(c) La figure de couverture représente les voltiges d'avions acrobatiques. Représenter sur la figure les cercles osculateurs des trajectoires des trois avions aux points où se trouvent les trois avions.

> [!tip]- 💡 Coup de pouce
> (a) $a=v^2/R$ avec $v$ en $\mathrm{m/s}$. (b) $r=R_T+h$ puis $v=2\pi r/T$ avec $T$ en secondes. (c) Pour chaque avion : tangent à la trajectoire, centre du côté concave.


> [!success]- ✅ Correction
> (a) $a=4\ \mathrm{m\,s^{-2}}\approx0{,}41\,g$. (b) $r=7{,}01\times10^6\ \mathrm m$, $v=\dfrac{2\pi r}T\approx7{,}49\ \mathrm{km/s}$, $a=\dfrac{v^2}r\approx8{,}0\ \mathrm{m\,s^{-2}}$. (c) Construction géométrique.


> [!example]- 📝 Solution détaillée
> **(a) Voiture**
>
> $v=72/3{,}6=20\ \mathrm{m/s}$ ; $a=\dfrac{v^2}R=\dfrac{400}{100}=\boxed{4{,}0\ \mathrm{m\,s^{-2}}}\approx0{,}41\,g$. L'accélération est horizontale, perpendiculaire à la vitesse, dirigée vers le centre du virage. C'est l'ordre de grandeur d'un virage sportif sur route.
>
> **(b) Satellite**
>
> Rayon de l'orbite : $r=R_T+h=6{,}37\times10^6+0{,}640\times10^6=7{,}01\times10^6\ \mathrm m$. Période : $T=98{,}0\times60=5\,880\ \mathrm s$.
> $$v=\frac{2\pi r}T=\frac{2\pi\times7{,}01\times10^6}{5\,880}\approx\boxed{7{,}49\times10^3\ \mathrm{m/s}=7{,}49\ \mathrm{km/s}}\ (\approx27\,000\ \mathrm{km/h}).$$
> Accélération : $a=\dfrac{v^2}r\approx8{,}0\ \mathrm{m\,s^{-2}}$, très proche de $g(R_T/r)^2\approx8{,}1\ \mathrm{m\,s^{-2}}$ : le satellite est « en chute libre » autour de la Terre, ce qui prépare la dynamique.
>
> **(c) Cercles osculateurs des avions**
>
> Pour chaque avion : (1) tracer la tangente à la trajectoire à la position de l'avion ; (2) tracer la normale, du côté **concave** de la trajectoire ; (3) estimer le rayon en cherchant le cercle qui « colle » à la trajectoire sur un petit arc autour du point ; (4) tracer ce cercle. Un avion au sommet d'une boucle a un cercle osculateur dont le centre est **en dessous** ; un avion en bas de boucle a un centre **au-dessus** ; un avion sur un tronçon presque rectiligne a un très grand rayon (cercle presque une droite). Plus la trajectoire est serrée, plus le rayon est petit et plus le pilote subit une forte accélération $v^2/R$.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Astronomie**
>
> Le satellite en orbite circulaire basse a $v\approx7{,}5\ \mathrm{km/s}$ et une période d'environ $90$ minutes. La station spatiale fait $16$ tours par jour.
>
> **Transport et sécurité routière**
>
> Un virage non relevé accepte $a_N\lesssim0{,}3$ à $0{,}7\,g$ selon l'adhérence ; la vitesse conseillée dans un virage est $v=\sqrt{a_{\max}R}$ (voir exercice 7).
>
> **Aviation et voltige**
>
> Le facteur de charge d'un avion en virage ou en boucle est $n=1+a_N/g$ ; un pilote de voltige subit jusqu'à $8$--$10\,g$ dans une boucle serrée.


> [!warning]- 🪤 Écueils classiques
> **Penser que $a=0$ car $v$ est constante**
>
> L'accélération est non nulle dès que la trajectoire est courbe. Elle a la norme $v^2/R$ et est perpendiculaire à la vitesse.
>
> **Confondre $\vec n$ et $\vec u_r$ dans le cercle**
>
> Pour un cercle centré en $O$, $\vec n=-\vec u_r$ (vers le centre) et $\vec\tau=\pm\vec u_\theta$ (signe de $\dot\theta$). L'accélération $-R\omega^2\,\vec u_r=R\omega^2\,\vec n$.
>
> **Oublier de convertir les unités**
>
> $72\ \mathrm{km/h}=20\ \mathrm{m/s}$, pas $72$. $98{,}0\ \mathrm{min}=5\,880\ \mathrm s$. L'altitude du satellite s'ajoute au rayon terrestre : $r=R_T+h$.
>
> **Prendre la distance à la surface pour le rayon de l'orbite**
>
> Pour un satellite à $640\ \mathrm{km}$ d'altitude, le rayon de l'orbite est $R_T+h=7{,}01\times10^6\ \mathrm m$ et non $6{,}4\times10^5\ \mathrm m$.


> [!tip]- 🎙️ Conseils d'animation
> **Faire tracer les cercles osculateurs au compas**
>
> Distribuer une parabole imprimée sur papier millimétré ($y=x^2$ avec $1\ \mathrm{cm}$ pour $0{,}5\ \mathrm m$). Les étudiants tracent $\vec n$ en $x=0$ et $x=1$, placent $C$ à la distance $R$, tracent le cercle au compas et constatent que le cercle **épouse** la courbe localement.
>
> **Estimer avant de calculer**
>
> « Un satellite de basse orbite fait un tour en environ une heure et demie : quelle vitesse ? » ($\sim8\ \mathrm{km/s}$). « Un TGV prend un virage à $300\ \mathrm{km/h}$ avec un rayon $\geq4\ \mathrm{km}$ : quelle accélération ? » ($\sim1{,}7\ \mathrm{m\,s^{-2}}$).


> [!success]- 🏁 Bilan pédagogique
> **Mouvement uniforme**
>
> $\vec a=\dfrac{v^2}R\,\vec n$ ; cercle : $R=$ cte, $a=R\omega^2$, $\vec\tau=\vec u_\theta$, $\vec n=-\vec u_r$. Parabole $y=kx^2$ : $R(x)=\dfrac{(1+4k^2x^2)^{3/2}}{2k}$ ; $R(0)=\dfrac1{2k}$ ; $a$ maximale au sommet : $a=2kv^2$. Voiture : $a=4\ \mathrm{m\,s^{-2}}$ ; satellite : $v\approx7{,}49\ \mathrm{km/s}$, $a\approx8{,}0\ \mathrm{m\,s^{-2}}$.


> [!question]- 🔭 Aller plus loin — Licence : Parabole et lois d'échelle
> Montrer que pour la parabole $y=kx^2$ le centre de courbure en $x$ est $C=\left(-4kx^3,\ \dfrac1{2k}+3kx^2\right)$ et que la développée est une parabole semi-cubique. Vérifier avec $k=1$, $x=1$ : $C=(-4;3{,}5)$.


> [!question]- 🔭 Aller plus loin — Master : Courbure maximale d'une ellipse et d'une orbite
> Pour l'ellipse de Kepler, l'accélération est maximale au périhélie : $\vec a=-\dfrac{C^2}{p\,r^2}\vec u_r$. Montrer que $R=p$ au périhélie ($R=b^2/a$) et que $a_N=v_{\max}^2/p$ retrouve $a=\mathcal GM/r_{\min}^2$ avec $v_{\max}^2=\dfrac{C^2(1+e)^2}{p^2}$.


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex1-base-de-frenet-demonstrations-de-cours-et-applications|Exercice 1 — Base de Frenet : démonstrations de cours et applications]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex3-circuit-de-monaco-courbure-et-acceleration-a-vitesse-constante|Exercice 3 — Circuit de Monaco : courbure et accélération à vitesse constante]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex4-abscisse-curviligne-et-rayon-de-courbure-d-une-trajectoire-parabolique|Exercice 4 — Abscisse curviligne et rayon de courbure d'une trajectoire parabolique]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex5-cycloide-point-d-une-roue-qui-roule-sans-glisser|Exercice 5 — Cycloïde : point d'une roue qui roule sans glisser]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex6-raccordement-routier-en-clothoide-courbure-variable-et-jerk|Exercice 6 — Raccordement routier en clothoïde (courbure variable et « jerk »)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex7-cercle-d-adherence-freiner-et-tourner-en-meme-temps|Exercice 7 — Cercle d'adhérence : freiner et tourner en même temps]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex8-tir-parabolique-vu-dans-la-base-de-frenet|Exercice 8 — Tir parabolique vu dans la base de Frenet]]

