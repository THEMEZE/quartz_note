---
title: "Exercice 2 — Fonction \\texttt{get\\_list} et mesure du temps d'exécution"
tags:
  - td
  - outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci
---

[[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-2-listes-fonctions-numpy-et-matplotlib/index|⬅ Retour]] · <a href="/pdfs/bloc_intro_td02_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_intro_td02_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_intro_td02_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_intro_td02_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 2. Fonction \texttt{get\_list} et mesure du temps d'exécution

*⭐ Indispensable · Difficulté ●○○○○ · ⏱ 15 min · Type : Application directe*

1. Créer une fonction \texttt{get\_list} qui génère une liste de $N$
   nombres réels régulièrement répartis entre une valeur \texttt{start}
   et une valeur \texttt{stop}. $N$, \texttt{start} et \texttt{stop}
   seront des paramètres de cette fonction. \texttt{start} aura une
   valeur par défaut de 0. \\
2. Mesurer le temps d'exécution de la création d'une liste
   \texttt{L\_test} de 10 000 points répartis entre 0 et 1.

> [!question]- 🪝 Accroche
> **Combien de temps met mon code ?**
>
> *Durée de l'introduction : 3 min*
>
> *Si je multiplie par 10 le nombre de points, mon programme est-il 10 fois plus lent ? 100 fois ?*
>
> **La complexité décrit comment le temps croît avec la taille $N$.** Remplir une liste par une boucle est en $O(N)$ : multiplier $N$ par 10 multiplie le temps par $\sim10$, à bruit de mesure près.


> [!abstract]- 🧠 À savoir avant
> **Paramètres par défaut**
>
> En Python, \texttt{def f(a, b, c=0):} définit un paramètre
> \texttt{c} optionnel : si l'appelant ne le fournit pas, la valeur
> \texttt{0} est utilisée.


> [!info]- 🎯 Ce que tu sauras faire
> **Suivre une signature imposée**
>
> Respecter l'ordre de paramètres demandé par l'énoncé
> (\texttt{N, stop, start=0}) plutôt que de le deviner par analogie
> avec \texttt{np.linspace(start, stop, num)}, qui utilise un ordre
> différent.
>
> **Mesurer un temps d'exécution proprement**
>
> Utiliser \texttt{time.perf\_counter()} en encadrant strictement la
> portion de code à mesurer, sans y inclure l'affichage ni les
> imports.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Préparer la comparaison avec Numpy**
>
> Ne pas s'attarder sur la valeur numérique du chronométrage : ce qui
> compte est la méthode de mesure, qui sera immédiatement réutilisée
> à l'identique dans l'exercice suivant (\texttt{bloc1\_td02\_ex03}) pour la
> comparaison liste Python / vecteur Numpy.


> [!tip]- 📖 Rappel de cours
> **Solution commentée**
>
> \begin{verbatim}
> import time
>
> def get_list(N: int, stop: float, start: float = 0) -> list[float]:
>     """Genere une liste de N reels regulierement repartis
>     entre start et stop (bornes incluses)."""
>     # N points -> N - 1 intervalles (meme piege qu'a l'exercice 1).
>     step = (stop - start) / (N - 1)
>     return [start + i * step for i in range(N)]
>
>
> # time.perf_counter() : plus precis que time.time(), et insensible
> # aux ajustements de l'horloge systeme. On n'encadre QUE l'appel
> # de la fonction, ni l'affichage ni l'import.
> debut = time.perf_counter()
> L_test = get_list(10_000, 1)
> fin = time.perf_counter()
>
> duree_liste_python = fin - debut
> print(f"Temps d'execution (liste Python, 10000 points) : "
>       f"{duree_liste_python:.6f} s")
> \end{verbatim}
> Ordre de grandeur observé (dépend fortement de la machine) : environ
> $0{,}0005$ à $0{,}001$ s pour 10 000 points.


> [!note]- 🧮 Outils mathématiques
> **Lire une loi de puissance**
>
> Si $t\propto N^p$, alors $\log t=p\log N+\text{cste}$ : en échelle log-log, les mesures s'alignent sur une droite de pente $p$ (ici $p\approx1$).


**q1.** Écrire \texttt{get\_list(N, stop, start=0)} en respectant l'ordre de
paramètres imposé par l'énoncé.

> [!tip]- 💡 Coup de pouce
> Le pas se calcule comme à l'exercice précédent : $N$ points, $N-1$
> intervalles.


> [!success]- ✅ Correction
> step = (stop - start) / (N - 1) ; return [start + i*step for i in range(N)]


> [!example]- 📝 Solution détaillée
> **Implémentation**
>
> \begin{verbatim}
> def get_list(N, stop, start=0):
>     step = (stop - start) / (N - 1)
>     return [start + i * step for i in range(N)]
> \end{verbatim}
> Test rapide : \texttt{get\_list(5, 1)} avec \texttt{start} par
> défaut (0), et \texttt{get\_list(5, 10, 5)} entre 5 et 10.


**q2.** Mesurer le temps d'exécution de la génération de 10 000 points
entre 0 et 1 avec cette fonction.

> [!tip]- 💡 Coup de pouce
> Encadrez uniquement l'appel de \texttt{get\_list}, pas
> l'\texttt{import time} ni le \texttt{print} du résultat.


> [!success]- ✅ Correction
> Environ 0.0005 à 0.001 s pour 10 000 points (ordre de grandeur, dépend de la machine).


> [!example]- 📝 Solution détaillée
> **Mesure**
>
> \begin{verbatim}
> debut = time.perf_counter()
> L_test = get_list(10_000, 1)
> fin = time.perf_counter()
> duree_liste_python = fin - debut
> \end{verbatim}
> La valeur absolue mesurée varie beaucoup d'une machine à
> l'autre : ce qui compte est l'ordre de grandeur, pour la
> comparaison avec la version Numpy de l'exercice suivant.


**q3.** Pourquoi utiliser \texttt{time.perf\_counter()} plutôt que
\texttt{time.time()} ?

> [!tip]- 💡 Coup de pouce
> L'un des deux peut être affecté par une resynchronisation de
> l'horloge système (ex. NTP) pendant la mesure.


> [!success]- ✅ Correction
> \texttt{perf\_counter()} est plus précis et insensible aux ajustements de l'horloge système.


> [!example]- 📝 Solution détaillée
> **Réponse**
>
> \texttt{time.time()} renvoie l'heure « murale » du système, qui
> peut être modifiée pendant l'exécution (synchronisation réseau,
> changement de fuseau...), ce qui fausserait une mesure de durée.
> \texttt{time.perf\_counter()} utilise une horloge monotone dédiée
> aux mesures de performance, avec une meilleure résolution :
> c'est le choix recommandé pour chronométrer un morceau de code.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Calcul haute performance**
>
> Choisir un algorithme revient à choisir un exposant $p$ ; l'optimisation du code ne modifie souvent que le préfacteur.


> [!warning]- 🪤 Écueils classiques
> **Mesurer trop de choses**
>
> Inclure l'affichage (\texttt{print}) ou l'import dans le
> chronométrage rend la mesure incomparable avec celle de l'exercice
> suivant : n'encadrer de \texttt{perf\_counter()} que la ligne
> d'appel de la fonction elle-même.
>
> **Confondre nombre de points et nombre d'intervalles**
>
> Même remède qu'à l'exercice précédent : dessiner un petit exemple
> pour fixer la formule du pas.


> [!success]- 🏁 Bilan pédagogique
> **\texttt{perf\_counter} plutôt que \texttt{time}**
>
> \texttt{time.perf\_counter()} est le bon outil pour mesurer un temps
> d'exécution : plus précis que \texttt{time.time()}, non affecté par
> un changement d'horloge système.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-2-listes-fonctions-numpy-et-matplotlib/ex7-equation-du-second-degre-reels-puis-complexes|Exercice 7 — Équation du second degré : réels puis complexes]] · [[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-2-listes-fonctions-numpy-et-matplotlib/ex3-generation-d-un-vecteur-avec-numpy-vectorisation|Exercice 3 — Génération d'un vecteur avec Numpy : vectorisation]] · [[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-3-fft-1d-2d-meshgrid-et-tramage/ex2-matrices-2d-double-boucle-vs-meshgrid|Exercice 2 — Matrices 2D : double boucle vs meshgrid]]

