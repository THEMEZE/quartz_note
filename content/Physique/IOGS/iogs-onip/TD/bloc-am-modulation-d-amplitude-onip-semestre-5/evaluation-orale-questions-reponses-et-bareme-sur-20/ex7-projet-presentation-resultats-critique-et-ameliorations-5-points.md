---
title: "Exercice 7 — Projet : présentation, résultats, critique et améliorations (5 points)"
tags:
  - td
  - bloc-am-modulation-d-amplitude-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/index|⬅ Retour]] · <a href="/pdfs/bloc_am_oral_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_am_oral_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_am_oral_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_am_oral_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 7. Projet : présentation, résultats, critique et améliorations (5 points)

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 10 · Type : évaluation orale de projet*

Présentation de 5 min, résultats, recul et pistes d'amélioration (total 5 points).

> [!question]- 🪝 Accroche
> **Recul**
>
> *Durée de l'introduction : 1 min*
>
> *Votre démodulation marche-t-elle sur toute la durée du son ?*
>
> **Une phase de porteuse inconnue ou qui dérive fait varier le volume.**


> [!abstract]- 🧠 À savoir avant
> **Énoncé**
>
> Les quatre étapes.


> [!info]- 🎯 Ce que tu sauras faire
> **Critiquer**
>
> Limites, causes, remèdes.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Faire écouter**
>
> Écouter le son démodulé avec eux.


**PJ1.** [N1, 1 pt] Présentation et exécution du code en 5 min.

> [!tip]- 💡 Coup de pouce
> Ne pas interrompre.


> [!success]- ✅ Correction
> Démarche claire, code qui s'exécute, temps respecté.


> [!example]- 📝 Solution détaillée
> **Notation**
>
> 0,5 : démarche ; 0,5 : exécution. Ne pas pénaliser l'absence de diapositives.


**PJ2.** [N1, 1 pt] Résumer les résultats pour les trois fichiers.

> [!tip]- 💡 Coup de pouce
> Fréquences, indice, contenu des sons.


> [!success]- ✅ Correction
> $f_p=2000$ Hz, $f_m=400$ Hz, $m=0{,}5$ ; $6$ kHz ; $12$, $24$, $36$ kHz.


> [!example]- 📝 Solution détaillée
> **Notation**
>
> 0,5 : \texttt{data\_01} ; 0,25 : \texttt{data\_02} ; 0,25 : \texttt{data\_03}.


**PJ5.** [N1, 0,5 pt] Qui a fait quoi ? Quelle difficulté ?

> [!tip]- 💡 Coup de pouce
> Demander la ligne concernée.


> [!success]- ✅ Correction
> Récit précis et cohérent.


> [!example]- 📝 Solution détaillée
> **Notation**
>
> 0,5 si chacun décrit une difficulté réelle et sa solution.


**PJ3.** [N3, 1,5 pt] Critiquez vos résultats : quelles hypothèses sont fragiles ?

> [!tip]- 💡 Coup de pouce
> Phase, fréquence exacte de la porteuse, coupure du filtre.


> [!success]- ✅ Correction
> Phase supposée nulle, fréquence supposée exacte, filtre et coupure choisis à la main.


> [!example]- 📝 Solution détaillée
> **Phase et fréquence**
>
> Un écart $\Delta f$ multiplie le message par $\cos(2\pi\Delta f\,t+\varphi)$. Écart estimé par le code de référence : $+0{,}03$ Hz sur \texttt{data\_02}, $-0{,}23$ Hz sur \texttt{data\_02\_fr}, où le signe du signal finit par s'inverser.
>
> **Filtre**
>
> Coupure trop basse : son étouffé ; trop haute : bruit et résidus. Effets de bord au début et à la fin.
>
> **Données**
>
> Quantification de 0,04 V sur data\_01 ; fichiers incomplets ; contradiction de l'énoncé sur la modulante.
>
> **Notation**
>
> 0,5 par critique pertinente et expliquée, trois au maximum.


**PJ4.** [N3, 1 pt] Comment améliorer ? Deux pistes et leur validation.

> [!tip]- 💡 Coup de pouce
> Comment démoduler sans connaître la phase ?


> [!success]- ✅ Correction
> Démodulation en quadrature, suivi de phase, meilleur filtre, ajustement de l'enveloppe.


> [!example]- 📝 Solution détaillée
> **Pistes**
>
> Calculer $I$ (cos) et $Q$ (sin) : $\sqrt{I^2+Q^2}=|m|$ est insensible à la phase, mais perd le signe ; la démodulation cohérente suit la phase et le conserve.
>
> **Validation**
>
> Signal synthétique avec phase et écart de fréquence connus.
>
> **Notation**
>
> 0,5 : deux pistes ; 0,5 : validation.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Ingénierie**
>
> Synchronisation d'un récepteur.


> [!warning]- 🪤 Écueils classiques
> **Résultat non vérifié**
>
> Présenter un son sans l'avoir écouté ni regardé son spectre.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Une démodulation se juge sur la durée entière.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex1-guide-de-l-examinateur-deroule-grille-sur-20-aide-memoire-des-valeurs|Exercice 1 — Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex2-grille-de-notation-par-niveau-sur-20|Exercice 2 — Grille de notation par niveau (sur 20)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex3-retours-et-echanges-5-minutes-deroule-phrases-pretes-cas-particuliers|Exercice 3 — Retours et échanges (5 minutes) : déroulé, phrases prêtes, cas particuliers]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex4-physique-et-mathematiques-de-la-modulation-d-amplitude-5-points|Exercice 4 — Physique et mathématiques de la modulation d'amplitude (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex5-programme-et-methodes-numeriques-6-points|Exercice 5 — Programme et méthodes numériques (6 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex6-graphiques-points-de-controle-et-questions-4-points|Exercice 6 — Graphiques : points de contrôle et questions (4 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex8-questions-de-niveau-ens-x-bonus-hors-bareme|Exercice 8 — Questions de niveau ENS / X (bonus, hors barème)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/etape-2-spectre-d-un-signal-module-en-amplitude/ex1-spectre-d-un-signal-module-en-amplitude-et-indice-de-modulation|Exercice 1 — Spectre d'un signal modulé en amplitude et indice de modulation]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-3-demodulation-d-un-signal-sonore/ex1-demoduler-un-signal-sonore-data-02-produit-filtrage-et-probleme-de-phase|Exercice 1 — Démoduler un signal sonore (data\_02) : produit, filtrage et problème de phase]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-4-generer-des-signaux-modules-multiplexage/ex1-generer-des-signaux-modules-et-verifier-leur-spectre|Exercice 1 — Générer des signaux modulés et vérifier leur spectre]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-4-generer-des-signaux-modules-multiplexage/ex2-un-multiplex-de-plusieurs-porteuses-data-03|Exercice 2 — Un multiplex de plusieurs porteuses (data\_03)]]

