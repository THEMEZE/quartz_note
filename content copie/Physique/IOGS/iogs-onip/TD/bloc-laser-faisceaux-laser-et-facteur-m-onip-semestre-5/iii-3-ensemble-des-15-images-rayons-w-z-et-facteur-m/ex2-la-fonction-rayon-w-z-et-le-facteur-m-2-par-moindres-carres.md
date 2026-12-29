---
title: "Exercice 2 — La fonction rayon $w(z)$ et le facteur $M^2$ par moindres carrés"
tags:
  - td
  - bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/index|⬅ Retour]] · <a href="/pdfs/bloc_laser_td03_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_laser_td03_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_laser_td03_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_laser_td03_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 2. La fonction rayon $w(z)$ et le facteur $M^2$ par moindres carrés

*⭐ Indispensable · Difficulté ●●●●○ · ⏱ 100 min · Type : traitement de données instrumentales*

On ajuste $w(z)=w_0\sqrt{1+\big(zM^2\lambda/(\pi w_0^2)\big)^2}$ sur les mesures de $w_x$ et $w_y$ avec $\lambda=1{,}3\ \mu$m, pour déterminer $w_0$ et $M^2$ dans chaque direction. On s'intéresse aussi à la fiabilité du résultat : corrélation des paramètres, position du col, pondération.

> [!question]- 🪝 Accroche
> **Un laser « parfait » diverge-t-il ?**
>
> *Durée de l'introduction : 5 min*
>
> *Un faisceau laser de $0{,}5$ mm de diamètre au départ semble parfaitement parallèle. Que devient sa taille après $100$ mm ? Après $10$ m ?*
>
> **La diffraction impose une divergence minimale $\theta=\lambda/(\pi w_0)$.** Pour $w_0=80\ \mu$m et $\lambda=1{,}3\ \mu$m : $5{,}2$ mrad, soit $\sim520\ \mu$m de plus de rayon par $100$ mm ; $M^2$ mesure de combien le faisceau réel diverge davantage.


> [!abstract]- 🧠 À savoir avant
> **Exercices précédents**
>
> Série de rayons, \texttt{curve\_fit}.
>
> **Optique ondulatoire**
>
> Faisceau gaussien, longueur de Rayleigh.


> [!info]- 🎯 Ce que tu sauras faire
> **Écrire et tester le modèle**
>
> Définir \texttt{rayon(z, w0, M2)} avec exactement deux paramètres ajustables.
>
> **Interpréter $M^2$**
>
> Relier $M^2$, la divergence $\theta=M^2\lambda/(\pi w_0)$ et la longueur de Rayleigh.
>
> **Juger la qualité d'un ajustement**
>
> Lire résidus, corrélations et incertitudes ; identifier un défaut de modèle.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Le résultat n'est pas unique**
>
> Le sujet ne fournit pas de valeur de référence. Résultats **calculés ici** (voir validation) : $M^2\approx1{,}25$--$1{,}29$ si le col est supposé en $z=0$ ; $1{,}33$--$1{,}40$ avec le col libre ; $1{,}39\pm0{,}05$ ($x$) et $1{,}41\pm0{,}05$ ($y$) en col libre pondéré. Accepter toute valeur justifiée entre $1{,}2$ et $1{,}5$ ; ce qui compte est l'**incertitude annoncée** et la discussion de ses limites. L'énoncé suppose implicitement que le col est en $z=0$ ; \texttt{data.csv} dit seulement que $z$ est « par rapport au plan du waist ».


> [!tip]- 📖 Rappel de cours
> **Faisceau gaussien idéal**
>
> $w(z)=w_0\sqrt{1+(z/z_R)^2}$ avec $z_R=\pi w_0^2/\lambda$ (longueur de Rayleigh) ; en champ lointain, $w\to\theta z$ avec $\theta=\lambda/(\pi w_0)$. **Admis ici** (le calcul part de l'équation de Helmholtz paraxiale dont $\psi\propto\exp(-r^2/w^2)$ est solution).
>
> **Facteur $M^2$**
>
> Un faisceau réel se propage comme un faisceau gaussien de mêmes $w_0$ et $z_0$ mais de divergence multipliée par $M^2$ : $\theta=M^2\lambda/(\pi w_0)$, $z_R=\pi w_0^2/(M^2\lambda)$. On a toujours $M^2\ge1$ ; $M^2=1$ pour un mode gaussien pur. Le produit $w_0\theta=M^2\lambda/\pi$ est le « paramètre de qualité » (produit taille-divergence).
>
> **Hyperbole ou parabole**
>
> $w^2(z)=w_0^2+\theta^2(z-z_0)^2$ : $w^2$ est un **polynôme du second degré** en $z$. Les trois coefficients $(c_0,c_1,c_2)$ de $w^2=c_0+c_1z+c_2z^2$ donnent $z_0=-c_1/(2c_2)$, $w_0^2=c_0-c_1^2/(4c_2)$, $\theta^2=c_2$ et $M^2=\pi w_0\theta/\lambda$.


> [!note]- 🧮 Outils mathématiques
> **Corrélation des paramètres**
>
> Pour $|z|\gg z_R$, $w\approx\theta|z|=M^2\lambda|z|/(\pi w_0)$ : seule la combinaison $M^2/w_0$ est déterminée par le champ lointain ; $w_0$ et $M^2$ ne sont séparés que par les points proches du col. Avec peu de points près du col, $w_0$ et $M^2$ sont **quasi parfaitement corrélés** : coefficient de corrélation mesuré $0{,}997$, incertitudes $\pm14\ \mu$m sur $w_0$ et $\pm0{,}23$ sur $M^2$ alors que $\theta=7{,}05\pm0{,}11$ mrad est connu à $1{,}6\,\%$.
>
> **Propagation de l'incertitude**
>
> Pour $\theta=M^2\lambda/(\pi w_0)$ : $\big(\sigma_\theta/\theta\big)^2=(\sigma_M/M)^2+(\sigma_{w_0}/w_0)^2-2\,\mathrm{cov}(w_0,M)/(w_0M)$. La covariance **positive** annule presque les deux premiers termes : il faut la prendre en compte (\texttt{pcov}), sinon on surestime $\sigma_\theta$ de plus d'un ordre de grandeur.
>
> **Pondération**
>
> Si l'erreur relative sur $w$ est à peu près constante, $\sigma(w^2)=2w\,\sigma_w\propto w^2$ : en moindres carrés linéaires sur $w^2$, chaque équation doit être divisée par $w_i^2$ (poids $1/w^4$). Sans pondération, les grandes valeurs de $z$ dominent.


**E3.** Écrire la fonction \texttt{rayon(z, w0, M2)} et la tracer pour plusieurs valeurs de $M^2$.

> [!tip]- 💡 Coup de pouce
> Que vaut $w$ en $z=0$ ? et pour $z\to\infty$ ? Quelle est l'influence de $M^2$ sur la pente asymptotique ?


> [!success]- ✅ Correction
> $w(0)=w_0$ ; pente asymptotique $\theta=M^2\lambda/(\pi w_0)$ ; $M^2=1$ donne le minimum de divergence.


> [!example]- 📝 Solution détaillée
> **Tests**
>
> Pour $w_0=80\ \mu$m et $M^2=1{,}3$ : $z_R=\pi w_0^2/(M^2\lambda)=11{,}9$ mm et $w(z_R)=\sqrt2\,w_0=113{,}1\ \mu$m. À $z=106$ mm : $w=0{,}717$ mm. Vérification de $w(z_R)=\sqrt2w_0$ par \texttt{assert} (écart $<10^{-12}$).


**E4.** Déterminer $w_0$ et $M^2$ dans les deux directions avec \texttt{curve\_fit} ($\lambda=1{,}3\ \mu$m). Valider le résultat.

> [!tip]- 💡 Coup de pouce
> Quels $p_0$ pour $w_0$ et $M^2$ ? $w_0\approx\min(w)$, $M^2\approx1$. Que vaut le résidu ? Les points s'alignent-ils sur la courbe ?


> [!success]- ✅ Correction
> Col fixé en $z=0$ : $M^2=1{,}25\pm0{,}23$ ($x$) et $1{,}29\pm0{,}33$ ($y$) ; avec col libre pondéré : $1{,}39\pm0{,}05$ et $1{,}41\pm0{,}05$.


> [!example]- 📝 Solution détaillée
> **Discussion**
>
> Le modèle de l'énoncé (col en $z=0$) laisse un résidu rms de $19{,}9$ ($x$) et $27{,}5\ \mu$m ($y$), très supérieur aux erreurs statistiques : le modèle est **incomplet**. Avec le col libre, le résidu tombe à $13{,}1$ et $8{,}7\ \mu$m et $M^2$ augmente de $\sim0{,}1$. Réponse recommandée aux étudiants : annoncer les deux, avec leurs incertitudes, et indiquer que le résultat dépend de la position du col.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Lasers et optique**
>
> $M^2$ est le paramètre de qualité de faisceau normalisé (ISO 11146) ; un laser à fibre ou diode fortement multimode a $M^2\gg1$.
>
> **Statistiques**
>
> Le $\chi^2$ réduit proche de 1 valide à la fois le modèle et les erreurs annoncées ; $\chi^2_{\rm red}\gg1$ indique des erreurs sous-estimées ou un défaut de modèle.


> [!warning]- 🪤 Écueils classiques
> **Annoncer $M^2=1{,}25$ sans incertitude**
>
> Avec $\pm0{,}23$ et une corrélation de $0{,}997$, la valeur est compatible avec $1{,}0$ à $1{,}1\sigma$ : on ne peut pas affirmer que le faisceau n'est pas parfait.
>
> **Oublier de convertir z**
>
> $z$ en mm dans le calcul de $zM^2\lambda/(\pi w_0^2)$ avec $\lambda$ et $w_0$ en mètres : erreur d'un facteur 1000 sur $M^2$.
>
> **Se contenter de $\sigma_{\rm stat}$**
>
> Les erreurs statistiques de $w$ (0,07 à 3,3 $\mu$m) sont très inférieures à la dispersion réelle ($\sim4{,}5\,\%$, soit $4$ à $35\ \mu$m) : un ajustement pondéré par ces seules erreurs sous-estime fortement l'incertitude.


> [!tip]- 🎙️ Conseils d'animation
> **Question-test**
>
> « Si je vous dis $M^2=1{,}25\pm0{,}23$, le faisceau est-il gaussien ? » Réponse attendue : on ne peut pas trancher avec ces données ; il faut des points près du col ou une position de col libre.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> $M^2$ se déduit de $w(z)$ par moindres carrés ; $w_0$ et $M^2$ sont très corrélés si peu de points sont près du col ; la position du col doit être un paramètre libre ; toute valeur de $M^2$ s'accompagne d'une incertitude et d'une discussion du modèle.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex1-guide-de-l-examinateur-deroule-grille-sur-20-aide-memoire-des-valeurs|Exercice 1 — Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex2-grille-de-notation-par-niveau-sur-20|Exercice 2 — Grille de notation par niveau (sur 20)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex3-retours-et-echanges-5-minutes-deroule-phrases-pretes-cas-particuliers|Exercice 3 — Retours et échanges (5 minutes) : déroulé, phrases prêtes, cas particuliers]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex4-physique-et-mathematiques-du-faisceau-gaussien-5-points|Exercice 4 — Physique et mathématiques du faisceau gaussien (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex5-programme-et-methodes-numeriques-6-points|Exercice 5 — Programme et méthodes numériques (6 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex6-graphiques-points-de-controle-et-questions-4-points|Exercice 6 — Graphiques : points de contrôle et questions (4 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex7-projet-presentation-resultats-critique-et-ameliorations-5-points|Exercice 7 — Projet : présentation, résultats, critique et améliorations (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex8-questions-de-niveau-ens-x-bonus-hors-bareme|Exercice 8 — Questions de niveau ENS / X (bonus, hors barème)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-2-image-seule-profils-gaussienne-moindres-carres/ex1-profils-transverses-et-fonction-gaussienne-a-b-e-2-x-x-0-2-w-2|Exercice 1 — Profils transverses et fonction gaussienne $A+B\,e^{-2(x-x_0)^2/w^2}$]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex1-analyse-critique-fond-non-nul-et-faisceau-elliptique-incline|Exercice 1 — Analyse critique : fond non nul et faisceau elliptique incliné]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex2-pour-aller-plus-loin-la-methode-d4-sigma-avec-orientation-de-l-ellipse|Exercice 2 — Pour aller plus loin : la méthode D4$\sigma$ avec orientation de l'ellipse]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex3-pour-aller-encore-plus-loin-somme-de-modes-de-laguerre-gauss-et-d4-sigma|Exercice 3 — Pour aller encore plus loin : somme de modes de Laguerre-Gauss et D4$\sigma$]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-2-image-seule-profils-gaussienne-moindres-carres/ex2-moindres-carres-et-texttt-curve-fit-principe-initialisation-incertitudes|Exercice 2 — Moindres carrés et \texttt{curve\_fit} : principe, initialisation, incertitudes]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex1-traiter-les-15-images-rayons-w-x-z-et-w-y-z|Exercice 1 — Traiter les 15 images : rayons $w_x(z)$ et $w_y(z)$]]

