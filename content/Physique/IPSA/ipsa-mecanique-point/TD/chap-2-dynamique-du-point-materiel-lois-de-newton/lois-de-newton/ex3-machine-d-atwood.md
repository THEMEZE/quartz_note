---
title: "Exercice 3 — Machine d'Atwood"
tags:
  - td
  - chap-2-dynamique-du-point-materiel-lois-de-newton
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/index|⬅ Retour]] · <a href="/pdfs/td4_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td4_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

### Exercice 3. Machine d'Atwood

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 40 min · Type : Application / Fondamental*

La machine d'Atwood est constituée de deux masses $m_1$ et $m_2$ ($m_2>m_1$) reliées par un fil passant par une poulie. On néglige les masses de la poulie et du fil, on suppose le fil inextensible, la poulie sans frottement, et on prendra $g=9{,}81~\mathrm{m\,s^{-2}}$. À $t=0$, les masses sont lâchées sans vitesse.

> [!question]- 🪝 Accroche
> **Ralentir la chute pour la mesurer**
>
> *Durée de l'introduction : 3 min*
>
> *Au XVIII\textsuperscript{e} siècle, la chute libre est trop rapide pour être mesurée précisément. Comment **ralentir** une chute, sans changer la gravité ? Que se passe-t-il si les deux masses sont presque égales ? Et si l'une est énorme ?*
>
> **Idée clé : deux masses liées partagent la même accélération (en norme).** L'accélération est $a=\dfrac{m_2-m_1}{m_1+m_2}\,g$ : elle est d'autant plus petite que les masses sont proches. Le fil transmet une tension $T$ comprise entre $m_1g$ et $m_2g$.


> [!abstract]- 🧠 À savoir avant
> **Fil idéal sur une poulie idéale**
>
> Pour un fil sans masse passant sur une poulie sans masse ni frottement, la tension a la même norme $T$ en tout point du fil. Un fil inextensible impose que les déplacements des deux extrémités soient égaux et opposés : $z_1+z_2=\text{cte}$.


> [!info]- 🎯 Ce que tu sauras faire
> **Traiter un système lié par un fil**
>
> Savoir isoler chaque masse, choisir un repère pour chacune, écrire la 2\textsuperscript{e} loi, traduire l'inextensibilité du fil par une relation entre accélérations, résoudre le système et vérifier les cas limites.


> [!tip]- 📖 Rappel de cours
> **Méthode pour un système de solides liés**
>
> On isole **chaque** solide, on écrit sa 2\textsuperscript{e} loi, et on ajoute les relations de liaison (fil inextensible, contact). Si l'on choisit un axe $Oz$ vertical ascendant commun, l'inextensibilité donne $a_1=-a_2$.


> [!note]- 🧮 Outils mathématiques
> **Résolution d'un système linéaire**
>
> Deux équations $T-m_1g=m_1a_1$, $T-m_2g=m_2a_2$ avec $a_2=-a_1$ : on soustrait pour éliminer $T$.
>
> **Mouvement uniformément accéléré**
>
> Départ du repos : $v=at$, $d=\tfrac12at^2$.
>
> **Étude de cas limites**
>
> $m_1=m_2\Rightarrow a=0$ ; $m_1\to0\Rightarrow a\to g$, $T\to0$ ; $m_2\gg m_1\Rightarrow a\to g$, $T\to2m_1g$. Un résultat doit passer ces tests.


**q1.** - [(a)] Pour chaque masse, tracer un repère et représenter les forces.
- [(b)] Appliquer le principe fondamental à chaque masse et le projeter sur les axes choisis.

> [!tip]- 💡 Coup de pouce
> Chaque masse subit son poids et la tension du fil. Choisissez le même axe vertical ascendant pour les deux (une seule contrainte cinématique à écrire ensuite).


**q2.** - [(c)] Déterminer les accélérations $a_1$ et $a_2$ des masses.
- [(d)] En déduire la distance parcourue à l'instant $t$ par les deux masses.
- [(e)] Quelle est la tension du fil ?
- [(f)] Que devient l'accélération $a_2$ pour $m_2\gg m_1$ ?

> [!tip]- 💡 Coup de pouce
> Le fil est inextensible : si $m_1$ monte de $\delta$, $m_2$ descend de $\delta$. En déduire la relation entre $a_1$ et $a_2$, puis soustraire les deux équations.


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex1-exercices-elementaires|Exercice 1 — Exercices élémentaires]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex2-decollage-d-un-corps|Exercice 2 — Décollage d'un corps]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex4-systeme-de-deux-blocs|Exercice 4 — Système de deux blocs]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex5-voiture-sur-une-bosse|Exercice 5 — Voiture sur une bosse]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex6-navette-columbia|Exercice 6 — (*) Navette Columbia]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex7-chute-avec-frottement-fluide-vitesse-limite|Exercice 7 — Chute avec frottement fluide : vitesse limite]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex8-pendule-conique|Exercice 8 — Pendule conique]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-2-dynamique-du-point-materiel-lois-de-newton/lois-de-newton/ex9-virage-releve-et-frottement-solide|Exercice 9 — Virage relevé et frottement solide]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-4-quantite-de-mouvement-systemes-de-points-collisions/etude-des-chocs/ex4-systeme-pendule-bloc|Exercice 4 — (*) Système pendule-bloc]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-4-quantite-de-mouvement-systemes-de-points-collisions/etude-des-chocs/ex5-pendule-balistique|Exercice 5 — (*) Pendule balistique]]

