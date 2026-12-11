---
title: "Lois de Newton"
tags:
  - td
  - chap-2-dynamique-du-point-materiel-lois-de-newton
---

[[physique/IPSA/ipsa-mecanique-point/index|⬅ Mécanique du point — IPSA]]

> [!info] ℹ️ Chap. 2 — Dynamique du point matériel : lois de Newton
> Séance 4


<a href="/pdfs/td4_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td4_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

> [!question]- 🪝 Accroche
> **Un seul principe, tous les mouvements : de l'ascenseur à la fusée**
>
> *Durée de l'introduction : 5 à 8 min, avant les exercices*
>
> *Pourquoi vous sentez-vous plus lourd quand un ascenseur démarre vers le haut, **mais pas** quand il roule à vitesse constante ? Comment une fusée de $2000$ tonnes peut-elle décoller ? Et pourquoi un virage relevé permet-il de rouler à une certaine vitesse **sans aucun frottement** ? Existe-t-il **un seul principe** qui répond à tout ?*
>
> **Idée clé : $\sum\vec F=m\vec a$, c'est l'accélération qui compte, pas la vitesse.**
>
>
> - **Système** : on isole l'objet étudié ; **forces** : on dresse la liste de **toutes** les actions extérieures ; **projection** : on écrit la 2\textsuperscript{e} loi sur des axes bien choisis.
> - **Équilibre ou mouvement uniforme** : $\sum\vec F=\vec0$ (ascenseur à vitesse constante, $T=mg$).
> - **Contraintes** : contact ($N\ge0$, décollage $N=0$), fil inextensible (accélérations liées), adhérence ($\|\vec f\|\le\mu N$).
> - **Accélération courbe** : centripète $-\dfrac{v^2}R\vec e_r$ (bosse, pendule conique, virage).
>
>
> Les forces fixent $\vec a$ ; la cinématique du TD1 donne alors $\vec v(t)$ et $\overrightarrow{OM}(t)$.

> [!abstract]- 🧠 À savoir avant
> **Cinématique du point (TD1)**
>
> Vecteurs position, vitesse, accélération en cartésien ; intégration avec conditions initiales ; mouvement à accélération constante ; mouvement circulaire uniforme, base polaire et dérivées $\dfrac{\mathrm d\vec e_r}{\mathrm d\theta}=\vec e_\theta$, $\dfrac{\mathrm d\vec e_\theta}{\mathrm d\theta}=-\vec e_r$.
>
> **Notions de force et de masse**
>
> Une force est une action mécanique exercée par un objet identifiable sur le système ; elle s'exprime en newton ($1~\mathrm N=1~\mathrm{kg\,m\,s^{-2}}$). La masse $m$ mesure l'inertie ; le poids $\vec P=m\vec g$ est une force.
>
> **Forces usuelles**
>
> Poids $m\vec g$ ; réaction normale $\vec N$ d'un support (perpendiculaire au support, $N\ge0$) ; frottement solide de Coulomb ($\|\vec f\|\le\mu\|\vec N\|$ sans glissement, $=\mu\|\vec N\|$ avec glissement) ; tension d'un fil ; rappel élastique $-k(\ell-\ell_0)\vec u$ ; frottement fluide $-\lambda\vec v$ ; poussée d'Archimède.
>
> **Résolution d'équations et de systèmes**
>
> Systèmes linéaires de deux ou trois équations (élimination d'une inconnue), équation du second degré, équation différentielle du premier ordre à coefficients constants $\dot v+v/\tau=g$ (solution $v_\ell+C\mathrm e^{-t/\tau}$).
>
> **Trigonométrie et projection de vecteurs**
>
> Projection d'une force sur des axes inclinés (plan incliné : $mg\sin\varphi$ le long de la pente, $mg\cos\varphi$ perpendiculairement), valeurs remarquables ($30^\circ,45^\circ,60^\circ$), $\tan\varphi=\sin\varphi/\cos\varphi$, formule d'addition de la tangente.
>
> **Notion de référentiel galiléen**
>
> Un référentiel galiléen est un référentiel dans lequel le principe d'inertie est vérifié. Le référentiel terrestre est galiléen avec une très bonne approximation pour les mouvements de courte durée et de faible étendue.

> [!info]- 🎯 Ce que tu sauras faire
> **Appliquer la méthode générale de la dynamique**
>
> Savoir définir le système, le référentiel et le repère, faire un schéma, dresser le bilan **complet** des forces, écrire la 2\textsuperscript{e} loi, la projeter sur des axes adaptés, résoudre pour l'accélération, une force inconnue (tension, réaction) ou une condition (décollage, rupture).
>
> **Utiliser la 1\textsuperscript{re} loi et la 3\textsuperscript{e} loi**
>
> Savoir reconnaître une situation d'équilibre ($\sum\vec F=\vec0$, y compris à vitesse constante), appliquer l'action--réaction pour des solides en contact ou reliés par un fil, et traduire l'inextensibilité d'un fil par une relation entre accélérations.
>
> **Exploiter les conditions de contact et d'adhérence**
>
> Savoir traduire « le contact est maintenu » par $N\ge0$ (décollage : $N=0$), « il y a glissement » par $\|\vec f\|=\mu N$ et obtenir des **conditions de seuil** sur une vitesse, un angle ou un instant.
>
> **Lier dynamique et cinématique**
>
> Savoir passer de $\sum\vec F$ à $\vec a$, puis à $\vec v(t)$ et $\overrightarrow{OM}(t)$ par intégration, y compris quand la force dépend du temps ($F=kt$) ou de la vitesse ($-\lambda v$, équation différentielle), et utiliser les coordonnées polaires et cylindriques pour un mouvement circulaire.
>
> **Valider et discuter un résultat**
>
> Savoir vérifier l'homogénéité, tester des cas limites (masses égales, $\lambda\to0$, $\beta\to0$), comparer à un ordre de grandeur, et confronter un modèle à une mesure en identifiant ses limites (navette Columbia).

> [!tip]- 📖 Rappel de cours
> **Les trois lois de Newton**
>
> **Principe d'inertie** : dans un référentiel galiléen, si $\sum\vec F=\vec0$ le mouvement est rectiligne uniforme (ou le repos), et réciproquement. **Principe fondamental** : $\sum\vec F=m\vec a=\dfrac{\mathrm d\vec p}{\mathrm dt}$ avec $\vec p=m\vec v$. **Action--réaction** : $\vec F_{A\to B}=-\vec F_{B\to A}$ (mêmes norme et droite d'action, sens opposés).
>
> **Méthode pour résoudre un problème de dynamique**
>
> (1) Système et référentiel galiléen. (2) Schéma avec repère adapté. (3) Bilan **exhaustif** des forces (contact : réaction, tension, frottement ; à distance : poids). (4) $\sum\vec F=m\vec a$, écrite avec $\vec a$ dans le repère choisi. (5) Projection sur les axes et résolution. (6) Intégrations pour $\vec v$ et $\overrightarrow{OM}$ avec les conditions initiales. (7) Vérifications.
>
> **Lois du frottement solide (Coulomb)**
>
> Sans glissement : $\|\vec f\|\le\mu_s\|\vec N\|$. Avec glissement : $\vec f$ opposé à la vitesse de glissement, $\|\vec f\|=\mu_d\|\vec N\|$. Angle de frottement $\varphi$ : $\tan\varphi=\mu$ ; la réaction totale reste dans un cône d'angle $\varphi$ autour de la normale.
>
> **Conditions de contact et de liaison**
>
> Un support ne pousse que : $N\ge0$ ; le décollage correspond à $N=0$. Un fil ne tire que : $T\ge0$ ; il se détend si $T=0$. Un fil inextensible impose des relations de déplacement et donc d'accélération entre les points reliés ; une poulie idéale conserve la tension.
>
> **Accélération en coordonnées polaires et cylindriques**
>
> $\vec a=(\ddot r-r\dot\theta^2)\,\vec e_r+(r\ddot\theta+2\dot r\dot\theta)\,\vec e_\theta+\ddot z\,\vec e_z$. Mouvement circulaire uniforme : $\vec a=-r\omega^2\vec e_r=-\dfrac{v^2}r\vec e_r$. La somme des forces est alors **centripète**.
>
> **Ordres de grandeur**
>
> Poids d'un kilogramme : $\approx10$ N ; accélération d'une voiture $2$ à $4~\mathrm{m\,s^{-2}}$ ; freinage d'urgence $\approx8~\mathrm{m\,s^{-2}}$ ; ascenseur $\approx1~\mathrm{m\,s^{-2}}$ ; adhérence pneu--route sèche $\mu\approx0{,}7$, mouillée $\approx0{,}3$, verglacée $\approx0{,}1$ ; poussée d'un lanceur $\approx1{,}2$ à $1{,}5$ fois son poids au décollage.

> [!note]- 🧮 Outils mathématiques
> **Projection et trigonométrie des plans inclinés**
>
> Poids sur un plan d'angle $\varphi$ : $mg\sin\varphi$ (le long de la pente), $mg\cos\varphi$ (perpendiculaire). Valeurs : $\sin30^\circ=\tfrac12$, $\sin60^\circ=\tfrac{\sqrt3}2$, $\cos30^\circ=\tfrac{\sqrt3}2$, $\cos60^\circ=\tfrac12$.
>
> **Systèmes linéaires et substitution**
>
> Deux équations de Newton + une contrainte : éliminer la tension par addition ou soustraction, puis isoler $a$. Contrôler en reportant dans l'autre équation (par exemple, $T$ doit être identique pour les deux blocs).
>
> **Équation différentielle du premier ordre**
>
> $\dot v+\dfrac v\tau=g$ : solution $v=v_\ell+C\,\mathrm e^{-t/\tau}$ avec $v_\ell=g\tau$ ; $C$ par la condition initiale. $\tau$ est le temps caractéristique ($63\%$ à $t=\tau$, $99\%$ à $4{,}6\,\tau$).
>
> **Développements limités**
>
> $\mathrm e^{-x}\approx1-x+\tfrac{x^2}2$, $\ln(1+x)\approx x-\tfrac{x^2}2$, $\cos\theta\approx1-\tfrac{\theta^2}2$ : pour tester une limite ($t\ll\tau$, $\lambda\to0$, petits angles).
>
> **Division membre à membre pour éliminer une inconnue**
>
> Deux projections $N\sin\beta+\dots=\dfrac{mv^2}R$ et $N\cos\beta-\dots=mg$ : leur rapport élimine $N$ et $m$ ; $\tan\beta=\dfrac{v^2}{gR}$ sans frottement.
>
> **Formule d'addition de la tangente et angle de frottement**
>
> $\tan(\beta\pm\varphi)=\dfrac{\tan\beta\pm\tan\varphi}{1\mp\tan\beta\tan\varphi}$ avec $\mu=\tan\varphi$ : écriture compacte des vitesses limites d'un virage relevé.
>
> **Minimum d'une fonction sur un intervalle**
>
> Condition vraie pour tout $\theta\in[-\alpha,\alpha]$ : chercher le cas le plus contraignant (le minimum de $\cos\theta$ est en $\pm\alpha$).
>
> **Analyse dimensionnelle**
>
> $[F]=\mathrm{kg\,m\,s^{-2}}$ ; $[k]=\mathrm{kg\,m\,s^{-3}}$ pour $F=kt$ ; $[\lambda]=\mathrm{kg\,s^{-1}}$ pour $-\lambda v$ ; $[\tau]=[m/\lambda]=\mathrm s$.


## Exercices

- [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex1-exercices-elementaires|Exercice 1 — Exercices élémentaires]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex2-decollage-d-un-corps|Exercice 2 — Décollage d'un corps]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex3-machine-d-atwood|Exercice 3 — Machine d'Atwood]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex4-systeme-de-deux-blocs|Exercice 4 — Système de deux blocs]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex5-voiture-sur-une-bosse|Exercice 5 — Voiture sur une bosse]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex6-navette-columbia|Exercice 6 — (*) Navette Columbia]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex7-chute-avec-frottement-fluide-vitesse-limite|Exercice 7 — Chute avec frottement fluide : vitesse limite]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex8-pendule-conique|Exercice 8 — Pendule conique]]
- [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex9-virage-releve-et-frottement-solide|Exercice 9 — Virage relevé et frottement solide]]
