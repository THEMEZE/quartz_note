---
title: "Exercice 4 — Physique et mathématiques du faisceau gaussien (5 points)"
tags:
  - td
  - bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/index|⬅ Retour]] · <a href="/pdfs/bloc_laser_oral_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_laser_oral_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_laser_oral_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_laser_oral_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 4. Physique et mathématiques du faisceau gaussien (5 points)

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 6 · Type : évaluation orale de projet*

Cinq questions notées (total 5 points) sur le rayon $w$, l'évolution $w(z)$, le facteur $M^2$, le barycentre et la méthode D4$\sigma$.

> [!question]- 🪝 Accroche
> **Sens physique**
>
> *Durée de l'introduction : 1 min*
>
> *Un faisceau laser reste-t-il un cylindre de lumière ?*
>
> **Non :** la diffraction l'élargit ; plus le col est petit, plus la divergence est grande.


> [!abstract]- 🧠 À savoir avant
> **Énoncé**
>
> Annexe « Faisceau gaussien ».


> [!info]- 🎯 Ce que tu sauras faire
> **Relier formule et mesure**
>
> Savoir ce que représentent $w$, $w_0$, $z$, $\lambda$, $M^2$.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Distinguer récitation et compréhension**
>
> Demander un dessin : le profil, puis la courbe w(z).


**PH1.** [N1, 1 pt] Que représente $\omega$ ? Pourquoi le facteur 2 et pourquoi $1/e^2$ ?

> [!tip]- 💡 Coup de pouce
> Que vaut l'intensité à la distance w du centre ?


> [!success]- ✅ Correction
> $\omega$ : rayon où l'intensité tombe à $1/e^2\approx13{,}5\,\%$ du maximum.


> [!example]- 📝 Solution détaillée
> **Réponse détaillée**
>
> Le champ varie en $\exp(-r^2/w^2)$, l'intensité, son carré, en $\exp(-2r^2/w^2)$. La puissance dans le disque de rayon $r$ vaut $1-\exp(-2r^2/w^2)$, soit $86{,}5\,\%$ pour $r=w$. Lien avec l'écart-type : $w=2\sigma$. Largeur à mi-hauteur : $w\sqrt{2\ln2}\approx1{,}18\,w$.
>
> **Piège**
>
> Confondre $w$ avec la largeur à mi-hauteur ou avec un diamètre.
>
> **Notation**
>
> 0,5 : définition à 1/e² de l'intensité ; 0,5 : origine du facteur 2 ou fraction de puissance.


**PH4.** [N1, 0,5 pt] Que représente le barycentre de l'image ? Qu'est-ce qui peut le fausser ?

> [!tip]- 💡 Coup de pouce
> Imaginer un léger fond uniforme sur tout le capteur.


> [!success]- ✅ Correction
> Centre de l'intensité ; un fond le tire vers le centre de l'image.


> [!example]- 📝 Solution détaillée
> **Réponse détaillée**
>
> C'est un centre de masse dont la densité est l'intensité. Mesuré sur \texttt{Profil1} : ajouter un fond de 5 niveaux déplace le barycentre de $8$ px, un fond de 20 niveaux de $14$ px.
>
> **Notation**
>
> 0,25 : définition ; 0,25 : effet du fond.


**PH2.** [N2, 1 pt] Dessiner $\omega(z)$. Où est le col ? Que devient la courbe loin du col ?

> [!tip]- 💡 Coup de pouce
> Que vaut la formule pour $z=0$, puis pour $z$ très grand ?


> [!success]- ✅ Correction
> Hyperbole : minimum $w_0$ au col, asymptote $w\approx\theta|z|$ avec $\theta=M^2\lambda/(\pi w_0)$.


> [!example]- 📝 Solution détaillée
> **Réponse détaillée**
>
> Longueur de Rayleigh $z_R=\pi w_0^2/(M^2\lambda)$ : en $z=z_R$, $w=\sqrt2\,w_0$. Avec $w_0\approx80\ \mu$m et $M^2\approx1{,}33$ : $z_R\approx12$ mm et $\theta\approx7$ mrad.
>
> **Question de relance**
>
> Si on divise $w_0$ par 2 ? La divergence double, $z_R$ est divisée par 4.
>
> **Notation**
>
> 0,5 : forme et col ; 0,5 : asymptote et divergence.


**PH3.** [N2, 1,5 pt] Qu'est-ce que le facteur $M^2$ ? Peut-il être inférieur à 1 ? Que change un $M^2$ de 1,3 en pratique ?

> [!tip]- 💡 Coup de pouce
> Comparer à un faisceau gaussien parfait de même col.


> [!success]- ✅ Correction
> Écart à la limite de diffraction : $M^2=\pi w_0\theta/\lambda\ge1$. À col égal, divergence 1,3 fois plus grande.


> [!example]- 📝 Solution détaillée
> **Réponse détaillée**
>
> $M^2=1$ : faisceau gaussien fondamental. Un faisceau réel (modes supérieurs, aberrations) diverge plus vite. Après focalisation avec la même optique, la tache est environ $M^2$ fois plus grande et l'éclairement environ $(M^2)^2$ fois plus faible.
>
> **Pourquoi au moins 1**
>
> Relation d'incertitude entre largeur spatiale et largeur angulaire (transformée de Fourier) : la gaussienne atteint l'égalité.
>
> **Piège**
>
> Un résultat $M^2<1$ signale une erreur (facteur 2, unités, rayon), pas un faisceau exceptionnel.
>
> **Notation**
>
> 0,5 : définition ; 0,5 : borne inférieure ; 0,5 : conséquence pratique.


**PH5.** [N3, 1 pt] Qu'est-ce que la méthode D4$\sigma$ ? Que vaut D4$\sigma$ pour un faisceau gaussien ? Avantage et défaut ?

> [!tip]- 💡 Coup de pouce
> $\sigma$ est un écart-type : de quelle « distribution » ?


> [!success]- ✅ Correction
> Diamètre $=4\sigma$, $\sigma$ écart-type de l'intensité ; gaussienne : D4$\sigma=2w$. Sans modèle, mais très sensible au fond et aux ailes.


> [!example]- 📝 Solution détaillée
> **Réponse détaillée**
>
> $\sigma_x^2=\iint(x-\bar x)^2I\,dx\,dy/\iint I\,dx\,dy$. La matrice de covariance, avec $\sigma_{xy}$, donne les axes de l'ellipse par diagonalisation. Norme ISO 11146. Elle vaut pour un faisceau non gaussien, contrairement à l'ajustement.
>
> **Mesure sur les données**
>
> Sur \texttt{Profil7}, le rayon D4$\sigma/2$ du grand axe passe de $87$ à $252\ \mu$m quand on élargit la fenêtre, à cause d'un halo faible.
>
> **Notation**
>
> 0,5 : définition ; 0,25 : lien avec w ; 0,25 : sensibilité au fond.


**PH6.** [Bonus] Peut-on mesurer $M^2$ avec seulement des images loin du col ?

> [!tip]- 💡 Coup de pouce
> Que reste-t-il de la formule quand $z\gg z_R$ ?


> [!success]- ✅ Correction
> Non : loin du col, on ne mesure que la pente $\theta=M^2\lambda/(\pi w_0)$.


> [!example]- 📝 Solution détaillée
> **Réponse détaillée**
>
> $w_0$ et $M^2$ n'interviennent que par leur rapport : il faut des points près du col. ISO 11146 en demande à la fois près du col (dans $z_R$) et au-delà de $2z_R$. Dans l'ajustement, la corrélation entre $w_0$ et $M^2$ vaut $0{,}997$.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Mécanique quantique**
>
> La borne M² supérieur ou égal à 1 a la même origine que la relation d'incertitude de Heisenberg.


> [!warning]- 🪤 Écueils classiques
> **Intensité et amplitude**
>
> Le facteur 2 de $\exp(-2x^2/w^2)$ vient du carré du champ.
>
> **Rayon et diamètre**
>
> $w$ est un rayon ; D4$\sigma$ est un diamètre.
>
> **M² comme erreur d'ajustement**
>
> $M^2$ est une propriété du faisceau, pas une mesure de la qualité du \texttt{fit}.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> $w(z)=w_0\sqrt{1+(z/z_R)^2}$ avec $z_R=\pi w_0^2/(M^2\lambda)$ ; divergence $\theta=M^2\lambda/(\pi w_0)$.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex1-guide-de-l-examinateur-deroule-grille-sur-20-aide-memoire-des-valeurs|Exercice 1 — Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex2-grille-de-notation-par-niveau-sur-20|Exercice 2 — Grille de notation par niveau (sur 20)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex3-retours-et-echanges-5-minutes-deroule-phrases-pretes-cas-particuliers|Exercice 3 — Retours et échanges (5 minutes) : déroulé, phrases prêtes, cas particuliers]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex5-programme-et-methodes-numeriques-6-points|Exercice 5 — Programme et méthodes numériques (6 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex6-graphiques-points-de-controle-et-questions-4-points|Exercice 6 — Graphiques : points de contrôle et questions (4 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex7-projet-presentation-resultats-critique-et-ameliorations-5-points|Exercice 7 — Projet : présentation, résultats, critique et améliorations (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex8-questions-de-niveau-ens-x-bonus-hors-bareme|Exercice 8 — Questions de niveau ENS / X (bonus, hors barème)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-2-image-seule-profils-gaussienne-moindres-carres/ex1-profils-transverses-et-fonction-gaussienne-a-b-e-2-x-x-0-2-w-2|Exercice 1 — Profils transverses et fonction gaussienne $A+B\,e^{-2(x-x_0)^2/w^2}$]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex2-la-fonction-rayon-w-z-et-le-facteur-m-2-par-moindres-carres|Exercice 2 — La fonction rayon $w(z)$ et le facteur $M^2$ par moindres carrés]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex1-analyse-critique-fond-non-nul-et-faisceau-elliptique-incline|Exercice 1 — Analyse critique : fond non nul et faisceau elliptique incliné]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex2-pour-aller-plus-loin-la-methode-d4-sigma-avec-orientation-de-l-ellipse|Exercice 2 — Pour aller plus loin : la méthode D4$\sigma$ avec orientation de l'ellipse]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex3-pour-aller-encore-plus-loin-somme-de-modes-de-laguerre-gauss-et-d4-sigma|Exercice 3 — Pour aller encore plus loin : somme de modes de Laguerre-Gauss et D4$\sigma$]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-2-image-seule-profils-gaussienne-moindres-carres/ex2-moindres-carres-et-texttt-curve-fit-principe-initialisation-incertitudes|Exercice 2 — Moindres carrés et \texttt{curve\_fit} : principe, initialisation, incertitudes]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex1-traiter-les-15-images-rayons-w-x-z-et-w-y-z|Exercice 1 — Traiter les 15 images : rayons $w_x(z)$ et $w_y(z)$]]

