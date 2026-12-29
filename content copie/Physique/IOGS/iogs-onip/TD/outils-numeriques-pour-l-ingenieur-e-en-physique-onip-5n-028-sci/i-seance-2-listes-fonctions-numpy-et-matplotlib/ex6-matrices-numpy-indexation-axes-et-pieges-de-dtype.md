---
title: "Exercice 6 — Matrices Numpy : indexation, axes et pièges de dtype"
tags:
  - td
  - outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci
---

[[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-2-listes-fonctions-numpy-et-matplotlib/index|⬅ Retour]] · <a href="/pdfs/bloc_intro_td02_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_intro_td02_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_intro_td02_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_intro_td02_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 6. Matrices Numpy : indexation, axes et pièges de dtype

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 35 min · Type : Application longue*

Soit la matrice
$A = \begin{pmatrix} 4 & 6 & -2 & 3 \\ 2 & -1 & 0 & 1 \\ -7 & 0 & 1 & 12
\end{pmatrix}$. \\
1. Créer \texttt{A} avec \texttt{np.array} et l'afficher. \\
2. Afficher le type de \texttt{A}, le type d'un élément, la taille de
   \texttt{A}. \\
3. Afficher la seconde colonne puis la troisième ligne. \\
4. Afficher la moyenne de tous les éléments, par colonne, par ligne. \\
5. Affichage formaté : « la moyenne de tous les éléments vaut ... ». \\
6. Modifier \texttt{A} : 2 premières lignes $\times 2$, puis dernière
   colonne $/3$. Quel est le type des éléments de \texttt{A} alors ? \\
7. Créer \texttt{B} (3×4, que des 2), remplacer sa première colonne par
   0. \\
8. Que représente \texttt{A*B} ? Comment faire un produit matriciel
   entre \texttt{A} et \texttt{B} ? \\
9. Créer \texttt{CC} : éléments de \texttt{A*B} supérieurs à 5 conservés,
   sinon 0.

> [!question]- 🪝 Accroche
> **Lignes, colonnes, axes : où est le piège ?**
>
> *Durée de l'introduction : 3 min*
>
> *\texttt{A.mean(axis=0)} moyenne-t-il sur les lignes ou sur les colonnes ?*
>
> **\texttt{axis=k} désigne l'axe qui DISPARAÎT.** Pour $A$ de forme $(3,4)$ : \texttt{axis=0} contracte les 3 lignes et renvoie 4 valeurs (une par colonne) ; \texttt{axis=1} renvoie 3 valeurs (une par ligne).


> [!abstract]- 🧠 À savoir avant
> **shape, dtype, axis**
>
> \texttt{A.shape} donne (nombre de lignes, nombre de colonnes) ;
> \texttt{A.dtype} donne le type des nombres stockés (indépendant du
> type Python de l'objet \texttt{A} lui-même, qui est toujours
> \texttt{numpy.ndarray}). Pour \texttt{np.mean(A, axis=k)}, l'axe
> \texttt{axis=0} *parcourt les lignes* (résultat par colonne),
> \texttt{axis=1} *parcourt les colonnes* (résultat par ligne).


> [!info]- 🎯 Ce que tu sauras faire
> **Distinguer type d'objet et type de données**
>
> Ne pas confondre \texttt{type(A)} (toujours \texttt{numpy.ndarray})
> et \texttt{A.dtype} (le type des nombres stockés, ex. \texttt{int64}
> ou \texttt{float64}).
>
> **Distinguer produit élément par élément et produit matriciel**
>
> \texttt{*} est toujours terme à terme sur des tableaux Numpy ; le
> produit matriciel au sens de l'algèbre linéaire s'écrit avec
> \texttt{@} (ou \texttt{np.dot} / \texttt{np.matmul}).


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Le piège de troncature entière, point le plus formateur**
>
> Diviser une colonne d'un tableau Numpy d'**entiers** et
> réassigner le résultat *dans ce même tableau* tronque
> silencieusement le résultat, sans erreur ni avertissement. Préparer
> un contre-exemple où la troncature change visiblement le résultat
> (par ex. diviser par 5 au lieu de 3), à montrer en direct si personne
> dans la salle ne l'a remarqué spontanément.


> [!tip]- 📖 Rappel de cours
> **Questions 1 à 5 : création, type, indexation, moyennes**
>
> \begin{verbatim}
> import numpy as np
>
> A = np.array([[4, 6, -2, 3], [2, -1, 0, 1], [-7, 0, 1, 12]])
> print("A =\n", A)
>
> print(type(A))            # numpy.ndarray (toujours)
> print(type(A[0, 0]))      # numpy.int64
> print(A.dtype)            # int64
> print(A.shape)            # (3, 4) : 3 lignes, 4 colonnes
> print(A.size)             # 12
>
> print(A[:, 1])            # seconde colonne (indice 1)
> print(A[2, :])            # troisieme ligne (indice 2)
>
> # axis=0 parcourt les LIGNES -> resultat par COLONNE
> # axis=1 parcourt les COLONNES -> resultat par LIGNE
> print(np.mean(A))                  # moyenne totale ~ 1.583
> print(np.mean(A, axis=0))          # [-0.333, 1.667, -0.333, 5.333]
> print(np.mean(A, axis=1))          # [2.75, 0.5, 1.5]
>
> moyenne_totale = np.mean(A)
> print(f"La moyenne de tous les elements vaut {moyenne_totale:.2f}")
> \end{verbatim}
>
> **Question 6 : le piège de la division entière en place**
>
> \begin{verbatim}
> # PIEGE : diviser une colonne d'entiers et reassigner DANS le meme
> # tableau tronque silencieusement le resultat (sans erreur !).
> A_piege = A.copy()
> A_piege[0:2, :] *= 2
> A_piege[:, -1] = A_piege[:, -1] / 3   # 2/3 -> 0 au lieu de 0.667 !
> print(A_piege.dtype)   # int64 : toujours des entiers, silencieusement
>
> # BONNE METHODE : convertir en float AVANT toute division.
> A = A.astype(float)
> A[0:2, :] = A[0:2, :] * 2
> A[:, -1] = A[:, -1] / 3
> print(A.dtype)   # float64
> \end{verbatim}
> À partir d'ici, \texttt{A} désigne la matrice **modifiée**
> (float, 2 premières lignes doublées, dernière colonne divisée par
> 3) : les questions suivantes portent sur cette version, pas sur la
> matrice d'entiers d'origine.
>
> **Questions 7-9 : produit élément par élément vs matriciel, np.where**
>
> \begin{verbatim}
> B = np.full((3, 4), 2)
> B[:, 0] = 0
>
> # '*' entre deux tableaux de meme forme : produit de HADAMARD
> # (element par element), PAS un produit matriciel.
> produit_elementwise = A * B
>
> # Produit matriciel : nombre de colonnes du 1er = nombre de lignes
> # du 2nd. A et B sont toutes deux 3x4 : A @ B est IMPOSSIBLE
> # directement (ValueError). Deux solutions usuelles :
> produit_3x3 = A @ B.T     # (3x4) @ (4x3) -> matrice 3x3
> produit_4x4 = A.T @ B     # (4x3) @ (3x4) -> matrice 4x4
>
> # np.where(condition, si_vrai, si_faux) : filtrage conditionnel
> # element par element, plus lisible et plus rapide qu'une boucle.
> CC = np.where(produit_elementwise > 5, produit_elementwise, 0)
> \end{verbatim}


> [!note]- 🧮 Outils mathématiques
> **Produits matriciel et terme à terme**
>
> $(AB)_{ij}=\sum_k A_{ik}B_{kj}$ exige $A$ de forme $(m,n)$ et $B$ de forme $(n,p)$ ; le produit de Hadamard $A*B$ (terme à terme) exige deux formes identiques. Pour $A,B$ de forme $(3,4)$ : $A*B$ est défini, $A@B$ ne l'est pas, $A@B^{\!\top}$ est $(3,3)$ et $A^{\!\top}@B$ est $(4,4)$.
>
> **Promotion de type (dtype)**
>
> Une affectation dans un tableau d'entiers **tronque** : \texttt{A[:,-1] = A[:,-1]/3} range $2/3$ sous la forme $0$. Convertir d'abord : \texttt{A = A.astype(float)}.


**q1.** Créer \texttt{A} avec \texttt{np.array}, afficher son type, le type
d'un élément, et sa taille (\texttt{.shape}, \texttt{.size}).

> [!tip]- 💡 Coup de pouce
> \texttt{type(A)} et \texttt{A.dtype} répondent à deux questions
> différentes.


> [!success]- ✅ Correction
> type(A) -> numpy.ndarray ; A.dtype -> int64 ; A.shape -> (3, 4).


> [!example]- 📝 Solution détaillée
> **Résultat**
>
> \texttt{type(A)} vaut \texttt{numpy.ndarray} (le type de
> l'objet), \texttt{A.dtype} vaut \texttt{int64} (le type des
> nombres stockés, car tous les éléments saisis sont des entiers),
> \texttt{A.shape} vaut $(3, 4)$ et \texttt{A.size} vaut $12$.


**q2.** Afficher la seconde colonne puis la troisième ligne de \texttt{A}.
Puis calculer la moyenne de tous les éléments, par colonne, par
ligne.

> [!tip]- 💡 Coup de pouce
> Les indices commencent à 0 : « seconde colonne » = indice 1,
> « troisième ligne » = indice 2.


> [!success]- ✅ Correction
> A[:, 1] et A[2, :] ; moyennes via np.mean(A, axis=0) et axis=1.


> [!example]- 📝 Solution détaillée
> **Résultat**
>
> Seconde colonne (indice 1) : $[6, -1, 0]$ ; troisième ligne
> (indice 2) : $[-7, 0, 1, 12]$. Moyenne totale $\approx 1{,}583$ ;
> moyenne par colonne (\texttt{axis=0}) :
> $[-0{,}333,\ 1{,}667,\ -0{,}333,\ 5{,}333]$ ; moyenne par ligne
> (\texttt{axis=1}) : $[2{,}75,\ 0{,}5,\ 1{,}5]$.


**q3.** Multiplier les deux premières lignes de \texttt{A} par 2, puis
diviser sa dernière colonne par 3. Quel est le type des éléments de
\texttt{A} après cette opération ? Que se passe-t-il si l'on oublie
de convertir \texttt{A} en \texttt{float} au préalable ?

> [!tip]- 💡 Coup de pouce
> Testez la division par 3 sur la valeur 6 de la dernière colonne, puis
> sur une valeur qui ne tombe pas juste, comme 2.


> [!success]- ✅ Correction
> Sans conversion, la division est tronquée silencieusement (int64) ; avec .astype(float) au préalable, on obtient bien float64.


> [!example]- 📝 Solution détaillée
> **Le piège et sa correction**
>
> Sans conversion préalable, \texttt{A[:, -1] = A[:, -1] / 3} sur
> un tableau \texttt{int64} tronque le résultat sans lever
> d'erreur : $12/3=4$ reste correct par coïncidence, mais $2/3$
> devient $0$ au lieu de $0{,}667$. Pour éviter ce piège, il faut
> convertir \texttt{A} en \texttt{float} *avant* toute
> division réassignée dans le tableau, avec
> \texttt{A = A.astype(float)}. Après conversion, \texttt{A.dtype}
> vaut bien \texttt{float64}.


**q4.** Créer \texttt{B} (3×4, que des 2), remplacer sa première colonne par
des 0. Que représente \texttt{A*B} ? Comment obtenir un véritable
produit matriciel entre \texttt{A} et \texttt{B} ?

> [!tip]- 💡 Coup de pouce
> Vérifiez si les dimensions de \texttt{A} et \texttt{B} permettent un
> produit matriciel direct \texttt{A @ B}.


> [!success]- ✅ Correction
> A*B est un produit élément par élément (Hadamard). A @ B est impossible (3x4 @ 3x4) ; utiliser A @ B.T ou A.T @ B.


> [!example]- 📝 Solution détaillée
> **Produit élément par élément vs matriciel**
>
> \texttt{A*B} effectue une multiplication terme à terme, valable
> car \texttt{A} et \texttt{B} ont la même forme $(3,4)$ : ce
> n'est pas un produit matriciel. Le produit matriciel classique
> nécessite que le nombre de colonnes du premier facteur soit égal
> au nombre de lignes du second : \texttt{A} et \texttt{B} étant
> toutes deux $3\times 4$, \texttt{A @ B} est impossible
> directement. On peut néanmoins calculer \texttt{A @ B.T} (donne
> une matrice $3\times3$) ou \texttt{A.T @ B} (donne une matrice
> $4\times4$).


**q5.** Créer \texttt{CC}, une matrice qui ne conserve que les éléments de
\texttt{A*B} supérieurs à 5, et force les autres à 0.

> [!tip]- 💡 Coup de pouce
> \texttt{np.where(condition, valeur\_si\_vrai, valeur\_si\_faux)} est
> l'outil adapté à ce filtrage conditionnel élément par élément.


> [!success]- ✅ Correction
> CC = np.where(A*B > 5, A*B, 0)


> [!example]- 📝 Solution détaillée
> **Utilisation de np.where**
>
> \texttt{CC = np.where(produit\_elementwise > 5,
> produit\_elementwise, 0)} calcule, pour chaque élément de
> \texttt{A*B}, la valeur elle-même si elle dépasse 5, et 0 sinon
> — un filtrage à la fois plus lisible et plus rapide qu'une
> double boucle \texttt{for} explicite. Ce calcul utilise
> \texttt{A} déjà modifiée par la question précédente (float,
> lignes doublées, dernière colonne divisée par 3).


> [!note]- 🔗 Liens avec d'autres disciplines
> **Algèbre linéaire**
>
> Une image est une matrice, une transformation linéaire (rotation, mise à l'échelle) est un produit matriciel ; le produit $A@B$ coûte $O(mnp)$ opérations.


> [!warning]- 🪤 Écueils classiques
> **Ne pas remarquer la troncature entière**
>
> Beaucoup d'étudiants ne remarqueront pas que leur division a été
> tronquée si le résultat « tombe juste » par coïncidence (par ex.
> $12/3=4$). Choisir un exemple en séance où la troncature change
> visiblement le résultat.
>
> **Confondre axis=0 et axis=1**
>
> Erreur d'inversion très fréquente. Moyen mnémotechnique : « axis=0
> fait disparaître la première dimension (les lignes), donc on obtient
> une valeur par colonne ».
>
> **Confondre * et @ (réflexe Matlab)**
>
> Confusion quasi systématique chez les étudiants venant d'autres
> langages (Matlab, où \texttt{*} est le produit matriciel par
> défaut) : insister particulièrement ici.
>
> **Utiliser A @ B directement**
>
> \texttt{A @ B} lève \texttt{ValueError} (dimensions incompatibles
> 3×4 @ 3×4). Faire chercher la condition de compatibilité (nombre de
> colonnes = nombre de lignes) et proposer \texttt{A @ B.T} ou
> \texttt{A.T @ B}.


> [!success]- 🏁 Bilan pédagogique
> **Trois règles à retenir**
>
> - Convertir en \texttt{float} avant toute division réassignée
>     dans un tableau d'entiers.
> - \texttt{axis=0} $\rightarrow$ résultat par colonne ;
>     \texttt{axis=1} $\rightarrow$ résultat par ligne.
> - \texttt{*} est toujours terme à terme ; le produit matriciel
>     s'écrit \texttt{@}.

