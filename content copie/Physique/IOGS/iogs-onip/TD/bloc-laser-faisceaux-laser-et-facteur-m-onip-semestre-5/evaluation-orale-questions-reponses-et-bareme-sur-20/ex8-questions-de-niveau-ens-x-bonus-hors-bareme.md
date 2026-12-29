---
title: "Exercice 8 — Questions de niveau ENS / X (bonus, hors barème)"
tags:
  - td
  - bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/index|⬅ Retour]] · <a href="/pdfs/bloc_laser_oral_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_laser_oral_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_laser_oral_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_laser_oral_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 8. Questions de niveau ENS / X (bonus, hors barème) *(facultatif)*

*Difficulté ●●●●● · ⏱ 15 · Type : évaluation orale de projet*

Pour départager les très bons binômes. Aucune n'est exigible : l'énoncé ne les demande pas. Valoriser le raisonnement, même incomplet.

> [!question]- 🪝 Accroche
> **Aller au fond**
>
> *Durée de l'introduction : 1 min*
>
> *Pourquoi la gaussienne est-elle le meilleur faisceau possible ?*
>
> **Parce qu'elle sature l'inégalité d'incertitude** entre position et fréquence spatiale.


> [!abstract]- 🧠 À savoir avant
> **Outils**
>
> Transformée de Fourier, algèbre linéaire, probabilités.


> [!info]- 🎯 Ce que tu sauras faire
> **Démontrer**
>
> Passer de la recette à la justification.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Doser**
>
> Une seule question par binôme, avec relances.


**X1.** [Bonus] Montrer que, pour tout faisceau paraxial, $\sigma_x^2(z)$ est un polynôme du second degré en $z$. En déduire que $M^2\ge1$.

> [!tip]- 💡 Coup de pouce
> En espace libre, chaque composante $k_x$ se propage à la pente $k_x/k_0$.


> [!success]- ✅ Correction
> $\sigma_x^2(z)=\sigma_x^2(0)+2(z/k_0)\,C+(z/k_0)^2\sigma_k^2$ ; $\sigma_x^2\sigma_k^2-C^2\ge1/4$.


> [!example]- 📝 Solution détaillée
> **Démonstration**
>
> Propagation : $x(z)=x+zk_x/k_0$ au sens des opérateurs ; on prend la variance, $C$ étant la covariance symétrisée. L'inégalité de Robertson--Schrödinger avec $[x,k_x]=i$ donne la borne ; d'où $M^2=2\sqrt{\sigma_x^2\sigma_k^2-C^2}\ge1$, égalité pour la gaussienne.


**X2.** [Bonus] Pourquoi les moindres carrés ? Dans quel cas faut-il pondérer ?

> [!tip]- 💡 Coup de pouce
> Supposer un bruit gaussien indépendant sur chaque point.


> [!success]- ✅ Correction
> Maximum de vraisemblance pour un bruit gaussien ; pondérer par $1/\sigma_k^2$ si la variance change.


> [!example]- 📝 Solution détaillée
> **Démonstration**
>
> La vraisemblance est proportionnelle à $\exp(-\frac12\sum_k r_k^2/\sigma_k^2)$ : la maximiser revient à minimiser $\chi^2$ pondéré. Ici l'erreur sur $w$ croît avec $w$.


**X3.** [Bonus] Écrire une itération de Gauss--Newton. D'où vient \texttt{pcov} ?

> [!tip]- 💡 Coup de pouce
> Linéariser le modèle autour du paramètre courant.


> [!success]- ✅ Correction
> $\delta p=(J^TJ)^{-1}J^Tr$ ; $C=s^2(J^TJ)^{-1}$.


> [!example]- 📝 Solution détaillée
> **Détail**
>
> $r=y-f(p)$, $J=\partial f/\partial p$, $s^2=\chi^2/(n-p)$. Levenberg--Marquardt ajoute un amortissement $\mu D$ à $J^TJ$. Si deux colonnes de $J$ sont presque colinéaires (ici $w_0$ et $M^2$), la matrice est mal conditionnée.


**X4.** [Bonus] Linéariser le problème $w(z)$ : peut-on se passer de \texttt{curve\_fit} ?

> [!tip]- 💡 Coup de pouce
> Regarder $w^2(z)$.


> [!success]- ✅ Correction
> $w^2(z)=c_0+c_1z+c_2z^2$ : régression linéaire, sans \texttt{p0}.


> [!example]- 📝 Solution détaillée
> **Détail**
>
> $z_0=-c_1/(2c_2)$, $w_0^2=c_0-c_1^2/(4c_2)$, $\theta^2=c_2$. Piège mesuré : sans pondération, l'axe $x$ donne $w_0^2<0$.


**X5.** [Bonus] Matrice de covariance de l'image : lien avec les axes de l'ellipse ? Quel est le $M^2$ d'un mode LG$_p^l$ ?

> [!tip]- 💡 Coup de pouce
> Diagonaliser une matrice symétrique ; penser à l'analyse en composantes principales.


> [!success]- ✅ Correction
> Vecteurs propres : axes ; diamètres $4\sqrt{\lambda_\pm}$ ; $M^2=2p+|l|+1$.


> [!example]- 📝 Solution détaillée
> **Détail**
>
> Angle : $\tan2\theta=2\sigma_{xy}/(\sigma_{xx}-\sigma_{yy})$. Pour un mode LG : $\langle r^2\rangle=(w^2/2)(2p+|l|+1)$.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Physique théorique**
>
> Analogie exacte entre équation paraxiale et équation de Schrödinger libre.


> [!warning]- 🪤 Écueils classiques
> **Bonus et barème**
>
> Ne pas retirer de points pour une question hors programme.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Les moments d'ordre 2 donnent une définition du M² valable pour tout faisceau.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex1-guide-de-l-examinateur-deroule-grille-sur-20-aide-memoire-des-valeurs|Exercice 1 — Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex2-grille-de-notation-par-niveau-sur-20|Exercice 2 — Grille de notation par niveau (sur 20)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex3-retours-et-echanges-5-minutes-deroule-phrases-pretes-cas-particuliers|Exercice 3 — Retours et échanges (5 minutes) : déroulé, phrases prêtes, cas particuliers]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex4-physique-et-mathematiques-du-faisceau-gaussien-5-points|Exercice 4 — Physique et mathématiques du faisceau gaussien (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex5-programme-et-methodes-numeriques-6-points|Exercice 5 — Programme et méthodes numériques (6 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex6-graphiques-points-de-controle-et-questions-4-points|Exercice 6 — Graphiques : points de contrôle et questions (4 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex7-projet-presentation-resultats-critique-et-ameliorations-5-points|Exercice 7 — Projet : présentation, résultats, critique et améliorations (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-2-image-seule-profils-gaussienne-moindres-carres/ex1-profils-transverses-et-fonction-gaussienne-a-b-e-2-x-x-0-2-w-2|Exercice 1 — Profils transverses et fonction gaussienne $A+B\,e^{-2(x-x_0)^2/w^2}$]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex2-la-fonction-rayon-w-z-et-le-facteur-m-2-par-moindres-carres|Exercice 2 — La fonction rayon $w(z)$ et le facteur $M^2$ par moindres carrés]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex1-analyse-critique-fond-non-nul-et-faisceau-elliptique-incline|Exercice 1 — Analyse critique : fond non nul et faisceau elliptique incliné]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex2-pour-aller-plus-loin-la-methode-d4-sigma-avec-orientation-de-l-ellipse|Exercice 2 — Pour aller plus loin : la méthode D4$\sigma$ avec orientation de l'ellipse]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex3-pour-aller-encore-plus-loin-somme-de-modes-de-laguerre-gauss-et-d4-sigma|Exercice 3 — Pour aller encore plus loin : somme de modes de Laguerre-Gauss et D4$\sigma$]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-2-image-seule-profils-gaussienne-moindres-carres/ex2-moindres-carres-et-texttt-curve-fit-principe-initialisation-incertitudes|Exercice 2 — Moindres carrés et \texttt{curve\_fit} : principe, initialisation, incertitudes]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex1-traiter-les-15-images-rayons-w-x-z-et-w-y-z|Exercice 1 — Traiter les 15 images : rayons $w_x(z)$ et $w_y(z)$]]

