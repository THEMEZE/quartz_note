---
title: "Exercice 1 — Lire data.csv et une image de caméra (Profil1.tif)"
tags:
  - td
  - bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-1-image-seule-lecture-barycentre-profil1-tif/index|⬅ Retour]] · <a href="/pdfs/bloc_laser_td01_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_laser_td01_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_laser_td01_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_laser_td01_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 1. Lire data.csv et une image de caméra (Profil1.tif)

*⭐ Indispensable · Difficulté ●●○○○ · ⏱ 50 min · Type : traitement de données instrumentales*

Le projet exploite 15 images d'un faisceau laser prises à des distances $z$ différentes du col (waist). Les distances sont dans \texttt{data.csv} (colonne 1 en **mm**, colonne 2 : nom du fichier image). Ici, on lit ce fichier et **une** image (\texttt{Profil1.tif}, $z=-51$ mm), on affiche l'image et on en relève les extrema.

> [!question]- 🪝 Accroche
> **Un faisceau laser vu par une caméra**
>
> *Durée de l'introduction : 4 min*
>
> *Une caméra voit une tache lumineuse. Que peut-on mesurer à partir d'une seule image ? De combien d'images a-t-on besoin pour savoir si le faisceau est « bon » ?*
>
> **Une image donne la taille du faisceau à une distance $z$ ; la qualité du faisceau se lit dans l'évolution de cette taille avec $z$.** D'où les 15 images prises à des positions différentes.


> [!abstract]- 🧠 À savoir avant
> **Python et Numpy**
>
> Listes, tableaux, \texttt{np.append}, indexation 2D, Bloc 1.
>
> **Matplotlib**
>
> \texttt{plt.imread}, \texttt{plt.imshow}.


> [!info]- 🎯 Ce que tu sauras faire
> **Lire un fichier CSV**
>
> Comprendre ce que font les lignes fournies par l'énoncé et en proposer une version plus robuste.
>
> **Contrôler le type des données**
>
> Constater qu'une image « 8 bits » est ici stockée en \texttt{uint16} et en tirer les conséquences.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Points de vigilance**
>
> (i) Les fichiers sont des TIFF \texttt{uint16} big-endian (valeurs 0--222), alors que l'énoncé annonce 8 bits ; (ii) \texttt{data.csv} a 15 lignes mais le dossier contient 16 images plus \texttt{Profil5ini.tif} : \texttt{Profil16.tif} n'est pas référencé ; (iii) \texttt{Profil5ini.tif} est la même mesure que \texttt{Profil5.tif} avec un fond non nul (voir TD04).


> [!tip]- 📖 Rappel de cours
> **Structure d'une image**
>
> Une image en niveaux de gris est un tableau \texttt{image[ligne, colonne]} $=$ \texttt{image[y, x]} : le **premier** indice est l'ordonnée (vers le bas). Ici $500\times500$ pixels, valeurs de $0$ (noir) à $222$ au maximum selon l'image.
>
> **Unités**
>
> $z$ est donné en **mm** ; la taille d'un pixel est $4{,}65\ \mu$m ; la longueur d'onde est $1{,}3\ \mu$m. Les ajustements se font en unités SI (mètres) pour que les paramètres aient des ordres de grandeur comparables.


**Q1.** Écrire les lignes de lecture de \texttt{data.csv} fournies. Que permettent-elles de faire ?

> [!tip]- 💡 Coup de pouce
> Que contient \texttt{row} à chaque itération ? Quel est le type de \texttt{z} et de \texttt{nom} à la fin ?


> [!success]- ✅ Correction
> Elles lisent \texttt{data.csv} et construisent \texttt{z} (15 positions en mm, flottants) et \texttt{nom} (15 noms de fichiers).


> [!example]- 📝 Solution détaillée
> **Contrôle**
>
> Avec la fonction \texttt{read\_positions} de \texttt{laser\_utils.py} : 15 lignes, $z$ de $-51$ à $106$ mm, \texttt{nom[0] = Profil1.tif}. Le fichier a des fins de ligne de type Windows (\texttt{CRLF}) et pas de saut de ligne final : \texttt{csv.reader} gère les deux.


**Q2.** Lire \texttt{Profil1.tif} et l'afficher.

> [!tip]- 💡 Coup de pouce
> \texttt{plt.imread} puis \texttt{plt.imshow}. Avant d'afficher, regarder la forme et le type du tableau.


> [!success]- ✅ Correction
> Tableau $(500,500)$ de type \texttt{uint16} ; faisceau décentré, de forme proche d'une gaussienne.


> [!example]- 📝 Solution détaillée
> **Conversion**
>
> \texttt{image = np.asarray(Image.open('Profil1.tif')).astype(float)} garantit un tableau \texttt{float64}. \texttt{plt.imread} renvoie ici un \texttt{uint16}, mais renverrait des flottants dans $[0,1]$ pour un PNG : le comportement dépend du format, d'où l'intérêt de convertir explicitement.


**Q4.** Que valent l'intensité maximale et l'intensité minimale de l'image ?

> [!tip]- 💡 Coup de pouce
> \texttt{image.max()}, \texttt{image.min()}. Que dire de la saturation de la caméra ?


> [!success]- ✅ Correction
> Maximum $171$, minimum $0$ : le capteur n'est pas saturé (la limite d'un 8 bits serait 255 ; pour la série, le maximum atteint $222$).


> [!example]- 📝 Solution détaillée
> **Interprétation**
>
> Un minimum à $0$ indique un fond nul après prétraitement des images. Le maximum varie d'une image à l'autre ($171$ pour \texttt{Profil1}, $200$ pour \texttt{Profil7}, $222$ pour \texttt{Profil16}) : l'exposition n'est pas constante, ce qui est sans conséquence pour la largeur du faisceau mais interdit de comparer les intensités absolues.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Instrumentation**
>
> Une caméra CCD/CMOS est une matrice de capteurs ; chaque pixel intègre une énergie convertie en niveaux de gris sur $n$ bits.
>
> **Informatique**
>
> Boutisme (endianness) : l'ordre des octets des \texttt{uint16} d'un TIFF est déclaré dans le fichier ; une bibliothèque d'images le lit pour vous.


> [!warning]- 🪤 Écueils classiques
> **Confondre mm et m**
>
> $z=-51$ correspond à $-0{,}051$ m ; un oubli de conversion donne un M$^2$ faux d'un facteur $10^3$.
>
> **Lire \texttt{image[x, y]}**
>
> L'indexation est \texttt{image[y, x]} ; l'inversion produit des profils transposés.
>
> **Supposer 8 bits**
>
> Le type est \texttt{uint16} : toute opération qui suppose des \texttt{uint8} (division, comparaison à $255$) est à vérifier.


> [!tip]- 🎙️ Conseils d'animation
> **Faire vérifier le type**
>
> Demander à chaque binôme d'imprimer \texttt{image.dtype} et \texttt{image.max()} avant toute autre opération.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Une image est un tableau \texttt{[y, x]} dont il faut contrôler type, forme et unités avant calcul ; $z$ en mm doit être converti ; le type entier non signé impose une conversion en flottant.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-1-image-seule-lecture-barycentre-profil1-tif/ex2-calculer-le-barycentre-d-une-image-boucles-meshgrid-pieges-d-indices|Exercice 2 — Calculer le barycentre d'une image (boucles, meshgrid, pièges d'indices)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex1-traiter-les-15-images-rayons-w-x-z-et-w-y-z|Exercice 1 — Traiter les 15 images : rayons $w_x(z)$ et $w_y(z)$]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex1-analyse-critique-fond-non-nul-et-faisceau-elliptique-incline|Exercice 1 — Analyse critique : fond non nul et faisceau elliptique incliné]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex2-pour-aller-plus-loin-la-methode-d4-sigma-avec-orientation-de-l-ellipse|Exercice 2 — Pour aller plus loin : la méthode D4$\sigma$ avec orientation de l'ellipse]]

