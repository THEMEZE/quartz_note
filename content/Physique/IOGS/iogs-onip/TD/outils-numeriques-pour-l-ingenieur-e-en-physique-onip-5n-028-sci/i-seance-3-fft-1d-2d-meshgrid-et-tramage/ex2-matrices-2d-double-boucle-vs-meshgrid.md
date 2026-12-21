---
title: "Exercice 2 — Matrices 2D : double boucle vs meshgrid"
tags:
  - td
  - outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci
---

[[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-3-fft-1d-2d-meshgrid-et-tramage/index|⬅ Retour]] · <a href="/pdfs/bloc_intro_td03_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_intro_td03_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_intro_td03_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_intro_td03_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 2. Matrices 2D : double boucle vs meshgrid

*⭐ Indispensable · Difficulté ●●○○○ · ⏱ 30 min · Type : Application directe + mesure de performance*

1. Générer une matrice 2D de taille 200 par 100 avec \texttt{np.ones()}. \\
2. Avec une double boucle, générer une matrice 2D (largeur 200, hauteur
   100 ; $x$ de 0 à 199 pas 1 ; $y$ de 0 à 99 pas 1) dont les valeurs
   décrivent une sinusoïde de période 10 dans le sens vertical. \\
3. Visualiser avec \texttt{plt.imshow()}. \\
4. Mesurer le temps d'exécution de cette fonction. \\
5. Générer cette même matrice avec un \texttt{meshgrid}. \\
6. Visualiser avec \texttt{plt.imshow()}. \\
7. Mesurer et comparer le temps d'exécution. Conclusion ?

> [!question]- 🪝 Accroche
> **Deux boucles ou un meshgrid ?**
>
> *Durée de l'introduction : 3 min*
>
> *Pour évaluer $f(x,y)$ sur une grille de $N\times M$ points, vaut-il mieux écrire une double boucle ou construire deux tableaux 2D ?*
>
> **\texttt{np.meshgrid(x, y)} renvoie deux tableaux de forme $(M,N)$** (avec \texttt{indexing='xy'}) : \texttt{X[i,j] = x[j]} et \texttt{Y[i,j] = y[i]}. Toute fonction de $(x,y)$ s'écrit alors comme une opération **vectorisée** sur \texttt{X} et \texttt{Y}.


> [!abstract]- 🧠 À savoir avant
> **Convention largeur/hauteur vs lignes/colonnes**
>
> Une matrice de « 200 par 100 » (largeur $\times$ hauteur, comme
> énoncé à l'oral) a un \texttt{.shape} Numpy de $(100, 200)$ —
> c'est-à-dire (hauteur, largeur), l'ordre inverse de celui énoncé.
> Cette confusion est LE point le plus piégeux de l'exercice, à
> illustrer avec un dessin.


> [!info]- 🎯 Ce que tu sauras faire
> **Construire une grille de coordonnées avec meshgrid**
>
> Savoir utiliser \texttt{np.meshgrid} pour générer, sans boucle
> explicite, deux matrices \texttt{X} et \texttt{Y} contenant
> respectivement les coordonnées horizontales et verticales de chaque
> point d'une grille 2D.
>
> **Comparer une double boucle et une opération vectorisée en 2D**
>
> Vérifier que les deux approches donnent le même résultat
> (\texttt{np.allclose}) et mesurer l'écart de performance.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Brique indispensable à l'exercice suivant**
>
> Ce résultat (meshgrid $\gg$ double boucle) prolonge directement la
> comparaison liste/Numpy de la séance 2 (\texttt{bloc1\_td02\_ex03}), mais en
> 2D où l'écart devient encore plus flagrant. C'est la brique
> indispensable à \texttt{bloc1\_td03\_ex03} (tramage) : ne pas avancer si la
> notion de \texttt{meshgrid} n'est pas comprise par la majorité de la
> salle.


> [!tip]- 📖 Rappel de cours
> **Convention et double boucle (extrait commenté)**
>
> \begin{verbatim}
> import time
> import numpy as np
> import matplotlib.pyplot as plt
>
> # Convention utilisee dans tout l'exercice, coherente avec l'enonce
> # ("largeur 200, hauteur 100") :
> #   - largeur = nombre de COLONNES = axe horizontal = x
> #   - hauteur = nombre de LIGNES   = axe vertical   = y
> # Une matrice de largeur L et hauteur H a donc pour .shape (H, L).
> largeur = 200   # colonnes (x : 0 a 199)
> hauteur = 100   # lignes   (y : 0 a 99)
> periode = 10
>
> matrice_ones = np.ones((hauteur, largeur))   # .shape = (100, 200)
>
> # "Sinusoide de periode 10 dans le sens VERTICAL" : la valeur ne
> # depend que de y (coordonnee verticale), pas de x.
> matrice_boucle = np.zeros((hauteur, largeur))
>
> debut = time.perf_counter()
> for y in range(hauteur):
>     valeur = np.sin(2 * np.pi * y / periode)
>     for x in range(largeur):
>         matrice_boucle[y, x] = valeur
> fin = time.perf_counter()
> duree_boucle = fin - debut
>
> plt.figure(); plt.imshow(matrice_boucle); plt.colorbar(); plt.show()
> \end{verbatim}
>
> **Version meshgrid (vectorisée)**
>
> \begin{verbatim}
> debut = time.perf_counter()
> X, Y = np.meshgrid(np.arange(largeur), np.arange(hauteur))
> matrice_meshgrid = np.sin(2 * np.pi * Y / periode)
> fin = time.perf_counter()
> duree_meshgrid = fin - debut
>
> # Verification : les deux matrices doivent etre identiques.
> print(np.allclose(matrice_boucle, matrice_meshgrid))   # True
>
> print(f"Double boucle : {duree_boucle:.6f} s")
> print(f"Meshgrid      : {duree_meshgrid:.6f} s")
> \end{verbatim}
> Temps mesurés (une exécution, ordre de grandeur) : double boucle
> $\approx 0{,}0027$ s, meshgrid $\approx 0{,}0006$ s, soit environ
> $\times 4$ plus rapide (le facteur croît fortement avec la taille de
> la matrice).


> [!note]- 🧮 Outils mathématiques
> **Grille cartésienne et convention d'indices**
>
> Une image $M\times N$ est indexée \texttt{I[ligne, colonne]} $=$ \texttt{I[y, x]} : la **première** coordonnée est l'ordonnée. \texttt{indexing='ij'} inverserait cette convention (\texttt{X[i,j] = x[i]}).


**q1.** Générer, avec une double boucle, une matrice (hauteur 100, largeur
200) dont les valeurs décrivent une sinusoïde de période 10 dans le
sens vertical, et l'afficher avec \texttt{plt.imshow()}.

> [!tip]- 💡 Coup de pouce
> La valeur ne doit dépendre que de la coordonnée verticale $y$
> (numéro de ligne), pas de $x$.


> [!success]- ✅ Correction
> matrice[y, x] = sin(2*pi*y/10), boucle sur y puis x.


> [!example]- 📝 Solution détaillée
> **Implémentation**
>
> Voir le code commenté ci-dessus. Le résultat est une image de
> bandes horizontales (variation uniquement verticale), avec une
> période de 10 pixels.


**q2.** Générer la même matrice avec \texttt{np.meshgrid}, vérifier qu'elle
est identique à la version en double boucle, puis mesurer et
comparer les deux temps d'exécution.

> [!tip]- 💡 Coup de pouce
> \texttt{X, Y = np.meshgrid(np.arange(largeur), np.arange(hauteur))}
> donne deux matrices de forme (hauteur, largeur).


> [!success]- ✅ Correction
> np.allclose(...) -> True ; meshgrid environ 4x plus rapide que la double boucle.


> [!example]- 📝 Solution détaillée
> **Comparaison**
>
> Les deux matrices sont identiques (\texttt{np.allclose} renvoie
> \texttt{True}). Le temps mesuré est d'environ $0{,}0027$ s pour
> la double boucle contre $0{,}0006$ s pour la version meshgrid,
> soit un facteur $\approx 4$ sur cette taille modeste — un écart
> qui s'amplifie fortement sur de plus grandes matrices, exactement
> comme observé en 1D à la séance 2 entre liste Python et vecteur
> Numpy.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Optique**
>
> Décrire un front d'onde ou un masque de phase sur une grille de pixels : c'est exactement la structure de données d'une simulation de propagation.


> [!warning]- 🪤 Écueils classiques
> **Confondre X et Y dans le calcul final**
>
> Inverser \texttt{X} et \texttt{Y} (\texttt{sin(2*pi*X/10)} au lieu de
> \texttt{Y}) donne des bandes verticales au lieu d'horizontales, sans
> provoquer d'erreur Python : bug silencieux, uniquement visible sur le
> graphique. Comparer visuellement avec l'exemple donné dans le sujet,
> et vérifier \texttt{np.allclose} entre la version boucle et la
> version meshgrid.
>
> **Confondre (largeur, hauteur) et (shape[0], shape[1])**
>
> Toujours vérifier \texttt{.shape} explicitement après création et le
> comparer à ce qui est attendu.


> [!success]- 🏁 Bilan pédagogique
> **meshgrid généralise la vectorisation à 2D**
>
> \texttt{meshgrid} généralise à 2D le gain de vectorisation Numpy déjà
> observé en 1D à la séance 2 : à privilégier systématiquement face à
> une double boucle Python, l'écart de performance croissant fortement
> avec la taille de la matrice.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-3-fft-1d-2d-meshgrid-et-tramage/ex3-trame-2d-sinusoidale-orientee-et-fft-2d|Exercice 3 — Trame 2D sinusoïdale orientée et FFT 2D]] · [[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-3-fft-1d-2d-meshgrid-et-tramage/ex4-si-vous-vous-ennuyez-galerie-de-motifs-avec-meshgrid|Exercice 4 — Si vous vous ennuyez... galerie de motifs avec meshgrid]] · [[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-2-listes-fonctions-numpy-et-matplotlib/ex2-fonction-texttt-get-list-et-mesure-du-temps-d-execution|Exercice 2 — Fonction \texttt{get\_list} et mesure du temps d'exécution]] · [[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-2-listes-fonctions-numpy-et-matplotlib/ex3-generation-d-un-vecteur-avec-numpy-vectorisation|Exercice 3 — Génération d'un vecteur avec Numpy : vectorisation]]

