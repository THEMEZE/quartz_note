---
title: "Exercice 2 — Pour aller plus loin : la méthode D4$\\sigma$ avec orientation de l'ellipse"
tags:
  - td
  - bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/index|⬅ Retour]] · <a href="/pdfs/bloc_laser_td04_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_laser_td04_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_laser_td04_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_laser_td04_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 2. Pour aller plus loin : la méthode D4$\sigma$ avec orientation de l'ellipse *(facultatif)*

*Difficulté ●●●●● · ⏱ 120 min · Type : traitement de données instrumentales*

On implémente la méthode D4$\sigma$ (second moment) : le diamètre du faisceau est $D=4\sigma$ où $\sigma$ est l'écart-type de la distribution d'intensité. On prend en compte l'orientation de l'ellipse, on évalue les tailles le long des axes principaux et on en déduit l'ellipticité. L'exercice est facultatif.

> [!question]- 🪝 Accroche
> **Mesurer la taille d'un faisceau sans modèle**
>
> *Durée de l'introduction : 4 min*
>
> *Un faisceau n'est pas gaussien. Comment définir sa taille ? Faut-il ajuster quand même une gaussienne ?*
>
> **On peut définir la taille par la dispersion de l'intensité elle-même : l'écart-type $\sigma$ ; D4$\sigma$ $=4\sigma$.** Aucun modèle n'est requis, mais la méthode pèse fortement les ailes (poids $r^2$), donc le bruit et le halo.


> [!abstract]- 🧠 À savoir avant
> **TD04 ex.1**
>
> Biais d'orientation.
>
> **Algèbre linéaire**
>
> \texttt{np.linalg.eigh}, diagonalisation d'une matrice symétrique.


> [!info]- 🎯 Ce que tu sauras faire
> **Implémenter un estimateur par moments**
>
> Calculer centroïde et matrice de covariance d'une image, en déduire axes et angle.
>
> **Mesurer la sensibilité à la fenêtre**
>
> Montrer que le D4$\sigma$ dépend du protocole de traitement (fond, fenêtre) et justifier un protocole.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Résultat important et délicat**
>
> Sur ces données le D4$\sigma$ est **très sensible à la fenêtre**, à cause d'un halo large et faible. Exemple mesuré sur \texttt{Profil7} ($z=0$, ajustement gaussien : $w=84\ \mu$m) : fenêtre $\pm30$ px : $87{,}1\ \mu$m ; $\pm60$ px : $123{,}0$ ; $\pm90$ px : $167{,}1$ ; $\pm200$ px : $252{,}3$ ; la procédure itérative « $3\times$D4$\sigma$ » **diverge** vers $252{,}3$. Profil radial de l'intensité moyenne (niveaux) : $87$ pour $r<18$ px, $5{,}2$ pour $18$--$36$, $0{,}61$ pour $36$--$54$, $0{,}36$ pour $54$--$90$, $0{,}10$ pour $100$--$150$, puis $0$ : un faisceau gaussien donnerait moins de $10^{-3}$ au-delà de $36$ px.


> [!tip]- 📖 Rappel de cours
> **Définition (ISO 11146)**
>
> Pour une intensité $I(x,y)$ : $\bar x=\iint xI/\iint I$, $\sigma_{xx}=\iint(x-\bar x)^2I/\iint I$, $\sigma_{xy}=\iint(x-\bar x)(y-\bar y)I/\iint I$. Le D4$\sigma$ selon les axes principaux vaut $4\sqrt{\lambda_\pm}$ ($\lambda_\pm$ valeurs propres de $\Sigma$). Pour un faisceau gaussien $I\propto e^{-2r^2/w^2}$ : $\sigma=w/2$ et D4$\sigma=2w$.
>
> **Propriété utile**
>
> La largeur de second moment $W=D4\sigma/2$ obéit en espace libre à $W^2(z)=W_0^2+\Theta^2(z-z_0)^2$ **pour tout faisceau**, gaussien ou non (loi de propagation des moments, Siegman), avec $M^2=\pi W_0\Theta/\lambda$ : c'est la définition ISO du $M^2$. Démontré dans le premier approfondissement ci-dessous (niveau ENS / X).


> [!note]- 🧮 Outils mathématiques
> **Diagonalisation**
>
> $\Sigma\,v_\pm=\lambda_\pm v_\pm$ ; l'angle du grand axe avec $x$ est $\theta=\tfrac12\arctan2(2\sigma_{xy},\sigma_{xx}-\sigma_{yy})$ ; l'ellipticité $\epsilon=\sqrt{\lambda_-/\lambda_+}\in]0,1]$. L'angle n'est défini qu'à $180^\circ$ près et devient instable quand $\epsilon\to1$.


**P1.** Implémenter le D4$\sigma$ : centroïde, matrice de covariance, axes principaux, angle, ellipticité. Valider sur une ellipse synthétique.

> [!tip]- 💡 Coup de pouce
> Avec \texttt{meshgrid}, écrire $\sum(X-\bar x)^2I/\sum I$, $\sum(X-\bar x)(Y-\bar y)I/\sum I$, puis \texttt{np.linalg.eigvalsh}.


> [!success]- ✅ Correction
> Rayons $90{,}00$ et $60{,}00$ px retrouvés exactement, angle $-60^\circ$ ($\equiv120^\circ$ mod $180^\circ$).


> [!example]- 📝 Solution détaillée
> **Code essentiel**
>
> \begin{verbatim}
> xc = (X * I).sum() / I.sum();  yc = (Y * I).sum() / I.sum()
> vxx = ((X - xc)**2 * I).sum() / I.sum()
> vyy = ((Y - yc)**2 * I).sum() / I.sum()
> vxy = ((X - xc) * (Y - yc) * I).sum() / I.sum()
> val = np.linalg.eigvalsh([[vxx, vxy], [vxy, vyy]])
> w_grand, w_petit = 2*np.sqrt(val.max()), 2*np.sqrt(val.min())
> theta = 0.5 * np.arctan2(2*vxy, vxx - vyy)
> \end{verbatim}


**P2.** Appliquer le D4$\sigma$ à la série, évaluer l'ellipticité et la sensibilité au protocole.

> [!tip]- 💡 Coup de pouce
> Intégrer d'abord sur toute l'image : que constate-t-on pour \texttt{Profil7} ? Réduire la fenêtre et tracer le résultat.


> [!success]- ✅ Correction
> Intégré sur toute l'image : $252{,}3\ \mu$m ; fenêtre fixe de $2{,}5\,w_{\rm fit}$ : $91{,}9\ \mu$m ; $w_{\rm fit}=84{,}1\ \mu$m. Ellipticité $0{,}89$ à $0{,}97$.


> [!example]- 📝 Solution détaillée
> **Conclusion**
>
> Le protocole fait partie du résultat : le D4$\sigma$ « sans protocole » est faux d'un facteur $3$ ; avec le protocole fixe il est cohérent avec l'ajustement (écart de $9\,\%$ dû aux ailes). L'ellipticité est faible ; le faisceau est quasi circulaire. Les images de $z\ge56$ mm sont trop grandes pour le capteur : on les exclut au lieu de les tronquer.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Probabilités**
>
> Une image normalisée est une densité de probabilité 2D ; D4$\sigma$ $=4\times$ écart-type ; la matrice de covariance est la même que celle de l'analyse en composantes principales (ACP).
>
> **Normes**
>
> ISO 11146 définit $M^2$ par les moments d'ordre 2 : c'est la méthode normative, contrairement à l'ajustement gaussien.


> [!warning]- 🪤 Écueils classiques
> **Intégrer sur toute l'image**
>
> Donne $252\ \mu$m au lieu de $\sim90\ \mu$m sur \texttt{Profil7} : le halo fausse tout.
>
> **Confondre D4$\sigma$ et $w$**
>
> D4$\sigma=2w$ pour une gaussienne : comparer le **rayon** D4$\sigma/2$ à $w$.
>
> **Oublier de centrer**
>
> Les moments centrés exigent le centroïde ; des moments non centrés mélangent position et taille.


> [!tip]- 🎙️ Conseils d'animation
> **Tracer la sensibilité**
>
> Faire tracer D4$\sigma$ en fonction de la taille de la fenêtre : le plateau (quand il existe) donne la valeur ; ici il n'existe pas et la discussion porte sur le protocole.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> D4$\sigma$ $=4\sigma$ se calcule par les moments et la diagonalisation de $\Sigma$ ; il est exact pour une ellipse synthétique ; il est très sensible aux ailes et au fond : le protocole (fenêtre, fond) fait partie du résultat.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex1-guide-de-l-examinateur-deroule-grille-sur-20-aide-memoire-des-valeurs|Exercice 1 — Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex2-grille-de-notation-par-niveau-sur-20|Exercice 2 — Grille de notation par niveau (sur 20)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex3-retours-et-echanges-5-minutes-deroule-phrases-pretes-cas-particuliers|Exercice 3 — Retours et échanges (5 minutes) : déroulé, phrases prêtes, cas particuliers]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex4-physique-et-mathematiques-du-faisceau-gaussien-5-points|Exercice 4 — Physique et mathématiques du faisceau gaussien (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex5-programme-et-methodes-numeriques-6-points|Exercice 5 — Programme et méthodes numériques (6 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex6-graphiques-points-de-controle-et-questions-4-points|Exercice 6 — Graphiques : points de contrôle et questions (4 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex7-projet-presentation-resultats-critique-et-ameliorations-5-points|Exercice 7 — Projet : présentation, résultats, critique et améliorations (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex8-questions-de-niveau-ens-x-bonus-hors-bareme|Exercice 8 — Questions de niveau ENS / X (bonus, hors barème)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-2-image-seule-profils-gaussienne-moindres-carres/ex1-profils-transverses-et-fonction-gaussienne-a-b-e-2-x-x-0-2-w-2|Exercice 1 — Profils transverses et fonction gaussienne $A+B\,e^{-2(x-x_0)^2/w^2}$]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex2-la-fonction-rayon-w-z-et-le-facteur-m-2-par-moindres-carres|Exercice 2 — La fonction rayon $w(z)$ et le facteur $M^2$ par moindres carrés]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex1-analyse-critique-fond-non-nul-et-faisceau-elliptique-incline|Exercice 1 — Analyse critique : fond non nul et faisceau elliptique incliné]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex3-pour-aller-encore-plus-loin-somme-de-modes-de-laguerre-gauss-et-d4-sigma|Exercice 3 — Pour aller encore plus loin : somme de modes de Laguerre-Gauss et D4$\sigma$]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-1-image-seule-lecture-barycentre-profil1-tif/ex1-lire-data-csv-et-une-image-de-camera-profil1-tif|Exercice 1 — Lire data.csv et une image de caméra (Profil1.tif)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-1-image-seule-lecture-barycentre-profil1-tif/ex2-calculer-le-barycentre-d-une-image-boucles-meshgrid-pieges-d-indices|Exercice 2 — Calculer le barycentre d'une image (boucles, meshgrid, pièges d'indices)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex1-traiter-les-15-images-rayons-w-x-z-et-w-y-z|Exercice 1 — Traiter les 15 images : rayons $w_x(z)$ et $w_y(z)$]]

