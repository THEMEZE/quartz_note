---
title: "Exercice 1 — Exercices élémentaires"
tags:
  - td
  - chap-2-dynamique-du-point-materiel-lois-de-newton
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/index|⬅ Retour]] · <a href="/pdfs/td4_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td4_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

### Exercice 1. Exercices élémentaires

*⭐ Indispensable · Difficulté ●○○○○ · ⏱ 40 min · Type : Cours actif / Application directe*

On se place dans le référentiel terrestre, supposé galiléen, muni d'un repère cartésien $Oxyz$ ($Oz$ vertical ascendant). On prendra $g=9{,}81~\mathrm{m\,s^{-2}}$. Six petits problèmes indépendants, qui servent à installer la méthode : **système, référentiel, bilan des forces, schéma, loi de Newton, projection**.

> [!question]- 🪝 Accroche
> **Quand un ascenseur monte, le câble tire-t-il plus fort ?**
>
> *Durée de l'introduction : 3 min*
>
> *Un ascenseur monte à vitesse constante : la tension du câble est-elle **plus grande, égale ou plus petite** que le poids de la cabine ? Et au démarrage ? Et quand la cabine s'arrête ?*
>
> **Idée clé : c'est l'accélération qui compte, pas la vitesse.** $\sum\vec F=m\vec a$. À vitesse constante, $\vec a=\vec0$ et la tension égale le poids ; au démarrage $T=m(g+a)$, à l'arrêt $T=m(g-|a|)$.


> [!abstract]- 🧠 À savoir avant
> **Les trois lois de Newton**
>
> 1\textsuperscript{re} loi : dans un référentiel galiléen, un point matériel isolé ou pseudo-isolé ($\sum\vec F=\vec0$) est au repos ou en mouvement rectiligne uniforme. 2\textsuperscript{e} loi : $\sum\vec F=m\,\vec a$ (masse constante). 3\textsuperscript{e} loi : $\vec F_{A\to B}=-\vec F_{B\to A}$.
>
> **Forces usuelles**
>
> Poids $\vec P=m\vec g$ ; tension d'un fil idéal (dirigée le long du fil, vers le fil) ; force de rappel d'un ressort $\vec F=-k(\ell-\ell_0)\,\vec u$ avec $\vec u$ dirigé du point fixe vers la masse ; réaction du support.


> [!info]- 🎯 Ce que tu sauras faire
> **Appliquer la méthode générale de la dynamique**
>
> Savoir définir le système, choisir le référentiel et le repère, faire le bilan des forces, projeter la loi de Newton, résoudre, puis commenter l'ordre de grandeur du résultat.


> [!tip]- 📖 Rappel de cours
> **Méthode en cinq étapes**
>
> (1) Système et référentiel. (2) Repère et schéma. (3) Bilan des forces, toutes représentées. (4) $\sum\vec F=m\vec a$ puis projection sur chaque axe. (5) Résolution littérale, application numérique, vérification.


> [!note]- 🧮 Outils mathématiques
> **Projection d'un vecteur**
>
> Un vecteur de norme $F$ faisant l'angle $\varphi$ avec $Ox$ a pour composantes $(F\cos\varphi,\ F\sin\varphi)$ ; pour la pente $\alpha$ d'un plan incliné, le poids se projette en $mg\sin\alpha$ le long du plan et $mg\cos\alpha$ perpendiculairement.
>
> **Résolution d'un système de deux équations**
>
> Pour deux cordes : deux équations (horizontale, verticale), deux inconnues $T_1,T_2$ ; on élimine l'une par substitution ou par combinaison.
>
> **Chute libre depuis le repos**
>
> $h=\tfrac12gt^2\Rightarrow t=\sqrt{2h/g}$.


**q1.** - [1/] Un bloc de $630$ g est suspendu au plafond par deux cordes inclinées d'angles $\theta_1$ et $\theta_2$ avec l'horizontale (voir figure). Déterminer littéralement, puis numériquement, le module de la tension dans chaque corde.
- [2/] On suspend un objet au bout d'un ressort vertical de raideur $k=16$ S.I. L'allongement est $\Delta\ell=5{,}4$ cm. Déterminer la masse $m$ de l'objet.

> [!tip]- 💡 Coup de pouce
> À l'équilibre, $\sum\vec F=\vec0$ : projetez sur l'horizontale puis sur la verticale. Pour le ressort, la force de rappel équilibre le poids.


**q2.** - [3/] Dans le plan $Oxy$, une particule de masse $m=370$ g est soumise à deux forces : $\vec F_1=3\,\vec u_x-\vec u_y$ (en N) et $\vec F_2$ de norme $3$ N formant l'angle de $60^\circ$ avec l'axe $Ox$ (dirigée vers les $y$ positifs). Quelle est l'accélération de la particule ?
- [4/] Un ascenseur dont la cabine pèse $1300$ kg monte du rez-de-chaussée au premier étage. Il démarre avec une accélération de $1{,}5~\mathrm{m\,s^{-2}}$. (a) Avec la 2\textsuperscript{e} loi de Newton, déterminer la tension du câble au démarrage. (b) Que devient-elle lorsque la vitesse est constante ?

> [!tip]- 💡 Coup de pouce
> Pour 3/, additionnez les composantes des forces puis divisez par $m$. Pour 4/, projetez sur $Oz$ ascendant : $T-mg=ma$.


**q3.** - [5/] Estimer le temps de chute d'une pomme qui se détache d'un arbre, sans vitesse initiale, d'une hauteur de $10$ m.
- [6/] Un skieur part sans vitesse initiale et descend une pente inclinée de $30^\circ$. Quelle est son accélération et sa vitesse après $5$ s ? On néglige les frottements.

> [!tip]- 💡 Coup de pouce
> 5/ : seule la pesanteur agit, donc $a=g$ vers le bas. 6/ : projetez le poids le long de la pente ; la réaction du sol est perpendiculaire à la pente.


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex2-decollage-d-un-corps|Exercice 2 — Décollage d'un corps]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex3-machine-d-atwood|Exercice 3 — Machine d'Atwood]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex4-systeme-de-deux-blocs|Exercice 4 — Système de deux blocs]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex5-voiture-sur-une-bosse|Exercice 5 — Voiture sur une bosse]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex6-navette-columbia|Exercice 6 — (*) Navette Columbia]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex7-chute-avec-frottement-fluide-vitesse-limite|Exercice 7 — Chute avec frottement fluide : vitesse limite]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex8-pendule-conique|Exercice 8 — Pendule conique]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex9-virage-releve-et-frottement-solide|Exercice 9 — Virage relevé et frottement solide]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-4-quantite-de-mouvement-systemes-de-points-collisions/etude-des-chocs/ex4-systeme-pendule-bloc|Exercice 4 — (*) Système pendule-bloc]]

