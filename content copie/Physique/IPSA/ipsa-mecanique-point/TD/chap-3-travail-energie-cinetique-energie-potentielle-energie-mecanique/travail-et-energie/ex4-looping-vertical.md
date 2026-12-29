---
title: "Exercice 4 — Looping vertical"
tags:
  - td
  - chap-3-travail-energie-cinetique-energie-potentielle-energie-mecanique
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-3-travail-energie-cinetique-energie-potentielle-energie-mecanique/travail-et-energie/index|⬅ Retour]] · <a href="/pdfs/td5_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td5_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td5_PhV111_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td5_PhV111_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 4. Looping vertical

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 45 min · Type : Application / Synthèse énergie et Newton*

Le wagon d'un manège, de masse $m$ assimilé à un point matériel $M$, est lâché **sans vitesse initiale** d'une hauteur $H$ au point $A$, glisse le long d'une grande descente, puis effectue un looping circulaire de rayon $R=19$ m. Le point $B$ est le sommet du looping, le point $C$ le point le plus bas. On néglige les frottements, on prendra $g=9{,}81~\mathrm{m\,s^{-2}}$ et on repère l'altitude $z$ à partir du sol (point $C$).

> [!question]- 🪝 Accroche
> **Pourquoi ne tombe-t-on pas la tête en bas ?**
>
> *Durée de l'introduction : 3 min*
>
> *Au sommet d'un looping, les passagers sont **la tête en bas** et ne tombent pas, sans être attachés par le haut. **À quelle vitesse minimale** faut-il arriver au sommet ? De quelle hauteur faut-il lâcher le wagon ?*
>
> **Idée clé : au sommet, le poids seul peut fournir la force centripète.** $N+mg=mv^2/R$ : si $v^2=gR$, $N=0$ et le poids suffit ; au-dessus, le rail pousse. La vitesse vient de l'énergie : $v^2=2g(H-2R)$.


> [!abstract]- 🧠 À savoir avant
> **Conservation de l'énergie mécanique**
>
> La réaction normale du rail lisse est perpendiculaire à $\vec v$, elle ne travaille pas ; seul le poids travaille : $E_m=\tfrac12mv^2+mgz=\text{cte}$.
>
> **Base de Frenet**
>
> $\vec a=\dfrac{\mathrm dv}{\mathrm dt}\vec t+\dfrac{v^2}{\rho}\vec n$, $\vec n$ dirigé vers le centre de courbure ; sur un cercle, $\rho=R$.
>
> **Condition de contact**
>
> $N\ge0$ ; le contact est rompu quand $N=0$.


> [!info]- 🎯 Ce que tu sauras faire
> **Combiner énergie et loi de Newton**
>
> Savoir obtenir la vitesse par l'énergie, la réaction par la projection normale, puis écrire la condition $N\ge0$ et en déduire une hauteur minimale. Chercher le **point le plus critique** du trajet.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Le schéma type « énergie pour $v$, Newton pour $N$ »**
>
> L'énergie est l'outil rapide pour la vitesse ; la réaction ne se trouve que par Newton. Le résultat $H_{\min}=\tfrac52R$ est un classique à retenir ; l'étude de $N(\theta)$ (questions (i)--(k)) est un complément qui montre que le sommet est le pire point. Il est utile de faire remarquer que $N_{\rm bas}=6mg$ : les occupants subissent $6\,g$ en bas pour $H=H_{\min}$, ce qui est dangereux pour un manège (limite d'environ $4\,g$) : un vrai looping n'est pas circulaire mais en clothoïde pour cette raison.


> [!tip]- 📖 Rappel de cours
> **Méthode**
>
> (1) Conservation de $E_m$ entre $A$ et le point étudié ; (2) PFD projeté sur la normale ; (3) $N\ge0$ en chaque point ; (4) étude du minimum de $N$ sur le trajet.
>
> **Rail lisse : un paramètre angulaire**
>
> Repérer la position par l'angle $\theta$ (mesuré depuis le bas du looping) : $z=R(1-\cos\theta)$. La projection de $m\vec a=m\vec g+\vec N$ sur la normale centripète donne $N-mg\cos\theta=\dfrac{mv^2}R$ ($\theta=0$ en bas, $\theta=\pi$ en haut).


> [!note]- 🧮 Outils mathématiques
> **Résolution d'inégalités**
>
> $2g(H-2R)\ge gR\iff H\ge\tfrac52R$ (diviser par $g>0$).
>
> **Position angulaire sur un cercle**
>
> Avec $\theta$ depuis le bas : $z=R(1-\cos\theta)$, composante radiale du poids $-mg\cos\theta$ (vers le centre pour $\cos\theta<0$).


**q1.** - [(a)] Appliquer la conservation de l'énergie mécanique du wagon entre $A$ et $B$.
- [(b)] En déduire l'expression de sa vitesse $v_B$ au point $B$ en fonction de $H$, $R$ et $g$.
- [(c)] Faire le bilan des forces qui s'exercent sur le wagon en $B$.

> [!tip]- 💡 Coup de pouce
> $A$ est à l'altitude $H$ avec $v_A=0$ ; $B$ est à l'altitude $2R$. La réaction du rail ne travaille pas.


> [!success]- ✅ Correction
> $E_m(A)=mgH=E_m(B)=\tfrac12mv_B^2+2mgR$, donc $v_B=\sqrt{2g(H-2R)}$ ; forces en $B$ : poids $m\vec g$ et réaction $\vec N$, toutes deux dirigées vers le bas (vers le centre du looping).


> [!example]- 📝 Solution détaillée
> **(a) Conservation de $E_m$**
>
> Système : le wagon. Forces : poids (conservatif) et réaction $\vec N$ du rail lisse (perpendiculaire à la vitesse, $W=0$). Donc $\Delta E_m=0$ entre $A$ ($z_A=H$, $v_A=0$) et $B$ ($z_B=2R$) :
> $$mgH=\tfrac12mv_B^2+mg\,(2R).$$
>
> **(b) Vitesse en $B$**
>
> $$\boxed{v_B=\sqrt{2g\,(H-2R)}}.$$
> Elle ne dépend pas de la masse ni de la forme de la descente, seulement de la différence d'altitude $H-2R$ ; réel si $H\ge2R$ (il faut au moins atteindre le sommet).
>
> **(c) Bilan des forces en $B$**
>
> En $B$ (sommet, le wagon roule à l'intérieur du cercle, tête en bas) : le poids $m\vec g$ vers le bas, la réaction $\vec N$ vers le centre $O$ du cercle, donc **aussi vers le bas**. Les deux forces sont colinéaires, dans la direction normale $\vec n$ dirigée vers le centre.


**q2.** - [(d)] Rappeler l'expression de l'accélération dans la base de Frenet.
- [(e)] Appliquer le PFD en $B$ et le projeter dans la base de Frenet.
- [(f)] Sous quelle condition physique le wagon se détache-t-il du rail ?
- [(g)] En déduire la vitesse minimale $v_{\min}$ en $B$ pour que le wagon reste en contact ; valeur numérique.
- [(h)] En déduire la hauteur minimale $H_{\min}$ permettant au wagon de franchir le looping jusqu'en $C$.

> [!tip]- 💡 Coup de pouce
> Au sommet, $\vec n$ est dirigé vers le bas. $\vec a=\dfrac{\mathrm dv}{\mathrm dt}\vec t+\dfrac{v^2}R\vec n$. Le contact est rompu quand la réaction s'annule.


> [!success]- ✅ Correction
> $N+mg=mv_B^2/R$ ; décollage $\iff N\le0$ ; $v_{\min}=\sqrt{gR}\approx13{,}7$ m/s ; $v_B^2\ge gR\Rightarrow H\ge H_{\min}=\tfrac52R=47{,}5$ m.


> [!example]- 📝 Solution détaillée
> **(d)(e) Accélération et PFD en $B$**
>
> Frenet : $\vec a=\dfrac{\mathrm dv}{\mathrm dt}\,\vec t+\dfrac{v^2}{R}\,\vec n$. Au sommet, $\vec n$ est dirigé vers le centre (vers le bas) et $\vec N$, $m\vec g$ sont selon $+\vec n$. Projection de $m\vec a=m\vec g+\vec N$ :
> $$\text{(selon }\vec n):\ \ mg+N=m\frac{v_B^2}R,\qquad\text{(selon }\vec t):\ \ m\frac{\mathrm dv}{\mathrm dt}=0\ \text{(en B)}.$$
> (La tangente est horizontale en $B$, le poids n'y a pas de composante : la vitesse est extremale en $B$.)
>
> **(f) Condition de détachement**
>
> Le rail ne peut que **pousser** : $N\ge0$. Le wagon quitte le rail dès que la réaction s'annule : $N\le0$ est la condition de décollage ($N<0$ est impossible physiquement ; la trajectoire circulaire n'est plus tenue).
>
> **(g) Vitesse minimale**
>
> $N=m\Big(\dfrac{v_B^2}R-g\Big)\ge0\iff v_B^2\ge gR$, soit
> $$\boxed{v_{\min}=\sqrt{gR}}=\sqrt{9{,}81\times19}\approx\boxed{13{,}7~\mathrm{m/s}}\approx49~\mathrm{km/h}.$$
> Interprétation : à cette vitesse, le poids seul fournit exactement la force centripète $mv^2/R=mg$ ; le wagon est en chute libre « le long du cercle » ($N=0$, apesanteur ressentie).
>
> **(h) Hauteur minimale**
>
> $v_B^2=2g(H-2R)\ge gR\iff H\ge2R+\tfrac R2$, soit
> $$\boxed{H_{\min}=\tfrac52R}=2{,}5\times19=\boxed{47{,}5~\mathrm m}.$$
> **Vérification** : si $H=2R$ le wagon arrive en $B$ à vitesse nulle (il n'y arrive pas vraiment, la réaction serait négative). $H=\tfrac52R$ est bien entre $2R$ et $3R$.


**q3.** **Compléments (le sommet est-il le pire point ?)** On repère le wagon par l'angle $\theta$ entre le rayon $\overrightarrow{OM}$ et la verticale descendante ($\theta=0$ en bas du looping, $\theta=\pi$ au sommet).


- [(i)] Exprimer l'altitude $z(\theta)$, puis $v^2(\theta)$ par l'énergie.
- [(j)] Établir $N(\theta)$ par le PFD projeté sur la normale centripète. Montrer que $N$ est minimale au sommet.
- [(k)] Pour $H=H_{\min}=\tfrac52R$, calculer $N_{\rm bas}/(mg)$ et commenter.

> [!tip]- 💡 Coup de pouce
> $z=R(1-\cos\theta)$. Projeter sur la direction vers le centre : $N-mg\cos\theta=mv^2/R$ (le poids a une composante vers le centre égale à $-mg\cos\theta$).


> [!success]- ✅ Correction
> $v^2=2g\big[H-R(1-\cos\theta)\big]$ ; $N(\theta)=mg\Big[\dfrac{2H}R-2+3\cos\theta\Big]$ ; minimale en $\theta=\pi$ ; pour $H=\tfrac52R$, $N_{\rm bas}=6mg$.


> [!example]- 📝 Solution détaillée
> **(i) Altitude et vitesse**
>
> $z(\theta)=R(1-\cos\theta)$ ($z=0$ en bas, $2R$ en haut). Conservation de $E_m$ : $mgH=\tfrac12mv^2+mgR(1-\cos\theta)$, d'où
> $$v^2(\theta)=2g\big[H-R(1-\cos\theta)\big].$$
>
> **(j) Réaction $N(\theta)$ et pire point**
>
> Vecteur unitaire centripète $\vec n=-\vec e_r$ (vers $O$). Composante du poids selon $\vec n$ : $-mg\cos\theta$ (en bas, le poids s'oppose à la direction centripète ; en haut il l'accompagne). PFD selon $\vec n$ :
> $$N-mg\cos\theta=\frac{mv^2}R\ \Rightarrow\ N=m\frac{v^2}R+mg\cos\theta=mg\Big[\frac{2H}R-2+3\cos\theta\Big].$$
> $N$ est une fonction croissante de $\cos\theta$ : minimale pour $\cos\theta=-1$, **donc au sommet** ($\theta=\pi$), où $N_B=mg\big(\dfrac{2H}R-5\big)$. Contrôle : $N_B\ge0\iff H\ge\tfrac52R$ $\sird$.
>
> **(k) Réaction en bas pour $H_{\min}$**
>
> $\theta=0$ : $N_{\rm bas}=mg\Big(\dfrac{2H}R-2+3\Big)=mg\Big(\dfrac{2H}R+1\Big)$. Pour $H=\tfrac52R$ : $N_{\rm bas}=6mg$. **Interprétation** : les passagers subissent $6\,g$ (facteur de charge $6$), ce qui est trop pour un manège. Raison d'être des loopings non circulaires : grand rayon en bas (petit $v^2/\rho$), petit rayon en haut (le poids suffit à assurer la courbure).


> [!note]- 🔗 Liens avec d'autres disciplines
> **Parcs d'attractions**
>
> Clothoïde (rayon de courbure variable) pour limiter l'accélération verticale et obtenir un looping plus « doux ».
>
> **Aéronautique**
>
> Looping en avion : le facteur de charge vaut $1+v^2/(gR)$ en bas du looping.


> [!warning]- 🪤 Écueils classiques
> **Vitesse au sommet nulle**
>
> $v_B=\sqrt{gR}$ est une vitesse minimale, non nulle : le wagon a besoin d'être rapide pour que le poids seul ne suffise pas à le faire quitter la trajectoire circulaire.
>
> **Se tromper d'altitude du point $B$**
>
> Avec l'origine des altitudes au sol, $z_A=H$ et $z_B=2R$ (la correction papier écrit par erreur « $z_B=H-2R$ » mais utilise ensuite correctement $2R$). La différence d'altitude $z_A-z_B=H-2R$ est ce qui compte pour $v_B$.
>
> **Le poids n'est pas toujours opposé à $N$**
>
> En $B$ (sommet), poids et réaction pointent **tous deux vers le centre** : $N+mg=mv^2/R$. En un point quelconque, seule la composante radiale du poids intervient.
>
> **Condition large ou stricte**
>
> On écrit $N\ge0$ : $N=0$ est la limite (contact juste maintenu). L'inégalité large donne $H\ge\tfrac52R$.


> [!tip]- 🎙️ Conseils d'animation
> **Mesure expérimentale**
>
> Avec une bille, mesurer $H_{\min}$ : on trouve $\approx2{,}7R$ au lieu de $2{,}5R$ parce que la bille roule (une partie de l'énergie passe en rotation : $\tfrac12J\omega^2$). Voir l'exercice 5, variante « roulement ».
>
> **Question de sécurité**
>
> Calculer la force ressentie en bas ($6\,g$) : pourquoi les vrais loopings ne sont pas circulaires ?


> [!success]- 🏁 Bilan pédagogique
> **Résultats**
>
> $v_B=\sqrt{2g(H-2R)}$ ; $N_B=m\Big(\dfrac{v_B^2}R-g\Big)$ ; contact en $B\iff v_B\ge\sqrt{gR}\approx13{,}7$ m/s ; $H_{\min}=\tfrac52R=47{,}5$ m ; $N(\theta)=mg\Big(\dfrac{2H}R-2+3\cos\theta\Big)$, minimale au sommet ; $N_{\rm bas}=6mg$ pour $H=\tfrac52R$.


> [!question]- 🔭 Aller plus loin — CPGE : Bille qui roule dans le looping
> Pour une bille pleine ($J=\tfrac25mr^2$) qui roule sans glisser, montrer que l'énergie mécanique comporte $\tfrac12mv^2\big(1+\tfrac25\big)$, puis $H_{\min}=\tfrac{27}{10}R$ (en négligeant le rayon de la bille).


> [!question]- 🔭 Aller plus loin — Licence : Looping non circulaire
> Si le rayon de courbure en bas vaut $\rho_b$ et au sommet $\rho_h$, la condition en haut devient $v_B^2\ge g\rho_h$. Montrer qu'un looping à courbure variable (grand rayon en bas, petit rayon en haut) permet de limiter l'accélération en bas à quelques $g$ pour la même hauteur.


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-3-travail-energie-cinetique-energie-potentielle-energie-mecanique/travail-et-energie/ex5-bille-sur-une-sphere-angle-de-decollage|Exercice 5 — (*) Bille sur une sphère : angle de décollage]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-4-quantite-de-mouvement-systemes-de-points-collisions/etude-des-chocs/ex4-systeme-pendule-bloc|Exercice 4 — (*) Système pendule-bloc]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-4-quantite-de-mouvement-systemes-de-points-collisions/etude-des-chocs/ex5-pendule-balistique|Exercice 5 — (*) Pendule balistique]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex2-decollage-d-un-corps|Exercice 2 — Décollage d'un corps]]

