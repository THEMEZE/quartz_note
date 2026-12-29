---
title: "Exercice 7 — Projet : présentation, résultats, critique et améliorations (5 points)"
tags:
  - td
  - bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/index|⬅ Retour]] · <a href="/pdfs/bloc_laser_oral_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_laser_oral_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_laser_oral_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_laser_oral_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 7. Projet : présentation, résultats, critique et améliorations (5 points)

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 10 · Type : évaluation orale de projet*

Évalue la présentation de 5 min, l'exécution du code, le recul sur les résultats (total 5 points) et les deux questions d'« Analyse critique » de l'énoncé.

> [!question]- 🪝 Accroche
> **Recul**
>
> *Durée de l'introduction : 1 min*
>
> *Quelle confiance accordez-vous à votre M² ?*
>
> **Une bonne réponse cite une valeur, une incertitude et une hypothèse fragile.**


> [!abstract]- 🧠 À savoir avant
> **Énoncé**
>
> Sections « Analyse critique » et « Pour aller plus loin ».


> [!info]- 🎯 Ce que tu sauras faire
> **Critiquer**
>
> Identifier les limites et proposer une amélioration testable.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Faire chiffrer**
>
> Demander : de combien cela change-t-il le résultat ?


**PJ1.** [N1, 1 pt] Présentation en 5 min, avec démonstration du code si les élèves le souhaitent.

> [!tip]- 💡 Coup de pouce
> Laisser présenter sans interrompre.


> [!success]- ✅ Correction
> Démarche claire, résultats reliés au code, temps respecté.


> [!example]- 📝 Solution détaillée
> **Notation**
>
> 0,5 : démarche (images, rayons, ajustement) ; 0,5 : résultats montrés dans le temps imparti. Ne pas pénaliser l'absence de diapositives.


**PJ2.** [N1, 1 pt] Donner $\omega_0$ et $M^2$ dans les deux directions. Sont-ils plausibles ?

> [!tip]- 💡 Coup de pouce
> Quelle incertitude ? Est-ce compatible avec $M^2\ge1$ ?


> [!success]- ✅ Correction
> $w_0\approx73\ \mu$m, $M^2\approx1{,}2$ à $1{,}3$ (col en $z=0$) ; $x$ et $y$ compatibles.


> [!example]- 📝 Solution détaillée
> **Réponse détaillée**
>
> $1{,}25\pm0{,}23$ et $1{,}29\pm0{,}33$ : la différence entre $x$ et $y$ n'est pas significative, et même $M^2=1$ n'est qu'à environ une incertitude.
>
> **Notation**
>
> 0,5 : valeurs avec unités ; 0,5 : incertitude ou plausibilité.


**PJ5.** [N1, 0,5 pt] Qui a fait quoi ? Quelle difficulté avez-vous rencontrée ?

> [!tip]- 💡 Coup de pouce
> Demander à voir la ligne concernée.


> [!success]- ✅ Correction
> Récit précis et cohérent entre les deux élèves.


> [!example]- 📝 Solution détaillée
> **Notation**
>
> 0,5 si chacun sait décrire une difficulté réelle et sa solution.


**PJ3.** [N3, 1,5 pt] Critique : fond non nul et ellipse inclinée. Quelle influence ? Quelles autres limites ?

> [!tip]- 💡 Coup de pouce
> Partir des deux questions de l'énoncé.


> [!success]- ✅ Correction
> Le fond biaise barycentre et moments ; une coupe selon x ou y mélange les deux axes de l'ellipse ; le col n'est pas en z = 0.


> [!example]- 📝 Solution détaillée
> **Fond**
>
> Barycentre tiré vers le centre de l'image, donc coupe au mauvais endroit. Cas réel : \texttt{Profil5ini.tif} donne un barycentre à $x=278$ au lieu de $326$, et $w_y=618\ \mu$m au lieu de $129$. L'ajustement gaussien, lui, absorbe le fond dans $A$.
>
> **Ellipse**
>
> Coupe selon $x$ d'une ellipse de demi-axes $a,b$ inclinée de $\theta$ : $1/w_x^2=\cos^2\theta/a^2+\sin^2\theta/b^2$. On n'obtient ni $a$ ni $b$.
>
> **Autres limites**
>
> Col supposé en $z=0$ ; ajustement non pondéré dominé par les grands rayons ; une seule ligne de pixels utilisée ; saturation à vérifier ; halo faible autour du faisceau.
>
> **Notation**
>
> 0,5 : fond ; 0,5 : ellipse ; 0,5 : une autre limite pertinente.


**PJ4.** [N3, 1 pt] Comment améliorer la méthode ? Proposer deux pistes et dire comment les valider.

> [!tip]- 💡 Coup de pouce
> Quelle information de l'image n'est pas utilisée ?


> [!success]- ✅ Correction
> Col libre, pondération, soustraction du fond, ajustement 2D ou D4$\sigma$ avec rotation.


> [!example]- 📝 Solution détaillée
> **Pistes**
>
> Paramètre $z_0$ (M² : $1{,}33$ et $1{,}40$, résidu divisé par 1,5 à 3) ; pondération $\sigma\propto w$ ($\approx1{,}4$) ; gaussienne 2D tournée ajustée sur tous les pixels ; D4$\sigma$ avec fenêtre et fond définis ; plus d'images près du col.
>
> **Validation**
>
> Tester la nouvelle méthode sur une image synthétique de paramètres connus.
>
> **Notation**
>
> 0,5 : deux pistes pertinentes ; 0,5 : moyen de validation.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Ingénierie**
>
> Un résultat se livre avec son domaine de validité.


> [!warning]- 🪤 Écueils classiques
> **Critique générique**
>
> « Il y a du bruit » n'est pas une critique : demander où, combien, et comment le corriger.
>
> **Trop de chiffres**
>
> $M^2=1{,}248203$ n'a pas de sens : écrire $1{,}2\pm0{,}2$.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Résultat, incertitude, hypothèses, amélioration.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex1-guide-de-l-examinateur-deroule-grille-sur-20-aide-memoire-des-valeurs|Exercice 1 — Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex2-grille-de-notation-par-niveau-sur-20|Exercice 2 — Grille de notation par niveau (sur 20)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex3-retours-et-echanges-5-minutes-deroule-phrases-pretes-cas-particuliers|Exercice 3 — Retours et échanges (5 minutes) : déroulé, phrases prêtes, cas particuliers]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex4-physique-et-mathematiques-du-faisceau-gaussien-5-points|Exercice 4 — Physique et mathématiques du faisceau gaussien (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex5-programme-et-methodes-numeriques-6-points|Exercice 5 — Programme et méthodes numériques (6 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex6-graphiques-points-de-controle-et-questions-4-points|Exercice 6 — Graphiques : points de contrôle et questions (4 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex8-questions-de-niveau-ens-x-bonus-hors-bareme|Exercice 8 — Questions de niveau ENS / X (bonus, hors barème)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-2-image-seule-profils-gaussienne-moindres-carres/ex1-profils-transverses-et-fonction-gaussienne-a-b-e-2-x-x-0-2-w-2|Exercice 1 — Profils transverses et fonction gaussienne $A+B\,e^{-2(x-x_0)^2/w^2}$]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex2-la-fonction-rayon-w-z-et-le-facteur-m-2-par-moindres-carres|Exercice 2 — La fonction rayon $w(z)$ et le facteur $M^2$ par moindres carrés]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex1-analyse-critique-fond-non-nul-et-faisceau-elliptique-incline|Exercice 1 — Analyse critique : fond non nul et faisceau elliptique incliné]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex2-pour-aller-plus-loin-la-methode-d4-sigma-avec-orientation-de-l-ellipse|Exercice 2 — Pour aller plus loin : la méthode D4$\sigma$ avec orientation de l'ellipse]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex3-pour-aller-encore-plus-loin-somme-de-modes-de-laguerre-gauss-et-d4-sigma|Exercice 3 — Pour aller encore plus loin : somme de modes de Laguerre-Gauss et D4$\sigma$]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-2-image-seule-profils-gaussienne-moindres-carres/ex2-moindres-carres-et-texttt-curve-fit-principe-initialisation-incertitudes|Exercice 2 — Moindres carrés et \texttt{curve\_fit} : principe, initialisation, incertitudes]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex1-traiter-les-15-images-rayons-w-x-z-et-w-y-z|Exercice 1 — Traiter les 15 images : rayons $w_x(z)$ et $w_y(z)$]]

