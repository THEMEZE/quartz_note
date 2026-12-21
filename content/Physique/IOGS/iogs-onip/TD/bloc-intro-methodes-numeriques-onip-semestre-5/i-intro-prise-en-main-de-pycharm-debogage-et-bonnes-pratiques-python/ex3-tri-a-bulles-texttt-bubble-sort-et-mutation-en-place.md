---
title: "Exercice 3 — Tri à bulles (\\texttt{bubble\\_sort}) et mutation en place"
tags:
  - td
  - bloc-intro-methodes-numeriques-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-intro-methodes-numeriques-onip-semestre-5/i-intro-prise-en-main-de-pycharm-debogage-et-bonnes-pratiques-python/index|⬅ Retour]] · <a href="/pdfs/bloc_intro_td01_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_intro_td01_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_intro_td01_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_intro_td01_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 3. Tri à bulles (\texttt{bubble\_sort}) et mutation en place

*⭐ Indispensable · Difficulté ●○○○○ · ⏱ 20 min · Type : Débogage + amélioration de la qualité du code*

On fournit \texttt{bubble\_sort.py}, un tri à bulles qui trie en fait
la liste dans l'ordre **décroissant** au lieu de croissant. Il faut
identifier la cause avec le débogueur, corriger, puis discuter un effet
de bord discret mais important : la fonction modifie la liste passée en
argument *en place*.

> [!question]- 🪝 Accroche
> **Les grosses valeurs « remontent » comme des bulles**
>
> *Durée de l'introduction : 3 min*
>
> *Après la première passe sur la liste, quel élément est certain d'être à sa place définitive ? Et après la deuxième passe ?*
>
> **Après la passe $i$, les $i$ plus grands éléments sont à leur place définitive, en fin de liste.** Cet invariant justifie à la fois la correction de l'algorithme et la réduction de la borne de la boucle interne.


> [!abstract]- 🧠 À savoir avant
> **Principe du tri à bulles**
>
> À chaque passage, on parcourt la liste et on échange deux éléments
> adjacents s'ils ne sont pas dans le bon ordre. Après $i$ passages,
> les $i$ plus grands éléments sont correctement placés en fin de
> liste : on peut donc réduire la zone parcourue d'un élément à chaque
> passage supplémentaire.


> [!info]- 🎯 Ce que tu sauras faire
> **Retrouver un bug de comparaison inversée**
>
> Diagnostiquer, à l'aide du débogueur, pourquoi un tri renvoie
> l'ordre inverse de celui attendu.
>
> **Comprendre la mutation en place**
>
> Observer qu'une fonction Python peut modifier un objet (ici une
> liste) reçu en argument, sans avoir besoin de renvoyer explicitement
> un nouvel objet.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Préparer le terrain pour la régression linéaire**
>
> La mutation en place est un sujet transversal qui réapparaît, sous
> une forme plus subtile, dans l'exercice sur la régression linéaire
> bruitée (\texttt{bloc1\_td01\_ex05}) : ne pas hésiter à l'amorcer ici sans
> trop insister sur l'efficacité algorithmique elle-même.


> [!tip]- 📖 Rappel de cours
> **Code original fourni (\texttt{bubble\_sort.py})**
>
> \begin{verbatim}
> def bubble_sort(arr):
>     n = len(arr)
>     for i in range(n):
>         for j in range(0, n - i - 1):
>             if arr[j] < arr[j + 1]:
>                 arr[j], arr[j + 1] = arr[j + 1], arr[j]
>     return arr
>
>
> unsorted_list = [64, 34, 25, 12, 22, 11, 90]
>
> # Expected output: [11, 12, 22, 25, 34, 64, 90]
> print("Sorted list:", bubble_sort(unsorted_list))
> \end{verbatim}
> La condition d'échange est \texttt{arr[j] < arr[j+1]} : elle échange
> donc les éléments quand le premier est plus **petit**, ce qui
> fait remonter les plus **petits** éléments en fin de liste — un
> tri décroissant, contrairement au commentaire « Expected output ».
>
> **Code corrigé et documenté (\texttt{bubble\_sort.py})**
>
> \begin{verbatim}
> def bubble_sort(values: list[int]) -> list[int]:
>     """Trie une liste d'entiers dans l'ordre croissant."""
>     number_of_values = len(values)
>
>     # A chaque passage, le plus grand element encore non place
>     # est deplace vers la fin de la liste.
>     for pass_number in range(number_of_values):
>
>         # La partie situee apres cet indice est deja triee :
>         # elle n'a plus besoin d'etre parcourue.
>         for index in range(0, number_of_values - pass_number - 1):
>
>             # Pour un ordre CROISSANT, on echange si l'element
>             # de gauche est plus GRAND que celui de droite.
>             if values[index] > values[index + 1]:
>                 values[index], values[index + 1] = (
>                     values[index + 1],
>                     values[index]
>                 )
>
>     return values
> \end{verbatim}
>
> **Démarche de débogage conseillée**
>
> 1. Exécuter le code original et comparer avec le commentaire
>     « Expected output ».
> 2. Poser un point d'arrêt dans la boucle interne et suivre la
>     liste après chaque échange.
> 3. Demander : « quel élément remonte en fin de liste à la fin
>     de la première passe ? » (attendu : 90, le plus grand ; dans
>     l'original c'est 11, le plus petit).
> 4. Corriger le sens de la comparaison et vérifier.
> 5. Afficher \texttt{unsorted\_list} après l'appel : la variable
>     d'origine a elle aussi été triée (mutation en place).


> [!note]- 🧮 Outils mathématiques
> **Nombre de comparaisons**
>
> Sans arrêt anticipé, la passe $i$ ($i=0,\dots,n-2$) fait $n-1-i$ comparaisons : $\sum_{i=0}^{n-2}(n-1-i)=\dfrac{n(n-1)}{2}=\Theta(n^2)$, **quelle que soit la liste**. Pour $n=10$ : 45 comparaisons, vérifié aussi bien sur une liste triée que sur une liste inversée.


**q1.** Exécuter \texttt{bubble\_sort.py}. Le résultat correspond-il au
commentaire « Expected output » ? Identifier la ligne responsable.

> [!tip]- 💡 Coup de pouce
> Suivez la liste après le premier échange dans la boucle interne : le
> plus petit ou le plus grand élément remonte-t-il en fin de liste ?


> [!success]- ✅ Correction
> La condition arr[j] < arr[j+1] trie en ordre décroissant.


> [!example]- 📝 Solution détaillée
> **Diagnostic**
>
> Le résultat affiché est \texttt{[90, 64, 34, 25, 22, 12, 11]} :
> décroissant, alors que le commentaire annonçait un ordre
> croissant. La condition d'échange \texttt{arr[j] < arr[j+1]} fait
> remonter les plus petits éléments à la fin, ce qui produit un tri
> décroissant.


**q2.** Corriger la fonction pour obtenir un tri croissant. Valider sur
\texttt{[64, 34, 25, 12, 22, 11, 90]}, \texttt{[]}, \texttt{[1]},
\texttt{[3, 1, 3, 2]} et le pire cas \texttt{[5, 4, 3, 2, 1]}.

> [!tip]- 💡 Coup de pouce
> Il suffit d'inverser le sens de la comparaison, pas de trier la
> liste par un autre moyen.


> [!success]- ✅ Correction
> Remplacer arr[j] < arr[j+1] par values[index] > values[index+1].


> [!example]- 📝 Solution détaillée
> **Correction et validation**
>
> Avec \texttt{values[index] > values[index+1]}, tous les cas
> proposés sont correctement triés en ordre croissant, y compris
> la liste vide et la liste à un seul élément (aucune itération de
> boucle n'est alors nécessaire).


**q3.** Que vaut \texttt{unsorted\_list} *après* l'appel à
\texttt{bubble\_sort(unsorted\_list)} ? Pourquoi ?

> [!tip]- 💡 Coup de pouce
> La fonction échange les éléments avec la notation
> \texttt{arr[j], arr[j+1] = arr[j+1], arr[j]} : sur quel objet
> opère-t-elle réellement ?


> [!success]- ✅ Correction
> La liste d'origine est triée aussi : la fonction modifie l'objet reçu en place.


> [!example]- 📝 Solution détaillée
> **Mutation en place**
>
> En Python, une liste est un objet *mutable* : le paramètre
> \texttt{arr} (ou \texttt{values}) référence le même objet que
> \texttt{unsorted\_list} dans le code appelant, sans en faire une
> copie. Les échanges effectués à l'intérieur de la fonction
> modifient donc directement la liste d'origine, qui se retrouve
> triée après l'appel — même si l'on n'utilise pas la valeur de
> retour de la fonction.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Traitement du signal**
>
> Le filtre médian (suppression du bruit impulsionnel) trie localement une fenêtre de $k$ échantillons : le coût du tri intervient directement dans le coût du filtre.


> [!warning]- 🪤 Écueils classiques
> **Masquer le bug plutôt que le corriger**
>
> Certains étudiants inversent la liste avec \texttt{.reverse()} ou
> \texttt{[::-1]} pour « corriger » le résultat : cela masque le
> symptôme sans corriger l'algorithme lui-même. Demander explicitement
> de corriger la comparaison dans la boucle.
>
> **Perte de stabilité avec <= ou >=**
>
> Remplacer \texttt{<} par \texttt{<=} ou \texttt{>=} peut laisser le
> résultat faux, ou faire des échanges inutiles d'éléments égaux.
> Tester avec des doublons, par exemple \texttt{[3, 1, 3, 2]}.
>
> **Confusion sur la borne n - i - 1**
>
> Faire dessiner l'état de la liste après chaque passe : la fin de
> liste est déjà triée, inutile de la reparcourir ; le « -1 » évite de
> sortir de la liste avec \texttt{j+1}.


> [!success]- 🏁 Bilan pédagogique
> **Aliasing : un sujet transversal**
>
> \texttt{bubble\_sort} modifie la liste *en place* ; c'est pour
> cela que la fonction n'a même pas besoin de renvoyer un nouvel
> objet pour que l'appelant voie le résultat trié. Cette même
> propriété devient une source d'effets de bord non désirés dans
> l'exercice sur la régression linéaire (\texttt{bloc1\_td01\_ex05}).


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-intro-methodes-numeriques-onip-semestre-5/i-intro-prise-en-main-de-pycharm-debogage-et-bonnes-pratiques-python/ex5-regression-lineaire-bruitee-et-effets-de-bord|Exercice 5 — Régression linéaire bruitée et effets de bord]] · [[physique/IOGS/iogs-onip/TD/bloc-intro-methodes-numeriques-onip-semestre-5/i-intro-prise-en-main-de-pycharm-debogage-et-bonnes-pratiques-python/ex2-recherche-dichotomique-recursive-texttt-binary-search|Exercice 2 — Recherche dichotomique récursive (\texttt{binary\_search})]] · [[physique/IOGS/iogs-onip/TD/bloc-intro-methodes-numeriques-onip-semestre-5/i-intro-prise-en-main-de-pycharm-debogage-et-bonnes-pratiques-python/ex6-somme-des-elements-d-une-liste-mauvais-argument-d-appel|Exercice 6 — Somme des éléments d'une liste : mauvais argument d'appel]]

