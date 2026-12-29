---
title: "Exercice 4 — Mouvement sur un manège"
tags:
  - td
  - chap-5-cinematique-et-dynamique-dans-des-referentiels-non-galileens
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-5-cinematique-et-dynamique-dans-des-referentiels-non-galileens/composition-du-mouvement-et-changement-de-referentiels/index|⬅ Retour]] · <a href="/pdfs/td7_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td7_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td7_PhV111_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td7_PhV111_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 4. Mouvement sur un manège

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 40 min · Type : Cours actif / Application fondamentale*

Un manège pour enfants tourne à une vitesse angulaire constante $\omega>0$ par rapport au sol. Le propriétaire (point $M$) parcourt la plate-forme pour ramasser les tickets. $\mathcal R$ est le référentiel du sol (repère $(Oxyz)$, base $(\vec e_x,\vec e_y,\vec e_z)$), $\mathcal R'$ celui du manège (repère $(Ox'y'z')$, base $(\vec e_x{}',\vec e_y{}',\vec e_z{}')$) ; les origines et les axes $Oz$, $Oz'$ coïncident (axe de rotation). Partant du centre à $t=0$, le propriétaire suit un mouvement uniforme de vitesse $v_0$ le long de l'axe $Ox'$ du manège.

> [!question]- 🪝 Accroche
> **Pourquoi un enfant marchant du centre vers le bord d'un manège est-il « tiré de côté » ?**
>
> *Durée de l'introduction : 3 min*
>
> *Quelle force tire l'enfant de côté ? Existe-t-elle vraiment, ou est-ce un effet de point de vue ?*
>
> **Idée clé : un mouvement rectiligne dans le manège devient une spirale dans le sol.** L'accélération perpendiculaire ($2\omega v_0$) est celle de Coriolis.


> [!abstract]- 🧠 À savoir avant
> **Rotation uniforme**
>
> $\vec\Omega=\omega\vec e_z$, $\theta=\omega t$ ; $\dot{\vec e}_x{}'=\omega\vec e_y{}'$, $\dot{\vec e}_y{}'=-\omega\vec e_x{}'$.
>
> **Composition des vitesses et accélérations**
>
> $\vec v_a=\vec v_r+\vec v_e$ ; $\vec a_a=\vec a_r+\vec a_e+\vec a_c$.
>
> **Résultat de l'exercice 3**
>
> Pour un point sur un axe tournant : $\vec a_e=-X\dot\theta^2\vec e_X+X\ddot\theta\vec e_Y$, $\vec a_c=2\dot X\dot\theta\vec e_Y$.


> [!info]- 🎯 Ce que tu sauras faire
> **Caractériser le mouvement de $\mathcal R'$ par rapport à $\mathcal R$**
>
> Savoir que c'est une rotation uniforme de vecteur $\vec\Omega=\omega\vec e_z$.
>
> **Trajectoire relative et absolue**
>
> Savoir que la trajectoire est une droite dans $\mathcal R'$ mais une spirale d'Archimède dans $\mathcal R$.
>
> **Calculer $\vec v_a$ et $\vec a_a$**
>
> Savoir appliquer les lois de composition en rotation uniforme et exprimer le résultat dans la base du manège.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Exemple fil rouge de tout le TD**
>
> Exemple le plus simple où apparaissent **les trois termes** : relatif ($\vec a_r=\vec0$ ici), centripète ($-\omega^2\vec r$) et Coriolis ($2\omega v_0\vec e_y{}'$). Comparer avec l'exercice 3 : $X=v_0t$, $\dot\theta=\omega$ constant.
>
> **Difficulté de lecture**
>
> La question « dans la base $(\vec e_x{}',\vec e_y{}',\vec e_z{}')$ » est essentielle : les vecteurs sont **exprimés** dans la base mobile mais restent des vecteurs absolus.


> [!tip]- 📖 Rappel de cours
> **Rotation uniforme**
>
> $\vec v_e=\vec\Omega\wedge\overrightarrow{OM}$, $\vec a_e=-\omega^2\,\overrightarrow{HM}$ (ici $H=O$ si $M$ est dans le plan), $\vec a_c=2\vec\Omega\wedge\vec v_r$.


> [!note]- 🧮 Outils mathématiques
> **Dérivation dans une base tournante**
>
> $\dfrac{\mathrm d}{\mathrm dt}(t\,\vec e_x{}')=\vec e_x{}'+\omega t\,\vec e_y{}'$.
>
> **Spirale d'Archimède**
>
> $r=a\theta$ avec $a=v_0/\omega$ ; pas de la spirale $2\pi a$.


**q1.** - [(a)] Quelle grandeur caractérise le mouvement de $\mathcal R'$ par rapport à $\mathcal R$ ?
- [(b)] Partant du centre à $t=0$, $M$ suit un mouvement uniforme de vitesse $v_0$ le long de $Ox'$. Quelle est la nature de sa trajectoire par rapport à $\mathcal R'$ ? Déterminer son équation horaire $\vec r(t)=\overrightarrow{OM}(t)$ dans $\mathcal R'$, puis sa vitesse relative $\vec v_r$ dans la base $(\vec e_x{}',\vec e_y{}',\vec e_z{}')$.

> [!tip]- 💡 Coup de pouce
> (a) Le référentiel $\mathcal R'$ tourne autour de l'axe commun $Oz$ à vitesse angulaire constante. (b) Dans $\mathcal R'$, la base $(\vec e_x{}',\vec e_y{}',\vec e_z{}')$ est fixe.


> [!success]- ✅ Correction
> (a) Le vecteur rotation $\vec\Omega=\omega\vec e_z$ ; (b) droite (demi-axe $Ox'$), $\vec r=v_0t\,\vec e_x{}'$, $\vec v_r=v_0\vec e_x{}'$.


> [!example]- 📝 Solution détaillée
> **(a) Vecteur rotation**
>
> $\mathcal R'$ est en **rotation uniforme** autour de l'axe $Oz$ ($O'=O$) : $\vec\Omega_{\mathcal R'/\mathcal R}=\omega\,\vec e_z$, avec $\theta=\omega t$ (si $\theta(0)=0$). On a $\dot{\vec e}_x{}'=\omega\vec e_y{}'$ et $\dot{\vec e}_y{}'=-\omega\vec e_x{}'$.
>
> **(b) Mouvement relatif**
>
> Dans $\mathcal R'$, $M$ part de $O$ avec la vitesse constante $v_0$ le long de $Ox'$ :
> $$\boxed{\vec r(t)=\overrightarrow{OM}=v_0t\,\vec e_x{}'},\qquad\boxed{\vec v_r=\frac{\mathrm d\vec r}{\mathrm dt}\Big|_{\mathcal R'}=v_0\,\vec e_x{}'}.$$
> La trajectoire dans $\mathcal R'$ est une **droite** (demi-droite $Ox'$), parcourue à vitesse constante : $\vec a_r=\vec0$.


**q2.** Étude du mouvement dans le référentiel absolu $\mathcal R$.


- [(c)] Rappeler la loi de composition des vitesses. En déduire $\vec v_a$ dans la base $(\vec e_x{}',\vec e_y{}',\vec e_z{}')$.
- [(d)] Rappeler la loi de composition des accélérations. En déduire $\vec a_a$.
- [(e)] Retrouver $\vec v_a$ et $\vec a_a$ par un calcul direct dans $\mathcal R$ (dériver $\overrightarrow{OM}$ dans $\mathcal R$).
- [(f)] Écrire l'équation polaire de la trajectoire dans $\mathcal R$. Application numérique : $v_0=1$ m/s, $\omega=2$ rad/s, valeurs de $\vec v_a$, $\vec a_a$ et de leurs normes à $t=2$ s.

> [!tip]- 💡 Coup de pouce
> (c) $\vec v_e=\vec\Omega\wedge\overrightarrow{OM}$. (d) $\vec a_e=-\omega^2\overrightarrow{OM}$, $\vec a_c=2\vec\Omega\wedge\vec v_r$. (e) Dériver $\overrightarrow{OM}=v_0t\,\vec e_x{}'$ dans $\mathcal R$ avec $\dot{\vec e}_x{}'=\omega\vec e_y{}'$.


> [!success]- ✅ Correction
> (c) $\vec v_a=v_0\vec e_x{}'+\omega v_0t\,\vec e_y{}'$ ; (d) $\vec a_a=-\omega^2v_0t\,\vec e_x{}'+2\omega v_0\,\vec e_y{}'$ ; (f) $r=(v_0/\omega)\theta$ ; à $t=2$ s : $\vec v_a=\vec e_x{}'+4\vec e_y{}'$, $\|\vec v_a\|=\sqrt{17}\approx4{,}12$ m/s ; $\vec a_a=-8\vec e_x{}'+4\vec e_y{}'$, $\|\vec a_a\|=\sqrt{80}\approx8{,}94$ m/s².


> [!example]- 📝 Solution détaillée
> **(c) Composition des vitesses**
>
> $\vec v_a=\vec v_r+\vec v_e$ avec $\vec v_e=\vec\Omega\wedge\overrightarrow{OM}=\omega\vec e_z\wedge v_0t\vec e_x{}'=\omega v_0t\,\vec e_y{}'$ (point $M$ pris fixe dans $\mathcal R'$ ; $\vec v_{O'}=\vec0$). Donc
> $$\boxed{\vec v_a=v_0\,\vec e_x{}'+\omega v_0t\,\vec e_y{}'}.$$
> Composante radiale constante $v_0$, composante orthoradiale croissante : $\|\vec v_a\|=v_0\sqrt{1+\omega^2t^2}$.
>
> **(d) Composition des accélérations**
>
> $\vec a_a=\vec a_r+\vec a_e+\vec a_c$ avec
> $\vec a_r=\vec0$ ; $\vec a_e=\vec\Omega\wedge(\vec\Omega\wedge\overrightarrow{OM})=-\omega^2\overrightarrow{OM}=-\omega^2v_0t\,\vec e_x{}'$ (rotation uniforme, $\dot{\vec\Omega}=\vec0$) ; $\vec a_c=2\vec\Omega\wedge\vec v_r=2\omega\vec e_z\wedge v_0\vec e_x{}'=2\omega v_0\,\vec e_y{}'$. D'où
> $$\boxed{\vec a_a=-\omega^2v_0t\,\vec e_x{}'+2\omega v_0\,\vec e_y{}'}.$$
> Le premier terme est **centripète**, le second est l'accélération de **Coriolis**.
>
> **(e) Vérification par calcul direct dans $\mathcal R$**
>
> $\overrightarrow{OM}=v_0t\,\vec e_x{}'$ ; $\vec v_a=v_0\vec e_x{}'+v_0t\,\omega\vec e_y{}'$ ; $\vec a_a=v_0\omega\vec e_y{}'+v_0\omega\vec e_y{}'+v_0t\omega(-\omega\vec e_x{}')=-\omega^2v_0t\,\vec e_x{}'+2\omega v_0\vec e_y{}'$ $\surd$. Le facteur 2 en $\vec e_y{}'$ vient de deux contributions égales : $\omega v_0\vec e_y{}'$ issu de la dérivée de $v_0\vec e_x{}'$ (la direction radiale tourne) et $\omega v_0\vec e_y{}'$ issu de la dérivée de $\omega v_0t\,\vec e_y{}'$ (la composante orthoradiale croît) ; c'est exactement $\vec a_c=2\omega v_0\vec e_y{}'$, tandis que $-\omega^2v_0t\,\vec e_x{}'$ est $\vec a_e$.
>
> **(f) Trajectoire et application numérique**
>
> Dans $\mathcal R$ : $r=v_0t$ et $\theta=\omega t$, soit $\boxed{r=\dfrac{v_0}{\omega}\theta}$ : **spirale d'Archimède**.
> À $t=2$ s ($v_0=1$, $\omega=2$) : $\vec v_a=\vec e_x{}'+4\vec e_y{}'$, $\|\vec v_a\|=\sqrt{17}\approx4{,}12\ {\rm m\cdot s^{-1}}$ ; $\vec a_a=-8\vec e_x{}'+4\vec e_y{}'$, $\|\vec a_a\|=\sqrt{80}\approx8{,}94\ {\rm m\cdot s^{-2}}$.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Centrifugeuses et vol spatial**
>
> Astronautes dans des stations tournantes : effet Coriolis lors des déplacements radiaux.
>
> **Biologie**
>
> Centrifugation (séparation de macromolécules).


> [!warning]- 🪤 Écueils classiques
> **Trajectoire relative $\neq$ absolue**
>
> Dans $\mathcal R'$ : droite $Ox'$. Dans $\mathcal R$ : spirale d'Archimède $r=\dfrac{v_0}{\omega}\theta$. Ne pas confondre.
>
> **Ne garder que $-\omega^2\vec r$**
>
> L'accélération de Coriolis $2\omega v_0\vec e_y{}'$ n'est pas nulle : l'oublier fausse $\vec a_a$.
>
> **Oublier $\vec a_r=\vec0$**
>
> Le mouvement relatif est uniforme : $\vec a_r=\vec0$, mais $\vec a_a\ne\vec0$.


> [!tip]- 🎙️ Conseils d'animation
> **Tracer la spirale**
>
> Demander de tracer, point par point, $r=v_0t$, $\theta=\omega t$ avec $v_0=1$ m/s, $\omega=2$ rad/s, pour $t=0;0{,}5;1;1{,}5;2$ s.
>
> **Interprétation des termes de $\vec a_a$**
>
> $-\omega^2v_0t\,\vec e_x{}'$ : centripète (vers l'axe, il faut une force qui le « retient » sur la plate-forme) ; $2\omega v_0\,\vec e_y{}'$ : l'enfant doit lutter contre la tendance à être dévié.


> [!success]- 🏁 Bilan pédagogique
> **Résultats**
>
> $\vec\Omega=\omega\vec e_z$ ; $\vec r=v_0t\,\vec e_x{}'$ ; $\vec v_r=v_0\vec e_x{}'$ ; $\vec v_a=v_0\vec e_x{}'+\omega v_0t\,\vec e_y{}'$ ; $\vec a_a=-\omega^2v_0t\,\vec e_x{}'+2\omega v_0\,\vec e_y{}'$.


> [!question]- 🔭 Aller plus loin — CPGE : Force exercée sur le propriétaire
> Pour $m=70$ kg, $v_0=1$ m/s, $\omega=2$ rad/s, à $t=2$ s : calculer la force horizontale (frottement) que le sol du manège doit exercer pour réaliser ce mouvement.


> [!question]- 🔭 Aller plus loin — Licence : Trajectoire en spirale
> Montrer que la trajectoire dans $\mathcal R$ est la spirale d'Archimède $r=(v_0/\omega)\theta$ ; calculer sa longueur de $\theta=0$ à $\theta=2\pi$ ($L=\dfrac{v_0}{2\omega}[\theta\sqrt{1+\theta^2}+{\rm arsinh}\,\theta]_0^{2\pi}$).


> [!question]- 🔭 Aller plus loin — Master : Mouvement libre sur le plateau
> Un objet lancé librement ($\vec F=\vec0$) depuis le centre à $v_0$ le long de $Ox'$ à $t=0$ : décrire sa trajectoire dans $\mathcal R'$ (spirale logarithmique ?) ; comparer avec le mouvement imposé.


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-5-cinematique-et-dynamique-dans-des-referentiels-non-galileens/composition-du-mouvement-et-changement-de-referentiels/ex1-vitesse-d-entrainement|Exercice 1 — Vitesse d'entraînement]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-5-cinematique-et-dynamique-dans-des-referentiels-non-galileens/composition-du-mouvement-et-changement-de-referentiels/ex2-traversee-d-une-riviere|Exercice 2 — Traversée d'une rivière]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-5-cinematique-et-dynamique-dans-des-referentiels-non-galileens/composition-du-mouvement-et-changement-de-referentiels/ex3-vitesse-et-acceleration-en-coordonnees-polaires|Exercice 3 — Vitesse et accélération en coordonnées polaires]]

