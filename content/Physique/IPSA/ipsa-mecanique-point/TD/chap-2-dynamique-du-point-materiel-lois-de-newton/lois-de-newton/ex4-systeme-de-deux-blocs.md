---
title: "Exercice 4 — Système de deux blocs"
tags:
  - td
  - chap-2-dynamique-du-point-materiel-lois-de-newton
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/index|⬅ Retour]] · <a href="/pdfs/td4_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td4_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

### Exercice 4. Système de deux blocs

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 50 min · Type : Application / Synthèse*

Deux blocs de masses $m_A=4$ kg et $m_B=5$ kg sont reliés par une corde passant par une poulie fixée au sommet d'un bloc triangulaire dont les faces sont inclinées de $\alpha=30^\circ$ (face portant $A$) et $\beta=60^\circ$ (face portant $B$). On néglige tous les frottements ainsi que les masses de la corde et de la poulie, la corde est inextensible, et on prendra $g=10~\mathrm{m\,s^{-2}}$. Le système est initialement au repos ; les blocs sont lâchés à $t=0$.

> [!question]- 🪝 Accroche
> **Deux pentes, une corde, qui l'emporte ?**
>
> *Durée de l'introduction : 3 min*
>
> *Un bloc de $4$ kg sur une pente à $30^\circ$ est relié à un bloc de $5$ kg sur une pente à $60^\circ$. **Lequel descend ?** Dans quelle direction la tension de la corde est-elle plus grande : elle est nulle ? égale au poids ? Quelle est l'accélération ?*
>
> **Idée clé : seule la composante du poids le long de la pente compte.** Pour A : $m_Ag\sin\alpha=20$ N ; pour B : $m_Bg\sin\beta\approx43$ N. Le plus « tirant » l'emporte et, la corde étant inextensible, les deux blocs ont la même accélération.


> [!abstract]- 🧠 À savoir avant
> **Projection du poids sur un plan incliné**
>
> Pour un plan incliné d'un angle $\varphi$ : composante du poids **le long de la pente** $mg\sin\varphi$, **perpendiculairement** $mg\cos\varphi$ ; la réaction normale équilibre cette dernière.
>
> **Fil inextensible et poulie idéale**
>
> La corde a la même tension $T$ des deux côtés de la poulie, et un déplacement $s_A$ le long d'une face s'accompagne d'un déplacement $s_B$ de même longueur le long de l'autre face.


> [!info]- 🎯 Ce que tu sauras faire
> **Système lié sur deux plans inclinés**
>
> Savoir choisir un repère adapté à chaque bloc (axe le long de la pente), écrire la 2\textsuperscript{e} loi pour chacun, relier les accélérations par la contrainte du fil, résoudre pour $a$ et $T$, puis utiliser la cinématique pour la vitesse.


> [!tip]- 📖 Rappel de cours
> **Système lié par un fil**
>
> Pour des solides reliés par un fil tendu, inextensible : mêmes accélérations (en norme) le long du fil, même tension en tout point si le fil et la poulie sont idéaux. On écrit la 2\textsuperscript{e} loi pour chaque solide en projetant sur l'axe du mouvement.


> [!note]- 🧮 Outils mathématiques
> **Valeurs remarquables**
>
> $\sin30^\circ=\tfrac12$, $\sin60^\circ=\dfrac{\sqrt3}2\approx0{,}866$, $\cos30^\circ=\dfrac{\sqrt3}2$, $\cos60^\circ=\tfrac12$.
>
> **Système de deux équations à deux inconnues**
>
> $T-m_Ag\sin\alpha=m_Aa$ et $m_Bg\sin\beta-T=m_Ba$ : en additionnant, $T$ disparaît.
>
> **Cinématique à accélération constante**
>
> Départ du repos : $v^2=2ad$ (élimination du temps entre $v=at$ et $d=\tfrac12at^2$).


**q1.** - [(a)] Citer et représenter sur la figure les forces qui s'exercent sur le bloc $A$ et sur le bloc $B$.
- [(b)] Pour chaque bloc, tracer un repère et donner les composantes des forces.
- [(c)] Relier le déplacement $s_A$ du bloc $A$ au déplacement $s_B$ du bloc $B$. En déduire la relation entre les accélérations.

> [!tip]- 💡 Coup de pouce
> Pour chaque bloc, prenez un axe $Ox$ le long de la pente, orienté dans le sens du mouvement présumé (A monte, B descend), et un axe $Oy$ perpendiculaire.


**q2.** - [(d)] Énoncer le principe fondamental de la dynamique et l'appliquer à chaque bloc.
- [(e)] Déterminer l'accélération des deux blocs.
- [(f)] En déduire la tension de la corde.
- [(g)] Quelle est la vitesse des blocs lorsqu'ils se sont déplacés d'une distance $d=40$ cm ?

> [!tip]- 💡 Coup de pouce
> Projetez la 2\textsuperscript{e} loi sur l'axe de la pente pour chaque bloc, avec la même accélération $a$. Additionnez les deux équations pour éliminer $T$.


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex1-exercices-elementaires|Exercice 1 — Exercices élémentaires]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex2-decollage-d-un-corps|Exercice 2 — Décollage d'un corps]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex3-machine-d-atwood|Exercice 3 — Machine d'Atwood]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex5-voiture-sur-une-bosse|Exercice 5 — Voiture sur une bosse]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex6-navette-columbia|Exercice 6 — (*) Navette Columbia]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex7-chute-avec-frottement-fluide-vitesse-limite|Exercice 7 — Chute avec frottement fluide : vitesse limite]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex8-pendule-conique|Exercice 8 — Pendule conique]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex9-virage-releve-et-frottement-solide|Exercice 9 — Virage relevé et frottement solide]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-4-quantite-de-mouvement-systemes-de-points-collisions/etude-des-chocs/ex4-systeme-pendule-bloc|Exercice 4 — (*) Système pendule-bloc]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-4-quantite-de-mouvement-systemes-de-points-collisions/etude-des-chocs/ex5-pendule-balistique|Exercice 5 — (*) Pendule balistique]]

