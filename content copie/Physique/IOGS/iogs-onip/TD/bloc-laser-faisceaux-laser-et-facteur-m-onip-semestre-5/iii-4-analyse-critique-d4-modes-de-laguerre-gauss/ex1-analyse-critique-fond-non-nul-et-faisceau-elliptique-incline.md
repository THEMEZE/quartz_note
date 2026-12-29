---
title: "Exercice 1 — Analyse critique : fond non nul et faisceau elliptique incliné"
tags:
  - td
  - bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/index|⬅ Retour]] · <a href="/pdfs/bloc_laser_td04_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_laser_td04_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_laser_td04_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_laser_td04_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 1. Analyse critique : fond non nul et faisceau elliptique incliné

*⭐ Indispensable · Difficulté ●●●●○ · ⏱ 80 min · Type : traitement de données instrumentales*

Deux questions d'analyse critique : (1) que se passe-t-il quand le fond des images n'est pas nul ? (2) que se passe-t-il quand le faisceau est elliptique avec des axes différents de $x$ et $y$ ? On les traite sur des cas **mesurés** et sur un cas synthétique de paramètres connus.

> [!question]- 🪝 Accroche
> **Mesurer correctement ou mesurer vite ?**
>
> *Durée de l'introduction : 4 min*
>
> *Une caméra renvoie $1{,}4$ niveau de bruit de fond sur tout le capteur. Sur un faisceau de crête $170$, est-ce négligeable ?*
>
> **Pas pour le barycentre.** Un fond de $5$ niveaux sur un faisceau de crête $171$ déplace le barycentre de $8$ px ; de $20$ niveaux, de $13{,}7$ px : le défaut croît avec la surface du capteur, pas avec l'intensité du faisceau.


> [!abstract]- 🧠 À savoir avant
> **TD01 à TD03**
>
> Barycentre, coupes, ajustement.
>
> **Algèbre linéaire**
>
> Matrice de covariance, valeurs propres.


> [!info]- 🎯 Ce que tu sauras faire
> **Prévoir avant de mesurer**
>
> Établir l'effet d'un fond sur le barycentre et sur l'ajustement, puis le vérifier.
>
> **Comprendre un biais d'orientation**
>
> Calculer la largeur d'une coupe d'une ellipse inclinée et la comparer aux axes principaux.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Cas réel à exploiter**
>
> \texttt{Profil5ini.tif} et \texttt{Profil5.tif} montrent le même faisceau avec des fonds différents (fond $\approx1{,}4$ partout pour l'original). Le barycentre passe de $278{,}2$ (biaisé) à $327{,}9$, alors que le centre robuste (zone $\ge50\,\%$ du maximum) vaut $325{,}8$ pour les deux. Conséquence sur la mesure : avec la colonne du barycentre biaisé ($x=278$), l'ajustement vertical donne $w_y=617{,}7\ \mu$m au lieu de $128{,}5\ \mu$m (**facteur 4,8**). À la différence de $w_y$, $w_x$ reste stable ($136{,}8$ contre $137{,}3\ \mu$m) grâce au paramètre $A$.


> [!tip]- 📖 Rappel de cours
> **Fond et moyennes**
>
> Un fond $c$ ajoute $c$ à chaque pixel : le barycentre est tiré vers le centre de l'image avec un poids $cN/(S+cN)$. Un ajustement avec un paramètre de fond $A$ n'est pas affecté ($A$ absorbe $c$).
>
> **Ellipse inclinée**
>
> Pour $I\propto\exp\!\big(-2(x'^2/a^2+y'^2/b^2)\big)$ avec $(x',y')$ tournés de $\theta$ par rapport à $(x,y)$, la coupe par le centre le long de $x$ est une gaussienne de rayon $w_x=\big(\cos^2\theta/a^2+\sin^2\theta/b^2\big)^{-1/2}$, ni $a$ ni $b$ ; de même pour $y$ en échangeant $\cos$ et $\sin$.


> [!note]- 🧮 Outils mathématiques
> **Largeur d'une coupe d'ellipse**
>
> Dans le repère tourné, $2(x'^2/a^2+y'^2/b^2)$ avec $x'=x\cos\theta+y\sin\theta$, $y'=-x\sin\theta+y\cos\theta$. Sur la droite $y=0$ : $x'=x\cos\theta$, $y'=-x\sin\theta$ et l'exposant vaut $-2x^2(\cos^2\theta/a^2+\sin^2\theta/b^2)$ ; d'où $w_x^{-2}=\cos^2\theta/a^2+\sin^2\theta/b^2$. Vérifié numériquement : $a=60$ px, $b=90$ px, $\theta=30^\circ$ : $w_x=64{,}66$ px et $w_y=78{,}56$ px (ajustement et formule identiques à $10^{-2}$ px).
>
> **Tenseur de covariance**
>
> La matrice $\Sigma=\begin{pmatrix}\sigma_{xx}&\sigma_{xy}\\\sigma_{xy}&\sigma_{yy}\end{pmatrix}$ des moments centrés d'ordre 2 est symétrique réelle : ses valeurs propres $\sigma_{\pm}^2$ sont les variances le long des axes principaux, dont l'angle vérifie $\tan2\theta=2\sigma_{xy}/(\sigma_{xx}-\sigma_{yy})$.


**C1.** Que pourrait-il se passer lorsque le fond des images n'est globalement pas égal à zéro ?

> [!tip]- 💡 Coup de pouce
> Ajouter un fond constant à \texttt{Profil1}. Que devient le barycentre ? l'ajustement ? Comparer \texttt{Profil5ini.tif} et \texttt{Profil5.tif}.


> [!success]- ✅ Correction
> Le barycentre est tiré vers le centre de l'image ; $A$ absorbe le fond dans l'ajustement mais la coupe peut être mal placée.


> [!example]- 📝 Solution détaillée
> **Résultat chiffré**
>
> Fond $5$ : barycentre déplacé de $8{,}1$ px ; fond $20$ : de $13{,}7$ px ; $w_x$ ajusté inchangé. Sur \texttt{Profil5ini} : barycentre $(278{,}2;\,259{,}6)$ contre centre robuste $(325{,}8;\,258{,}8)$, soit $47{,}6$ px d'écart ; coupe verticale à $x=278$ : $w_y=617{,}7\ \mu$m ; à $x=326$ : $128{,}5\ \mu$m. Ces mesures sont reproductibles avec \texttt{laser\_04\_critique\_et\_d4sigma.py}.


**C2.** Le faisceau est légèrement elliptique avec des axes non alignés sur $x$ et $y$. Quelle influence ? Comment améliorer la méthode ?

> [!tip]- 💡 Coup de pouce
> Que vaut la largeur d'une coupe selon $x$ d'une ellipse inclinée ? Comment trouver les axes sans les connaître ?


> [!success]- ✅ Correction
> Les coupes mélangent les axes : $w_x^{-2}=\cos^2\theta/a^2+\sin^2\theta/b^2$. Améliorer : moments d'ordre 2 et diagonalisation (D4$\sigma$) ou gaussienne 2D inclinée.


> [!example]- 📝 Solution détaillée
> **Application**
>
> Sur la série, l'ellipticité mesurée par D4$\sigma$ est de $0{,}89$ à $0{,}97$ (voir exercice suivant) ; l'effet sur $M^2$ est donc de quelques pour cent, mais il fait varier $w_x$ et $w_y$ de façon corrélée avec l'angle, qui varie fortement d'une image à l'autre ($-34{,}5^\circ$ à $z=0$, $+75{,}8^\circ$ à $z=10$ mm, $+68{,}8^\circ$ à $z=44$ mm) : il est mal défini parce que l'ellipticité est proche de 1.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Métrologie**
>
> Le biais de fond est un exemple d'erreur systématique : il ne diminue pas avec le nombre de mesures.
>
> **Algèbre linéaire**
>
> Les axes d'une ellipse sont les vecteurs propres de la matrice de covariance.


> [!warning]- 🪤 Écueils classiques
> **Croire que $A$ règle tout**
>
> Le paramètre $A$ protège l'ajustement du fond mais pas le choix de la coupe, qui dépend du barycentre.
>
> **Confondre largeur de coupe et rayon principal**
>
> Pour $\theta=30^\circ$, $a=60$ et $b=90$ px, la coupe en $x$ donne $64{,}7$ px, la coupe en $y$ $78{,}6$ px : l'ellipticité apparente est $0{,}82$ au lieu de $0{,}67$.


> [!tip]- 🎙️ Conseils d'animation
> **Produire l'ellipse eux-mêmes**
>
> Faire générer une ellipse inclinée avec \texttt{meshgrid}, tracer les coupes et vérifier la formule ; l'étudiant comprend ainsi le biais avant de le chercher dans les données.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Un fond décale le barycentre ; l'ajustement avec $A$ y est insensible mais pas le choix de la coupe ; une ellipse inclinée fausse les rayons $w_x$ et $w_y$ ; la matrice de covariance et ses vecteurs propres donnent les axes.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-1-image-seule-lecture-barycentre-profil1-tif/ex1-lire-data-csv-et-une-image-de-camera-profil1-tif|Exercice 1 — Lire data.csv et une image de caméra (Profil1.tif)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-1-image-seule-lecture-barycentre-profil1-tif/ex2-calculer-le-barycentre-d-une-image-boucles-meshgrid-pieges-d-indices|Exercice 2 — Calculer le barycentre d'une image (boucles, meshgrid, pièges d'indices)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex1-traiter-les-15-images-rayons-w-x-z-et-w-y-z|Exercice 1 — Traiter les 15 images : rayons $w_x(z)$ et $w_y(z)$]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex2-pour-aller-plus-loin-la-methode-d4-sigma-avec-orientation-de-l-ellipse|Exercice 2 — Pour aller plus loin : la méthode D4$\sigma$ avec orientation de l'ellipse]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex1-guide-de-l-examinateur-deroule-grille-sur-20-aide-memoire-des-valeurs|Exercice 1 — Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex2-grille-de-notation-par-niveau-sur-20|Exercice 2 — Grille de notation par niveau (sur 20)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex3-retours-et-echanges-5-minutes-deroule-phrases-pretes-cas-particuliers|Exercice 3 — Retours et échanges (5 minutes) : déroulé, phrases prêtes, cas particuliers]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex4-physique-et-mathematiques-du-faisceau-gaussien-5-points|Exercice 4 — Physique et mathématiques du faisceau gaussien (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex5-programme-et-methodes-numeriques-6-points|Exercice 5 — Programme et méthodes numériques (6 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex6-graphiques-points-de-controle-et-questions-4-points|Exercice 6 — Graphiques : points de contrôle et questions (4 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex7-projet-presentation-resultats-critique-et-ameliorations-5-points|Exercice 7 — Projet : présentation, résultats, critique et améliorations (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex8-questions-de-niveau-ens-x-bonus-hors-bareme|Exercice 8 — Questions de niveau ENS / X (bonus, hors barème)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-2-image-seule-profils-gaussienne-moindres-carres/ex1-profils-transverses-et-fonction-gaussienne-a-b-e-2-x-x-0-2-w-2|Exercice 1 — Profils transverses et fonction gaussienne $A+B\,e^{-2(x-x_0)^2/w^2}$]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex2-la-fonction-rayon-w-z-et-le-facteur-m-2-par-moindres-carres|Exercice 2 — La fonction rayon $w(z)$ et le facteur $M^2$ par moindres carrés]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex3-pour-aller-encore-plus-loin-somme-de-modes-de-laguerre-gauss-et-d4-sigma|Exercice 3 — Pour aller encore plus loin : somme de modes de Laguerre-Gauss et D4$\sigma$]]

