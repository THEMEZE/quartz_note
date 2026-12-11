---
title: "Exercice 2 — Décollage d'un corps"
tags:
  - td
  - chap-2-dynamique-du-point-materiel-lois-de-newton
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/index|⬅ Retour]] · <a href="/pdfs/td4_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td4_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

### Exercice 2. Décollage d'un corps

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 45 min · Type : Application / Cours actif*

Un corps de masse $m$ repose sur un plan horizontal et subit une force $\vec F$ dont la norme varie suivant la loi $F(t)=kt$, avec $k$ une constante positive. La force forme un angle $\alpha$ constant avec le plan (dirigée vers le haut et vers l'avant) et commence à agir à $t=0$, le corps étant au repos. On néglige les frottements et on prendra $g=9{,}81~\mathrm{m\,s^{-2}}$. Le repère $Oxy$ est choisi avec $Ox$ horizontal dans le sens de la force et $Oy$ vertical ascendant.

> [!question]- 🪝 Accroche
> **Quand le sol ne pousse plus**
>
> *Durée de l'introduction : 3 min*
>
> *Vous tirez une valise posée au sol avec une corde oblique, de plus en plus fort. Elle finit par **se soulever**. **À quel instant exact** ? Que vaut alors la réaction du sol ?*
>
> **Idée clé : décoller, c'est $N=0$.** Tant que le corps touche le plan, $a_y=0$ ; la projection verticale donne $N(t)=mg-kt\sin\alpha$, et le décollage a lieu à l'instant où cette expression s'annule.


> [!abstract]- 🧠 À savoir avant
> **Réaction normale d'un support**
>
> Un support exerce une réaction $\vec N$ perpendiculaire à sa surface, toujours dirigée vers l'extérieur : $N\ge0$. Le contact est rompu quand $N$ s'annule.


> [!info]- 🎯 Ce que tu sauras faire
> **Traduire une condition physique en équation**
>
> Savoir exprimer « le corps décolle » par $N=0$, utiliser l'absence de mouvement vertical avant le décollage ($a_y=0$) pour obtenir $N(t)$, puis intégrer une accélération qui dépend du temps avec les bonnes conditions initiales.


> [!tip]- 📖 Rappel de cours
> **Conditions de contact**
>
> Tant que le corps reste sur le plan : $a_y=0$ et $N\ge0$. Le décollage a lieu à l'instant où $N=0$ (et $N<0$ serait impossible : le plan ne peut pas tirer).


> [!note]- 🧮 Outils mathématiques
> **Analyse dimensionnelle**
>
> $[kt]=[F]\Rightarrow[k]=\mathrm N\,\mathrm s^{-1}=\mathrm{kg\,m\,s^{-3}}$.
>
> **Primitives de puissances de $t$**
>
> $\int t\,\mathrm dt=\dfrac{t^2}2$ et $\int t^2\,\mathrm dt=\dfrac{t^3}3$ ; constantes fixées par $v(0)=0$, $x(0)=0$.
>
> **Résolution d'une équation affine**
>
> $mg-kt\sin\alpha=0\iff t=\dfrac{mg}{k\sin\alpha}$.


**q1.** - [(a)] Quelle est l'unité de $k$ dans le système international ?
- [(b)] Faire le bilan des forces qui agissent sur le corps et les projeter selon $Ox$ et $Oy$.
- [(c)] Quelle est la condition physique pour que le corps décolle du plan ?
- [(d)] Que peut-on dire de la composante verticale de l'accélération avant le décollage ?
- [(e)] Appliquer le principe fondamental de la dynamique et projeter selon $Ox$ et $Oy$ afin d'obtenir deux équations.

> [!tip]- 💡 Coup de pouce
> $F=kt$ impose les dimensions de $k$. Les forces sont le poids, la réaction normale et $\vec F$ ; le décollage correspond à la perte du contact.


**q2.** - [(f)] Donner l'accélération $a(t)$ du corps en fonction des paramètres du problème et en déduire sa vitesse $v(t)$.
- [(g)] Appliquer la condition de décollage pour calculer l'instant $t_d$ du décollage.
- [(h)] En déduire la vitesse au décollage $v(t_d)$.
- [(i)] Quelle est la distance parcourue par le corps jusqu'au décollage ?

> [!tip]- 💡 Coup de pouce
> L'accélération vient de (Ox). Intégrez deux fois en partant du repos. Pour (g), résolvez $N(t_d)=0$ dans l'équation de (Oy).


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex1-exercices-elementaires|Exercice 1 — Exercices élémentaires]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex3-machine-d-atwood|Exercice 3 — Machine d'Atwood]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex4-systeme-de-deux-blocs|Exercice 4 — Système de deux blocs]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex5-voiture-sur-une-bosse|Exercice 5 — Voiture sur une bosse]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex6-navette-columbia|Exercice 6 — (*) Navette Columbia]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex7-chute-avec-frottement-fluide-vitesse-limite|Exercice 7 — Chute avec frottement fluide : vitesse limite]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex8-pendule-conique|Exercice 8 — Pendule conique]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex9-virage-releve-et-frottement-solide|Exercice 9 — Virage relevé et frottement solide]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-4-quantite-de-mouvement-systemes-de-points-collisions/etude-des-chocs/ex4-systeme-pendule-bloc|Exercice 4 — (*) Système pendule-bloc]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-3-travail-energie-cinetique-energie-potentielle-energie-mecanique/travail-et-energie/ex4-looping-vertical|Exercice 4 — Looping vertical]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-3-travail-energie-cinetique-energie-potentielle-energie-mecanique/travail-et-energie/ex5-bille-sur-une-sphere-angle-de-decollage|Exercice 5 — (*) Bille sur une sphère : angle de décollage]]

