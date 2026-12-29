---
title: "Exercice 1 — Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs"
tags:
  - td
  - bloc-am-modulation-d-amplitude-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/index|⬅ Retour]] · <a href="/pdfs/bloc_am_oral_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_am_oral_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_am_oral_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_am_oral_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 1. Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs

*⭐ Indispensable · Difficulté ●○○○○ · ⏱ 10 · Type : évaluation orale de projet*

**Document réservé à l'enseignant.** Déroulé annoncé aux élèves : 10 min de préparation, puis 15 min réparties à titre indicatif en 5 min de présentation, 5 min de questions et 5 min de retours et d'échanges (voir la fiche « Retours et échanges »). Les diapositives sont facultatives ; l'énoncé AM demande au moins une exécution du code. Barème : physique 5, programmation 6, graphiques 4, projet 5.

> [!question]- 🪝 Accroche
> **Ce que l'on cherche à savoir**
>
> *Durée de l'introduction : 2 min*
>
> *Savent-ils lire un spectre et expliquer leur démodulation ?*
>
> **Trois preuves :** placer les raies sans calculer le code, expliquer une ligne, prévoir l'effet d'une modification.


> [!abstract]- 🧠 À savoir avant
> **Préparation**
>
> Avoir les trois fichiers et un casque pour écouter les sons démodulés.


> [!info]- 🎯 Ce que tu sauras faire
> **Pour l'élève**
>
> Relier formule, spectre et son.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Vérifier l'appropriation**
>
> Alterner questions de physique et questions « montre-moi la ligne ».


**D1.** Parcours express A.

> [!tip]- 💡 Coup de pouce
> Une question par minute.


> [!success]- ✅ Correction
> PH1 (spectre), PR3 (FFT), PH3 (démodulation), PR6-a (sin ou cos), PJ3 (critique).


> [!example]- 📝 Solution détaillée
> **Détail**
>
> Les graphiques se notent pendant la présentation.


**D2.** Parcours express B (binôme suivant).

> [!tip]- 💡 Coup de pouce
> Mêmes compétences, autres questions.


> [!success]- ✅ Correction
> PH2 (indice), PR2 (Base64), PH4 (porteuse supprimée), PR6-b (axe des fréquences), PJ4 (améliorations).


> [!example]- 📝 Solution détaillée
> **Détail**
>
> Même difficulté que le parcours A.


**D3.** Grille d'appropriation : ont-ils fait le travail eux-mêmes ?

> [!tip]- 💡 Coup de pouce
> Choisir une ligne au hasard.


> [!success]- ✅ Correction
> Acquis : explique, prévoit, corrige. Non acquis : ne sait pas ce que contient une variable.


> [!example]- 📝 Solution détaillée
> **Signes favorables**
>
> Cite la fréquence d'échantillonnage sans chercher ; a écouté ses sons ; raconte une erreur corrigée.
>
> **Signes d'alerte**
>
> Ne sait pas expliquer \texttt{fftshift}, la normalisation ou le filtre présents dans son code.
>
> **Conduite à tenir**
>
> Demander une modification en direct (PR6).


**D4.** Aide-mémoire : valeurs de référence.

> [!tip]- 💡 Coup de pouce
> Comparer avec les chiffres annoncés.


> [!success]- ✅ Correction
> \texttt{data\_01} : $f_p=2000$ Hz, $f_m=400$ Hz, $A_p=0{,}50$ V, $m=0{,}50$.


> [!example]- 📝 Solution détaillée
> **data\_01**
>
> $N=4000$, $f_e=25$ kHz, durée $160$ ms, $\Delta f=6{,}25$ Hz ; raies à 1600, 2000, 2400 Hz d'amplitudes $0{,}125$ ; $0{,}50$ ; $0{,}125$ V.
>
> **data\_02**
>
> 24 kHz, 16 bits, $181\,248$ échantillons ($7{,}55$ s), porteuse supprimée à $6000$ Hz. \texttt{data\_02\_fr} : $3{,}7$ s.
>
> **data\_03**
>
> 160 kHz ; porteuses supprimées à $12$, $24$, $36$ kHz. Le CSV dure $2$ s, le TXT $0{,}30$ s et en est le début.
>
> **Diagnostic des résultats faux**
>
> Pic à 995 : FFT non normalisée. $m=0{,}25$ : facteur 2 oublié. Porteuse à $0{,}08$ : \texttt{fftfreq} sans \texttt{d=Te}. Porteuse à $-10\,500$ Hz : \texttt{fftshift} sur le spectre mais pas sur l'axe. Canaux à 12,5 / 25 / 37,5 kHz : $f_e$ calculée sur les deux premiers instants arrondis.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Métrologie**
>
> Une fréquence se donne avec la résolution de l'analyse.


> [!warning]- 🪤 Écueils classiques
> **Juger à l'oreille seulement**
>
> Un son reconnaissable peut venir d'un code incomplet : vérifier le spectre et le filtre.


> [!success]- 🏁 Bilan pédagogique
> **Règle de notation**
>
> Note commune sur les graphiques et résultats ; modulation individuelle sur les réponses.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex2-grille-de-notation-par-niveau-sur-20|Exercice 2 — Grille de notation par niveau (sur 20)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex3-retours-et-echanges-5-minutes-deroule-phrases-pretes-cas-particuliers|Exercice 3 — Retours et échanges (5 minutes) : déroulé, phrases prêtes, cas particuliers]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex4-physique-et-mathematiques-de-la-modulation-d-amplitude-5-points|Exercice 4 — Physique et mathématiques de la modulation d'amplitude (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex5-programme-et-methodes-numeriques-6-points|Exercice 5 — Programme et méthodes numériques (6 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex6-graphiques-points-de-controle-et-questions-4-points|Exercice 6 — Graphiques : points de contrôle et questions (4 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex7-projet-presentation-resultats-critique-et-ameliorations-5-points|Exercice 7 — Projet : présentation, résultats, critique et améliorations (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex8-questions-de-niveau-ens-x-bonus-hors-bareme|Exercice 8 — Questions de niveau ENS / X (bonus, hors barème)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/etape-2-spectre-d-un-signal-module-en-amplitude/ex1-spectre-d-un-signal-module-en-amplitude-et-indice-de-modulation|Exercice 1 — Spectre d'un signal modulé en amplitude et indice de modulation]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-3-demodulation-d-un-signal-sonore/ex1-demoduler-un-signal-sonore-data-02-produit-filtrage-et-probleme-de-phase|Exercice 1 — Démoduler un signal sonore (data\_02) : produit, filtrage et problème de phase]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-4-generer-des-signaux-modules-multiplexage/ex1-generer-des-signaux-modules-et-verifier-leur-spectre|Exercice 1 — Générer des signaux modulés et vérifier leur spectre]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-4-generer-des-signaux-modules-multiplexage/ex2-un-multiplex-de-plusieurs-porteuses-data-03|Exercice 2 — Un multiplex de plusieurs porteuses (data\_03)]]

