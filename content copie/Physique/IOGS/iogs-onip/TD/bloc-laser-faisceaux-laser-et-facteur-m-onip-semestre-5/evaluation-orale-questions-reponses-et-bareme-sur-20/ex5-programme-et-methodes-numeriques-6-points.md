---
title: "Exercice 5 — Programme et méthodes numériques (6 points)"
tags:
  - td
  - bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/index|⬅ Retour]] · <a href="/pdfs/bloc_laser_oral_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_laser_oral_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_laser_oral_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_laser_oral_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 5. Programme et méthodes numériques (6 points)

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 8 · Type : évaluation orale de projet*

Questions à poser **sur le code des élèves**, ouvert à l'écran (total 6 points). Les extraits donnés ici viennent des codes de référence : leurs noms de variables peuvent différer.

> [!question]- 🪝 Accroche
> **Lire son propre code**
>
> *Durée de l'introduction : 1 min*
>
> *Pouvez-vous dire ce que contient cette variable ?*
>
> **Forme, type, unité :** les trois informations à exiger pour tout tableau.


> [!abstract]- 🧠 À savoir avant
> **Numpy**
>
> Indexation, slicing, meshgrid.
>
> **SciPy**
>
> \texttt{curve\_fit}.


> [!info]- 🎯 Ce que tu sauras faire
> **Expliquer et modifier**
>
> Retrouver une ligne, l'expliquer, prévoir l'effet d'un changement.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Interroger chacun**
>
> Alterner les questions entre les deux membres du binôme.
>
> **Modification en direct**
>
> Faire travailler sur une copie du script.


**PR1.** [N1, 1 pt] Que font les lignes de lecture de \texttt{data.csv} fournies ? Quels sont le type et la forme d'une image lue ?

> [!tip]- 💡 Coup de pouce
> Que contient \texttt{z} après la boucle ? En quelle unité ?


> [!success]- ✅ Correction
> Deux tableaux : 15 positions en mm et 15 noms de fichiers. Image $500\times500$, ici \texttt{uint16}.


> [!example]- 📝 Solution détaillée
> **Réponse détaillée**
>
> \texttt{csv.reader} découpe chaque ligne en chaînes ; \texttt{float(row[0])} convertit la position, de $-51$ à $106$ mm. \texttt{np.append} recrée un tableau à chaque tour : acceptable pour 15 lignes, une liste puis \texttt{np.array} est préférable.
>
> **Piège**
>
> L'énoncé annonce 8 bits, mais le fichier est un conteneur 16 bits : le vérifier avec \texttt{image.dtype}.
>
> **Notation**
>
> 0,5 : contenu et unité ; 0,5 : forme et type de l'image.


**PR2.** [N1, 1 pt] Montrer le calcul du barycentre. Quel tableau contient les indices de colonne ? Avez-vous vérifié la formule de l'énoncé ?

> [!tip]- 💡 Coup de pouce
> Que vaut \texttt{X[0, 3]} après \texttt{meshgrid} ?


> [!success]- ✅ Correction
> \texttt{X[i,j]=j} (colonne), \texttt{Y[i,j]=i} (ligne) ; la formule de l'annexe échange $x$ et $y$.


> [!example]- 📝 Solution détaillée
> **Code attendu**
>
> \begin{verbatim}
> X, Y = np.meshgrid(np.arange(nx), np.arange(ny))
> x_bary = (X * image).sum() / image.sum()
> y_bary = (Y * image).sum() / image.sum()
> \end{verbatim}
>
> **Piège de l'énoncé**
>
> L'annexe pondère par $i$, indice de ligne, et l'appelle $x$, avec des indices à partir de 1. Sur \texttt{Profil1} elle donne $(266{,}06;\,241{,}89)$ au lieu de $(240{,}89;\,265{,}06)$. Valoriser fortement les élèves qui l'ont détecté en traçant les droites.
>
> **Notation**
>
> 0,5 : explication du calcul ; 0,5 : axes corrects et contrôle graphique.


**PR3.** [N1, 0,5 pt] Comment extrayez-vous les deux coupes ? Laquelle donne $\omega_x$ ?

> [!tip]- 💡 Coup de pouce
> \texttt{image[iy, :]} : qu'est-ce qui varie ?


> [!success]- ✅ Correction
> \texttt{image[iy, :]} (ligne, fonction de $x$) donne $w_x$ ; \texttt{image[:, ix]} donne $w_y$.


> [!example]- 📝 Solution détaillée
> **Piège**
>
> Indices échangés : les coupes culminent à $132$ et $130$ au lieu de $171$, et les rayons trouvés valent environ $347$ et $342\ \mu$m. L'erreur est discrète.
>
> **Notation**
>
> 0,5 si la ligne est expliquée ; 0 si l'élève ne sait pas quel indice varie.


**PR4.** [N2, 1,5 pt] Que minimise \texttt{curve\_fit} ? Quels sont ses arguments et ses sorties ? Comment avez-vous choisi \texttt{p0} ?

> [!tip]- 💡 Coup de pouce
> Écrire $\chi^2$. Que se passe-t-il si tous les paramètres partent de 1 ?


> [!success]- ✅ Correction
> Somme des carrés des écarts ; renvoie \texttt{popt} et \texttt{pcov} ; \texttt{p0} déduit des données.


> [!example]- 📝 Solution détaillée
> **Méthode numérique**
>
> $\chi^2(p)=\sum_k[y_k-f(x_k,p)]^2$. Modèle non linéaire : algorithme itératif de Levenberg--Marquardt, entre descente de gradient et Gauss--Newton. Il converge vers un minimum local, proche du départ.
>
> **Signature**
>
> La variable vient en premier : \texttt{gauss(x, A, B, x0, w)}. $A$ fond, $B$ hauteur, $x_0$ centre, $w$ rayon.
>
> **Initialisation**
>
> $A=\min$, $B=\max-\min$, $x_0$ = position du maximum, $w=\mathrm{FWHM}/1{,}18$.
>
> **Incertitudes**
>
> \texttt{np.sqrt(np.diag(pcov))} : incertitude statistique seulement. $w$ n'intervient que par $w^2$ : prendre \texttt{abs(w)}.
>
> **Notation**
>
> 0,5 : critère ; 0,5 : p0 justifié ; 0,5 : lecture de popt et pcov.


**PR5.** [N2, 1 pt] Comment traitez-vous les 15 images ? Quelles fonctions avez-vous écrites et comment les avez-vous testées ?

> [!tip]- 💡 Coup de pouce
> Que faudrait-il changer pour 100 images ?


> [!success]- ✅ Correction
> Une boucle unique sur les noms, des fonctions réutilisables, un test sur cas connu.


> [!example]- 📝 Solution détaillée
> **Attendu**
>
> Fonctions \texttt{barycentre}, \texttt{gauss}, \texttt{rayon} avec docstring ; tableaux \texttt{wx}, \texttt{wy} remplis dans la boucle ; conversion en mètres faite une seule fois.
>
> **Test**
>
> Créer une gaussienne de paramètres connus, ajouter du bruit, vérifier que l'ajustement les retrouve.
>
> **Piège**
>
> Écrire \texttt{rayon(z, w0, M2, lam)} sans \texttt{p0} : \texttt{curve\_fit} ajuste aussi $\lambda$, parfaitement corrélée à $M^2$.
>
> **Notation**
>
> 0,5 : structure ; 0,5 : validation.


**PR6.** [N3, 1 pt] Épreuve en direct (une au choix) : prévoir le résultat, puis exécuter.

> [!tip]- 💡 Coup de pouce
> Exiger la prévision **avant** l'exécution.


> [!success]- ✅ Correction
> L'élève annonce le sens de l'effet, fait la modification et interprète.


> [!example]- 📝 Solution détaillée
> **a) Retirer p0 du fit gaussien**
>
> En pixels sur \texttt{Profil1} : $w\approx-109$ px avec un centre à 65 px au lieu de 241 ; en mètres, la coupe $y$ lève \texttt{RuntimeError}.
>
> **b) Ajouter 20 à toute l'image**
>
> Le barycentre passe à $(247{,}5;\,253{,}1)$ ; $w_x$ reste $328{,}5\ \mu$m car le paramètre $A$ absorbe le fond.
>
> **c) Supprimer le facteur 2 dans gauss**
>
> $w_x$ tombe à $232\ \mu$m, soit divisé par $\sqrt2$ ; la courbe ajustée reste identique.
>
> **d) Donner z en mm à l'ajustement w(z)**
>
> $M^2$ devient $0{,}00125$.
>
> **Notation**
>
> 0,5 : modification réussie ; 0,5 : prévision ou interprétation correcte.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Informatique**
>
> Validation par test, réutilisabilité, lisibilité.


> [!warning]- 🪤 Écueils classiques
> **image[x, y]**
>
> Numpy indexe \texttt{image[ligne, colonne]}, donc \texttt{image[y, x]}.
>
> **Entiers non signés**
>
> Les fichiers sont en \texttt{uint16} : \texttt{image - 5} donne $65535$ là où l'image vaut 4 de moins que zéro. Convertir en \texttt{float}.
>
> **p0 oublié**
>
> Sur les profils, l'ajustement sans \texttt{p0} échoue ou renvoie une solution absurde.
>
> **Plusieurs boucles**
>
> L'énoncé autorise **une seule** boucle \texttt{for} pour la série.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Un programme est validé par un test sur des données de paramètres connus, pas seulement parce qu'il s'exécute.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex1-guide-de-l-examinateur-deroule-grille-sur-20-aide-memoire-des-valeurs|Exercice 1 — Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex2-grille-de-notation-par-niveau-sur-20|Exercice 2 — Grille de notation par niveau (sur 20)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex3-retours-et-echanges-5-minutes-deroule-phrases-pretes-cas-particuliers|Exercice 3 — Retours et échanges (5 minutes) : déroulé, phrases prêtes, cas particuliers]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex4-physique-et-mathematiques-du-faisceau-gaussien-5-points|Exercice 4 — Physique et mathématiques du faisceau gaussien (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex6-graphiques-points-de-controle-et-questions-4-points|Exercice 6 — Graphiques : points de contrôle et questions (4 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex7-projet-presentation-resultats-critique-et-ameliorations-5-points|Exercice 7 — Projet : présentation, résultats, critique et améliorations (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex8-questions-de-niveau-ens-x-bonus-hors-bareme|Exercice 8 — Questions de niveau ENS / X (bonus, hors barème)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-2-image-seule-profils-gaussienne-moindres-carres/ex1-profils-transverses-et-fonction-gaussienne-a-b-e-2-x-x-0-2-w-2|Exercice 1 — Profils transverses et fonction gaussienne $A+B\,e^{-2(x-x_0)^2/w^2}$]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex2-la-fonction-rayon-w-z-et-le-facteur-m-2-par-moindres-carres|Exercice 2 — La fonction rayon $w(z)$ et le facteur $M^2$ par moindres carrés]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex1-analyse-critique-fond-non-nul-et-faisceau-elliptique-incline|Exercice 1 — Analyse critique : fond non nul et faisceau elliptique incliné]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex2-pour-aller-plus-loin-la-methode-d4-sigma-avec-orientation-de-l-ellipse|Exercice 2 — Pour aller plus loin : la méthode D4$\sigma$ avec orientation de l'ellipse]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex3-pour-aller-encore-plus-loin-somme-de-modes-de-laguerre-gauss-et-d4-sigma|Exercice 3 — Pour aller encore plus loin : somme de modes de Laguerre-Gauss et D4$\sigma$]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-2-image-seule-profils-gaussienne-moindres-carres/ex2-moindres-carres-et-texttt-curve-fit-principe-initialisation-incertitudes|Exercice 2 — Moindres carrés et \texttt{curve\_fit} : principe, initialisation, incertitudes]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex1-traiter-les-15-images-rayons-w-x-z-et-w-y-z|Exercice 1 — Traiter les 15 images : rayons $w_x(z)$ et $w_y(z)$]]

