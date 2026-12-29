---
title: "Exercice 2 — Grille de notation par niveau (sur 20)"
tags:
  - td
  - bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/index|⬅ Retour]] · <a href="/pdfs/bloc_laser_oral_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_laser_oral_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_laser_oral_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_laser_oral_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 2. Grille de notation par niveau (sur 20)

*⭐ Indispensable · Difficulté ●○○○○ · ⏱ 3 · Type : évaluation orale de projet*

Toutes les lignes notées, rangées par niveau. Cocher et reporter la note pendant la présentation et les questions. Commencer par le niveau 1 et monter tant que les réponses sont acquises.

> [!question]- 🪝 Accroche
> **Noter vite**
>
> *Durée de l'introduction : 30 s*
>
> *Qu'est-ce qui se juge sans poser de question ?*
>
> **La présentation, les figures et le code à l'écran :** garder les questions pour le reste.


> [!abstract]- 🧠 À savoir avant
> **Impression**
>
> Une grille par groupe.


> [!info]- 🎯 Ce que tu sauras faire
> **Transparence**
>
> Critères identiques pour tous les groupes.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Notation rapide**
>
> Trois valeurs par ligne : acquis, partiel, non acquis.


**G1.** N1 Essentiel : 8 points.

> [!tip]- 💡 Coup de pouce
> À vérifier pour tous les groupes.


> [!success]- ✅ Correction
> Total du niveau : \underline{\hspace{1cm}} / 8.


> [!example]- 📝 Solution détaillée
> **$\square$ PH1 (Physique, 1 pt)**
>
> Que représente $\omega$ ? Pourquoi le facteur 2 et pourquoi $1/e^2$ ?
> Acquis : 1 ; partiel : 0,5 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : question.
> Attendu : $\omega$ : rayon où l'intensité tombe à $1/e^2\approx13{,}5\,\%$ du maximum.
> Détail des points : 0,5 : définition à 1/e² de l'intensité ; 0,5 : origine du facteur 2 ou fraction de puissance.
>
> **$\square$ PH4 (Physique, 0,5 pt)**
>
> Que représente le barycentre de l'image ? Qu'est-ce qui peut le fausser ?
> Acquis : 0,5 ; partiel : 0,25 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : question.
> Attendu : Centre de l'intensité ; un fond le tire vers le centre de l'image.
> Détail des points : 0,25 : définition ; 0,25 : effet du fond.
>
> **$\square$ PR1 (Programmation, 1 pt)**
>
> Que font les lignes de lecture de \texttt{data.csv} fournies ? Quels sont le type et la forme d'une image lue ?
> Acquis : 1 ; partiel : 0,5 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : code à l'écran ou question.
> Attendu : Deux tableaux : 15 positions en mm et 15 noms de fichiers. Image $500\times500$, ici \texttt{uint16}.
> Détail des points : 0,5 : contenu et unité ; 0,5 : forme et type de l'image.
>
> **$\square$ PR2 (Programmation, 1 pt)**
>
> Montrer le calcul du barycentre. Quel tableau contient les indices de colonne ? Avez-vous vérifié la formule de l'énoncé ?
> Acquis : 1 ; partiel : 0,5 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : code à l'écran ou question.
> Attendu : \texttt{X[i,j]=j} (colonne), \texttt{Y[i,j]=i} (ligne) ; la formule de l'annexe échange $x$ et $y$.
> Détail des points : 0,5 : explication du calcul ; 0,5 : axes corrects et contrôle graphique.
>
> **$\square$ PR3 (Programmation, 0,5 pt)**
>
> Comment extrayez-vous les deux coupes ? Laquelle donne $\omega_x$ ?
> Acquis : 0,5 ; partiel : 0,25 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : question.
> Attendu : \texttt{image[iy, :]} (ligne, fonction de $x$) donne $w_x$ ; \texttt{image[:, ix]} donne $w_y$.
> Détail des points : 0,5 si la ligne est expliquée ; 0 si l'élève ne sait pas quel indice varie.
>
> **$\square$ GR1 (Graphiques, 1 pt)**
>
> Image et barycentre : que faut-il y voir ?
> Acquis : 1 ; partiel : 0,5 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : présentation.
> Attendu : Axes nommés avec unité, barre de couleur, droites et croix sur le maximum, origine en haut à gauche.
> Détail des points : 0,5 : axes, titre, barre de couleur ; 0,5 : droites correctes et commentées.
>
> **$\square$ GR4 (Graphiques, 0,5 pt)**
>
> Lisibilité d'ensemble.
> Acquis : 0,5 ; partiel : 0,25 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : présentation.
> Attendu : Polices lisibles, légendes hors des données, pas de chevauchement.
> Détail des points : 0,5 si lisible ; \texttt{tight\_layout} et taille de police adaptée.
>
> **$\square$ PJ1 (Projet, 1 pt)**
>
> Présentation en 5 min, avec démonstration du code si les élèves le souhaitent.
> Acquis : 1 ; partiel : 0,5 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : présentation.
> Attendu : Démarche claire, résultats reliés au code, temps respecté.
> Détail des points : 0,5 : démarche (images, rayons, ajustement) ; 0,5 : résultats montrés dans le temps imparti. Ne pas pénaliser l'absence de diapositives.
>
> **$\square$ PJ2 (Projet, 1 pt)**
>
> Donner $\omega_0$ et $M^2$ dans les deux directions. Sont-ils plausibles ?
> Acquis : 1 ; partiel : 0,5 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : présentation.
> Attendu : $w_0\approx73\ \mu$m, $M^2\approx1{,}2$ à $1{,}3$ (col en $z=0$) ; $x$ et $y$ compatibles.
> Détail des points : 0,5 : valeurs avec unités ; 0,5 : incertitude ou plausibilité.
>
> **$\square$ PJ5 (Projet, 0,5 pt)**
>
> Qui a fait quoi ? Quelle difficulté avez-vous rencontrée ?
> Acquis : 0,5 ; partiel : 0,25 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : question.
> Attendu : Récit précis et cohérent entre les deux élèves.
> Détail des points : 0,5 si chacun sait décrire une difficulté réelle et sa solution.


**G2.** N2 Maîtrise : 7,5 points.

> [!tip]- 💡 Coup de pouce
> Continuer si le niveau 1 est globalement acquis.


> [!success]- ✅ Correction
> Total du niveau : \underline{\hspace{1cm}} / 7,5.


> [!example]- 📝 Solution détaillée
> **$\square$ PH2 (Physique, 1 pt)**
>
> Dessiner $\omega(z)$. Où est le col ? Que devient la courbe loin du col ?
> Acquis : 1 ; partiel : 0,5 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : question.
> Attendu : Hyperbole : minimum $w_0$ au col, asymptote $w\approx\theta|z|$ avec $\theta=M^2\lambda/(\pi w_0)$.
> Détail des points : 0,5 : forme et col ; 0,5 : asymptote et divergence.
>
> **$\square$ PH3 (Physique, 1,5 pt)**
>
> Qu'est-ce que le facteur $M^2$ ? Peut-il être inférieur à 1 ? Que change un $M^2$ de 1,3 en pratique ?
> Acquis : 1,5 ; partiel : 0,75 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : question.
> Attendu : Écart à la limite de diffraction : $M^2=\pi w_0\theta/\lambda\ge1$. À col égal, divergence 1,3 fois plus grande.
> Détail des points : 0,5 : définition ; 0,5 : borne inférieure ; 0,5 : conséquence pratique.
>
> **$\square$ PR4 (Programmation, 1,5 pt)**
>
> Que minimise \texttt{curve\_fit} ? Quels sont ses arguments et ses sorties ? Comment avez-vous choisi \texttt{p0} ?
> Acquis : 1,5 ; partiel : 0,75 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : question.
> Attendu : Somme des carrés des écarts ; renvoie \texttt{popt} et \texttt{pcov} ; \texttt{p0} déduit des données.
> Détail des points : 0,5 : critère ; 0,5 : p0 justifié ; 0,5 : lecture de popt et pcov.
>
> **$\square$ PR5 (Programmation, 1 pt)**
>
> Comment traitez-vous les 15 images ? Quelles fonctions avez-vous écrites et comment les avez-vous testées ?
> Acquis : 1 ; partiel : 0,5 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : code à l'écran ou question.
> Attendu : Une boucle unique sur les noms, des fonctions réutilisables, un test sur cas connu.
> Détail des points : 0,5 : structure ; 0,5 : validation.
>
> **$\square$ GR2 (Graphiques, 1 pt)**
>
> Profils et ajustement : le modèle est-il bon ?
> Acquis : 1 ; partiel : 0,5 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : présentation.
> Attendu : Données en points, ajustement en trait, $w$ avec unité ; écart visible au sommet de la coupe $x$.
> Détail des points : 0,5 : figure complète ; 0,5 : commentaire de la qualité de l'ajustement.
>
> **$\square$ GR3 (Graphiques, 1,5 pt)**
>
> Courbes $\omega_x(z)$ et $\omega_y(z)$ : commenter. La courbe passe-t-elle par les points ? Le col est-il en $z=0$ ?
> Acquis : 1,5 ; partiel : 0,75 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : présentation.
> Attendu : Allure hyperbolique ; avec $z_0=0$ le modèle est trop haut à gauche : le col est plutôt vers $-3$ à $-5$ mm.
> Détail des points : 0,5 : figure complète ; 0,5 : forme expliquée ; 0,5 : écart au modèle repéré.


**G3.** N3 Avancé : 4,5 points.

> [!tip]- 💡 Coup de pouce
> Pour les groupes à l'aise : départage le haut de la grille.


> [!success]- ✅ Correction
> Total du niveau : \underline{\hspace{1cm}} / 4,5.


> [!example]- 📝 Solution détaillée
> **$\square$ PH5 (Physique, 1 pt)**
>
> Qu'est-ce que la méthode D4$\sigma$ ? Que vaut D4$\sigma$ pour un faisceau gaussien ? Avantage et défaut ?
> Acquis : 1 ; partiel : 0,5 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : question.
> Attendu : Diamètre $=4\sigma$, $\sigma$ écart-type de l'intensité ; gaussienne : D4$\sigma=2w$. Sans modèle, mais très sensible au fond et aux ailes.
> Détail des points : 0,5 : définition ; 0,25 : lien avec w ; 0,25 : sensibilité au fond.
>
> **$\square$ PR6 (Programmation, 1 pt)**
>
> Épreuve en direct (une au choix) : prévoir le résultat, puis exécuter.
> Acquis : 1 ; partiel : 0,5 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : question.
> Attendu : L'élève annonce le sens de l'effet, fait la modification et interprète.
> Détail des points : 0,5 : modification réussie ; 0,5 : prévision ou interprétation correcte.
>
> **$\square$ PJ3 (Projet, 1,5 pt)**
>
> Critique : fond non nul et ellipse inclinée. Quelle influence ? Quelles autres limites ?
> Acquis : 1,5 ; partiel : 0,75 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : présentation ou question.
> Attendu : Le fond biaise barycentre et moments ; une coupe selon x ou y mélange les deux axes de l'ellipse ; le col n'est pas en z = 0.
> Détail des points : 0,5 : fond ; 0,5 : ellipse ; 0,5 : une autre limite pertinente.
>
> **$\square$ PJ4 (Projet, 1 pt)**
>
> Comment améliorer la méthode ? Proposer deux pistes et dire comment les valider.
> Acquis : 1 ; partiel : 0,5 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : présentation ou question.
> Attendu : Col libre, pondération, soustraction du fond, ajustement 2D ou D4$\sigma$ avec rotation.
> Détail des points : 0,5 : deux pistes pertinentes ; 0,5 : moyen de validation.


**GT.** Report des points par partie du barème.

> [!tip]- 💡 Coup de pouce
> Additionner les trois niveaux.


> [!success]- ✅ Correction
> Total sur 20.


> [!example]- 📝 Solution détaillée
> **Physique (/5)**
>
> N1 : \underline{\hspace{1cm}} / 1,5 ; N2 : \underline{\hspace{1cm}} / 2,5 ; N3 : \underline{\hspace{1cm}} / 1 ; total : \underline{\hspace{1cm}} / 5.
>
> **Programmation (/6)**
>
> N1 : \underline{\hspace{1cm}} / 2,5 ; N2 : \underline{\hspace{1cm}} / 2,5 ; N3 : \underline{\hspace{1cm}} / 1 ; total : \underline{\hspace{1cm}} / 6.
>
> **Graphiques (/4)**
>
> N1 : \underline{\hspace{1cm}} / 1,5 ; N2 : \underline{\hspace{1cm}} / 2,5 ; N3 : \underline{\hspace{1cm}} / 0 ; total : \underline{\hspace{1cm}} / 4.
>
> **Projet (/5)**
>
> N1 : \underline{\hspace{1cm}} / 2,5 ; N2 : \underline{\hspace{1cm}} / 0 ; N3 : \underline{\hspace{1cm}} / 2,5 ; total : \underline{\hspace{1cm}} / 5.
>
> **Note finale**
>
> Groupe : \underline{\hspace{3cm}} Note : \underline{\hspace{1cm}} / 20. Modulation individuelle : \underline{\hspace{3cm}}


> [!note]- 🔗 Liens avec d'autres disciplines
> **Évaluation**
>
> Grille critériée.


> [!warning]- 🪤 Écueils classiques
> **Question non posée**
>
> Ne pas mettre 0 d'office : juger sur la présentation et le code, ou retirer la ligne et ramener la note sur 20.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Niveaux 1 et 2 entièrement acquis : 15,5 sur 20.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex1-guide-de-l-examinateur-deroule-grille-sur-20-aide-memoire-des-valeurs|Exercice 1 — Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex3-retours-et-echanges-5-minutes-deroule-phrases-pretes-cas-particuliers|Exercice 3 — Retours et échanges (5 minutes) : déroulé, phrases prêtes, cas particuliers]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex4-physique-et-mathematiques-du-faisceau-gaussien-5-points|Exercice 4 — Physique et mathématiques du faisceau gaussien (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex5-programme-et-methodes-numeriques-6-points|Exercice 5 — Programme et méthodes numériques (6 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex6-graphiques-points-de-controle-et-questions-4-points|Exercice 6 — Graphiques : points de contrôle et questions (4 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex7-projet-presentation-resultats-critique-et-ameliorations-5-points|Exercice 7 — Projet : présentation, résultats, critique et améliorations (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex8-questions-de-niveau-ens-x-bonus-hors-bareme|Exercice 8 — Questions de niveau ENS / X (bonus, hors barème)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-2-image-seule-profils-gaussienne-moindres-carres/ex1-profils-transverses-et-fonction-gaussienne-a-b-e-2-x-x-0-2-w-2|Exercice 1 — Profils transverses et fonction gaussienne $A+B\,e^{-2(x-x_0)^2/w^2}$]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex2-la-fonction-rayon-w-z-et-le-facteur-m-2-par-moindres-carres|Exercice 2 — La fonction rayon $w(z)$ et le facteur $M^2$ par moindres carrés]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex1-analyse-critique-fond-non-nul-et-faisceau-elliptique-incline|Exercice 1 — Analyse critique : fond non nul et faisceau elliptique incliné]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex2-pour-aller-plus-loin-la-methode-d4-sigma-avec-orientation-de-l-ellipse|Exercice 2 — Pour aller plus loin : la méthode D4$\sigma$ avec orientation de l'ellipse]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex3-pour-aller-encore-plus-loin-somme-de-modes-de-laguerre-gauss-et-d4-sigma|Exercice 3 — Pour aller encore plus loin : somme de modes de Laguerre-Gauss et D4$\sigma$]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-2-image-seule-profils-gaussienne-moindres-carres/ex2-moindres-carres-et-texttt-curve-fit-principe-initialisation-incertitudes|Exercice 2 — Moindres carrés et \texttt{curve\_fit} : principe, initialisation, incertitudes]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex1-traiter-les-15-images-rayons-w-x-z-et-w-y-z|Exercice 1 — Traiter les 15 images : rayons $w_x(z)$ et $w_y(z)$]]

