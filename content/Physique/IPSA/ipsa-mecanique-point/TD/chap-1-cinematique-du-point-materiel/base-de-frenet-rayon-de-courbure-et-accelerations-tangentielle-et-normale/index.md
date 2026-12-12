---
title: "Base de Frenet, rayon de courbure et accélérations tangentielle et normale"
tags:
  - td
  - chap-1-cinematique-du-point-materiel
---

[[physique/IPSA/ipsa-mecanique-point/index|⬅ Mécanique du point — IPSA]]

> [!info] ℹ️ Chap. 1 — Cinématique du point matériel
> Séance 3


<a href="/pdfs/td3_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td3_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td3_PhV111_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td3_PhV111_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

> [!question]- 🪝 Accroche
> **Pourquoi la voiture vous pousse-t-elle vers l'extérieur ?**
>
> *Durée de l'introduction : 5 min, avant le mini-cours*
>
> *Une voiture roule à $72$ km/h sur une route droite, puis entre dans un virage serré sans changer de vitesse. Son compteur n'a pas bougé : pourtant les passagers sont plaqués contre la portière. Qu'est-ce qui a changé, puisque la **vitesse** (la norme) est la même ? Et dans quelle direction pointe l'accélération ?*
>
> **Idée clé : la direction de $\vec v$ change aussi.** L'accélération a deux sources : la variation de la norme de la vitesse ($a_T=\dot v$, le long de la trajectoire) et la rotation du vecteur vitesse ($a_N=v^2/R$, vers le centre du virage). Plus la route est courbée ($R$ petit), plus l'accélération normale est grande, **même à vitesse constante**. Le rayon de courbure $R$ est une propriété de la **route** ; la vitesse $v$ est celle du **mobile**.

> [!abstract]- 🧠 À savoir avant
> **Cinématique cartésienne et polaire (TD1, TD2)**
>
> Savoir dériver une loi horaire pour obtenir $\vec v$ et $\vec a$ en cartésien, calculer une norme, éliminer le temps pour obtenir une trajectoire. En polaire : $\vec v=\dot r\,\vec u_r+r\dot\theta\,\vec u_\theta$ et $\vec a=(\ddot r-r\dot\theta^2)\,\vec u_r+(r\ddot\theta+2\dot r\dot\theta)\,\vec u_\theta$. Mouvement circulaire uniforme : $\vec a=-R\omega^2\,\vec u_r$.
>
> **Dérivée d'un vecteur unitaire tournant**
>
> Si $\vec e(\alpha)=\cos\alpha\,\vec\imath+\sin\alpha\,\vec\jmath$ alors $\dfrac{\mathrm d\vec e}{\mathrm d\alpha}=-\sin\alpha\,\vec\imath+\cos\alpha\,\vec\jmath$ est le vecteur obtenu par rotation de $+\pi/2$, et $\dfrac{\mathrm d\vec e}{\mathrm dt}=\dot\alpha\,\dfrac{\mathrm d\vec e}{\mathrm d\alpha}$ (dérivée composée).
>
> **Produits scalaire et vectoriel dans le plan**
>
> $\vec A\cdot\vec B=A_xB_x+A_yB_y$ ; $\vec A\wedge\vec B=(A_xB_y-A_yB_x)\,\vec k$, de norme $|A_xB_y-A_yB_x|=AB\,|\sin\varphi|$. Orthogonalité : $\vec A\cdot\vec B=0$. Colinéarité : $\vec A\wedge\vec B=\vec0$.
>
> **Dérivation, développements limités, calcul intégral**
>
> Dérivée de $y(x)$ et de $y(x(t))$, $\dfrac{\mathrm d}{\mathrm dt}\sqrt{u}=\dfrac{\dot u}{2\sqrt u}$, DL de $\cos u$ et $\sin u$ à l'ordre 3, primitive de $\sqrt{1+u^2}$, et formules de duplication ($1-\cos\varphi=2\sin^2\frac\varphi2$, $\sin\varphi=2\sin\frac\varphi2\cos\frac\varphi2$).
>
> **Ordres de grandeur**
>
> $g=9{,}81\ \mathrm{m\,s^{-2}}$ ; $36\ \mathrm{km/h}=10\ \mathrm{m/s}$ ; accélération normale d'une voiture dans un virage $\sim3$ à $8\ \mathrm{m\,s^{-2}}$ ; limite d'un pilote de chasse $\sim9g$.

> [!info]- 🎯 Ce que tu sauras faire
> **Décomposer le mouvement dans la base de Frenet**
>
> Écrire $\vec v=v\,\vec\tau$ et $\vec a=\dfrac{\mathrm dv}{\mathrm dt}\,\vec\tau+\dfrac{v^2}{R}\,\vec n$, savoir ce que représente chaque terme (changement de **norme** de la vitesse, changement de **direction**) et construire la base en un point quelconque d'une trajectoire dessinée.
>
> **Calculer un rayon de courbure par la méthode adaptée**
>
> Choisir entre $R=\dfrac{v^3}{\|\vec v\wedge\vec a\|}$ (paramétrique), $R=\dfrac{(1+y'^2)^{3/2}}{|y''|}$ (courbe $y(x)$) et $R=\dfrac{(r^2+r'^2)^{3/2}}{|r^2+2r'^2-rr''|}$ (polaire), ou $R=v^2/a_N$ quand $a_N$ est déjà connue.
>
> **Construire le cercle osculateur et lire la physique sur un tracé**
>
> Placer le centre de courbure du côté concave, tracer le cercle osculateur et en déduire sans calcul où l'accélération normale est grande (virage serré) ou petite (virage large), à vitesse donnée.
>
> **Compétences transversales**
>
> Faire un schéma soigné (trajectoire, $\vec v$, $\vec a$, $\vec\tau$, $\vec n$, cercle osculateur), **valider** chaque résultat (cas limites, homogénéité, $a^2=a_T^2+a_N^2$), relier la cinématique à des situations réelles (route, circuit, avion, satellite) et utiliser Python pour tracer trajectoires et cercles osculateurs.

> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Positionnement du TD et progression**
>
> Ce TD fait suite aux coordonnées polaires (TD2) et prépare la dynamique : la base de Frenet est la base naturelle pour projeter le principe fondamental ($m\,a_N=F_N$ donne la tension, la réaction, l'adhérence). Progression en trois temps : (1) **outils** (exercice 1 : démonstrations de cours et formules de $R$ ; exercice 2 : mouvement uniforme, cercle et parabole), (2) **lecture et calcul** (exercices 3 et 4 : circuit de Monaco, trajectoire parabolique avec $a_T$, $a_N$, $s(t)$), (3) **synthèse et ouverture** (exercices 5 à 8 : cycloïde, raccordement en clothoïde, cercle d'adhérence, tir parabolique).
>
> **Quatre parcours selon le temps disponible**
>
> **Parcours essentiel** (environ 1 h 45) : exercice 1 (parties 1 et 2(a)--(d)), exercice 2 (parties 1 et 2), exercice 4.
>
> **Parcours renforcé** (environ 2 h 30) : ajouter l'exercice 3 (Monaco), les applications de l'exercice 1 (2(f)) et l'exercice 8 (tir parabolique, lecture de $a_T$, $a_N$ sur un mouvement connu).
>
> **Parcours approfondi** (CPGE/licence, travail personnel ou 2\textsuperscript{e} séance, environ 3 h) : exercice 1 complet y compris 2(e) et 3, exercice 5 (cycloïde), exercice 7 (cercle d'adhérence).
>
> **Parcours « excellence »** (colle ou projet, environ 1 h) : exercice 6 (clothoïde et jerk, avec simulation Python), à traiter après les exercices 1 et 4.
>
> **Compétences évaluables**
>
> **S'approprier** (reconnaître que la direction de $\vec a$ se lit sur la trajectoire, identifier le côté concave), **Analyser** (choisir la formule de $R$ adaptée, traduire « vitesse constante » par $a_T=0$), **Réaliser** (calculs de $\vec v$, $\vec a$, $a_T$, $a_N$, $R$, $s$), **Valider** (cas limites : cercle $R=$ cte, droite $R\to\infty$, $a^2=a_T^2+a_N^2$, points de rebroussement), **Communiquer** (schéma avec cercles osculateurs, bases locales).
>
> **Points de vigilance sur la gestion de séance**
>
> (1) Imposer un schéma avec $\vec\tau$ et $\vec n$ **avant** tout calcul. (2) Insister sur le fait que $\vec n$ pointe **toujours** vers l'intérieur du virage, quel que soit le sens de parcours (alors que $\vec u_\theta$ de la base polaire change de sens avec $\dot\theta$). (3) Séparer la géométrie ($R$, ne dépend que de la **courbe**) de la cinématique ($a_N=v^2/R$ dépend en plus de la **vitesse**). (4) L'exercice 3 dépend de la figure du circuit : à fournir en impression grand format pour tracer les cercles osculateurs. (5) Chronométrer : 25 min avant correction pour un exercice de 35 min.

> [!tip]- 📖 Rappel de cours
> **Résumé en trois formules**
>
> $$\vec v=v\,\vec\tau,\qquad\vec a=\frac{\mathrm dv}{\mathrm dt}\,\vec\tau+\frac{v^2}R\,\vec n,\qquad R=\frac{v^3}{\|\vec v\wedge\vec a\|}.$$
>
> **Exemples de lecture rapide**
>
> Cercle uniforme : $a_T=0$, $a_N=v^2/R_0=R_0\omega^2$. Trajectoire rectiligne : $a_N=0$. Mouvement uniforme sur une courbe quelconque : $\vec a=\dfrac{v^2}{R(s)}\,\vec n$, grande là où la courbe est serrée.

> [!note]- 🧮 Outils mathématiques
> **Dérivée d'un vecteur de norme constante**
>
> Si $\|\vec e\|=1$ alors $\vec e\cdot\dfrac{\mathrm d\vec e}{\mathrm dt}=0$ (dériver $\vec e\cdot\vec e=1$) : la dérivée d'un vecteur unitaire lui est perpendiculaire. C'est pourquoi $\dfrac{\mathrm d\vec\tau}{\mathrm ds}\parallel\vec n$.
>
> **Produit vectoriel et aire du parallélogramme**
>
> $\|\vec v\wedge\vec a\|=v\,a\,|\sin\varphi|$ où $\varphi$ est l'angle entre $\vec v$ et $\vec a$ : c'est $v\,a_N$. Dans le plan : $\|\vec v\wedge\vec a\|=|v_xa_y-v_ya_x|$.
>
> **Courbe $y(x)$ comme courbe paramétrée**
>
> Avec $x$ pour paramètre, $\dot x=1$, $\ddot x=0$, $\dot y=y'$, $\ddot y=y''$ : on retrouve $R=\dfrac{(1+y'^2)^{3/2}}{|y''|}$. Le rayon de courbure ne dépend **pas** de la paramétrisation (c'est une propriété de la courbe).
>
> **Primitive de $\sqrt{1+u^2}$**
>
> $\displaystyle\int\sqrt{1+u^2}\,\mathrm du=\dfrac12\left(u\sqrt{1+u^2}+\operatorname{arsinh}u\right)$, avec $\operatorname{arsinh}u=\ln\left(u+\sqrt{1+u^2}\right)$. Elle sert pour la longueur d'un arc de parabole (exercice 4).
>
> **Longueur d'un arc**
>
> $L=\displaystyle\int\|\vec v\|\,\mathrm dt=\int\sqrt{\dot x^2+\dot y^2}\,\mathrm dt=\int\sqrt{1+y'^2}\,\mathrm dx$.
>
> **Décomposition d'un vecteur sur deux axes orthogonaux**
>
> $a_T=\vec a\cdot\vec\tau$ et $a_N=\vec a\cdot\vec n$ : projections orthogonales. $a^2=a_T^2+a_N^2$ (Pythagore) permet de calculer l'une des deux composantes quand on connaît l'autre.


## Exercices

- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex1-base-de-frenet-demonstrations-de-cours-et-applications|Exercice 1 — Base de Frenet : démonstrations de cours et applications]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex2-mouvement-curviligne-uniforme-cercle-parabole-applications|Exercice 2 — Mouvement curviligne uniforme : cercle, parabole, applications]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex3-circuit-de-monaco-courbure-et-acceleration-a-vitesse-constante|Exercice 3 — Circuit de Monaco : courbure et accélération à vitesse constante]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex4-abscisse-curviligne-et-rayon-de-courbure-d-une-trajectoire-parabolique|Exercice 4 — Abscisse curviligne et rayon de courbure d'une trajectoire parabolique]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex5-cycloide-point-d-une-roue-qui-roule-sans-glisser|Exercice 5 — Cycloïde : point d'une roue qui roule sans glisser]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex6-raccordement-routier-en-clothoide-courbure-variable-et-jerk|Exercice 6 — Raccordement routier en clothoïde (courbure variable et « jerk »)]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex7-cercle-d-adherence-freiner-et-tourner-en-meme-temps|Exercice 7 — Cercle d'adhérence : freiner et tourner en même temps]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex8-tir-parabolique-vu-dans-la-base-de-frenet|Exercice 8 — Tir parabolique vu dans la base de Frenet]]

> [!note]- 🔗 Liens avec d'autres disciplines
> **Mathématiques**
>
> Courbure d'une courbe plane, développée, cercle osculateur, équations différentielles de Frenet, longueur d'arc, géométrie différentielle des courbes et des surfaces.
>
> **Génie civil et transports**
>
> Tracé des routes, des voies ferrées et des autoroutes : raccordements en **clothoïde** pour limiter le « jerk » (variation de l'accélération latérale), dévers des virages, rayon minimal en fonction de la vitesse de conception.
>
> **Sport automobile et aéronautique**
>
> Trajectoire idéale sur un circuit (rayon maximal dans un virage), cercle d'adhérence, voltige aérienne, facteur de charge d'un avion en virage ($n=a_N/g$), limite physiologique des pilotes.
>
> **Astronomie et physique des particules**
>
> Satellite en orbite circulaire ($a_N=v^2/R=g(R_T/R)^2$), particule chargée dans un champ magnétique (rayon de Larmor, accélérateurs et cyclotrons).
>
> **Robotique et animation**
>
> Planification de trajectoires lisses (splines, clothoïdes) pour robots mobiles et véhicules autonomes ; limitation de la vitesse selon la courbure ; caméras de jeu vidéo suivant une courbe.

> [!warning]- 🪤 Écueils classiques
> **Croire que $\vec a=\vec 0$ quand la vitesse est constante**
>
> $\|\vec v\|=$ cte implique seulement $\vec a\perp\vec v$ ($a_T=0$). Dès que la trajectoire est courbe, $a_N=v^2/R\ne0$.
>
> **Confondre $\dfrac{\mathrm d\|\vec v\|}{\mathrm dt}$ et $\left\|\dfrac{\mathrm d\vec v}{\mathrm dt}\right\|$**
>
> $a_T=\dot v$ est la dérivée de la **norme** (peut être négative), alors que $\|\vec a\|=\sqrt{a_T^2+a_N^2}$ est la norme de la dérivée du **vecteur**. Ce sont deux grandeurs différentes dès que $a_N\ne0$.
>
> **Orienter $\vec n$ du mauvais côté**
>
> $\vec n$ pointe vers le centre de courbure (côté concave), jamais « vers l'extérieur du virage ». Sur une trajectoire en S, $\vec n$ change de côté au point d'inflexion (où $R=\infty$ et $a_N=0$).
>
> **Utiliser la formule $R=v^2/a$ au lieu de $R=v^2/a_N$**
>
> $R=v^2/a_N$ avec la composante **normale** seule. Prendre la norme totale $a$ donne un rayon trop petit dès que $a_T\ne0$ (par exemple sur la parabole de l'exercice 4).
>
> **Oublier les valeurs absolues et le facteur $3/2$**
>
> $R=\dfrac{(1+y'^2)^{3/2}}{|y''|}$ : l'exposant est $3/2$ (et non $2$ ni $1/2$) et $y''$ est en valeur absolue (un rayon est positif). Pour $y''=0$, $R=\infty$ : point d'inflexion ou droite.
>
> **Confondre les angles $\alpha$, $\theta$ et $\beta$**
>
> $\alpha$ : angle de la **tangente** avec $Ox$ ; $\theta$ : angle polaire du **point** $M$ ; $\beta$ : angle entre $\vec v$ et $\vec u_r$. Un schéma avec les trois angles distincts évite la confusion.

> [!tip]- 🎙️ Conseils d'animation
> **Un vélo, une corde et un stylo**
>
> Faire dessiner un virage à main levée, puis un cercle qui épouse la courbe localement : les étudiants **voient** le cercle osculateur avant de le calculer. Un jouet sur circuit ou une bille sur une gouttière courbe illustrent $a_N=v^2/R$ : plus la courbure est forte, plus la bille pousse la paroi.
>
> **Prédire avant de calculer**
>
> Pour la parabole : « où l'accélération est-elle la plus grande à vitesse constante ? » (au sommet). Pour Monaco : « ordre de $a_9$, $a_{15}$, $a_{16}$ ? ». Pour la cycloïde : « que vaut $R$ au point de contact avec le sol ? » (zéro : point de rebroussement).
>
> **Python en séance**
>
> Tracer en 15 lignes (\texttt{numpy}, \texttt{matplotlib}) : trajectoire, vecteurs $\vec\tau$, $\vec n$, $\vec a$ avec \texttt{quiver}, cercle osculateur (centre $M+R\,\vec n$) pour la parabole, la cycloïde et la clothoïde. Avec \texttt{np.gradient} on retrouve $R$ numériquement à partir d'une loi horaire.

> [!success]- 🏁 Bilan pédagogique
> **Ce qu'il faut savoir faire à la fin du TD**
>
> Construire $(\vec\tau,\vec n)$ en tout point ; démontrer $\vec a=\dot v\,\vec\tau+\dfrac{v^2}R\,\vec n$ ; calculer $R$ en cartésien, paramétrique, $y(x)$ et polaire ; décomposer $\vec a$ en $a_T$ et $a_N$ ; tracer le cercle osculateur ; relier $a_N$, $v$ et $R$ aux situations réelles (voiture, satellite, avion, circuit) ; valider par $a^2=a_T^2+a_N^2$ et les cas limites.
>
> **Résultats marquants du TD**
>
> Uniforme : $\vec a=\dfrac{v^2}R\vec n$. Parabole $y=kx^2$ : $R(0)=\dfrac1{2k}$. Ellipse : $R=\dfrac{b^2}a$ en $(a,0)$. Cardioïde : $R=\tfrac43a|\cos\tfrac\theta2|$. Trajectoire $x=bt$, $y=ct(t-1)$ : $R(0{,}5)=0{,}5$ m. Cycloïde : $R=4R_0\sin\tfrac\varphi2$, $L=8R_0$, $\vec a=R_0\omega^2$ constante. Clothoïde : $R=A^2/s$, jerk $j=v^3/A^2$. Adhérence : $a_T^2+a_N^2\le(\mu g)^2$. Tir : $R=\dfrac{v_x^2}{g\cos^3\varphi}$.
>
> **Ce qui sera réutilisé dans la suite**
>
> La projection du principe fondamental sur $\vec\tau$ et $\vec n$ (pendule : tension et $a_N=v^2/\ell$, mouvement sur un rail, véhicule en virage), la conservation de l'énergie le long d'une trajectoire guidée, le mouvement des particules chargées (rayon de Larmor $R=mv/qB$ : $a_N=v^2/R$ avec $a_N=qvB/m$), puis les référentiels non galiléens.

> [!question]- 🔭 Aller plus loin — CPGE : Cercle osculateur numérique
> À partir d'une loi horaire $(x(t),y(t))$, calculer $R(t)$ par \texttt{np.gradient} puis tracer, pour quelques instants, le cercle de centre $M+R\,\vec n$ et de rayon $R$. Comparer au résultat analytique pour la parabole et l'ellipse.

> [!question]- 🔭 Aller plus loin — Licence : Développée d'une courbe et trièdre de Frenet 3D
> La **développée** est le lieu des centres de courbure. Montrer que celle de la cycloïde est une cycloïde identique translatée (Huygens, exercice 5). En 3D on complète $(\vec\tau,\vec n)$ par la binormale $\vec b=\vec\tau\wedge\vec n$ : formules de Serret--Frenet $\dfrac{\mathrm d\vec\tau}{\mathrm ds}=\kappa\vec n$, $\dfrac{\mathrm d\vec n}{\mathrm ds}=-\kappa\vec\tau+\tau_g\vec b$, $\dfrac{\mathrm d\vec b}{\mathrm ds}=-\tau_g\vec n$ (torsion $\tau_g$). Pour l'hélice (TD2) : $\kappa=\dfrac a{a^2+h^2}$, $\tau_g=\dfrac h{a^2+h^2}$.

> [!question]- 🔭 Aller plus loin — Master : Courbes de courbure donnée et théorème fondamental
> Une courbe plane est entièrement déterminée, à un déplacement près, par sa courbure $\kappa(s)$ : $\alpha(s)=\int_0^s\kappa$, $x=\int\cos\alpha$, $y=\int\sin\alpha$. Pour $\kappa=$ cte on trouve le cercle, pour $\kappa=s/A^2$ la clothoïde (exercice 6), pour $\kappa=1/s$ la spirale logarithmique. Reformuler le « jerk » comme dérivée de l'accélération et relier au confort (ingénierie ferroviaire et routière).

> [!question]- 🔭 Aller plus loin — Doctorat : Géométrie différentielle et mécanique des fils
> L'équation de la courbure s'obtient comme les équations de la statique d'un fil élastique (élastica d'Euler : courbure proportionnelle au moment fléchissant). Établir que les courbes planes d'énergie de courbure $\int\kappa^2\,\mathrm ds$ minimale à longueur fixée sont les élastica, et relier à la spline cubique utilisée en conception de pistes et de profils.

