---
title: "Exercice 3 — Course automobile : rattrapage de deux mobiles"
tags:
  - td
  - chap-1-cinematique-du-point-materiel
---

[[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/index|⬅ Retour]] · <a href="/pdfs/td1_PhV111_enonces.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td1_PhV111_aides.pdf" target="_blank" rel="noopener">📄 Aides</a>

### Exercice 3. Course automobile : rattrapage de deux mobiles *(facultatif)*

*Difficulté ●●○○○ · ⏱ 20 min · Type : Entraînement / Exercice non guidé*

Deux pilotes amateurs prennent le départ d'une course sur une longue ligne droite, depuis la même
ligne de départ. Le pilote $A$ démarre à $t=0$ s avec une accélération $a_A = 4~\mathrm{m\,s^{-2}}$.
Le pilote $B$, dont la voiture est plus puissante, démarre avec une accélération $a_B = 5~\mathrm{m\,s^{-2}}$.
$A$ a cependant plus de réflexes que $B$ et démarre une seconde avant lui.
On suppose que les deux voitures partent du repos et que leurs accélérations restent constantes.

> [!question]- 🪝 Accroche
> **Celui qui part en retard peut-il rattraper celui qui part en avance ?**
>
> *Durée de l'introduction : 3 à 5 min, avant de lire l'énoncé*
>
> *Dans une course en ligne droite, un pilote A part une seconde avant son rival B, mais B a une voiture plus puissante. **Qui est devant au bout de 3 secondes ? de 10 secondes ?** Le plus puissant gagne-t-il « tout de suite » ? Peut-on prévoir l'instant exact du dépassement, et même savoir s'il aura lieu ?*
>
> **Idée clé : une loi horaire n'est valable qu'à partir de l'instant de départ.** Pour un mouvement rectiligne uniformément accéléré partant du repos à $t_d$ :
> $$v(t)=a\,(t-t_d),\qquad x(t)=\tfrac12\,a\,(t-t_d)^2\qquad(t\ge t_d).$$
> Le décalage temporel s'applique à la **variable $t$** (on remplace $t$ par $t-t_d$) et non au résultat. « Se rencontrer » signifie **avoir la même abscisse au même instant** : $x_A(t^\star)=x_B(t^\star)$. Une équation du second degré donne deux racines, et **la physique décide** laquelle garder.


> [!abstract]- 🧠 À savoir avant
> **Mouvement rectiligne uniformément accéléré (MRUA)**
>
> Pour un mouvement sur un axe $Ox$ d'accélération constante $a$, partant du repos en $x=0$ à l'instant $t_d$ :
> $$v(t) = a\,(t-t_d), \qquad x(t) = \tfrac{1}{2}\,a\,(t-t_d)^2 \qquad (t \ge t_d).$$
> Avant $t_d$, le mobile est immobile en $x=0$. La loi horaire n'est valable qu'à partir de l'instant de départ.


> [!info]- 🎯 Ce que tu sauras faire
> **Modéliser une situation de rattrapage**
>
> Savoir écrire les lois horaires de deux mobiles avec des origines des temps différentes, poser la condition de rencontre $x_A(t)=x_B(t)$, résoudre l'équation obtenue et **discriminer les solutions physiquement acceptables**.


> [!tip]- 📖 Rappel de cours
> **Condition de rencontre**
>
> Deux mobiles se rencontrent à l'instant $t^\star$ si et seulement si leurs abscisses coïncident : $x_A(t^\star)=x_B(t^\star)$. Une équation du second degré fournit en général deux racines ; il faut vérifier que chacune est compatible avec le domaine de validité des lois horaires utilisées.


> [!note]- 🧮 Outils mathématiques
> **Translation d'une fonction : $f(t-\tau)$**
>
> Le graphe de $t\mapsto f(t-\tau)$ est celui de $f$ **décalé de $\tau$ vers la droite** (retard). C'est exactement ce qui se passe pour $x_B(t)=\tfrac12a_B(t-1)^2$ par rapport à $\tfrac12a_Bt^2$.
>
> **Équation du second degré**
>
> $\alpha t^2+\beta t+\gamma=0\Rightarrow\Delta=\beta^2-4\alpha\gamma$ et $t=\dfrac{-\beta\pm\sqrt\Delta}{2\alpha}$. Les deux racines sont les abscisses des points d'intersection de deux paraboles ; toute racine doit être confrontée au domaine de validité ($t\ge1$ s ici).
>
> **Égalité de carrés et identité remarquable**
>
> $A^2=B^2\iff(A-B)(A+B)=0$. Ici $2t^2=2{,}5(t-1)^2$ devient $\sqrt{a_A}\,t=\pm\sqrt{a_B}\,(t-1)$ : le signe $+$ donne la racine physique, le signe $-$ la racine parasite. Le passage à la racine carrée fait donc le tri automatiquement.
>
> **Extremum par la dérivée**
>
> L'écart $d(t)=x_A-x_B$ est maximal quand $\dot d=0$, c'est-à-dire quand $v_A=v_B$. Un extremum se trouve là où la dérivée s'annule et change de signe.
>
> **Intégrale : l'aire sous la courbe $v(t)$**
>
> $x(t)=\displaystyle\int_{t_d}^{t}v(t')\,\mathrm dt'$. Avec $v=a(t'-t_d)$, l'aire est celle d'un **triangle** : $\tfrac12\times(t-t_d)\times a(t-t_d)=\tfrac12a(t-t_d)^2$. On retrouve la loi horaire sans calcul.


**q1.** À quel instant le pilote $B$ rattrape-t-il le pilote $A$ ?

> [!tip]- 💡 Coup de pouce
> Choisissez une origine des temps unique (le départ de $A$), écrivez la loi horaire de chaque voiture en tenant compte de l'instant de départ de $B$, puis traduisez « $B$ rattrape $A$ » par une égalité de positions.


**q2.** (*) Entraînement : à quel instant l'écart entre les deux voitures est-il maximal, et que vaut-il ?

> [!tip]- 💡 Coup de pouce
> L'écart $d(t)=x_A(t)-x_B(t)$ est maximal quand sa dérivée s'annule, c'est-à-dire quand les deux vitesses sont égales.


> [!note] 🔗 Voir aussi
> [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex4-le-dilemme-du-feu-orange|Exercice 4 — Le dilemme du feu orange]] · [[physique/IPSA/ipsa-mecanique-point/TD/chap-1-cinematique-du-point-materiel/cinematique-en-coordonnees-cartesiennes/ex7-balle-rebondissante-et-paradoxe-de-zenon|Exercice 7 — Balle rebondissante et paradoxe de Zénon]]

