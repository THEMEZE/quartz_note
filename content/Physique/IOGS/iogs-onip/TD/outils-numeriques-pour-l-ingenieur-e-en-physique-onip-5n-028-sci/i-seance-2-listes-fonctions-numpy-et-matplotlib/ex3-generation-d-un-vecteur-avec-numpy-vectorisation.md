---
title: "Exercice 3 — Génération d'un vecteur avec Numpy : vectorisation"
tags:
  - td
  - outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci
---

[[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-2-listes-fonctions-numpy-et-matplotlib/index|⬅ Retour]] · <a href="/pdfs/bloc_intro_td02_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_intro_td02_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_intro_td02_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_intro_td02_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 3. Génération d'un vecteur avec Numpy : vectorisation

*⭐ Indispensable · Difficulté ●○○○○ · ⏱ 15 min · Type : Application directe*

1. Importer la bibliothèque Numpy. \\
2. Générer un vecteur \texttt{V\_test} de 10 000 nombres réels répartis
   entre 0 et 1 avec Numpy. \\
3. Afficher la taille de ce vecteur. \\
4. Afficher le dernier élément de ce vecteur. \\
5. Mesurer le temps d'exécution de cette génération. \\
6. Comparer à la mesure de l'exercice précédent. Que concluez-vous ?

> [!question]- 🪝 Accroche
> **Pourquoi Numpy est-il (beaucoup) plus rapide qu'une boucle ?**
>
> *Durée de l'introduction : 4 min*
>
> *Une boucle Python et \texttt{np.linspace} produisent le même vecteur. Pourquoi l'un est-il nettement plus rapide ?*
>
> **Vectoriser, c'est déléguer la boucle à du code compilé** opérant sur un tableau contigu de nombres de même type, au lieu d'interpréter chaque itération en Python.


> [!abstract]- 🧠 À savoir avant
> **np.linspace**
>
> \texttt{np.linspace(start, stop, num)} génère \texttt{num} valeurs
> régulièrement réparties entre \texttt{start} et \texttt{stop}
> (bornes incluses) : c'est l'équivalent Numpy, vectorisé, de la
> fonction \texttt{get\_list} écrite à la main à l'exercice précédent.


> [!info]- 🎯 Ce que tu sauras faire
> **Comprendre pourquoi Numpy est plus rapide**
>
> Formuler explicitement la raison de l'écart de performance :
> vectorisation, exécution en code C compilé, absence de boucle
> Python interprétée élément par élément.
>
> **Utiliser .size plutôt que len()**
>
> Préférer \texttt{.size} (nombre total d'éléments) à \texttt{len()}
> sur un tableau Numpy : \texttt{.size} reste correct en 2D et plus,
> contrairement à \texttt{len()} qui ne renverrait que la taille de la
> première dimension.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Résultat clé du bloc**
>
> Ce constat (Numpy vectorisé bat une boucle Python) sera réutilisé et
> amplifié en séance 3 (comparaison boucle / meshgrid) : insister sur
> le principe général plutôt que sur la valeur numérique précise du
> facteur d'accélération, qui varie beaucoup d'une machine à l'autre.


> [!tip]- 📖 Rappel de cours
> **Solution commentée**
>
> \begin{verbatim}
> import time
> import numpy as np   # alias quasi universel
>
> V_test = np.linspace(0, 1, 10_000)
>
> print("Taille de V_test (.size) :", V_test.size)
> print("Forme de V_test (.shape) :", V_test.shape)
> print("Dernier element de V_test :", V_test[-1])
>
> debut = time.perf_counter()
> V_test_mesure = np.linspace(0, 1, 10_000)
> fin = time.perf_counter()
> duree_numpy = fin - debut
> print(f"Temps d'execution (Numpy, 10000 points) : {duree_numpy:.6f} s")
> \end{verbatim}
>
> **Comparaison et conclusion**
>
> \begin{verbatim}
> print(f"Rappel - temps liste Python (boucle)  : {duree_liste_python:.6f} s")
> print(f"Temps vecteur Numpy (vectorise)        : {duree_numpy:.6f} s")
> print(f"Facteur d'acceleration approximatif    : "
>       f"x{duree_liste_python / duree_numpy:.0f}")
> \end{verbatim}
> Mesure typique observée (une exécution) : liste Python
> $\approx 0{,}00067$ s, Numpy $\approx 0{,}00007$ s, soit un facteur
> $\approx \times 10$ (peut varier de $\times 5$ à $\times 100$ selon
> la machine). Conclusion attendue : Numpy est plus rapide car
> vectorisé (code C, pas de boucle Python explicite, pas d'overhead
> d'interpréteur à chaque élément).


> [!note]- 🧮 Outils mathématiques
> **Flottants double précision**
>
> Un \texttt{float64} a $\approx16$ chiffres décimaux significatifs ; le $\varepsilon$ machine vaut $\approx2{,}2\times10^{-16}$. Deux calculs mathématiquement égaux peuvent différer de quelques $\varepsilon$ : comparer avec \texttt{np.allclose}.


**q1.** Générer \texttt{V\_test = np.linspace(0, 1, 10\_000)}. Afficher sa
taille (\texttt{.size}), sa forme (\texttt{.shape}) et son dernier
élément.

> [!tip]- 💡 Coup de pouce
> \texttt{.size} donne le nombre total d'éléments ; \texttt{.shape}
> donne la forme du tableau sous forme de tuple.


> [!success]- ✅ Correction
> \texttt{V\_test.size} = 10000 ; \texttt{V\_test.shape} = (10000,) ; \texttt{V\_test[-1]} = 1.0.


> [!example]- 📝 Solution détaillée
> **Résultat**
>
> \texttt{np.linspace(0, 1, 10\_000)} génère 10 000 valeurs entre 0
> et 1 (bornes incluses), donc \texttt{.size} vaut $10\,000$,
> \texttt{.shape} vaut $(10\,000,)$ et le dernier élément vaut
> exactement $1{,}0$.


**q2.** Mesurer le temps d'exécution de cette génération et le comparer à
celui de la fonction \texttt{get\_list} de l'exercice précédent.
Conclure.

> [!tip]- 💡 Coup de pouce
> Recalculez si besoin \texttt{duree\_liste\_python} dans le même
> script, pour comparer sur la même exécution.


> [!success]- ✅ Correction
> Numpy est nettement plus rapide (souvent x10 à x100) : vectorisation, code C compilé.


> [!example]- 📝 Solution détaillée
> **Comparaison**
>
> Sur une exécution typique : liste Python $\approx 0{,}00067$ s,
> vecteur Numpy $\approx 0{,}00007$ s, soit un facteur d'environ
> $\times 10$ (le facteur exact varie fortement d'une machine à
> l'autre, parfois de $\times 5$ à $\times 100$). La cause : une
> boucle Python réévalue chaque itération une par une (overhead de
> l'interpréteur CPython à chaque tour), alors que
> \texttt{np.linspace} est implémenté en C et exécute le calcul de
> façon vectorisée, en une seule opération sur tout le tableau.


**q3.** Le facteur d'accélération serait-il le même avec $N=10$ ou
$N=1\,000\,000$ ?

> [!tip]- 💡 Coup de pouce
> Un tableau Numpy a un coût fixe de création, indépendant de $N$.


> [!success]- ✅ Correction
> Non : pour un petit N le coût fixe de création domine, Numpy peut même être plus lent.


> [!example]- 📝 Solution détaillée
> **Discussion**
>
> Pour un très petit $N$ (quelques dizaines de points), le coût
> fixe de création de l'objet \texttt{ndarray} peut dominer le
> calcul lui-même : Numpy peut alors se révéler plus lent qu'une
> simple liste Python. À l'inverse, pour un très grand $N$ (par
> ex. $1\,000\,000$), le coût par élément de la boucle Python
> domine largement le coût fixe de Numpy, et le facteur
> d'accélération devient encore plus favorable à Numpy qu'avec
> $N=10\,000$.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Architecture des ordinateurs**
>
> Les tableaux Numpy sont stockés de façon contiguë en mémoire : le processeur lit des blocs entiers (cache), ce qui explique une partie du gain.


> [!warning]- 🪤 Écueils classiques
> **Conclure sans expliquer**
>
> Se contenter de « Numpy est plus rapide » sans expliquer pourquoi :
> faire formuler explicitement vectorisation, code compilé C, absence
> de boucle interprétée.
>
> **Comparaison biaisée**
>
> Vérifier que les deux mesures (liste et Numpy) portent strictement
> sur la même tâche : même $N$, même intervalle, aucune opération
> annexe incluse dans le chronométrage.
>
> **Généraliser trop vite**
>
> Pour de très petits $N$ (quelques dizaines de points), Numpy peut
> être plus lent que la liste Python à cause du coût fixe de création
> de l'objet \texttt{ndarray} : ne pas généraliser « Numpy toujours
> plus rapide » sans préciser « à partir d'une certaine taille ».


> [!success]- 🏁 Bilan pédagogique
> **Vectorisation Numpy**
>
> Préférer les opérations Numpy vectorisées aux boucles Python
> explicites dès que l'on manipule de grands volumes de données
> numériques : le gain de performance devient net à partir de
> quelques milliers d'éléments.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-2-listes-fonctions-numpy-et-matplotlib/ex4-generation-de-signaux-et-affichage-avec-matplotlib|Exercice 4 — Génération de signaux et affichage avec matplotlib]] · [[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-2-listes-fonctions-numpy-et-matplotlib/ex5-fonction-porte-indexation-booleenne-numpy|Exercice 5 — Fonction porte : indexation booléenne Numpy]] · [[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-2-listes-fonctions-numpy-et-matplotlib/ex7-equation-du-second-degre-reels-puis-complexes|Exercice 7 — Équation du second degré : réels puis complexes]] · [[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-2-listes-fonctions-numpy-et-matplotlib/ex2-fonction-texttt-get-list-et-mesure-du-temps-d-execution|Exercice 2 — Fonction \texttt{get\_list} et mesure du temps d'exécution]] · [[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-3-fft-1d-2d-meshgrid-et-tramage/ex2-matrices-2d-double-boucle-vs-meshgrid|Exercice 2 — Matrices 2D : double boucle vs meshgrid]]

