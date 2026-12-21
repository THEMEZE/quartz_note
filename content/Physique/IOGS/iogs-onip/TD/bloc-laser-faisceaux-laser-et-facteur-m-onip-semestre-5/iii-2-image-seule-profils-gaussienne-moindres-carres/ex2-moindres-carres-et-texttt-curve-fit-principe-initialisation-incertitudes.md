---
title: "Exercice 2 — Moindres carrés et \\texttt{curve\\_fit} : principe, initialisation, incertitudes"
tags:
  - td
  - bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-2-image-seule-profils-gaussienne-moindres-carres/index|⬅ Retour]] · <a href="/pdfs/bloc_laser_td02_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_laser_td02_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_laser_td02_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_laser_td02_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 2. Moindres carrés et \texttt{curve\_fit} : principe, initialisation, incertitudes

*⭐ Indispensable · Difficulté ●●●●○ · ⏱ 90 min · Type : traitement de données instrumentales*

On ajuste la fonction gaussienne sur les deux profils de \texttt{Profil1.tif} avec \texttt{scipy.optimize.curve\_fit}. Il faut comprendre ce que minimise la méthode, choisir des valeurs de départ \texttt{p0} **à partir des données**, interpréter les incertitudes renvoyées et convertir les rayons en micromètres.

> [!question]- 🪝 Accroche
> **Pourquoi pas simplement lire la largeur sur le graphe ?**
>
> *Durée de l'introduction : 5 min*
>
> *Lire la largeur à mi-hauteur sur le graphe prend 10 secondes. Pourquoi ajuster une courbe ?*
>
> **Un ajustement utilise les 500 points de la coupe, pas seulement deux, et fournit une incertitude.** Lecture directe : $\pm$ quelques pixels. Ajustement : $w=70{,}65\pm0{,}14$ px (statistique).


> [!abstract]- 🧠 À savoir avant
> **Régression linéaire**
>
> Bloc 1 séance 1 : moindres carrés pour une droite.
>
> **Dérivées partielles**
>
> Dérivation, gradient, matrice jacobienne.


> [!info]- 🎯 Ce que tu sauras faire
> **Principe**
>
> Écrire $\chi^2(p)=\sum_k[f(x_k,p)-y_k]^2$ et savoir pourquoi on le minimise.
>
> **Initialiser un ajustement non linéaire**
>
> Déduire $p_0$ du graphe (fond, hauteur, position du maximum, largeur à mi-hauteur).
>
> **Lire les incertitudes**
>
> Interpréter la matrice de covariance renvoyée par \texttt{curve\_fit}.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Ce qui se passe avec p0 par défaut**
>
> Mesuré sur \texttt{Profil1} avec $p_0=[1,1,1,1]$ : **en pixels**, l'ajustement renvoie $w=-109$ (coupe $x$) et $-125$ (coupe $y$) avec des centres à $65$ et $76$ px au lieu de $241$ et $266$ : solutions aberrantes ; **en mètres**, la coupe $x$ converge (par chance) et la coupe $y$ échoue (\texttt{RuntimeError}). Le comportement est **erratique** : ne pas laisser les étudiants conclure que « ça marche » parce qu'une des deux coupes a convergé.


> [!tip]- 📖 Rappel de cours
> **Moindres carrés non linéaires**
>
> On cherche $p^\star=\arg\min\chi^2(p)$. Le gradient est $\partial_{p_i}\chi^2=2\sum_k r_k\,\partial_{p_i}f(x_k)$ avec $r_k=f(x_k,p)-y_k$. Pour un modèle **linéaire** en $p$, $f=J p$ ($J$ matrice des dérivées), le minimum est donné par les équations normales $J^{\!\top}J\,p=J^{\!\top}y$. Pour un modèle non linéaire (ici en $x_0$ et $w$), on itère : $p\leftarrow p-(J^{\!\top}J+\mu\,\mathrm{diag})^{-1}J^{\!\top}r$ (Gauss--Newton, amorti par Levenberg--Marquardt).
>
> **Minimum local**
>
> $\chi^2$ n'est pas convexe en $(x_0,w)$ : l'algorithme converge vers le minimum **le plus proche** de $p_0$, pas forcément global. Un mauvais $p_0$ conduit à un minimum parasite (courbe presque plate, $w<0$) ou à l'échec.
>
> **Incertitudes**
>
> Sous l'hypothèse d'un bruit indépendant de variance $s^2$ sur chaque point, la covariance des paramètres est $C=s^2(J^{\!\top}J)^{-1}$ avec $s^2=\chi^2/(n-p)$ ($p$ paramètres) ; \texttt{curve\_fit} renvoie $C$ (\texttt{pcov}) ; $\sigma_i=\sqrt{C_{ii}}$. C'est l'incertitude **statistique** : elle ne contient aucune erreur de modèle.


> [!note]- 🧮 Outils mathématiques
> **Moindres carrés = maximum de vraisemblance**
>
> Si $y_k=f(x_k,p)+\epsilon_k$ avec $\epsilon_k\sim\mathcal N(0,s^2)$ indépendants, la vraisemblance est $\propto\exp(-\chi^2/2s^2)$ : maximiser la vraisemblance revient à minimiser $\chi^2$. L'hypothèse (bruit gaussien, homoscédastique, indépendant) justifie la méthode ; ici le « bruit » comprend aussi un défaut de modèle (halo, quantification).
>
> **Estimation initiale de $w$**
>
> $w_0=\mathrm{FWHM}/\sqrt{2\ln2}$ où FWHM est la largeur du profil à la hauteur $A+B/2$ ; $A_0=\min$, $B_0=\max-\min$, $x_{00}$ = position du maximum.


**Q8a.** Mettre en place la méthode des moindres carrés avec \texttt{curve\_fit} sur les deux profils, d'abord avec \texttt{p0} par défaut puis avec un \texttt{p0} raisonné. Comment initialiser correctement ?

> [!tip]- 💡 Coup de pouce
> Que vaut $A$ loin du pic ? que vaut $A+B$ ? où est le maximum ? Comment relier la largeur lue sur le graphe à $w$ ?


> [!success]- ✅ Correction
> $p_0=[\min,\ \max-\min,\ x_{\rm argmax},\ \mathrm{FWHM}/\sqrt{2\ln2}]$ (unités SI). Avec $p_0=1$ : échec ou solution aberrante (voir ci-dessus).


> [!example]- 📝 Solution détaillée
> **Résultats**
>
> Avec $p_0$ raisonné : $w_x=328{,}5\ \mu$m et $w_y=334{,}9\ \mu$m (voir \texttt{laser\_02\_ajustement\_profil.py}). Pour la coupe $x$, $p_0=[0;171;1{,}111\times10^{-3};3{,}12\times10^{-4}]$ en SI ; la valeur ajustée de $w$ ($3{,}285\times10^{-4}$ m) diffère de $5\,\%$ de $w_0$ : une estimation à $20\,\%$ suffit.


**Q8b.** La taille d'un pixel est $4{,}65\ \mu$m. Quelles sont les tailles de faisceau en $x$ et en $y$ ?

> [!tip]- 💡 Coup de pouce
> L'ajustement a-t-il été fait en pixels ou en mètres ? Convertir une seule fois.


> [!success]- ✅ Correction
> $w_x=70{,}66$ px $=328{,}5\ \mu$m ; $w_y=72{,}02$ px $=334{,}9\ \mu$m.


> [!example]- 📝 Solution détaillée
> **Précision**
>
> Incertitudes statistiques : $\pm0{,}67$ et $\pm0{,}43\ \mu$m. L'écart $w_y-w_x=6{,}4\ \mu$m ($1{,}9\,\%$) est **8 fois** l'incertitude statistique : le faisceau est légèrement elliptique, ce qui est cohérent avec la remarque de l'analyse critique.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Métrologie**
>
> Toute grandeur ajustée doit être donnée avec son incertitude et ses hypothèses ; l'erreur statistique ($\pm0{,}67\ \mu$m) est ici très inférieure à l'incertitude systématique (définition du rayon, halo, quantification).
>
> **Optimisation**
>
> L'initialisation guide la convergence de toutes les méthodes locales (réseaux de neurones, recalage d'images).


> [!warning]- 🪤 Écueils classiques
> **Garder les paramètres à 1**
>
> Voir mesures ci-dessus : l'ajustement peut « marcher » sur une coupe et échouer sur l'autre.
>
> **Se fier à $\sigma$**
>
> $\sigma_w=0{,}67\ \mu$m ne mesure que le bruit des points : tous les points sont affectés de la même erreur de modèle (halo, offset de position).
>
> **Oublier la valeur absolue**
>
> Un $w$ négatif a un sens mathématique nul mais n'est pas signalé par \texttt{curve\_fit}.


> [!tip]- 🎙️ Conseils d'animation
> **Faire échouer d'abord**
>
> Faire lancer \texttt{curve\_fit} sans \texttt{p0}, observer l'échec ou le résultat absurde, puis demander comment déduire $p_0$ du graphe ; les étudiants redécouvrent seuls la règle $w=\mathrm{FWHM}/1{,}177$.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Les moindres carrés minimisent $\chi^2$ ; pour un modèle non linéaire le résultat dépend de $p_0$ ; $p_0$ se déduit du graphe ; \texttt{pcov} donne une incertitude statistique seulement ; on valide l'ajustement sur un cas de paramètres connus.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex1-guide-de-l-examinateur-deroule-grille-sur-20-aide-memoire-des-valeurs|Exercice 1 — Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex2-grille-de-notation-par-niveau-sur-20|Exercice 2 — Grille de notation par niveau (sur 20)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex3-retours-et-echanges-5-minutes-deroule-phrases-pretes-cas-particuliers|Exercice 3 — Retours et échanges (5 minutes) : déroulé, phrases prêtes, cas particuliers]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex4-physique-et-mathematiques-du-faisceau-gaussien-5-points|Exercice 4 — Physique et mathématiques du faisceau gaussien (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex5-programme-et-methodes-numeriques-6-points|Exercice 5 — Programme et méthodes numériques (6 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex6-graphiques-points-de-controle-et-questions-4-points|Exercice 6 — Graphiques : points de contrôle et questions (4 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex7-projet-presentation-resultats-critique-et-ameliorations-5-points|Exercice 7 — Projet : présentation, résultats, critique et améliorations (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex8-questions-de-niveau-ens-x-bonus-hors-bareme|Exercice 8 — Questions de niveau ENS / X (bonus, hors barème)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex1-traiter-les-15-images-rayons-w-x-z-et-w-y-z|Exercice 1 — Traiter les 15 images : rayons $w_x(z)$ et $w_y(z)$]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex2-la-fonction-rayon-w-z-et-le-facteur-m-2-par-moindres-carres|Exercice 2 — La fonction rayon $w(z)$ et le facteur $M^2$ par moindres carrés]]

