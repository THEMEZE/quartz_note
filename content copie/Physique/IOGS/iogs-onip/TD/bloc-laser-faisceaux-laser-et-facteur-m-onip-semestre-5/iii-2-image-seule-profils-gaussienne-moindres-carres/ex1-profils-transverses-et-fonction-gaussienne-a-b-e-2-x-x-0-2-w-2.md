---
title: "Exercice 1 — Profils transverses et fonction gaussienne $A+B\\,e^{-2(x-x_0)^2/w^2}$"
tags:
  - td
  - bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-2-image-seule-profils-gaussienne-moindres-carres/index|⬅ Retour]] · <a href="/pdfs/bloc_laser_td02_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_laser_td02_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_laser_td02_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_laser_td02_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 1. Profils transverses et fonction gaussienne $A+B\,e^{-2(x-x_0)^2/w^2}$

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 60 min · Type : traitement de données instrumentales*

On extrait de \texttt{Profil1.tif} les deux profils passant par le barycentre, on écrit la fonction gaussienne à quatre paramètres, on explique la signification de chacun et on la teste.

> [!question]- 🪝 Accroche
> **Que mesure-t-on : la taille de la tache ?**
>
> *Durée de l'introduction : 3 min*
>
> *La tache n'a pas de bord net. Comment définir « sa taille » de façon reproductible ?*
>
> **On convient du rayon à $1/e^2$ de l'intensité.** Pour un faisceau gaussien, $86{,}5\,\%$ de la puissance est contenue dans le disque de rayon $w$ ; la définition ne dépend ni de l'éclairement ni du réglage de la caméra.


> [!abstract]- 🧠 À savoir avant
> **TD01**
>
> Barycentre. Fonctions Python : \texttt{def}.


> [!info]- 🎯 Ce que tu sauras faire
> **Extraire une coupe**
>
> Choisir ligne et colonne passant par le barycentre sans confondre les axes.
>
> **Interpréter un modèle**
>
> Donner la signification physique de $A,B,x_0,w$ et vérifier la définition du rayon à $1/e^2$.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Convention de nommage**
>
> La coupe « selon $y=y_{\rm bary}$ » est la **ligne** \texttt{image[iy, :]}, fonction de $x$ : elle donne $w_x$. La coupe « selon $x=x_{\rm bary}$ » est la colonne \texttt{image[:, ix]}, fonction de $y$ : elle donne $w_y$. L'énoncé dit « deux coupes dans la direction $x=x_{\rm bary}$ et $y=y_{\rm bary}$ » : la formulation est ambiguë, il faut la clarifier avec les étudiants.


> [!tip]- 📖 Rappel de cours
> **Faisceau gaussien**
>
> L'intensité transverse est $I(x)=I_0\exp(-2x^2/w^2)$. Le **rayon** $w$ est la distance du centre où l'intensité vaut $I_0/e^2\approx13{,}5\,\%$ du maximum : $\exp(-2)=0{,}1353$.
>
> **Modèle à quatre paramètres**
>
> $f(x)=A+B\exp\!\big(-2(x-x_0)^2/w^2\big)$ : $A$ fond (niveau hors du faisceau), $B$ hauteur du pic au-dessus du fond, $x_0$ centre, $w$ rayon à $1/e^2$ en intensité.
>
> **Largeur à mi-hauteur**
>
> $f=A+B/2$ pour $2(x-x_0)^2/w^2=\ln2$ : $\mathrm{FWHM}=w\sqrt{2\ln2}\approx1{,}1774\,w$. Utile pour initialiser $w$ à partir du graphe.


> [!note]- 🧮 Outils mathématiques
> **Vérification de la définition du rayon**
>
> $f(x_0+w)-A=B\,e^{-2}=0{,}1353\,B$. Test numérique : \texttt{gauss(x0+w, A, B, x0, w) - A} $=0{,}135335\,B$ (pour $B=1$), égal à $e^{-2}$ à $10^{-6}$ près. Fraction de puissance dans le disque de rayon $w$ : $1-e^{-2}=86{,}5\,\%$.


**Q6.** Tracer, sur deux graphiques, les profils de \texttt{Profil1} selon la ligne $y=y_{\rm bary}$ et la colonne $x=x_{\rm bary}$.

> [!tip]- 💡 Coup de pouce
> Arrondir $x_{\rm bary}$ et $y_{\rm bary}$ à l'entier le plus proche pour indexer. Quel indice choisit la ligne ? Quelle abscisse donner au graphe (pixels ou mètres) ?


> [!success]- ✅ Correction
> Deux profils en cloche, de maximum $171$ ; abscisse en pixels ou, mieux, en mètres (pixel $=4{,}65\ \mu$m).


> [!example]- 📝 Solution détaillée
> **Code**
>
> \begin{verbatim}
> ix, iy = int(round(x_bary)), int(round(y_bary))     # 241, 265
> profil_x = image[iy, :]      # ligne iy : fonction de x
> profil_y = image[:, ix]      # colonne ix : fonction de y
> \end{verbatim}
> On observe que les maxima des deux coupes valent tous deux $171$ (le maximum de l'image) : les droites passent bien par le sommet.


**Q7.** Écrire la fonction \texttt{gauss(x, A, B, x0, w)}. Que représentent les quatre paramètres ? La tester.

> [!tip]- 💡 Coup de pouce
> Que vaut la fonction en $x_0$ ? loin de $x_0$ ? en $x_0+w$ ?


> [!success]- ✅ Correction
> $A$ fond, $B$ amplitude du pic, $x_0$ centre, $w$ rayon à $1/e^2$ ; $\mathrm{gauss}(x_0+w)-A=Be^{-2}$.


> [!example]- 📝 Solution détaillée
> **Fonction et tests**
>
> \begin{verbatim}
> def gauss(x, A, B, x0, w):
>     return A + B * np.exp(-2.0 * (x - x0) ** 2 / w ** 2)
> \end{verbatim}
> Tests : $f(x_0)=A+B$ ; $f(x_0\pm w)=A+B\,e^{-2}$ (mesuré : $0{,}135335=e^{-2}$) ; $f\to A$ à l'infini. **Piège** : $w$ n'intervient que par $w^2$ : $(A,B,x_0,w)$ et $(A,B,x_0,-w)$ donnent la même courbe ; l'ajustement peut renvoyer $w<0$ : prendre la valeur absolue.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Probabilités**
>
> $\exp(-2x^2/w^2)$ est une loi normale de variance $\sigma^2=w^2/4$, donc $w=2\sigma$ : le rayon à $1/e^2$ vaut deux écarts-types de l'intensité.
>
> **Optique**
>
> Pour un faisceau gaussien, c'est la **puissance** (et non l'amplitude) qui est gaussienne : le champ électrique varie en $\exp(-x^2/w^2)$.


> [!warning]- 🪤 Écueils classiques
> **Confondre intensité et amplitude**
>
> Dans $\exp(-2x^2/w^2)$ le facteur 2 vient du carré de l'amplitude $\exp(-x^2/w^2)$. Oublier ce 2 donne un rayon sous-estimé d'un facteur $\sqrt2$.
>
> **Axes inversés**
>
> Prendre \texttt{image[:, iy]} au lieu de \texttt{image[iy, :]} : le profil tracé est celui d'une autre direction.


> [!tip]- 🎙️ Conseils d'animation
> **Tester avant d'ajuster**
>
> Faire tracer \texttt{gauss} pour des valeurs choisies par les étudiants ($A=10$, $B=100$, $x_0=250$, $w=60$) et prédire la largeur à mi-hauteur ($70{,}6$ px) avant de la lire.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> $A$ : fond, $B$ : amplitude, $x_0$ : centre, $w$ : rayon à $1/e^2$ de l'intensité ; $\mathrm{FWHM}=1{,}177\,w$ ; une coupe selon $y=y_{\rm bary}$ est une fonction de $x$.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex1-guide-de-l-examinateur-deroule-grille-sur-20-aide-memoire-des-valeurs|Exercice 1 — Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex2-grille-de-notation-par-niveau-sur-20|Exercice 2 — Grille de notation par niveau (sur 20)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex3-retours-et-echanges-5-minutes-deroule-phrases-pretes-cas-particuliers|Exercice 3 — Retours et échanges (5 minutes) : déroulé, phrases prêtes, cas particuliers]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex4-physique-et-mathematiques-du-faisceau-gaussien-5-points|Exercice 4 — Physique et mathématiques du faisceau gaussien (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex5-programme-et-methodes-numeriques-6-points|Exercice 5 — Programme et méthodes numériques (6 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex6-graphiques-points-de-controle-et-questions-4-points|Exercice 6 — Graphiques : points de contrôle et questions (4 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex7-projet-presentation-resultats-critique-et-ameliorations-5-points|Exercice 7 — Projet : présentation, résultats, critique et améliorations (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex8-questions-de-niveau-ens-x-bonus-hors-bareme|Exercice 8 — Questions de niveau ENS / X (bonus, hors barème)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex2-la-fonction-rayon-w-z-et-le-facteur-m-2-par-moindres-carres|Exercice 2 — La fonction rayon $w(z)$ et le facteur $M^2$ par moindres carrés]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex1-analyse-critique-fond-non-nul-et-faisceau-elliptique-incline|Exercice 1 — Analyse critique : fond non nul et faisceau elliptique incliné]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex2-pour-aller-plus-loin-la-methode-d4-sigma-avec-orientation-de-l-ellipse|Exercice 2 — Pour aller plus loin : la méthode D4$\sigma$ avec orientation de l'ellipse]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex3-pour-aller-encore-plus-loin-somme-de-modes-de-laguerre-gauss-et-d4-sigma|Exercice 3 — Pour aller encore plus loin : somme de modes de Laguerre-Gauss et D4$\sigma$]]

