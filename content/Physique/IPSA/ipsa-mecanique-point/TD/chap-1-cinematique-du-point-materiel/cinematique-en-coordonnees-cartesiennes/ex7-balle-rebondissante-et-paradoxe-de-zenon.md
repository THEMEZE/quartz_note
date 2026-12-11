---
title: "Exercice 7 — Balle rebondissante et paradoxe de Zénon"
tags:
  - td
  - chap-1-cinematique-du-point-materiel
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/index|⬅ Retour]] · <a href="/pdfs/td1_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td1_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

### Exercice 7. Balle rebondissante et paradoxe de Zénon *(facultatif)*

*Difficulté ●●●●○ · ⏱ 45 min · Type : Approfondissement / Exercice non guidé*

Une balle est lâchée sans vitesse initiale d'une hauteur $h_0=1{,}00$ m au-dessus d'un sol horizontal. On néglige les frottements de l'air et on assimile la balle à un point matériel dans le champ de pesanteur $g=9{,}81~\mathrm{m\,s^{-2}}$.
Chaque choc avec le sol est supposé **instantané** : la composante verticale de la vitesse est inversée et **multipliée par** un coefficient de restitution $e$ (avec $0<e<1$) ; on prendra $e=0{,}80$. On repère la balle par son altitude $z$ (axe $Oz$ vertical ascendant, origine au sol), l'origine des temps étant l'instant du lâcher.

> [!question]- 🪝 Accroche
> **Une infinité de rebonds en un temps fini ?**
>
> *Durée de l'introduction : 5 min, avant de lire l'énoncé*
>
> *Vous lâchez un ballon de 1 m de hauteur. Il rebondit, rebondit de plus en plus bas, de plus en plus vite... jusqu'à s'immobiliser. Combien de temps dure ce spectacle ? Et **combien de rebonds** faut-il compter, en théorie ?*
>
> **Idée clé : on répète la même chute libre à vitesse réduite.** Après chaque choc la vitesse est multipliée par $e$ : $v_n=e^nv_0$. Les durées $T_n=2v_n/g=2e^nt_0$ forment une **suite géométrique** de raison $e<1$, dont la somme converge :
> $$t_\infty=t_0+\sum_{n=1}^{\infty}2e^nt_0=t_0\,\frac{1+e}{1-e}.$$
> Le nombre de rebonds est infini, mais la durée est **finie** : c'est le paradoxe de Zénon (Achille et la tortue) en version mécanique.


> [!abstract]- 🧠 À savoir avant
> **Chute libre et temps de vol**
>
> Un point lâché sans vitesse initiale d'une hauteur $h$ atteint le sol à la vitesse $v=\sqrt{2gh}$ après la durée $t=\sqrt{2h/g}=v/g$. Réciproquement, un point lancé verticalement vers le haut à la vitesse $v$ monte jusqu'à $h=\dfrac{v^2}{2g}$ pendant $v/g$, puis retombe en $v/g$ : la durée totale d'un aller-retour est $2v/g$.
>
> **Somme d'une série géométrique**
>
> Pour $|q|<1$ : $\displaystyle\sum_{n=0}^{N}q^n=\frac{1-q^{N+1}}{1-q}\xrightarrow[N\to\infty]{}\frac{1}{1-q}$ et $\displaystyle\sum_{n=1}^{\infty}q^n=\frac{q}{1-q}$.


> [!info]- 🎯 Ce que tu sauras faire
> **Décrire un mouvement répété et sommer une infinité de durées finies**
>
> Savoir exprimer la vitesse, la hauteur et la durée de chaque rebond comme des suites géométriques de raison $e$ (ou $e^2$), en déduire une durée et une distance totales par sommation d'une série, et interpréter physiquement ce résultat (une infinité de rebonds en un temps fini).


> [!tip]- 📖 Rappel de cours
> **Rebonds successifs : trois suites géométriques**
>
> Avec une vitesse d'impact $v_0$ et un coefficient de restitution $e$, après le $n$-ième choc :
> $$v_n=e^n v_0,\qquad h_n=\frac{v_n^2}{2g}=e^{2n}h_0,\qquad T_n=\frac{2v_n}{g}=2\,e^n t_0,$$
> où $T_n$ est la durée séparant le $n$-ième du $(n+1)$-ième choc. L'énergie mécanique perdue à chaque choc est une fraction $1-e^2$ de l'énergie juste avant le choc.


> [!note]- 🧮 Outils mathématiques
> **Suites et séries géométriques**
>
> Terme général $u_n=u_0q^n$. Somme partielle $\displaystyle\sum_{k=0}^{N}q^k=\frac{1-q^{N+1}}{1-q}$. Si $|q|<1$, elle converge vers $\dfrac1{1-q}$ ; sinon elle diverge.
>
> **Logarithme pour résoudre $q^n<\varepsilon$**
>
> $q^n<\varepsilon\iff n\ln q<\ln\varepsilon\iff n>\dfrac{\ln\varepsilon}{\ln q}$ (on inverse l'inégalité car $\ln q<0$ pour $q<1$).
>
> **Aire sous une courbe $z(t)$ ou distance parcourue**
>
> Une distance parcourue par un mobile qui change de sens est la somme des valeurs absolues des déplacements : on compte la montée et la descente séparément.
>
> **Composition de mouvements indépendants**
>
> Dans le champ de pesanteur, les mouvements horizontal et vertical sont indépendants : $x(t)=v_xt$ (uniforme) et $z(t)$ (avec rebonds). Le temps est le même pour les deux : c'est le lien entre eux.


**q1.** - [(a)] Calculer la vitesse $v_0$ de la balle juste avant le premier choc et la durée $t_0$ de la première chute.
- [(b)] Après le $n$-ième choc ($n\ge1$), exprimer la vitesse initiale $v_n$ de la balle, la hauteur maximale $h_n$ atteinte et la durée $T_n$ qui sépare le $n$-ième du $(n+1)$-ième choc, en fonction de $e$, $v_0$, $h_0$ et $t_0$.
- [(c)] Représenter schématiquement $z(t)$ sur les premiers rebonds.

> [!tip]- 💡 Coup de pouce
> Après chaque choc, la balle repart verticalement vers le haut avec la vitesse $e$ fois celle de l'arrivée : c'est un lancer vertical. Utilisez les résultats d'un lancer vertical ($h=v^2/2g$, durée aller-retour $2v/g$).


**q2.** - [(d)] Calculer la durée totale $t_\infty$ entre le lâcher et l'immobilisation (limite), en fonction de $t_0$ et $e$. Application numérique.
- [(e)] Calculer la distance totale $D$ parcourue par la balle. Application numérique.
- [(f)] À partir de quel rebond la hauteur maximale devient-elle inférieure à $1$ mm ?
- [(g)] La balle effectue-t-elle un nombre fini ou infini de rebonds ? Commenter.

> [!tip]- 💡 Coup de pouce
> La durée totale est $t_0+\sum_{n\ge1}T_n$ : une série géométrique de raison $e$. La distance est la somme de la hauteur initiale $h_0$ et des montées-descentes ($2h_n$). Pour (f), résolvez $e^{2n}h_0<10^{-3}$ avec un logarithme.


**q3.** - [(h)] On enregistre le son des chocs d'une balle lâchée sans vitesse initiale d'une hauteur inconnue. Les quatre premiers chocs se produisent aux instants $0{,}45$ s ; $1{,}17$ s ; $1{,}75$ s ; $2{,}21$ s. En déduire le coefficient de restitution $e$ et la hauteur de lâcher $h_0$.
- [(i)] La balle est maintenant **lancée horizontalement** depuis la hauteur $h_0=1{,}00$ m avec la vitesse $v_x=2{,}0~\mathrm{m\,s^{-1}}$, sans frottement à l'impact (la composante horizontale de la vitesse est conservée). Quelle distance horizontale totale $L$ parcourt-elle ? Quelle est la longueur de la première arche ?

> [!tip]- 💡 Coup de pouce
> Pour (h), les intervalles entre chocs successifs sont $T_1,T_2,T_3$ : calculez leurs rapports. Le premier instant de choc est $t_0=\sqrt{2h_0/g}$. Pour (i), le temps est commun aux deux mouvements : la distance horizontale se déduit de la durée totale.


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex3-course-automobile-rattrapage-de-deux-mobiles|Exercice 3 — Course automobile : rattrapage de deux mobiles]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex4-le-dilemme-du-feu-orange|Exercice 4 — Le dilemme du feu orange]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex2-balle-de-golf-mouvement-de-projectile|Exercice 2 — Balle de golf (mouvement de projectile)]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex6-parabole-de-s-rete-et-tir-sur-une-pente|Exercice 6 — Parabole de sûreté et tir sur une pente]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex10-planeur-en-ascendance-trajectoire-helicoidale|Exercice 10 — Planeur en ascendance : trajectoire hélicoïdale]]

