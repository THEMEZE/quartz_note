---
title: "Exercice 6 — Graphiques : points de contrôle et questions (4 points)"
tags:
  - td
  - bloc-am-modulation-d-amplitude-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/index|⬅ Retour]] · <a href="/pdfs/bloc_am_oral_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_am_oral_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_am_oral_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_am_oral_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 6. Graphiques : points de contrôle et questions (4 points)

*⭐ Indispensable · Difficulté ●●○○○ · ⏱ 4 · Type : évaluation orale de projet*

Signal temporel, spectres, démodulation et forme générale (total 4 points).

> [!question]- 🪝 Accroche
> **Choisir l'échelle**
>
> *Durée de l'introduction : 1 min*
>
> *Voit-on quelque chose en traçant 4000 points d'un coup ?*
>
> **Non :** il faut un zoom pour la porteuse et l'enveloppe.


> [!abstract]- 🧠 À savoir avant
> **Matplotlib**
>
> \texttt{plot}, \texttt{subplot}, \texttt{semilogy}.


> [!info]- 🎯 Ce que tu sauras faire
> **Choisir une représentation**
>
> Temps ou fréquence, linéaire ou logarithmique.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Faire lire**
>
> Demander de pointer la porteuse et le message sur la figure.


**GR1.** [N1, 0,75 pt] Signal temporel de \texttt{data\_01} : que doit-on voir ?

> [!tip]- 💡 Coup de pouce
> Combien de périodes de porteuse par période de modulante ?


> [!success]- ✅ Correction
> Zoom de quelques ms : 5 périodes de porteuse (0,5 ms) par période de modulante (2,5 ms).


> [!example]- 📝 Solution détaillée
> **À contrôler**
>
> Temps en ms, tension en V, titre ; zoom lisible.
>
> **Notation**
>
> 0,25 : axes ; 0,5 : zoom commenté.


**GR4.** [N1, 0,75 pt] Lisibilité d'ensemble.

> [!tip]- 💡 Coup de pouce
> La figure se comprend-elle seule ?


> [!success]- ✅ Correction
> Titres, légendes, polices lisibles, pas de courbes superposées illisibles.


> [!example]- 📝 Solution détaillée
> **Notation**
>
> 0,75 si tout est lisible ; retirer 0,25 par défaut majeur.


**GR2.** [N2, 1,5 pt] Spectres avant et après multiplication par la porteuse : identifier chaque raie.

> [!tip]- 💡 Coup de pouce
> Où part la raie à 2000 Hz ?


> [!success]- ✅ Correction
> Avant : 1600, 2000, 2400 Hz. Après : continu, 400 Hz, puis 3600, 4000, 4400 Hz.


> [!example]- 📝 Solution détaillée
> **À contrôler**
>
> Axe en Hz, amplitude en V, plage utile ; raies annotées. L'échelle logarithmique montre le plancher de bruit vers $10^{-3}$ V.
>
> **Piège**
>
> Raie continue de $0{,}014$ V dans le signal brut : décalage de l'appareil, pas la porteuse.
>
> **Notation**
>
> 0,5 : axes ; 0,5 : raies avant ; 0,5 : raies après.


**GR3.** [N2, 1 pt] \texttt{data\_02} et \texttt{data\_03} : comment montrez-vous que la démodulation a réussi ?

> [!tip]- 💡 Coup de pouce
> Comparer les spectres avant et après.


> [!success]- ✅ Correction
> Spectre ramené en bande de base ; pour \texttt{data\_03}, trois bandes identifiées à 12, 24, 36 kHz.


> [!example]- 📝 Solution détaillée
> **À contrôler**
>
> Pour \texttt{data\_03}, échelle logarithmique utile et un tracé par canal avec légende. Un fichier son écouté complète la figure.
>
> **Lecture critique**
>
> Amplitudes en unités entières : l'axe doit dire « u.a. » et non « V ».
>
> **Notation**
>
> 0,5 : figure ; 0,5 : interprétation.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Communication scientifique**
>
> Choisir l'échelle est déjà interpréter.


> [!warning]- 🪤 Écueils classiques
> **Axe en indices**
>
> Tracer contre l'indice au lieu du temps ou de la fréquence.
>
> **Module oublié**
>
> Tracer un tableau complexe n'affiche que la partie réelle.
>
> **Trop de points**
>
> Le tracé complet produit un aplat et un moiré qui ne disent rien.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Chaque figure répond à une question précise.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex1-guide-de-l-examinateur-deroule-grille-sur-20-aide-memoire-des-valeurs|Exercice 1 — Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex2-grille-de-notation-par-niveau-sur-20|Exercice 2 — Grille de notation par niveau (sur 20)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex3-retours-et-echanges-5-minutes-deroule-phrases-pretes-cas-particuliers|Exercice 3 — Retours et échanges (5 minutes) : déroulé, phrases prêtes, cas particuliers]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex4-physique-et-mathematiques-de-la-modulation-d-amplitude-5-points|Exercice 4 — Physique et mathématiques de la modulation d'amplitude (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex5-programme-et-methodes-numeriques-6-points|Exercice 5 — Programme et méthodes numériques (6 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex7-projet-presentation-resultats-critique-et-ameliorations-5-points|Exercice 7 — Projet : présentation, résultats, critique et améliorations (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex8-questions-de-niveau-ens-x-bonus-hors-bareme|Exercice 8 — Questions de niveau ENS / X (bonus, hors barème)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/etape-2-spectre-d-un-signal-module-en-amplitude/ex1-spectre-d-un-signal-module-en-amplitude-et-indice-de-modulation|Exercice 1 — Spectre d'un signal modulé en amplitude et indice de modulation]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-3-demodulation-d-un-signal-sonore/ex1-demoduler-un-signal-sonore-data-02-produit-filtrage-et-probleme-de-phase|Exercice 1 — Démoduler un signal sonore (data\_02) : produit, filtrage et problème de phase]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-4-generer-des-signaux-modules-multiplexage/ex1-generer-des-signaux-modules-et-verifier-leur-spectre|Exercice 1 — Générer des signaux modulés et vérifier leur spectre]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-4-generer-des-signaux-modules-multiplexage/ex2-un-multiplex-de-plusieurs-porteuses-data-03|Exercice 2 — Un multiplex de plusieurs porteuses (data\_03)]]

