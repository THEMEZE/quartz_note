---
title: "Exercice 6 — Graphiques : points de contrôle et questions (4 points)"
tags:
  - td
  - bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/index|⬅ Retour]] · <a href="/pdfs/bloc_laser_oral_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_laser_oral_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_laser_oral_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_laser_oral_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 6. Graphiques : points de contrôle et questions (4 points)

*⭐ Indispensable · Difficulté ●●○○○ · ⏱ 4 · Type : évaluation orale de projet*

Trois figures attendues (image, profils, $w(z)$) et la forme générale (total 4 points). Noter d'abord la figure, puis poser la question.

> [!question]- 🪝 Accroche
> **Test de la figure isolée**
>
> *Durée de l'introduction : 1 min*
>
> *La figure se comprend-elle sans le code ni l'oral ?*
>
> **Titre, grandeurs, unités, légende, valeurs :** sans cela, la figure n'est pas exploitable.


> [!abstract]- 🧠 À savoir avant
> **Matplotlib**
>
> \texttt{imshow}, \texttt{plot}, \texttt{scatter}, \texttt{subplot}.


> [!info]- 🎯 Ce que tu sauras faire
> **Lire une figure**
>
> Commenter ce que la courbe montre et ce qu'elle ne montre pas.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Faire parler la figure**
>
> Demander : où voyez-vous que le modèle est bon ou mauvais ?


**GR1.** [N1, 1 pt] Image et barycentre : que faut-il y voir ?

> [!tip]- 💡 Coup de pouce
> Où est l'origine avec \texttt{imshow} ? Que signifie la couleur ?


> [!success]- ✅ Correction
> Axes nommés avec unité, barre de couleur, droites et croix sur le maximum, origine en haut à gauche.


> [!example]- 📝 Solution détaillée
> **À contrôler**
>
> \texttt{plt.colorbar()} avec « niveaux de gris » ; \texttt{axvline(x\_bary)} verticale et \texttt{axhline(y\_bary)} horizontale ; aspect carré.
>
> **Piège**
>
> Droites qui ratent le faisceau : formule de l'énoncé recopiée. Avec \texttt{imshow}, $y$ croît vers le bas.
>
> **Notation**
>
> 0,5 : axes, titre, barre de couleur ; 0,5 : droites correctes et commentées.


**GR4.** [N1, 0,5 pt] Lisibilité d'ensemble.

> [!tip]- 💡 Coup de pouce
> La figure est-elle lisible depuis le fond de la salle ?


> [!success]- ✅ Correction
> Polices lisibles, légendes hors des données, pas de chevauchement.


> [!example]- 📝 Solution détaillée
> **Notation**
>
> 0,5 si lisible ; \texttt{tight\_layout} et taille de police adaptée.


**GR2.** [N2, 1 pt] Profils et ajustement : le modèle est-il bon ?

> [!tip]- 💡 Coup de pouce
> Regarder le sommet et les pieds de la courbe.


> [!success]- ✅ Correction
> Données en points, ajustement en trait, $w$ avec unité ; écart visible au sommet de la coupe $x$.


> [!example]- 📝 Solution détaillée
> **À contrôler**
>
> Abscisse en mm ou $\mu$m, deux sous-figures, légende avec la valeur de $w$.
>
> **Lecture critique**
>
> Coupe $x$ : sommet mesuré à 171, ajusté à 165 ($A+B$) ; résidu rms $1{,}7$ niveaux. Un tracé des résidus est un plus.
>
> **Notation**
>
> 0,5 : figure complète ; 0,5 : commentaire de la qualité de l'ajustement.


**GR3.** [N2, 1,5 pt] Courbes $\omega_x(z)$ et $\omega_y(z)$ : commenter. La courbe passe-t-elle par les points ? Le col est-il en $z=0$ ?

> [!tip]- 💡 Coup de pouce
> Comparer les points à $z=-51$ mm et le modèle. La courbe est-elle symétrique par rapport aux données ?


> [!success]- ✅ Correction
> Allure hyperbolique ; avec $z_0=0$ le modèle est trop haut à gauche : le col est plutôt vers $-3$ à $-5$ mm.


> [!example]- 📝 Solution détaillée
> **À contrôler**
>
> Points mesurés, modèle continu, $z$ en mm, $w$ en $\mu$m, mêmes échelles en $x$ et $y$, $w_0$ et $M^2$ écrits sur la figure.
>
> **Lecture critique**
>
> Écart systématique et non aléatoire : défaut de modèle, pas simple bruit. Barres d'erreur statistiques (0,1 à 3 $\mu$m) invisibles à cette échelle.
>
> **Notation**
>
> 0,5 : figure complète ; 0,5 : forme expliquée ; 0,5 : écart au modèle repéré.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Communication scientifique**
>
> La figure est la première chose lue dans un rapport.


> [!warning]- 🪤 Écueils classiques
> **Unités**
>
> Axes en pixels et légende en $\mu$m sans le dire ; « um » au lieu de $\mu$m.
>
> **Mesures reliées par des segments**
>
> Les points mesurés restent des points ; seul le modèle est une courbe continue.
>
> **Modèle tracé sur les 15 abscisses**
>
> La courbe est anguleuse : évaluer le modèle avec \texttt{np.linspace} sur 400 points.
>
> **Figures de référence imparfaites**
>
> Elles n'ont pas de barre de couleur, de barres d'erreur ni de résidus : ne pas les prendre comme un maximum.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Une bonne figure montre à la fois le résultat et sa limite.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex1-guide-de-l-examinateur-deroule-grille-sur-20-aide-memoire-des-valeurs|Exercice 1 — Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex2-grille-de-notation-par-niveau-sur-20|Exercice 2 — Grille de notation par niveau (sur 20)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex3-retours-et-echanges-5-minutes-deroule-phrases-pretes-cas-particuliers|Exercice 3 — Retours et échanges (5 minutes) : déroulé, phrases prêtes, cas particuliers]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex4-physique-et-mathematiques-du-faisceau-gaussien-5-points|Exercice 4 — Physique et mathématiques du faisceau gaussien (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex5-programme-et-methodes-numeriques-6-points|Exercice 5 — Programme et méthodes numériques (6 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex7-projet-presentation-resultats-critique-et-ameliorations-5-points|Exercice 7 — Projet : présentation, résultats, critique et améliorations (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex8-questions-de-niveau-ens-x-bonus-hors-bareme|Exercice 8 — Questions de niveau ENS / X (bonus, hors barème)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-2-image-seule-profils-gaussienne-moindres-carres/ex1-profils-transverses-et-fonction-gaussienne-a-b-e-2-x-x-0-2-w-2|Exercice 1 — Profils transverses et fonction gaussienne $A+B\,e^{-2(x-x_0)^2/w^2}$]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex2-la-fonction-rayon-w-z-et-le-facteur-m-2-par-moindres-carres|Exercice 2 — La fonction rayon $w(z)$ et le facteur $M^2$ par moindres carrés]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex1-analyse-critique-fond-non-nul-et-faisceau-elliptique-incline|Exercice 1 — Analyse critique : fond non nul et faisceau elliptique incliné]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex2-pour-aller-plus-loin-la-methode-d4-sigma-avec-orientation-de-l-ellipse|Exercice 2 — Pour aller plus loin : la méthode D4$\sigma$ avec orientation de l'ellipse]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex3-pour-aller-encore-plus-loin-somme-de-modes-de-laguerre-gauss-et-d4-sigma|Exercice 3 — Pour aller encore plus loin : somme de modes de Laguerre-Gauss et D4$\sigma$]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-2-image-seule-profils-gaussienne-moindres-carres/ex2-moindres-carres-et-texttt-curve-fit-principe-initialisation-incertitudes|Exercice 2 — Moindres carrés et \texttt{curve\_fit} : principe, initialisation, incertitudes]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex1-traiter-les-15-images-rayons-w-x-z-et-w-y-z|Exercice 1 — Traiter les 15 images : rayons $w_x(z)$ et $w_y(z)$]]

