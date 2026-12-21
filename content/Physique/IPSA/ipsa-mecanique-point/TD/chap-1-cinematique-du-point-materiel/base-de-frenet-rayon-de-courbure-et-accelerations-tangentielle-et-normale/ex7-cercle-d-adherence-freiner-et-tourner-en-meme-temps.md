---
title: "Exercice 7 — Cercle d'adhérence : freiner et tourner en même temps"
tags:
  - td
  - chap-1-cinematique-du-point-materiel
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/index|⬅ Retour]] · <a href="/pdfs/td3_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td3_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td3_PhV111_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td3_PhV111_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 7. Cercle d'adhérence : freiner et tourner en même temps *(facultatif)*

*Difficulté ●●●●○ · ⏱ 40 min · Type : Entraînement / Application technique*

Une voiture roule sur une route horizontale. Les seules forces horizontales qu'elle subit sont les forces de
frottement des pneus sur le sol, dont la norme est bornée par l'**adhérence** : $F\le\mu\,mg$ où $\mu$ est le
coefficient d'adhérence (admis ici ; sa justification relève de la dynamique). D'après la deuxième loi de Newton, la
norme de l'accélération est donc limitée :
$$\|\vec a\|=\sqrt{a_T^2+a_N^2}\le\mu g.$$
Dans le plan $(a_N,a_T)$, les accélérations réalisables sont donc à l'intérieur du **cercle d'adhérence** de rayon
$\mu g$ : tout ce qu'on utilise pour tourner ($a_N=v^2/R$) n'est plus disponible pour freiner ($a_T<0$) ou accélérer
($a_T>0$). On prendra $g=9{,}81\ \mathrm{m\,s^{-2}}$ et $\mu=0{,}8$ (route sèche), sauf mention contraire.

> [!question]- 🪝 Accroche
> **Freiner ou tourner : il faut choisir ?**
>
> *Durée de l'introduction : 3 à 5 min, avant de lire l'énoncé*
>
> *Sur route mouillée, on vous conseille de ne pas freiner dans un virage mais avant. Pourquoi ? Si un virage consomme déjà « presque toute » l'adhérence disponible, combien de décélération reste-t-il pour freiner ? Peut-on freiner dans un virage sans sortir de la route ?*
>
> **Idée clé : l'adhérence est un budget partagé entre $a_T$ et $a_N$.** Elle limite la norme totale de l'accélération, pas chaque composante : $a_T^2+a_N^2\le(\mu g)^2$. Un virage pris à la limite ($a_N=\mu g$) ne laisse **aucun** budget pour freiner.


> [!abstract]- 🧠 À savoir avant
> **Composantes tangentielle et normale**
>
> $\vec a=a_T\,\vec\tau+a_N\,\vec n$, $a_T=\dot v$, $a_N=v^2/R$, $\|\vec a\|^2=a_T^2+a_N^2$.
>
> **Mouvement rectiligne uniformément varié**
>
> $v=v_0+a_Tt$, $d=v_0t+\tfrac12a_Tt^2$, $v^2=v_0^2+2a_Td$.
>
> **Rayon de courbure d'une parabole**
>
> $R(x)=\dfrac{(1+4k^2x^2)^{3/2}}{2k}$ pour $y=kx^2$ (exercice 2).


> [!info]- 🎯 Ce que tu sauras faire
> **Utiliser la décomposition de Frenet pour résoudre un problème d'ingénierie**
>
> Traduire une contrainte physique (adhérence) en inégalité sur les composantes $a_T$ et $a_N$, en déduire les vitesses limites en virage, les décélérations possibles en courbe et un profil de vitesse maximale le long d'une trajectoire de courbure variable.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Préparer l'utilisation de Frenet en dynamique**
>
> L'exercice ne fait pas de dynamique : la contrainte $\|\vec a\|\le\mu g$ est donnée. Il s'agit de manipuler $a_T$ et $a_N$ et de montrer l'intérêt de la base de Frenet : le cercle d'adhérence est un **disque** dans le plan $(a_N,a_T)$, ce qui rend la question « freiner en virage » presque immédiate. À la fin, les étudiants ont une intuition quantitative : on peut perdre de la vitesse en ligne droite à $0{,}8\,g$, mais pas dans un virage pris à la limite. Lien avec Monaco (exercice 3) : la vitesse maximale est plus faible dans l'épingle.


> [!tip]- 📖 Rappel de cours
> **Cercle d'adhérence**
>
> $a_T^2+a_N^2\le(\mu g)^2$ avec $a_N=v^2/R$. En virage stationnaire ($a_T=0$) : $v_{\max}=\sqrt{\mu gR}$. En ligne droite ($a_N=0$) : $a_T\ge-\mu g$, soit une distance de freinage $d=\dfrac{v^2}{2\mu g}$. En virage, la décélération possible est $|a_T|\le\sqrt{(\mu g)^2-v^4/R^2}$.


> [!note]- 🧮 Outils mathématiques
> **Inéquation du disque**
>
> $a_T^2\le(\mu g)^2-a_N^2$, soit $|a_T|\le\sqrt{(\mu g)^2-a_N^2}$ : valable si $a_N\le\mu g$.
>
> **Racine quatrième**
>
> $v_0^4\le R^2\left[(\mu g)^2-b^2\right]$ conduit à $v_0\le\left(R^2\left[(\mu g)^2-b^2\right]\right)^{1/4}$.
>
> **Mouvement rectiligne uniformément décéléré**
>
> $d=\dfrac{v_0^2}{2|a_T|}$ et $t=\dfrac{v_0}{|a_T|}$.


**q1.** **1/ Virage stationnaire et freinage droit.**


(a) Une voiture roule à vitesse constante sur un arc de cercle de rayon $R$. Établir la vitesse maximale $v_{\max}$ en fonction de $\mu$, $g$ et $R$. Application numérique pour $R=50\ \mathrm m$ et $\mu=0{,}8\ ;\ 0{,}5\ ;\ 0{,}1$.

(b) En ligne droite, établir la distance de freinage $d$ en fonction de $v_0$, $\mu$ et $g$. Calculer $d$ pour $v_0=90\ \mathrm{km/h}$ sur route sèche ($\mu=0{,}8$) et sur verglas ($\mu=0{,}1$).

> [!tip]- 💡 Coup de pouce
> (a) $a_T=0$ : $a_N=v^2/R\le\mu g$. (b) $a_N=0$ : $|a_T|\le\mu g$ ; utiliser le mouvement uniformément décéléré.


> [!success]- ✅ Correction
> (a) $v_{\max}=\sqrt{\mu gR}$ : $19{,}8\ \mathrm{m/s}\ (71\ \mathrm{km/h})$, $15{,}7\ \mathrm{m/s}\ (56\ \mathrm{km/h})$, $7{,}0\ \mathrm{m/s}\ (25\ \mathrm{km/h})$. (b) $d=\dfrac{v_0^2}{2\mu g}$ : $39{,}8\ \mathrm m$ et $318\ \mathrm m$.


> [!example]- 📝 Solution détaillée
> **(a) Virage stationnaire**
>
> $v=$ cte donc $a_T=0$ et $\|\vec a\|=a_N=\dfrac{v^2}R\le\mu g$, soit
> $$\boxed{v_{\max}=\sqrt{\mu gR}}.$$
> $R=50\ \mathrm m$ : $\mu=0{,}8$ : $\sqrt{392{,}4}=19{,}8\ \mathrm{m/s}=71\ \mathrm{km/h}$ ; $\mu=0{,}5$ : $15{,}7\ \mathrm{m/s}=56\ \mathrm{km/h}$ ; $\mu=0{,}1$ : $7{,}0\ \mathrm{m/s}=25\ \mathrm{km/h}$. La vitesse limite varie en $\sqrt{\mu}$ et en $\sqrt R$ : quadrupler le rayon double la vitesse limite.
>
> **(b) Freinage en ligne droite**
>
> $R=\infty$ : $a_N=0$ et $a_T\ge-\mu g$. Décélération maximale constante $b=\mu g$ : $v^2=v_0^2-2bd$ donne $v=0$ pour
> $$\boxed{d=\frac{v_0^2}{2\mu g}}.$$
> $v_0=25\ \mathrm{m/s}$ : $\mu=0{,}8$ : $d=\dfrac{625}{15{,}7}\approx39{,}8\ \mathrm m$ ; $\mu=0{,}1$ : $d=\dfrac{625}{1{,}96}\approx318\ \mathrm m$. Résultat à rapprocher des distances de sécurité sur verglas.


**q2.** **2/ Freiner dans un virage.** La voiture parcourt maintenant un arc de cercle de rayon $R=50\ \mathrm m$ ($\mu=0{,}8$) en freinant.


(a) Établir la décélération maximale $b_{\max}(v)$ possible à la vitesse $v$. Calculer $b_{\max}$ pour $v=15\ \mathrm{m/s}$ et pour $v=19\ \mathrm{m/s}$. Commenter.

(b) Le conducteur freine avec une décélération constante $b=4\ \mathrm{m\,s^{-2}}$ dès l'entrée dans le virage. Quelle est la vitesse d'entrée maximale $v_0$ pour que la voiture ne sorte pas du disque d'adhérence ? Que se passe-t-il ensuite ?

(c) Représenter l'évolution de $(a_N,a_T)$ dans le plan du disque d'adhérence.

> [!tip]- 💡 Coup de pouce
> $b^2+a_N^2\le(\mu g)^2$ avec $a_N=v^2/R$. Pour (d), c'est à $t=0$ que $a_N$ est maximale (la vitesse décroît), donc la condition la plus contraignante est à l'entrée.


> [!success]- ✅ Correction
> (c) $b_{\max}=\sqrt{(\mu g)^2-v^4/R^2}$ : $6{,}43\ \mathrm{m\,s^{-2}}$ à $15\ \mathrm{m/s}$ ; $3{,}08\ \mathrm{m\,s^{-2}}$ à $19\ \mathrm{m/s}$. (d) $v_0^4\le R^2\left[(\mu g)^2-b^2\right]$ : $v_0\le18{,}4\ \mathrm{m/s}=66\ \mathrm{km/h}$.


> [!example]- 📝 Solution détaillée
> **(c) Décélération maximale en virage**
>
> $a_T=-b$, $a_N=\dfrac{v^2}R$ : $b^2+\dfrac{v^4}{R^2}\le(\mu g)^2$ donc
> $$\boxed{b_{\max}(v)=\sqrt{(\mu g)^2-\frac{v^4}{R^2}}}.$$
> $\mu g=7{,}85\ \mathrm{m\,s^{-2}}$. $v=15$ : $a_N=4{,}5$, $b_{\max}=\sqrt{61{,}6-20{,}3}=6{,}43\ \mathrm{m\,s^{-2}}$ ($82\ \%$ de $\mu g$). $v=19$ : $a_N=7{,}22$, $b_{\max}=\sqrt{61{,}6-52{,}1}=3{,}08\ \mathrm{m\,s^{-2}}$ ($39\ \%$ de $\mu g$) : à $19\ \mathrm{m/s}$, quasiment toute l'adhérence est consommée pour tenir le virage ; il ne reste presque rien pour freiner. À $19{,}8\ \mathrm{m/s}$ ($=v_{\max}$), $b_{\max}=0$ : impossible de freiner sans sortir de la trajectoire.
>
> **(d) Freinage constant à l'entrée**
>
> Avec $v=v_0-bt$, $a_N=v^2/R$ décroît au cours du temps : la condition la plus sévère est à $t=0$ :
> $$b^2+\frac{v_0^4}{R^2}\le(\mu g)^2\ \Longrightarrow\ v_0\le\left(R^2\left[(\mu g)^2-b^2\right]\right)^{1/4}=\left(2\,500\times(61{,}6-16)\right)^{1/4}\approx\boxed{18{,}4\ \mathrm{m/s}\approx66\ \mathrm{km/h}}.$$
> (à comparer à $v_{\max}=71\ \mathrm{km/h}$ sans freinage). Si $v_0$ est inférieur à cette valeur, la voiture reste dans le disque ensuite, car $a_N$ diminue.
>
> **(e) Trajet dans le plan $(a_N,a_T)$**
>
> Au point d'entrée : $(a_N,a_T)=(v_0^2/R,-b)$ = $(6{,}75\ ;\ -4)$ avec $v_0=18{,}4$, point situé **sur le bord** du disque ($\|\vec a\|=\sqrt{6{,}75^2+4^2}\approx7{,}85\ \mathrm{m\,s^{-2}}=\mu g$) : c'est le cas limite. Ensuite $a_N$ décroît (la voiture ralentit) tandis que $a_T=-4$ reste constant : le point se déplace horizontalement vers la gauche à l'intérieur du disque. À la fin du freinage, la voiture est à l'arrêt : le point arrive sur l'axe $a_N=0$.


**q3.** **3/ Trajectoire de courbure variable.** Une voiture parcourt à la limite d'adhérence la parabole $y=kx^2$ avec $k=0{,}01\ \mathrm m^{-1}$ (rayon de courbure au sommet $R_0=50\ \mathrm m$), avec $\mu=0{,}8$.


(a) Exprimer la vitesse maximale $v_{\max}(x)$ qui peut être tenue en chaque point si la vitesse était constante, et la calculer au sommet ($x=0$) puis en $x=50\ \mathrm m$.

(b) En déduire où le conducteur doit freiner et où il peut accélérer.

> [!tip]- 💡 Coup de pouce
> $R(x)=\dfrac{(1+4k^2x^2)^{3/2}}{2k}$ ; $v_{\max}(x)=\sqrt{\mu gR(x)}$.


> [!success]- ✅ Correction
> $v_{\max}(x)=\sqrt{\mu g\,R(x)}$ ; $19{,}8\ \mathrm{m/s}\ (71\ \mathrm{km/h})$ en $x=0$ ($R=50$ m), $33{,}3\ \mathrm{m/s}\ (120\ \mathrm{km/h})$ en $x=50\ \mathrm m$ ($R=141\ \mathrm m$).


> [!example]- 📝 Solution détaillée
> **(f) Profil de vitesse limite**
>
> $$v_{\max}(x)=\sqrt{\mu g\,\frac{(1+4k^2x^2)^{3/2}}{2k}}.$$
> Sommet : $R=\dfrac1{2k}=50\ \mathrm m$, $v_{\max}=\sqrt{0{,}8\times9{,}81\times50}=19{,}8\ \mathrm{m/s}=71\ \mathrm{km/h}$. En $x=50\ \mathrm m$ : $4k^2x^2=4\times10^{-4}\times2\,500=1$, $R=\dfrac{2^{3/2}}{0{,}02}=141\ \mathrm m$, $v_{\max}=\sqrt{0{,}8\times9{,}81\times141}=33{,}3\ \mathrm{m/s}=120\ \mathrm{km/h}$.
>
> **(g) Stratégie**
>
> $v_{\max}$ est minimale au sommet (virage le plus serré) et croît quand on s'en éloigne. La voiture doit donc **freiner avant** le sommet (de manière à y arriver à moins de $71\ \mathrm{km/h}$) et peut **accélérer après** le sommet (puisque $R$ augmente). Le freinage doit être terminé **avant** la zone la plus courbée : dans la zone serrée, la voiture ne peut plus décélérer (disque presque saturé par $a_N$). Une stratégie « freiner tard puis tourner » est dangereuse.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Sécurité routière**
>
> Distance de freinage : $d=v^2/(2\mu g)$ ; adhérence sur sec ($\mu\approx0{,}8$), mouillé ($\approx0{,}5$), neige ($\approx0{,}2$), verglas ($\approx0{,}1$). Les systèmes ESP et ABS cherchent à maintenir le véhicule à l'intérieur du disque d'adhérence.
>
> **Sport automobile**
>
> Le « diagramme g-g » (accélération latérale en abscisse, longitudinale en ordonnée) est l'outil standard des ingénieurs de course ; la trajectoire idéale est celle qui reste au bord du disque.
>
> **Robotique et véhicules autonomes**
>
> La planification de vitesse sur une trajectoire donnée impose $v(s)\le\sqrt{\mu g/\kappa(s)}$ ; un véhicule autonome ralentit à l'avance avant un virage serré.


> [!warning]- 🪤 Écueils classiques
> **Additionner $a_T$ et $a_N$ arithmétiquement**
>
> Les deux composantes sont orthogonales : la norme est $\sqrt{a_T^2+a_N^2}$ et non $|a_T|+|a_N|$. La condition d'adhérence est un **disque**, pas un losange.
>
> **Oublier que $a_N$ dépend de $v^2$**
>
> Si $v$ diminue, $a_N=v^2/R$ diminue aussi : freiner « libère » de l'adhérence pour tourner. Un conducteur qui freine à la limite en entrant dans un virage peut rester dans le disque d'adhérence grâce à la baisse de $v$.
>
> **Utiliser $v_{\max}$ pour une trajectoire non circulaire sans tenir compte de $R(s)$**
>
> $v_{\max}(s)=\sqrt{\mu gR(s)}$ varie le long d'une trajectoire de courbure variable. Elle est minimale là où $R$ est minimal (le sommet de la parabole).
>
> **Confondre vitesse de passage et vitesse de freinage**
>
> La distance d'arrêt $d=v^2/(2\mu g)$ est en $v^2$ : doubler la vitesse multiplie par 4 la distance.


> [!tip]- 🎙️ Conseils d'animation
> **Dessiner le disque d'adhérence**
>
> Faire tracer un disque dans le plan $(a_N,a_T)$ et y placer des points représentant : freinage en ligne droite (point en bas), virage stationnaire (point à droite), freinage en virage (point intérieur, bas-droite). Les étudiants voient immédiatement ce qu'un conducteur peut ou ne peut pas faire.
>
> **Un cas concret**
>
> « Pourquoi dit-on de ne pas freiner fort dans un virage ? » : parce que $a_N$ occupe déjà une grande partie du disque et laisse peu de place pour $a_T$.


> [!success]- 🏁 Bilan pédagogique
> **Cercle d'adhérence**
>
> $a_T^2+a_N^2\le(\mu g)^2$. Virage : $v_{\max}=\sqrt{\mu gR}$ ($\mu=0{,}8$, $R=50\ \mathrm m$ : $19{,}8\ \mathrm{m/s}=71\ \mathrm{km/h}$). Freinage droit : $d=\dfrac{v^2}{2\mu g}$ ($39{,}8\ \mathrm m$ à $90\ \mathrm{km/h}$, $318\ \mathrm m$ sur verglas $\mu=0{,}1$). Freinage en virage : $|a_T|_{\max}=\sqrt{(\mu g)^2-(v^2/R)^2}$. Profil sur une parabole de rayon de sommet $50\ \mathrm m$ : $v_{\max}=19{,}8\ \mathrm{m/s}$ au sommet, $33{,}3\ \mathrm{m/s}$ à $50\ \mathrm m$ du sommet.


> [!question]- 🔭 Aller plus loin — CPGE : Appui aérodynamique
> Pour une voiture de F1, l'appui aérodynamique augmente la force normale avec la vitesse : $\mu_{\rm eff}\,g=\mu g(1+\kappa v^2)$. Montrer que $v_{\max}$ en virage vérifie $v^2=\mu gR(1+\kappa v^2)$, soit $v_{\max}^2=\dfrac{\mu gR}{1-\mu g\kappa R}$, valable si $\mu g\kappa R<1$ : au-delà, il n'y a plus de limite d'adhérence (le virage est « plat »). Appliquer aux virages de Monaco (exercice 3).


> [!question]- 🔭 Aller plus loin — Licence : Profil de vitesse optimal
> Sur un circuit de courbure $\kappa(s)$ donnée, le profil de vitesse le plus rapide vérifie $v\dot v=a_T v$ avec $a_T=\pm\sqrt{(\mu g)^2-v^4\kappa^2}$ (freinage en entrée, accélération en sortie) : intégrer numériquement l'équation $\dfrac{\mathrm dv}{\mathrm ds}=\dfrac{a_T(v,s)}v$ pour la parabole de la question 4 et comparer au profil de vitesse stationnaire $\sqrt{\mu g R(s)}$.


> [!question]- 🔭 Aller plus loin — Master : Frottement anisotrope et glissement
> Dans un modèle plus réaliste, le disque devient une ellipse (adhérence longitudinale différente de l'adhérence latérale). Comparer au « diagramme g-g » des ingénieurs de course.


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex1-base-de-frenet-demonstrations-de-cours-et-applications|Exercice 1 — Base de Frenet : démonstrations de cours et applications]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex2-mouvement-curviligne-uniforme-cercle-parabole-applications|Exercice 2 — Mouvement curviligne uniforme : cercle, parabole, applications]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex3-circuit-de-monaco-courbure-et-acceleration-a-vitesse-constante|Exercice 3 — Circuit de Monaco : courbure et accélération à vitesse constante]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex4-abscisse-curviligne-et-rayon-de-courbure-d-une-trajectoire-parabolique|Exercice 4 — Abscisse curviligne et rayon de courbure d'une trajectoire parabolique]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex5-cycloide-point-d-une-roue-qui-roule-sans-glisser|Exercice 5 — Cycloïde : point d'une roue qui roule sans glisser]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex6-raccordement-routier-en-clothoide-courbure-variable-et-jerk|Exercice 6 — Raccordement routier en clothoïde (courbure variable et « jerk »)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/base-de-frenet-rayon-de-courbure-et-accelerations-tangentielle-et-normale/ex8-tir-parabolique-vu-dans-la-base-de-frenet|Exercice 8 — Tir parabolique vu dans la base de Frenet]]

