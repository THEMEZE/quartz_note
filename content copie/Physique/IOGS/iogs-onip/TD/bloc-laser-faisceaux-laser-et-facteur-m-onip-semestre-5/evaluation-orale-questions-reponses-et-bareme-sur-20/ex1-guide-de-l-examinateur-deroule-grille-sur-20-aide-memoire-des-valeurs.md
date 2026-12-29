---
title: "Exercice 1 — Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs"
tags:
  - td
  - bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/index|⬅ Retour]] · <a href="/pdfs/bloc_laser_oral_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_laser_oral_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_laser_oral_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_laser_oral_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 1. Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs

*⭐ Indispensable · Difficulté ●○○○○ · ⏱ 10 · Type : évaluation orale de projet*

**Document réservé à l'enseignant.** Déroulé annoncé aux élèves : 10 min de préparation, puis 15 min réparties à titre indicatif en 5 min de présentation, 5 min de questions et 5 min de retours et d'échanges (voir la fiche « Retours et échanges »). Les diapositives sont facultatives. Barème : physique 5, programmation 6, graphiques 4, projet 5. Les points entre crochets dans chaque partie totalisent le barème ; on ne pose pas tout, on choisit un parcours.

> [!question]- 🪝 Accroche
> **Ce que l'on cherche à savoir**
>
> *Durée de l'introduction : 2 min*
>
> *Les élèves ont-ils compris la physique et leur propre programme ?*
>
> **Trois preuves :** expliquer une ligne choisie par l'examinateur, prévoir l'effet d'une modification avant de l'exécuter, critiquer un résultat.


> [!abstract]- 🧠 À savoir avant
> **Préparation**
>
> Avoir sous la main \texttt{Profil1.tif}, \texttt{data.csv} et le tableau des valeurs ci-dessous.


> [!info]- 🎯 Ce que tu sauras faire
> **Pour l'élève**
>
> Justifier ses choix, donner des valeurs avec unités, reconnaître les limites de ses résultats.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Vérifier l'appropriation**
>
> Ne pas demander « qu'avez-vous fait ? » mais « montre-moi la ligne qui \ldots » puis « que se passe-t-il si je la change ? ».


**D1.** Parcours express A (5 min de questions).

> [!tip]- 💡 Coup de pouce
> Une question par minute ; enchaîner si la réponse est acquise.


> [!success]- ✅ Correction
> PH3 (M²), PR2 (barycentre), PR4 (curve\_fit), PR6-a (retirer p0), PJ3 (critique).


> [!example]- 📝 Solution détaillée
> **Détail**
>
> PH3 : 1 min 30. PR2 : 1 min. PR4 et PR6-a : 1 min 30. PJ3 : 1 min. Les graphiques se notent pendant la présentation.


**D2.** Parcours express B (pour le binôme suivant, afin d'éviter la fuite des questions).

> [!tip]- 💡 Coup de pouce
> Mêmes compétences, autres questions.


> [!success]- ✅ Correction
> PH2 (w(z)), PR3 (coupes), PR4 (curve\_fit), PR6-b (fond ajouté), PJ4 (améliorations).


> [!example]- 📝 Solution détaillée
> **Détail**
>
> Même durée et même difficulté que le parcours A.


**D3.** Grille d'appropriation : comment savoir s'ils ont fait le travail eux-mêmes ?

> [!tip]- 💡 Coup de pouce
> Choisir une ligne au hasard dans leur code.


> [!success]- ✅ Correction
> Acquis : explique, prévoit, corrige. Douteux : récite. Non acquis : ne sait pas ce que contient une variable.


> [!example]- 📝 Solution détaillée
> **Signes favorables**
>
> Dit la forme et le type d'une variable ; retrouve vite la ligne demandée ; raconte une erreur rencontrée et comment elle a été corrigée ; les deux membres du binôme sont cohérents.
>
> **Signes d'alerte**
>
> Ne sait pas expliquer \texttt{pcov}, \texttt{meshgrid}, \texttt{assert} ou un \texttt{try} présent dans son propre code ; vocabulaire très au-dessus des explications orales ; chiffres annoncés différents de ceux que le code affiche.
>
> **Conduite à tenir**
>
> Demander une petite modification en direct (PR6). La note repose sur ce que l'élève montre, pas sur un soupçon.


**D4.** Aide-mémoire : valeurs de référence obtenues avec les codes fournis.

> [!tip]- 💡 Coup de pouce
> Comparer les chiffres annoncés par les élèves.


> [!success]- ✅ Correction
> Profil1 : barycentre $(240{,}9;\,265{,}1)$ px ; $w_x=328{,}5\ \mu$m ; $w_y=334{,}9\ \mu$m. Série ($z_0=0$) : $M^2_x=1{,}25$, $M^2_y=1{,}29$.


> [!example]- 📝 Solution détaillée
> **Ajustement de l'énoncé, col fixé en z = 0**
>
> $x$ : $w_0=73\pm14\ \mu$m, $M^2=1{,}25\pm0{,}23$. $y$ : $w_0=73\pm19\ \mu$m, $M^2=1{,}29\pm0{,}33$.
>
> **Position du col libre (amélioration)**
>
> $x$ : $w_0=80\ \mu$m, $M^2=1{,}33$, $z_0=-2{,}8$ mm. $y$ : $w_0=82\ \mu$m, $M^2=1{,}40$, $z_0=-4{,}7$ mm. Avec pondération : $M^2\approx1{,}39$ et $1{,}41$.
>
> **Diagnostic des résultats faux**
>
> $M^2\approx0{,}62$ : facteur 2 oublié dans la gaussienne. $M^2\approx1{,}7$ : largeur à mi-hauteur prise pour $w$. $M^2\approx5$ : diamètre au lieu du rayon. $M^2\approx0{,}00125$ : $z$ resté en mm. $M^2=1{,}000$ exactement : rayons restés en pixels, l'ajustement n'a pas bougé. Barycentre $(266{,}1;\,241{,}9)$ : formule de l'énoncé recopiée telle quelle.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Métrologie**
>
> Une valeur sans unité ni incertitude n'est pas un résultat.


> [!warning]- 🪤 Écueils classiques
> **Juger sur le seul style du code**
>
> Un code très soigné n'est pas une preuve de copie. Seules les réponses et les modifications en direct permettent de conclure.
>
> **Un seul élève répond**
>
> En binôme, poser au moins une question de code à chacun.


> [!success]- 🏁 Bilan pédagogique
> **Règle de notation**
>
> Note commune sur les graphiques et les résultats ; note individuelle modulée sur la physique, la programmation et la discussion.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex2-grille-de-notation-par-niveau-sur-20|Exercice 2 — Grille de notation par niveau (sur 20)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex3-retours-et-echanges-5-minutes-deroule-phrases-pretes-cas-particuliers|Exercice 3 — Retours et échanges (5 minutes) : déroulé, phrases prêtes, cas particuliers]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex4-physique-et-mathematiques-du-faisceau-gaussien-5-points|Exercice 4 — Physique et mathématiques du faisceau gaussien (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex5-programme-et-methodes-numeriques-6-points|Exercice 5 — Programme et méthodes numériques (6 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex6-graphiques-points-de-controle-et-questions-4-points|Exercice 6 — Graphiques : points de contrôle et questions (4 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex7-projet-presentation-resultats-critique-et-ameliorations-5-points|Exercice 7 — Projet : présentation, résultats, critique et améliorations (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex8-questions-de-niveau-ens-x-bonus-hors-bareme|Exercice 8 — Questions de niveau ENS / X (bonus, hors barème)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-2-image-seule-profils-gaussienne-moindres-carres/ex1-profils-transverses-et-fonction-gaussienne-a-b-e-2-x-x-0-2-w-2|Exercice 1 — Profils transverses et fonction gaussienne $A+B\,e^{-2(x-x_0)^2/w^2}$]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex2-la-fonction-rayon-w-z-et-le-facteur-m-2-par-moindres-carres|Exercice 2 — La fonction rayon $w(z)$ et le facteur $M^2$ par moindres carrés]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex1-analyse-critique-fond-non-nul-et-faisceau-elliptique-incline|Exercice 1 — Analyse critique : fond non nul et faisceau elliptique incliné]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex2-pour-aller-plus-loin-la-methode-d4-sigma-avec-orientation-de-l-ellipse|Exercice 2 — Pour aller plus loin : la méthode D4$\sigma$ avec orientation de l'ellipse]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex3-pour-aller-encore-plus-loin-somme-de-modes-de-laguerre-gauss-et-d4-sigma|Exercice 3 — Pour aller encore plus loin : somme de modes de Laguerre-Gauss et D4$\sigma$]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-2-image-seule-profils-gaussienne-moindres-carres/ex2-moindres-carres-et-texttt-curve-fit-principe-initialisation-incertitudes|Exercice 2 — Moindres carrés et \texttt{curve\_fit} : principe, initialisation, incertitudes]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex1-traiter-les-15-images-rayons-w-x-z-et-w-y-z|Exercice 1 — Traiter les 15 images : rayons $w_x(z)$ et $w_y(z)$]]

