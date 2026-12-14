---
title: "Exercice 3 — Pour aller encore plus loin : somme de modes de Laguerre-Gauss et D4$\\sigma$"
tags:
  - td
  - bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/index|⬅ Retour]] · <a href="/pdfs/bloc_laser_td04_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_laser_td04_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_laser_td04_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_laser_td04_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 3. Pour aller encore plus loin : somme de modes de Laguerre-Gauss et D4$\sigma$ *(facultatif)*

*Difficulté ●●●●● · ⏱ 120 min · Type : traitement de données instrumentales*

En partant de l'expression des modes de Laguerre-Gauss, on calcule l'intensité d'une somme de modes avec des amplitudes et des phases relatives différentes, et on évalue le diamètre D4$\sigma$ dans plusieurs cas. L'exercice est facultatif et théorique : tout est vérifié contre des formules analytiques.

> [!question]- 🪝 Accroche
> **Un faisceau en anneau : de quelle taille ?**
>
> *Durée de l'introduction : 4 min*
>
> *Un faisceau « donut » (LG$_0^1$) a un trou noir au centre. Est-il plus grand ou plus petit qu'un faisceau gaussien de même $w$ ?*
>
> **Plus grand : $\mathrm{D4}\sigma=2w\sqrt2=2{,}83\,w$ contre $2w$.** L'énergie est repoussée vers l'extérieur ; $M^2=2$ pour LG$_0^{\pm1}$.


> [!abstract]- 🧠 À savoir avant
> **Exercice D4$\sigma$**
>
> Moments d'ordre 2.
>
> **Optique ondulatoire**
>
> Modes d'un faisceau paraxial ; polynômes de Laguerre.


> [!info]- 🎯 Ce que tu sauras faire
> **Superposer des champs**
>
> Sommer des **amplitudes complexes** avant de prendre le module au carré.
>
> **Comprendre l'effet de la phase**
>
> Savoir quand la phase relative modifie le D4$\sigma$ et quand elle ne le modifie pas.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Rigueur sur les modes**
>
> La formule est celle du plan du waist ($z=0$) ; en $z\ne0$ s'ajoutent une phase de Gouy $(2p+|l|+1)\psi(z)$ et le facteur $w(z)$. La phase de Gouy dépend du mode : une superposition de modes d'ordres différents **change de forme** en se propageant. Tout le calcul ici est donc relatif à $z=0$.


> [!tip]- 📖 Rappel de cours
> **Modes de Laguerre-Gauss**
>
> Dans le plan du col, $E_p^l(r,\varphi)=C_p^l\Big(\dfrac{\sqrt2r}{w}\Big)^{|l|}L_p^{|l|}\!\Big(\dfrac{2r^2}{w^2}\Big)e^{-r^2/w^2}e^{il\varphi}$ avec $C_p^l$ constante de normalisation ($\iint|E|^2=1$) et $L_p^\alpha$ les polynômes de Laguerre généralisés. Orthogonalité : $\iint E_p^{l*}E_{p'}^{l'}dA=\delta_{pp'}\delta_{ll'}$.
>
> **Second moment d'un mode**
>
> $\langle r^2\rangle=\dfrac{w^2}{2}(2p+|l|+1)$, donc $\mathrm{D4}\sigma_x=\mathrm{D4}\sigma_y=2w\sqrt{2p+|l|+1}$ et $M^2=2p+|l|+1$. Pour $\mathrm{HG}_{10}\propto x\,e^{-r^2/w^2}$ : $\mathrm{D4}\sigma_x=2w\sqrt3$, $\mathrm{D4}\sigma_y=2w$.


> [!note]- 🧮 Outils mathématiques
> **Superposition cohérente**
>
> Pour $E=\sum_kc_kE_k$ : $I=|E|^2=\sum_k|c_k|^2|E_k|^2+2\mathrm{Re}\sum_{k<k'}c_k^*c_{k'}E_k^*E_{k'}$. Les termes d'interférence dépendent de la **phase relative**. Pour $l\ne l'$ ils contiennent $e^{i(l'-l)\varphi}$ : après intégration azimutale, ils ne contribuent à $\langle r^2\rangle$ que si $|l'-l|=0$, donc $\langle r^2\rangle$ **autour de l'origine** ne dépend pas de la phase. Mais ils contribuent au **centroïde** (terme en $e^{\pm i\varphi}$ pour $|l'-l|=1$) : le D4$\sigma$, calculé autour du centroïde, dépend donc de la phase par $\mathrm{D4}\sigma_x^2=16(\langle x^2\rangle-\bar x^2)$.
>
> **Cas de même $l$**
>
> Pour $E=(E_0^0+e^{i\phi}E_1^0)/\sqrt2$, avec $\langle E_0^0|r^2|E_1^0\rangle=-w^2/2$ (valeur numérique $-0{,}50000\,w^2$) : $\langle r^2\rangle=\tfrac{w^2}{2}\big(\tfrac12+\tfrac32\big)+2\cdot\tfrac12\cos\phi\cdot\big(-\tfrac{w^2}{2}\big)=w^2\big(1-\tfrac12\cos\phi\big)$. D'où $\mathrm{D4}\sigma=4\sqrt{\langle r^2\rangle/2}$ : $\phi=0$ : $2{,}000\,w$ ; $\phi=\pi/2$ : $2{,}828\,w$ ; $\phi=\pi$ : $3{,}464\,w$. Valeurs **mesurées** identiques ; le produit scalaire $\langle\mathrm{LG}_0^0|r^2|\mathrm{LG}_1^0\rangle$ vaut $-0{,}50000$ (en $w=1$).
>
> **Cas $l=0$ et $l'=1$**
>
> Pour $E=(E_0^0+e^{i\phi}E_0^1)/\sqrt2$ : $\bar x=\cos\phi/(2\sqrt2)$, $\bar y=-\sin\phi/(2\sqrt2)$ (en unités de $w$), $\langle x^2\rangle=\langle y^2\rangle=3/8$, d'où $\mathrm{D4}\sigma_x=4\sqrt{3/8-\cos^2\phi/8}$ et $\mathrm{D4}\sigma_y=4\sqrt{3/8-\sin^2\phi/8}$. Vérifié numériquement pour $\phi=0$, $0{,}7$, $\pi/2$, $2{,}0$ et $\pi$ (écart $<10^{-4}$).


**PP1.** Écrire un code qui calcule l'intensité d'une somme de modes LG avec amplitudes et phases relatives. Valider chaque brique.

> [!tip]- 💡 Coup de pouce
> Implémenter la récurrence de Laguerre, comparer à \texttt{scipy}. Normaliser numériquement. Sommer les champs complexes.


> [!success]- ✅ Correction
> Récurrence validée ; modes purs : $\mathrm{D4}\sigma=2w\sqrt{2p+|l|+1}$ à $10^{-5}$.


> [!example]- 📝 Solution détaillée
> **Script**
>
> Voir \texttt{laser\_05\_modes\_laguerre\_gauss.py} : fonctions \texttt{laguerre}, \texttt{lg\_mode}, \texttt{d4sigma\_xy}, avec assertions sur les formules analytiques.


**PP2.** Évaluer le D4$\sigma$ dans plusieurs cas de superposition et interpréter.

> [!tip]- 💡 Coup de pouce
> Prédire avant de calculer : le cas $l\ne l'$ dépend-il de la phase ? le cas $l=l'$ ?


> [!success]- ✅ Correction
> Voir tableau de validation : les trois comportements sont retrouvés et comparés aux prévisions analytiques.


> [!example]- 📝 Solution détaillée
> **Interprétation**
>
> LG$_0^0$ + LG$_0^1$ : le moment d'ordre 2 autour de l'origine est indépendant de $\phi$, mais le centroïde se déplace de $0{,}354\,w$ dans une direction qui tourne avec $\phi$ ; le D4$\sigma$ centré varie de $2{,}000$ à $2{,}449$ selon l'axe (formule $4\sqrt{3/8-\cos^2\phi/8}$). LG$_0^0$ + LG$_1^0$ : D4$\sigma$ varie de $2{,}000$ à $3{,}464$ avec la phase (interférence directe sur $\langle r^2\rangle$).


> [!note]- 🔗 Liens avec d'autres disciplines
> **Optique quantique**
>
> Les modes LG portent un moment cinétique orbital $l\hbar$ par photon.
>
> **Algèbre linéaire**
>
> Les modes LG forment une base orthonormée de l'espace des champs paraxiaux ; la décomposition d'un faisceau sur cette base est un produit scalaire (projection).


> [!warning]- 🪤 Écueils classiques
> **Sommer les intensités au lieu des amplitudes**
>
> $|E_1|^2+|E_2|^2$ supprime les interférences : le résultat ne dépend plus de la phase. Il faut sommer les champs **complexes** puis prendre $|E|^2$.
>
> **Oublier la normalisation**
>
> Sans $C_p^l$, les poids relatifs ne correspondent pas aux amplitudes affichées.
>
> **Croire que D4$\sigma$ mesure $M^2$ seul**
>
> Il faut le D4$\sigma$ à plusieurs $z$ pour obtenir $M^2$ (loi de propagation des moments).


> [!tip]- 🎙️ Conseils d'animation
> **Exercice de recherche guidée**
>
> Demander une prédiction analytique avant chaque simulation ; les trois cas ($l=l'$, $l\ne l'$, mode unique) donnent des comportements distincts à l'œil.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> On somme les amplitudes complexes ; les moments d'ordre 2 d'un mode LG valent $(2p+|l|+1)w^2/2$ ; la phase relative modifie le D4$\sigma$ pour des modes de même $l$ (et le centroïde dans les autres cas) ; toute simulation se valide contre un cas analytique.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex1-guide-de-l-examinateur-deroule-grille-sur-20-aide-memoire-des-valeurs|Exercice 1 — Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex2-grille-de-notation-par-niveau-sur-20|Exercice 2 — Grille de notation par niveau (sur 20)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex3-retours-et-echanges-5-minutes-deroule-phrases-pretes-cas-particuliers|Exercice 3 — Retours et échanges (5 minutes) : déroulé, phrases prêtes, cas particuliers]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex4-physique-et-mathematiques-du-faisceau-gaussien-5-points|Exercice 4 — Physique et mathématiques du faisceau gaussien (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex5-programme-et-methodes-numeriques-6-points|Exercice 5 — Programme et méthodes numériques (6 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex6-graphiques-points-de-controle-et-questions-4-points|Exercice 6 — Graphiques : points de contrôle et questions (4 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex7-projet-presentation-resultats-critique-et-ameliorations-5-points|Exercice 7 — Projet : présentation, résultats, critique et améliorations (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex8-questions-de-niveau-ens-x-bonus-hors-bareme|Exercice 8 — Questions de niveau ENS / X (bonus, hors barème)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-2-image-seule-profils-gaussienne-moindres-carres/ex1-profils-transverses-et-fonction-gaussienne-a-b-e-2-x-x-0-2-w-2|Exercice 1 — Profils transverses et fonction gaussienne $A+B\,e^{-2(x-x_0)^2/w^2}$]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex2-la-fonction-rayon-w-z-et-le-facteur-m-2-par-moindres-carres|Exercice 2 — La fonction rayon $w(z)$ et le facteur $M^2$ par moindres carrés]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex1-analyse-critique-fond-non-nul-et-faisceau-elliptique-incline|Exercice 1 — Analyse critique : fond non nul et faisceau elliptique incliné]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex2-pour-aller-plus-loin-la-methode-d4-sigma-avec-orientation-de-l-ellipse|Exercice 2 — Pour aller plus loin : la méthode D4$\sigma$ avec orientation de l'ellipse]]

