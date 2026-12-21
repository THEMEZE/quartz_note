---
title: "Exercice 6 — Somme des éléments d'une liste : mauvais argument d'appel"
tags:
  - td
  - bloc-intro-methodes-numeriques-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-intro-methodes-numeriques-onip-semestre-5/i-intro-prise-en-main-de-pycharm-debogage-et-bonnes-pratiques-python/index|⬅ Retour]] · <a href="/pdfs/bloc_intro_td01_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_intro_td01_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_intro_td01_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_intro_td01_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 6. Somme des éléments d'une liste : mauvais argument d'appel

*⭐ Indispensable · Difficulté ●○○○○ · ⏱ 10 min · Type : Débogage rapide*

On fournit \texttt{sum\_list\_elements.py} : la fonction
\texttt{sum\_list\_elements} elle-même est correcte, mais le script
affiche \texttt{Sum of elements = 10} au lieu des \texttt{15} annoncés
par le commentaire « Expected output ». Exercice très court, à traiter
en échauffement ou en fin de séance.

> [!question]- 🪝 Accroche
> **La fonction est juste, le résultat est faux**
>
> *Durée de l'introduction : 3 min*
>
> *Le programme affiche 10 au lieu de 15. Où chercher en premier : dans la fonction ou dans l'appel ?*
>
> **Remonter de l'effet vers la cause.** Un point d'arrêt à l'appel montre que l'argument vaut \texttt{[1, 2, 3, 4]} : la fonction a bien calculé la somme de ce qu'on lui a donné. Le bug est **en amont**, dans l'expression \texttt{sample\_list[:-1]}.


> [!abstract]- 🧠 À savoir avant
> **Slicing Python**
>
> Pour une liste \texttt{L}, \texttt{L[:-1]} désigne tous les éléments
> sauf le dernier. C'est un slicing valide syntaxiquement, mais qui
> change le contenu réellement transmis à une fonction si on ne le
> fait pas intentionnellement.


> [!info]- 🎯 Ce que tu sauras faire
> **Distinguer bug de logique interne et mauvais appel**
>
> Vérifier qu'une fonction, correcte en elle-même, peut donner un
> résultat faux si elle est appelée avec de mauvais arguments.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Exercice d'échauffement ou de fin de séance**
>
> Volontairement bref : à utiliser pour occuper les étudiants les plus
> rapides en attendant la suite, ou pour clore la séance sur une note
> simple après des exercices plus longs.


> [!tip]- 📖 Rappel de cours
> **Code fourni (\texttt{sum\_list\_elements.py})**
>
> \begin{verbatim}
> def sum_list_elements(my_list):
>     total = 0
>     for i in range(len(my_list)):
>         total += my_list[i]
>     return total
>
>
> sample_list = [1, 2, 3, 4, 5]
>
> # Expected output: Sum of elements = 15
> print("Sum of elements =", sum_list_elements(sample_list[:-1]))
> \end{verbatim}
>
> **Localisation du bug**
>
> La fonction \texttt{sum\_list\_elements} elle-même est correcte :
> elle additionne bien tous les éléments qu'on lui donne. Le bug est
> dans l'**appel** : \texttt{sample\_list[:-1]} transmet
> \texttt{[1, 2, 3, 4]} (sans le dernier élément, 5), et non
> \texttt{sample\_list} en entier. La somme calculée, $1+2+3+4=10$,
> est donc exacte *pour les arguments reçus*, mais ne correspond
> pas à l'intention du commentaire.


> [!note]- 🧮 Outils mathématiques
> **Découpage (slicing) et intervalles demi-ouverts**
>
> \texttt{l[a:b]} est l'intervalle $[a,b[$ ; \texttt{l[:-1]} retire le **dernier** élément (longueur $n-1$). Somme attendue : $1+2+3+4+5=15$ ; sans le dernier élément : $10$.


**q1.** Exécuter le script. Le résultat correspond-il au commentaire
« Expected output: Sum of elements = 15 » ? Localiser précisément la
cause de l'écart, sans modifier la fonction \texttt{sum\_list\_elements}.

> [!tip]- 💡 Coup de pouce
> Affichez \texttt{sample\_list[:-1]} séparément avant l'appel à la
> fonction.


> [!success]- ✅ Correction
> \texttt{sample\_list[:-1]} exclut le dernier élément (5) de l'argument transmis.


> [!example]- 📝 Solution détaillée
> **Diagnostic**
>
> Le résultat affiché est \texttt{10}, et non \texttt{15}. La
> fonction \texttt{sum\_list\_elements} additionne correctement
> tous les éléments qu'elle reçoit, mais l'appel
> \texttt{sum\_list\_elements(sample\_list[:-1])} lui transmet
> \texttt{[1, 2, 3, 4]} (le slicing \texttt{[:-1]} exclut le
> dernier élément), et non la liste complète
> \texttt{[1, 2, 3, 4, 5]}.


**q2.** Corriger l'appel pour obtenir \texttt{Sum of elements = 15}.

> [!tip]- 💡 Coup de pouce
> Il suffit de transmettre la liste complète, sans slicing.


> [!success]- ✅ Correction
> \texttt{sum\_list\_elements(sample\_list)} (sans le [:-1]).


> [!example]- 📝 Solution détaillée
> **Correction**
>
> En appelant \texttt{sum\_list\_elements(sample\_list)} (sans le
> slicing \texttt{[:-1]}), les cinq éléments sont bien additionnés
> et le résultat affiché devient \texttt{15}, conforme au
> commentaire.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Métrologie**
>
> Avant de suspecter l'instrument, on vérifie la chaîne d'entrée (câblage, calibre). De même, avant de suspecter la fonction, on vérifie ce qu'on lui transmet.


> [!warning]- 🪤 Écueils classiques
> **Chercher le bug dans la boucle plutôt que dans l'appel**
>
> Un réflexe fréquent est de relire la boucle \texttt{for} en
> cherchant une erreur d'indice, alors que la boucle est parfaitement
> correcte : faire d'abord vérifier ce qui est réellement passé en
> argument, par exemple en affichant \texttt{sample\_list[:-1]} avant
> l'appel.


> [!success]- 🏁 Bilan pédagogique
> **Une fonction correcte peut être mal utilisée**
>
> Avant de chercher un bug *à l'intérieur* d'une fonction,
> vérifier ce qui lui est réellement transmis en argument : le
> problème peut très bien se situer du côté de l'appelant.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-intro-methodes-numeriques-onip-semestre-5/i-intro-prise-en-main-de-pycharm-debogage-et-bonnes-pratiques-python/ex2-recherche-dichotomique-recursive-texttt-binary-search|Exercice 2 — Recherche dichotomique récursive (\texttt{binary\_search})]] · [[physique/IOGS/iogs-onip/TD/bloc-intro-methodes-numeriques-onip-semestre-5/i-intro-prise-en-main-de-pycharm-debogage-et-bonnes-pratiques-python/ex3-tri-a-bulles-texttt-bubble-sort-et-mutation-en-place|Exercice 3 — Tri à bulles (\texttt{bubble\_sort}) et mutation en place]]

