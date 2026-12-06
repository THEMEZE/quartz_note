---
title: "Exercice 1 — Listes : génération d'un vecteur temps régulier"
tags:
  - td
  - outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci
---

[[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-2-listes-fonctions-numpy-et-matplotlib/index|⬅ Retour]] · <a href="/pdfs/bloc_intro_td02_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_intro_td02_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_intro_td02_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_intro_td02_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 1. Listes : génération d'un vecteur temps régulier

*⭐ Indispensable · Difficulté ●○○○○ · ⏱ 10 min · Type : Application directe*

1. Générer une liste \texttt{L\_temps} de 101 points régulièrement
   répartis entre 0 et 1 s. \\
2. Afficher la taille de cette liste. \\
3. Afficher le dernier élément de la liste. \\
4. Quelle est la période d'échantillonnage ?

> [!question]- 🪝 Accroche
> **Un oscilloscope est d'abord une liste de temps régulière**
>
> *Durée de l'introduction : 3 min*
>
> *Pour afficher 101 points entre 0 et 1 s, quelle est la distance entre deux instants consécutifs ? 100 ou 101 intervalles ?*
>
> **$N$ points définissent $N-1$ intervalles** : $T_e=(t_{\rm fin}-t_{\rm début})/(N-1)$. Pour $N=101$ sur $1$ s : $T_e=10$ ms, $f_e=100$ Hz. L'erreur « $N$ intervalles » (décalage d'une unité) est l'erreur de clôture la plus fréquente.


> [!abstract]- 🧠 À savoir avant
> **Compréhensions de liste**
>
> À ce stade de la progression, Numpy n'a pas encore été introduit
> (il arrive à l'exercice 3) : l'attendu est donc une liste Python
> « pure », construite par exemple avec une compréhension de liste
> \texttt{[expr for i in range(n)]}, pas encore un tableau Numpy.


> [!info]- 🎯 Ce que tu sauras faire
> **Compter des intervalles, pas des points**
>
> Retenir que $N$ points régulièrement répartis sur un intervalle
> définissent $N-1$ intervalles : le pas vaut donc
> $(\text{stop}-\text{start})/(N-1)$, pas $/N$.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Ancrer un piège récurrent du bloc**
>
> Le décompte des intervalles ($N$ points $\rightarrow$ $N-1$
> intervalles) revient à chaque exercice de génération de vecteur du
> bloc (\texttt{bloc1\_td02\_ex02}, \texttt{bloc1\_td02\_ex03}...) : bien l'ancrer ici,
> dès le premier exercice.


> [!tip]- 📖 Rappel de cours
> **Solution commentée**
>
> \begin{verbatim}
> nombre_de_points = 101
> pas = 1 / (nombre_de_points - 1)   # 1/100 = 0.01, PAS 1/101
>
> L_temps = [i * pas for i in range(nombre_de_points)]
>
> print("Taille de L_temps :", len(L_temps))
> print("Dernier element de L_temps :", L_temps[-1])
>
> Te = L_temps[1] - L_temps[0]
> print(f"Periode d'echantillonnage Te = {Te} s")
> \end{verbatim}
> Résultats : \texttt{len(L\_temps) = 101} ; \texttt{L\_temps[-1] = 1.0} ;
> \texttt{Te = 0.01 s}.
>
> **Précision flottante**
>
> Avec des flottants, \texttt{L\_temps[k+1] - L\_temps[k]} peut varier
> de quelques $10^{-17}$ d'un couple de points à l'autre à cause des
> arrondis binaires : c'est normal et sans conséquence pratique — bonne
> occasion d'introduire la précision \texttt{float64} si des étudiants
> s'en étonnent.


> [!note]- 🧮 Outils mathématiques
> **Suite arithmétique**
>
> $t_k=t_0+kT_e$ pour $k=0,\dots,N-1$ ; $t_{N-1}=t_0+(N-1)T_e$ ; les différences successives $t_{k+1}-t_k$ sont constantes (à l'arrondi flottant près).


**q1.** Générer \texttt{L\_temps}, puis afficher sa taille et son dernier
élément.

> [!tip]- 💡 Coup de pouce
> Combien d'intervalles y a-t-il entre 101 points ?


> [!success]- ✅ Correction
> \texttt{len(L\_temps)} = 101 ; \texttt{L\_temps[-1]} = 1.0.


> [!example]- 📝 Solution détaillée
> **Construction et vérification**
>
> Avec \texttt{pas = 1/100}, la compréhension de liste
> \texttt{[i * pas for i in range(101)]} produit bien 101 valeurs
> allant de $0$ à $100 \times 0{,}01 = 1{,}0$ inclus.


**q2.** Quelle est la période d'échantillonnage $T_e$ de cette liste ?

> [!tip]- 💡 Coup de pouce
> $T_e$ est l'écart entre deux points consécutifs.


> [!success]- ✅ Correction
> Te = 0.01 s.


> [!example]- 📝 Solution détaillée
> **Calcul de Te**
>
> $T_e = L\_temps[1] - L\_temps[0] = 0{,}01$ s. On peut aussi la
> lire directement dans le code (variable \texttt{pas}), mais la
> retrouver à partir de la liste elle-même est une bonne pratique
> si l'on ne connaît pas la formule de génération (utile par
> exemple si la liste provient d'un fichier de données).


**q3.** Si l'on voulait un pas de 5 ms, combien de points faudrait-il pour
couvrir 1 seconde ?

> [!tip]- 💡 Coup de pouce
> 1 seconde / 5 ms donne le nombre d'intervalles, pas directement le
> nombre de points.


> [!success]- ✅ Correction
> 201 points (200 intervalles de 5 ms).


> [!example]- 📝 Solution détaillée
> **Calcul**
>
> Un pas de $5$ ms sur $1$ s correspond à $1/0{,}005 = 200$
> intervalles, donc $200 + 1 = 201$ points.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Instrumentation**
>
> C'est le rôle de l'horloge d'acquisition d'un oscilloscope ou d'une carte d'acquisition : la régularité de $T_e$ conditionne la validité de toute analyse spectrale ultérieure.


> [!warning]- 🪤 Écueils classiques
> **Diviser par N au lieu de N-1**
>
> \texttt{pas = 1/101} au lieu de \texttt{1/100} fait que le dernier
> point vaut environ 0,99 au lieu de 1,0 : la liste ne couvre pas tout
> l'intervalle demandé. Faire compter les intervalles sur un petit
> exemple (3 points sur [0,1] $\rightarrow$ 2 intervalles de 0,5) avant
> de généraliser à 101 points.
>
> **Utiliser range() pour générer des réels**
>
> \texttt{range(0, 1, pas)} lève une \texttt{TypeError} : \texttt{range}
> n'accepte que des entiers, ce n'est pas un outil de génération de
> valeurs réelles.


> [!tip]- 🎙️ Conseils d'animation
> **Exercice d'échauffement rapide**
>
> Le seul vrai piège est le décompte des intervalles ; ne pas s'y
> attarder au-delà du temps nécessaire pour le faire bien comprendre à
> toute la salle.


> [!success]- 🏁 Bilan pédagogique
> **N points, N-1 intervalles**
>
> Une règle à retenir pour tout le bloc : générer $N$ points
> régulièrement répartis entre \texttt{start} et \texttt{stop}
> nécessite un pas de $(\text{stop}-\text{start})/(N-1)$.

