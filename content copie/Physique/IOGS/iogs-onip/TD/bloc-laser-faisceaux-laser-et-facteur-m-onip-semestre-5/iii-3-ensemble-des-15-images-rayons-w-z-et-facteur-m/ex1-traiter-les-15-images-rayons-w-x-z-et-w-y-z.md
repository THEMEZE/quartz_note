---
title: "Exercice 1 — Traiter les 15 images : rayons $w_x(z)$ et $w_y(z)$"
tags:
  - td
  - bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/index|⬅ Retour]] · <a href="/pdfs/bloc_laser_td03_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_laser_td03_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_laser_td03_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_laser_td03_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 1. Traiter les 15 images : rayons $w_x(z)$ et $w_y(z)$

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 60 min · Type : traitement de données instrumentales*

On répète le traitement d'une image (barycentre, deux coupes, ajustement gaussien) pour les 15 images, avec **une seule boucle \texttt{for}**, et on range $w_x$ et $w_y$ dans des tableaux.

> [!question]- 🪝 Accroche
> **Automatiser sans se tromper**
>
> *Durée de l'introduction : 3 min*
>
> *Vous répétez 15 fois le traitement de \texttt{Profil1}. Quelle partie du traitement ne doit surtout pas être « recopiée » depuis la première image ?*
>
> **Tout ce qui dépend de l'image : le barycentre, la valeur de départ $p_0$, la taille du faisceau.** Seules les constantes (taille du pixel, fonction \texttt{gauss}) sont communes.


> [!abstract]- 🧠 À savoir avant
> **TD01 et TD02**
>
> Barycentre, coupes, \texttt{curve\_fit} avec $p_0$ raisonné.


> [!info]- 🎯 Ce que tu sauras faire
> **Structurer un traitement répété**
>
> Isoler les opérations par image dans une fonction ou un bloc de boucle et stocker les résultats dans des tableaux préalloués.
>
> **Contrôler une série**
>
> Repérer un ajustement raté ou une image aberrante en traçant les résultats avant de les exploiter.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Ce que montrent les données**
>
> Le faisceau se déplace sur le capteur ($x_{\rm bary}$ de $201$ à $380$ px, $y_{\rm bary}$ de $240$ à $273$ px) : il faut **recalculer** le barycentre de chaque image et non réutiliser celui de \texttt{Profil1}. Le fichier \texttt{Profil5.tif} a un barycentre ($327{,}9$) très différent de ses voisins ($258{,}9$ et $264{,}1$) car le faisceau y est réellement décentré : ce n'est pas un défaut de calcul (centre robuste à $325{,}8$).


> [!tip]- 📖 Rappel de cours
> **Une boucle, un tableau**
>
> On préalloue \texttt{wx = np.zeros(15)} ; à chaque image : lire, calculer le barycentre, extraire deux coupes, ajuster, ranger \texttt{wx[k]}, \texttt{wy[k]}. Les $15$ barycentres, $30$ ajustements : le temps est dominé par la lecture et par la double boucle du barycentre si on la garde ; avec \texttt{meshgrid} la série s'exécute en quelques secondes.


**E1.** Répéter le traitement pour les 15 images avec une seule boucle \texttt{for}.

> [!tip]- 💡 Coup de pouce
> Que doit-on recalculer pour chaque image ? Quel est l'ordre : lire, barycentre, coupes, ajustement ?


> [!success]- ✅ Correction
> Voir le squelette ci-dessus ; $30$ ajustements convergent avec $p_0$ raisonné.


> [!example]- 📝 Solution détaillée
> **Remarque**
>
> Le fichier \texttt{data.csv} ne référence que \texttt{Profil1} à \texttt{Profil15} ; \texttt{Profil16.tif} et \texttt{Profil5ini.tif} sont présents dans le dossier mais hors série. \texttt{Profil5ini.tif} sert à l'analyse critique (TD04).


**E2.** Récupérer $w_x$ et $w_y$ dans des tableaux et les tracer en fonction de $z$.

> [!tip]- 💡 Coup de pouce
> Préallouer deux tableaux de 15 éléments. Convertir $z$ en mètres si les rayons sont en mètres.


> [!success]- ✅ Correction
> Tableau des rayons : voir validation ; courbes en forme d'hyperbole, minimum près de $z=0$.


> [!example]- 📝 Solution détaillée
> **Lecture du graphe**
>
> La courbe $w(z)$ est une demi-hyperbole : $w^2=w_0^2+\theta^2(z-z_0)^2$. L'asymétrie ($w$ à $z=-10$ plus petit qu'à $+10$) est visible à l'œil : première indication que le col n'est pas exactement en $z=0$.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Métrologie**
>
> Tracer les résultats d'une série (w en fonction de z) avant tout ajustement est un contrôle élémentaire : un point aberrant se voit immédiatement.


> [!warning]- 🪤 Écueils classiques
> **Réutiliser le barycentre de Profil1**
>
> Le faisceau se déplace de $\sim180$ px sur la série : la coupe tombe alors hors du faisceau et $w$ est faux.
>
> **Écraser les résultats**
>
> Écrire \texttt{wx = popt[3]} dans la boucle écrase le tableau : on garde seulement la dernière valeur.


> [!tip]- 🎙️ Conseils d'animation
> **Tracer avant d'ajuster**
>
> Demander le graphe $w_x(z)$ et $w_y(z)$ avant le calcul de $M^2$ et laisser les étudiants commenter sa forme (parabole/hyperbole) et son asymétrie.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Tout ce qui dépend de l'image se recalcule dans la boucle ; on stocke les résultats dans des tableaux préalloués ; on trace la série avant d'ajuster.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-1-image-seule-lecture-barycentre-profil1-tif/ex1-lire-data-csv-et-une-image-de-camera-profil1-tif|Exercice 1 — Lire data.csv et une image de caméra (Profil1.tif)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-1-image-seule-lecture-barycentre-profil1-tif/ex2-calculer-le-barycentre-d-une-image-boucles-meshgrid-pieges-d-indices|Exercice 2 — Calculer le barycentre d'une image (boucles, meshgrid, pièges d'indices)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex1-analyse-critique-fond-non-nul-et-faisceau-elliptique-incline|Exercice 1 — Analyse critique : fond non nul et faisceau elliptique incliné]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex2-pour-aller-plus-loin-la-methode-d4-sigma-avec-orientation-de-l-ellipse|Exercice 2 — Pour aller plus loin : la méthode D4$\sigma$ avec orientation de l'ellipse]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex1-guide-de-l-examinateur-deroule-grille-sur-20-aide-memoire-des-valeurs|Exercice 1 — Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex2-grille-de-notation-par-niveau-sur-20|Exercice 2 — Grille de notation par niveau (sur 20)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex3-retours-et-echanges-5-minutes-deroule-phrases-pretes-cas-particuliers|Exercice 3 — Retours et échanges (5 minutes) : déroulé, phrases prêtes, cas particuliers]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex4-physique-et-mathematiques-du-faisceau-gaussien-5-points|Exercice 4 — Physique et mathématiques du faisceau gaussien (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex5-programme-et-methodes-numeriques-6-points|Exercice 5 — Programme et méthodes numériques (6 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex6-graphiques-points-de-controle-et-questions-4-points|Exercice 6 — Graphiques : points de contrôle et questions (4 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex7-projet-presentation-resultats-critique-et-ameliorations-5-points|Exercice 7 — Projet : présentation, résultats, critique et améliorations (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex8-questions-de-niveau-ens-x-bonus-hors-bareme|Exercice 8 — Questions de niveau ENS / X (bonus, hors barème)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-2-image-seule-profils-gaussienne-moindres-carres/ex2-moindres-carres-et-texttt-curve-fit-principe-initialisation-incertitudes|Exercice 2 — Moindres carrés et \texttt{curve\_fit} : principe, initialisation, incertitudes]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex2-la-fonction-rayon-w-z-et-le-facteur-m-2-par-moindres-carres|Exercice 2 — La fonction rayon $w(z)$ et le facteur $M^2$ par moindres carrés]]

