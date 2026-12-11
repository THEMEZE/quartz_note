---
title: "Exercice 8 — Pendule conique"
tags:
  - td
  - chap-2-dynamique-du-point-materiel-lois-de-newton
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/index|⬅ Retour]] · <a href="/pdfs/td4_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td4_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

### Exercice 8. Pendule conique *(facultatif)*

*Difficulté ●●●●○ · ⏱ 50 min · Type : Synthèse / Exercice non guidé*

Une petite masse $m=100$ g, assimilée à un point matériel $M$, est accrochée à l'extrémité d'un fil inextensible de masse négligeable et de longueur $L=1{,}00$ m, dont l'autre extrémité est fixée en un point $O$. La masse décrit à vitesse angulaire constante $\omega$ un cercle **horizontal** autour de la verticale $Oz$ passant par $O$ ; le fil fait alors un angle constant $\theta$ avec la verticale descendante (voir schéma : fil, cône de demi-angle $\theta$). On travaille dans le référentiel terrestre galiléen, avec $g=9{,}81~\mathrm{m\,s^{-2}}$ ; $Oz$ est vertical **descendant** et on utilise les coordonnées cylindriques $(r,\varphi,z)$ d'axe $Oz$, de base $(\vec e_r,\vec e_\varphi,\vec e_z)$.

> [!question]- 🪝 Accroche
> **Pourquoi une balle au bout d'une ficelle ne tourne-t-elle jamais à l'horizontale ?**
>
> *Durée de l'introduction : 4 min*
>
> *Vous faites tourner une balle au bout d'une ficelle de plus en plus vite. La ficelle se **soulève** mais ne devient **jamais** horizontale, même à très grande vitesse. Pourquoi ? Et à partir de quelle vitesse de rotation la balle quitte-t-elle la verticale ?*
>
> **Idée clé : deux projections de la 2\textsuperscript{e} loi.** Verticale : $T\cos\theta=mg$ (pas de mouvement vertical). Horizontale : $T\sin\theta=m\,r\omega^2=m\omega^2L\sin\theta$. D'où $T=m\omega^2L$ et $\cos\theta=\dfrac g{\omega^2L}$, qui n'a de solution que si $\omega^2L>g$.


> [!abstract]- 🧠 À savoir avant
> **Cinématique en coordonnées cylindriques**
>
> $\overrightarrow{OM}=r\,\vec e_r+z\,\vec e_z$, $\vec v=\dot r\,\vec e_r+r\dot\varphi\,\vec e_\varphi+\dot z\,\vec e_z$, $\vec a=(\ddot r-r\dot\varphi^2)\,\vec e_r+(r\ddot\varphi+2\dot r\dot\varphi)\,\vec e_\varphi+\ddot z\,\vec e_z$. Pour un cercle de rayon $r$ parcouru à $\omega$ constante : $\vec a=-r\omega^2\,\vec e_r$.


> [!info]- 🎯 Ce que tu sauras faire
> **Mouvement circulaire uniforme sous tension et pesanteur**
>
> Savoir identifier les forces (poids, tension), écrire l'accélération en cylindriques, projeter sur $\vec e_r$ et $\vec e_z$, résoudre pour la tension et l'angle, discuter l'existence d'une solution ($\omega$ minimale), et exploiter une limite de rupture du fil.


> [!tip]- 📖 Rappel de cours
> **Mouvement circulaire uniforme**
>
> Cercle de rayon $r$ parcouru à vitesse angulaire $\omega$ constante : $v=r\omega$, $\vec a=-r\omega^2\,\vec e_r$ (accélération centripète), période $T_0=2\pi/\omega$. La somme des forces est dirigée vers le centre du cercle : $\sum\vec F=-mr\omega^2\,\vec e_r$.


> [!note]- 🧮 Outils mathématiques
> **Projection d'une force oblique**
>
> Fil faisant l'angle $\theta$ avec la verticale : la tension se décompose en $T\cos\theta$ (verticale) et $T\sin\theta$ (horizontale, radiale).
>
> **Fonction arccosinus**
>
> $\theta=\arccos\Big(\dfrac g{\omega^2L}\Big)$ défini si $\dfrac g{\omega^2L}\le1$ ; $\arccos(0{,}613)\approx52{,}2^\circ$.
>
> **Développement limité de $\cos\theta$**
>
> $\cos\theta\approx1-\dfrac{\theta^2}2$ : $\dfrac g{\omega^2L}\approx1-\dfrac{\theta^2}2$ donne $\omega^2\approx\dfrac gL\Big(1+\dfrac{\theta^2}2\Big)$.
>
> **Division membre à membre**
>
> Diviser $T\sin\theta=m\omega^2L\sin\theta$ par $T\cos\theta=mg$ pour éliminer $T$ : $\tan\theta=\dfrac{\omega^2L\sin\theta}g$, soit $\cos\theta=\dfrac g{\omega^2L}$ pour $\theta\ne0$.


**q1.** - [(a)] Faire un schéma et le bilan des forces s'exerçant sur $M$. Exprimer le rayon $r$ du cercle en fonction de $L$ et $\theta$.
- [(b)] Donner l'expression du vecteur vitesse $\vec v$ et du vecteur accélération $\vec a$ de $M$ en coordonnées cylindriques. Exprimer $v$ en fonction de $L$, $\theta$, $\omega$.

> [!tip]- 💡 Coup de pouce
> $M$ est à distance $L$ de $O$ et à angle $\theta$ de l'axe : $r=L\sin\theta$ et $z=L\cos\theta$ constants. Dérivez : $\dot r=\dot z=0$ et $\dot\varphi=\omega$.


**q2.** - [(c)] Appliquer la 2\textsuperscript{e} loi de Newton et la projeter sur $\vec e_r$ et $\vec e_z$.
- [(d)] En déduire la tension $T$ du fil et la relation entre $\theta$, $\omega$, $L$ et $g$.
- [(e)] À quelle condition sur $\omega$ le mouvement avec $\theta\ne0$ est-il possible ? Calculer cette vitesse angulaire critique.
- [(f)] Application numérique pour $\omega=4{,}0~\mathrm{rad/s}$ : calculer $\theta$, $T$, $r$, $v$ et la période de révolution.

> [!tip]- 💡 Coup de pouce
> Selon $\vec e_z$ : $a_z=0$. Selon $\vec e_r$ : $a_r=-r\omega^2$. Éliminez $T$ entre les deux projections, ou utilisez la projection radiale pour avoir $T$ directement.


**q3.** - [(g)] Le fil se rompt si la tension dépasse $T_{\max}=5{,}0$ N. Quelle est la vitesse de rotation maximale (en rad/s et en tours par minute) ? Quel est alors l'angle $\theta$ ?
- [(h)] Le fil casse. Décrire qualitativement le mouvement ultérieur de la masse, à partir de ses conditions initiales juste après la rupture.

> [!tip]- 💡 Coup de pouce
> $T=m\omega^2L$ : la rupture se produit quand $T=T_{\max}$. Après rupture, il ne reste que le poids : quel type de mouvement ?


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex4-mouvement-helicoidal-extension-en-3d|Exercice 4 — Mouvement hélicoïdal (extension en 3D)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex9-virage-releve-et-frottement-solide|Exercice 9 — Virage relevé et frottement solide]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex8-mouvement-circulaire-en-base-cartesienne|Exercice 8 — Mouvement circulaire en base cartésienne]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex12-equations-horaires-2d-ou-3d|Exercice 12 — (*) Équations horaires 2D ou 3D]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-polaires-2d-et-cylindriques-3d/ex2-mouvement-circulaire-en-base-polaire|Exercice 2 — Mouvement circulaire en base polaire]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex1-exercices-elementaires|Exercice 1 — Exercices élémentaires]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex2-decollage-d-un-corps|Exercice 2 — Décollage d'un corps]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex3-machine-d-atwood|Exercice 3 — Machine d'Atwood]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex4-systeme-de-deux-blocs|Exercice 4 — Système de deux blocs]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex5-voiture-sur-une-bosse|Exercice 5 — Voiture sur une bosse]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex6-navette-columbia|Exercice 6 — (*) Navette Columbia]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex7-chute-avec-frottement-fluide-vitesse-limite|Exercice 7 — Chute avec frottement fluide : vitesse limite]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-4-quantite-de-mouvement-systemes-de-points-collisions/etude-des-chocs/ex4-systeme-pendule-bloc|Exercice 4 — (*) Système pendule-bloc]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-4-quantite-de-mouvement-systemes-de-points-collisions/etude-des-chocs/ex5-pendule-balistique|Exercice 5 — (*) Pendule balistique]]

