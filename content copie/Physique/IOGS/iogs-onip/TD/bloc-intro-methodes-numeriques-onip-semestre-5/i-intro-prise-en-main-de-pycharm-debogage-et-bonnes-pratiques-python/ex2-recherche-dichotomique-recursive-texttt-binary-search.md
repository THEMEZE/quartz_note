---
title: "Exercice 2 — Recherche dichotomique récursive (\\texttt{binary\\_search})"
tags:
  - td
  - bloc-intro-methodes-numeriques-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-intro-methodes-numeriques-onip-semestre-5/i-intro-prise-en-main-de-pycharm-debogage-et-bonnes-pratiques-python/index|⬅ Retour]] · <a href="/pdfs/bloc_intro_td01_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_intro_td01_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_intro_td01_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_intro_td01_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 2. Recherche dichotomique récursive (\texttt{binary\_search})

*⭐ Indispensable · Difficulté ●●○○○ · ⏱ 25 min · Type : Débogage + amélioration de la qualité du code*

On fournit \texttt{binary\_search.py}, une recherche dichotomique
récursive dans une liste triée qui renvoie un résultat *faux sans
planter* : elle affiche que 10 n'est pas présent dans la liste
\texttt{[2, 3, 4, 10, 40]}, alors qu'il est bien à l'indice 3. Il faut
localiser le bug avec le débogueur, le corriger, puis améliorer la
lisibilité du code (noms, docstring, annotations de type).

> [!question]- 🪝 Accroche
> **Trouver un mot parmi un million, en 20 coups**
>
> *Durée de l'introduction : 4 min*
>
> *Un dictionnaire trié contient $10^6$ mots. En ouvrant au milieu et en éliminant une moitié à chaque fois, combien d'ouvertures au pire faut-il pour trouver (ou conclure à l'absence) d'un mot ?*
>
> **Chaque comparaison divise la zone de recherche par deux** : il faut au plus $\lfloor\log_2 n\rfloor+1$ comparaisons ; pour $n=10^6$ : $\log_2 10^6\approx 19{,}93$, donc **20** comparaisons au pire, contre $10^6$ pour un parcours linéaire.


> [!abstract]- 🧠 À savoir avant
> **Principe de la recherche dichotomique**
>
> Sur une liste triée par ordre croissant, on compare la cible à
> l'élément central : si la cible est plus grande, elle se trouve dans
> la moitié droite ; si elle est plus petite, dans la moitié gauche.
> On répète récursivement jusqu'à trouver la cible, ou jusqu'à ce que
> la zone de recherche soit vide (indice de fin \textless\ indice de
> début), auquel cas la valeur est absente.


> [!info]- 🎯 Ce que tu sauras faire
> **Déboguer par hypothèse, pas au hasard**
>
> Observer un symptôme (résultat faux), formuler une hypothèse sur sa
> cause, puis utiliser le débogueur pour la vérifier — plutôt que de
> modifier le code par tâtonnement.
>
> **Écrire du code lisible et documenté**
>
> Utiliser des noms de variables explicites, une docstring au format
> numpydoc et des annotations de type.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Un bug silencieux est le plus dangereux**
>
> Insister sur le fait que le programme ne plante pas et affiche
> pourtant un résultat faux : c'est le type de bug le plus dangereux,
> car rien n'attire spontanément l'attention dessus. Encourager
> l'écriture de cas de test avant même de corriger.


> [!tip]- 📖 Rappel de cours
> **Code original fourni (\texttt{binary\_search.py})**
>
> \begin{verbatim}
> def binary_search(arr, low, high, x):
>     if high < low:
>         return -1
>     mid = (low + high) // 2
>     if arr[mid] == x:
>         return mid
>     elif arr[mid] < x:
>         return binary_search(arr, low, mid - 1, x)
>     else:
>         return binary_search(arr, mid + 1, high, x)
>
> sorted_list = [2, 3, 4, 10, 40]
> x = 10
>
> result = binary_search(sorted_list, 0, len(sorted_list) - 1, x)
> if result != -1:
>     print(f"{x} is present at index {result}")
> else:
>     print(f"{x} is not present in list")
> \end{verbatim}
> Sortie observée : \texttt{"10 is not present in list"} — un résultat
> **faux**, puisque 10 est bien à l'indice 3.
>
> **Localisation du bug**
>
> Les deux branches récursives sont **inversées**. Si
> \texttt{arr[mid] < x}, la cible est dans la partie **droite**
> (indices \texttt{mid+1} à \texttt{high}), mais le code original
> cherche à gauche (\texttt{low} à \texttt{mid-1}) ; c'est l'inverse
> dans le \texttt{else}. Trace d'exécution sur
> \texttt{arr = [2, 3, 4, 10, 40]}, \texttt{x = 10} :
> \begin{verbatim}
> appel 1 : low=0, high=4, mid=2, arr[2]=4 < 10 -> appelle (0, 1)   [devrait être (3, 4)]
> appel 2 : low=0, high=1, mid=0, arr[0]=2 < 10 -> appelle (0, -1)
> appel 3 : high < low -> renvoie -1
> \end{verbatim}
>
> **Code corrigé et documenté (\texttt{binary\_search.py})**
>
> \begin{verbatim}
> def binary_search(
>     sorted_values: list[int],
>     lower_index: int,
>     upper_index: int,
>     target: int
> ) -> int:
>     """
>     Recherche un element dans une liste triee par dichotomie.
>
>     Parameters
>     ----------
>     sorted_values : list[int]
>         Liste d'entiers triee dans l'ordre croissant.
>     lower_index : int
>         Indice de debut de la zone de recherche.
>     upper_index : int
>         Indice de fin de la zone de recherche.
>     target : int
>         Valeur recherchee.
>
>     Returns
>     -------
>     int
>         Indice de la valeur recherchee si elle est presente,
>         -1 sinon.
>     """
>     # Si la zone de recherche est vide, la valeur n'est pas presente.
>     if upper_index < lower_index:
>         return -1
>
>     # On choisit l'indice situe au milieu de la zone de recherche.
>     middle_index = (lower_index + upper_index) // 2
>
>     # Si la valeur centrale est la cible, la recherche est terminee.
>     if sorted_values[middle_index] == target:
>         return middle_index
>
>     # Si la valeur centrale est plus petite que la cible, la cible
>     # se trouve necessairement dans la partie DROITE (liste triee).
>     elif sorted_values[middle_index] < target:
>         return binary_search(
>             sorted_values, middle_index + 1, upper_index, target
>         )
>
>     # Sinon, la cible se trouve dans la partie gauche.
>     else:
>         return binary_search(
>             sorted_values, lower_index, middle_index - 1, target
>         )
> \end{verbatim}
> Points forts : logique corrigée, noms explicites, docstring
> numpydoc, annotations de type, commentaires expliquant le
> raisonnement. Point à améliorer : les variables globales
> \texttt{sorted\_values} et \texttt{target} masquent (« shadowing »)
> les paramètres de même nom — bon prétexte pour parler de portée des
> variables ; il manque aussi une garde
> \texttt{if \_\_name\_\_ == "\_\_main\_\_":}.
>
> **Démarche de débogage conseillée**
>
> 1. Exécuter le code original et constater le message erroné.
> 2. Poser un point d'arrêt sur la ligne du calcul de \texttt{mid}
>     (Ctrl+F8), lancer le débogueur (Maj+F9).
> 3. Observer \texttt{low}, \texttt{high}, \texttt{mid} et
>     \texttt{arr[mid]} à chaque appel dans le panneau Variables.
> 4. Faire remarquer que \texttt{arr[mid]=4 < 10} mais que la
>     recherche continue pourtant vers la gauche.
> 5. Faire formuler la règle : liste triée croissante, valeur
>     centrale plus petite que la cible $\Rightarrow$ chercher à
>     droite.
> 6. Corriger, relancer, valider avec plusieurs cas de test.


> [!note]- 🧮 Outils mathématiques
> **Majoration de la taille de la zone de recherche**
>
> Soit $m=\text{haut}-\text{bas}+1$ la taille de la zone et $\text{mid}=\lfloor(\text{bas}+\text{haut})/2\rfloor$. La sous-zone de gauche contient $\lfloor (m-1)/2\rfloor$ éléments, celle de droite $\lceil (m-1)/2\rceil=\lfloor m/2\rfloor$. Donc **la taille est au plus divisée par deux** : après $k$ appels elle vaut au plus $\lfloor n/2^k\rfloor$. La récursion s'arrête quand la taille est nulle, c'est-à-dire pour $k\le\lfloor\log_2 n\rfloor+1$.
>
> **Invariant**
>
> Si la cible est présente, elle se trouve toujours dans $[\text{bas},\text{haut}]$. Cet invariant est préservé **uniquement** si l'on choisit la bonne moitié : c'est exactement ce que l'inversion des deux appels récursifs de l'original viole.


**q1.** Exécuter \texttt{binary\_search.py}. Le résultat affiché
(\texttt{"10 is not present in list"}) est-il correct ? Utiliser le
débogueur pour identifier précisément où le raisonnement échoue.

> [!tip]- 💡 Coup de pouce
> Posez un point d'arrêt sur la ligne de calcul de \texttt{mid} et
> observez \texttt{arr[mid]} comparé à \texttt{x} à chaque appel.


> [!success]- ✅ Correction
> Les branches elif/else de la récursion sont inversées.


> [!example]- 📝 Solution détaillée
> **Diagnostic**
>
> Le résultat est faux : 10 est présent à l'indice 3. En suivant
> l'exécution, on constate qu'à l'appel 1, \texttt{arr[mid]=4} est
> plus petit que la cible \texttt{10}, ce qui devrait orienter la
> recherche vers la *droite* (indices 3 à 4) ; or le code
> appelle \texttt{binary\_search(arr, low, mid-1, x)}, c'est-à-dire
> la partie *gauche*. Les deux branches récursives sont
> inverties.


**q2.** Corriger le bug, puis vérifier le résultat sur les cas de test :
cible 10 (attendu : indice 3), cible 2 (indice 0), cible 40 (indice
4), cible 5 (absente, -1), liste vide (-1), liste à un seul élément.

> [!tip]- 💡 Coup de pouce
> Dans la branche \texttt{arr[mid] < x}, il faut appeler
> \texttt{binary\_search(arr, mid + 1, high, x)}.


> [!success]- ✅ Correction
> Échanger les deux appels récursifs des branches elif et else.


> [!example]- 📝 Solution détaillée
> **Correction et validation**
>
> Après échange des deux appels récursifs, tous les cas de test
> suivants sont vérifiés :
>
> \begin{center}
> \begin{tabular}{lcc}
> \hline
> Liste & Cible & Résultat attendu \\
> \hline
> \texttt{[2,3,4,10,40]} & 10 & 3 \\
> \texttt{[2,3,4,10,40]} & 2 & 0 \\
> \texttt{[2,3,4,10,40]} & 40 & 4 \\
> \texttt{[2,3,4,10,40]} & 5 & -1 \\
> \texttt{[]} & 1 & -1 \\
> \texttt{[7]} & 7 & 0 \\
> \hline
> \end{tabular}
> \end{center}


**q3.** Pourquoi la liste doit-elle impérativement être triée pour que
l'algorithme fonctionne ? Combien de comparaisons au maximum sont
nécessaires pour une liste de 1 000 000 d'éléments ?

> [!tip]- 💡 Coup de pouce
> À chaque appel récursif, la zone de recherche est divisée par deux.


> [!success]- ✅ Correction
> Environ log2(1 000 000) $\approx$ 20 comparaisons au maximum.


> [!example]- 📝 Solution détaillée
> **Rôle du tri et complexité**
>
> L'algorithme décide de quel côté chercher en comparant la cible
> à \texttt{arr[mid]} : ce raisonnement n'est valable que si la
> liste est triée (sinon la cible pourrait très bien se trouver du
> « mauvais » côté sans que l'algorithme ne le sache). Comme la
> zone de recherche est divisée par 2 à chaque appel, il faut au
> maximum $\lceil \log_2(n) \rceil$ comparaisons, soit environ 20
> pour $n = 1\,000\,000$ — une complexité logarithmique bien plus
> favorable qu'une recherche linéaire en $O(n)$.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Calcul scientifique**
>
> Même principe que la méthode de la bissection pour trouver le zéro d'une fonction continue (théorème des valeurs intermédiaires).
>
> **Génie logiciel**
>
> \texttt{git bisect} localise le commit qui a introduit un bug par dichotomie sur l'historique.


> [!warning]- 🪤 Écueils classiques
> **Corriger le symptôme plutôt que la cause**
>
> Certains étudiants inversent la comparaison (\texttt{<} en
> \texttt{>}) au lieu d'inverser les appels : le code renvoie alors un
> résultat correct sur l'exemple donné par chance, mais le sens de la
> logique reste faux. Faire tester avec la valeur 2, la valeur 40 et
> une valeur absente comme 5 pour démasquer ce faux correctif.
>
> **Déboguer sans méthode**
>
> D'autres trient la liste ou ajoutent des \texttt{print} un peu
> partout sans formuler d'hypothèse claire : reprendre avec le
> débogueur et, si besoin, dessiner l'arbre des appels récursifs sur
> papier avec les indices \texttt{low}/\texttt{high} à chaque étape.


> [!tip]- 🎙️ Conseils d'animation
> **Ne pas donner la solution trop vite**
>
> Le bug est un classique : la structure du code est bonne, seules les
> branches sont inversées. Laisser les étudiants formuler l'hypothèse
> eux-mêmes après observation du débogueur.


> [!success]- 🏁 Bilan pédagogique
> **Un résultat correct n'est pas toujours un résultat vrai**
>
> Un programme qui ne plante pas peut quand même être faux : toujours
> comparer avec un résultat attendu, sur plusieurs cas de test
> (valeur présente en début, en fin, absente, liste vide).


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-intro-methodes-numeriques-onip-semestre-5/i-intro-prise-en-main-de-pycharm-debogage-et-bonnes-pratiques-python/ex3-tri-a-bulles-texttt-bubble-sort-et-mutation-en-place|Exercice 3 — Tri à bulles (\texttt{bubble\_sort}) et mutation en place]] · [[physique/IOGS/iogs-onip/TD/bloc-intro-methodes-numeriques-onip-semestre-5/i-intro-prise-en-main-de-pycharm-debogage-et-bonnes-pratiques-python/ex6-somme-des-elements-d-une-liste-mauvais-argument-d-appel|Exercice 6 — Somme des éléments d'une liste : mauvais argument d'appel]]

