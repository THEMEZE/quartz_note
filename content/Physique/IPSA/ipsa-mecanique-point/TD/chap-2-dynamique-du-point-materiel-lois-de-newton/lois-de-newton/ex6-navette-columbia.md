---
title: "Exercice 6 — (*) Navette Columbia"
tags:
  - td
  - chap-2-dynamique-du-point-materiel-lois-de-newton
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/index|⬅ Retour]] · <a href="/pdfs/td4_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td4_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

### Exercice 6. (*) Navette Columbia *(facultatif)*

*Difficulté ●●○○○ · ⏱ 25 min · Type : Entraînement / Esprit critique*

Lors de son premier vol en 1981, la navette spatiale Columbia faisait partie d'un ensemble de masse $m=2{,}0\times10^6$ kg qui développait une poussée totale $F=2{,}85\times10^7$ N. On suppose le décollage vertical, dans le champ de pesanteur $g=9{,}81~\mathrm{m\,s^{-2}}$ ; la navette est assimilée à un point matériel et on néglige les frottements de l'air.

> [!question]- 🪝 Accroche
> **Vérifier un chiffre de presse**
>
> *Durée de l'introduction : 3 min*
>
> *Un journal annonce que la navette atteint $33{,}5$ m/s six secondes après le décollage. **Avec seulement la masse et la poussée**, pouvez-vous vérifier ce chiffre ? Si l'écart est de $20\%$, qui a tort : le journaliste ou le modèle ?*
>
> **Idée clé : bilan des forces, puis intégration.** Poussée vers le haut, poids vers le bas : $ma=F-mg$. Avec $a$ constante : $v=at$. La comparaison avec la mesure indique ce que le modèle néglige.


> [!abstract]- 🧠 À savoir avant
> **Poussée d'un moteur-fusée**
>
> La poussée est la force exercée sur la fusée par les gaz éjectés. Pour un décollage vertical, avec masse $m$ constante : $F-mg=ma$.


> [!info]- 🎯 Ce que tu sauras faire
> **Comparer un modèle à une mesure et expliquer l'écart**
>
> Savoir appliquer la 2\textsuperscript{e} loi à un décollage, intégrer une accélération constante, comparer à une donnée expérimentale et identifier les hypothèses du modèle qui expliquent un écart.


> [!tip]- 📖 Rappel de cours
> **Décollage vertical**
>
> $a=\dfrac Fm-g$. Il faut $F>mg$ pour décoller. Avec $a$ constante partant du repos : $v=at$, $z=\tfrac12at^2$.


> [!note]- 🧮 Outils mathématiques
> **Notation scientifique**
>
> $2{,}85\times10^7/2{,}0\times10^6=14{,}25$ : manipuler les puissances de dix sans calculatrice.
>
> **Écart relatif**
>
> $\dfrac{|v_{\rm mesuré}-v_{\rm modèle}|}{v_{\rm mesuré}}=\dfrac{33{,}5-26{,}6}{33{,}5}\approx21\%$.
>
> **Résolution inverse**
>
> Pour trouver la masse moyenne qui donnerait $\bar a=33{,}5/6$ : $\bar m=\dfrac{F}{g+\bar a}$.


**q1.** - [(a)] Quelle était l'accélération de l'ensemble à pleine puissance ?
- [(b)] Selon les rapports de presse, $6{,}0$ s après s'être dégagée de la tour de soutien, la navette avait une vitesse de $33{,}5~\mathrm{m\,s^{-1}}$. Vérifier si les rapports sont corrects.
- [(c)] Proposer une explication s'il y a une différence.

> [!tip]- 💡 Coup de pouce
> Bilan sur l'axe vertical : poussée, poids. Supposez l'accélération constante et la vitesse initiale nulle. Pour (c), demandez-vous quelles grandeurs ont été supposées constantes.


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex1-exercices-elementaires|Exercice 1 — Exercices élémentaires]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex2-decollage-d-un-corps|Exercice 2 — Décollage d'un corps]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex3-machine-d-atwood|Exercice 3 — Machine d'Atwood]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex4-systeme-de-deux-blocs|Exercice 4 — Système de deux blocs]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex5-voiture-sur-une-bosse|Exercice 5 — Voiture sur une bosse]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex7-chute-avec-frottement-fluide-vitesse-limite|Exercice 7 — Chute avec frottement fluide : vitesse limite]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex8-pendule-conique|Exercice 8 — Pendule conique]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex9-virage-releve-et-frottement-solide|Exercice 9 — Virage relevé et frottement solide]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-4-quantite-de-mouvement-systemes-de-points-collisions/etude-des-chocs/ex4-systeme-pendule-bloc|Exercice 4 — (*) Système pendule-bloc]] · [[physique/IPSA/ipsa-mecanique-point/Mini-Projet/application-a-la-propulsion-spatiale/mini-projet-phv111-conservation-de-la-quantite-de-mouvement-et-equation-de-tsiolkovski/ex5-seance-2-equation-de-tsiolkovski-propulsion-par-ejection-de-masse|Exercice 5 — Séance 2 -- Équation de Tsiolkovski : propulsion par éjection de masse]]

