---
title: "Exercice 2 — Grille de notation par niveau (sur 20)"
tags:
  - td
  - bloc-am-modulation-d-amplitude-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/index|⬅ Retour]] · <a href="/pdfs/bloc_am_oral_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_am_oral_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_am_oral_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_am_oral_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 2. Grille de notation par niveau (sur 20)

*⭐ Indispensable · Difficulté ●○○○○ · ⏱ 3 · Type : évaluation orale de projet*

Toutes les lignes notées, rangées par niveau. Cocher et reporter la note pendant la présentation et les questions. Commencer par le niveau 1 et monter tant que les réponses sont acquises.

> [!question]- 🪝 Accroche
> **Noter vite**
>
> *Durée de l'introduction : 30 s*
>
> *Qu'est-ce qui se juge sans poser de question ?*
>
> **La présentation, les figures et le code à l'écran :** garder les questions pour le reste.


> [!abstract]- 🧠 À savoir avant
> **Impression**
>
> Une grille par groupe.


> [!info]- 🎯 Ce que tu sauras faire
> **Transparence**
>
> Critères identiques pour tous les groupes.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Notation rapide**
>
> Trois valeurs par ligne : acquis, partiel, non acquis.


**G1.** N1 Essentiel : 8 points.

> [!tip]- 💡 Coup de pouce
> À vérifier pour tous les groupes.


> [!success]- ✅ Correction
> Total du niveau : \underline{\hspace{1cm}} / 8.


> [!example]- 📝 Solution détaillée
> **$\square$ PH1 (Physique, 1 pt)**
>
> Établir le spectre de $s(t)=A_p(1+m\cos2\pi f_mt)\sin2\pi f_pt$.
> Acquis : 1 ; partiel : 0,5 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : question.
> Attendu : Raies à $f_p$ (amplitude $A_p$) et $f_p\pm f_m$ (amplitude $mA_p/2$) ; bande $2f_m$.
> Détail des points : 0,5 : trois fréquences ; 0,5 : amplitudes.
>
> **$\square$ PH2 (Physique, 1 pt)**
>
> Qu'est-ce que l'indice de modulation ? Deux façons de le mesurer. Que se passe-t-il s'il dépasse 1 ?
> Acquis : 1 ; partiel : 0,5 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : question.
> Attendu : $m=2A_{\rm lat}/A_p=(V_{\max}-V_{\min})/(V_{\max}+V_{\min})$ ; au-delà de 1, surmodulation.
> Détail des points : 0,5 : une mesure correcte ; 0,5 : surmodulation.
>
> **$\square$ PR1 (Programmation, 1 pt)**
>
> Comment lisez-vous \texttt{data\_01.csv} ? Comment obtenez-vous $f_e$ ?
> Acquis : 1 ; partiel : 0,5 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : code à l'écran ou question.
> Attendu : Ignorer en-tête et pied de page ; $f_e=1/$\texttt{np.mean(np.diff(t))}$=25$ kHz.
> Détail des points : 0,5 : lecture ; 0,5 : fréquence d'échantillonnage.
>
> **$\square$ PR2 (Programmation, 1 pt)**
>
> Comment décodez-vous le Base64 ? Pourquoi int16 ?
> Acquis : 1 ; partiel : 0,5 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : code à l'écran ou question.
> Attendu : \texttt{np.frombuffer(base64.b64decode(data), np.int16)} : échantillons signés sur 16 bits.
> Détail des points : 0,5 : principe ; 0,5 : justification du type.
>
> **$\square$ GR1 (Graphiques, 0,75 pt)**
>
> Signal temporel de \texttt{data\_01} : que doit-on voir ?
> Acquis : 0,75 ; partiel : 0,25 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : présentation.
> Attendu : Zoom de quelques ms : 5 périodes de porteuse (0,5 ms) par période de modulante (2,5 ms).
> Détail des points : 0,25 : axes ; 0,5 : zoom commenté.
>
> **$\square$ GR4 (Graphiques, 0,75 pt)**
>
> Lisibilité d'ensemble.
> Acquis : 0,75 ; partiel : 0,25 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : présentation.
> Attendu : Titres, légendes, polices lisibles, pas de courbes superposées illisibles.
> Détail des points : 0,75 si tout est lisible ; retirer 0,25 par défaut majeur.
>
> **$\square$ PJ1 (Projet, 1 pt)**
>
> Présentation et exécution du code en 5 min.
> Acquis : 1 ; partiel : 0,5 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : présentation.
> Attendu : Démarche claire, code qui s'exécute, temps respecté.
> Détail des points : 0,5 : démarche ; 0,5 : exécution. Ne pas pénaliser l'absence de diapositives.
>
> **$\square$ PJ2 (Projet, 1 pt)**
>
> Résumer les résultats pour les trois fichiers.
> Acquis : 1 ; partiel : 0,5 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : présentation.
> Attendu : $f_p=2000$ Hz, $f_m=400$ Hz, $m=0{,}5$ ; $6$ kHz ; $12$, $24$, $36$ kHz.
> Détail des points : 0,5 : \texttt{data\_01} ; 0,25 : \texttt{data\_02} ; 0,25 : \texttt{data\_03}.
>
> **$\square$ PJ5 (Projet, 0,5 pt)**
>
> Qui a fait quoi ? Quelle difficulté ?
> Acquis : 0,5 ; partiel : 0,25 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : question.
> Attendu : Récit précis et cohérent.
> Détail des points : 0,5 si chacun décrit une difficulté réelle et sa solution.


**G2.** N2 Maîtrise : 8 points.

> [!tip]- 💡 Coup de pouce
> Continuer si le niveau 1 est globalement acquis.


> [!success]- ✅ Correction
> Total du niveau : \underline{\hspace{1cm}} / 8.


> [!example]- 📝 Solution détaillée
> **$\square$ PH3 (Physique, 1,5 pt)**
>
> Expliquer la démodulation synchrone. Pourquoi filtrer ? Que se passe-t-il si la porteuse locale est déphasée ?
> Acquis : 1,5 ; partiel : 0,75 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : question.
> Attendu : $s\cdot\sin(\omega_pt+\varphi)=\frac{m(t)}{2}[\cos\varphi-\cos(2\omega_pt+\varphi)]$ ; le passe-bas garde $\frac m2\cos\varphi$.
> Détail des points : 0,5 : translation de spectre ; 0,5 : filtre ; 0,5 : rôle de la phase.
>
> **$\square$ PH4 (Physique, 1 pt)**
>
> Dans \texttt{data\_02}, où est la porteuse ? Comment la trouver ?
> Acquis : 1 ; partiel : 0,5 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : question.
> Attendu : Pas de raie : porteuse supprimée, à $6000$ Hz, centre de symétrie des deux bandes latérales.
> Détail des points : 0,5 : absence de raie ; 0,5 : méthode pour trouver la porteuse.
>
> **$\square$ PH5 (Physique, 0,5 pt)**
>
> Quelle condition sur $f_e$ ? Que voit-on si elle n'est pas respectée ?
> Acquis : 0,5 ; partiel : 0,25 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : question.
> Attendu : $f_e>2f_{\max}$ ; sinon repliement : ici une raie apparaît à 10 kHz.
> Détail des points : 0,25 : critère de Shannon ; 0,25 : exemple de repliement.
>
> **$\square$ PR3 (Programmation, 1,5 pt)**
>
> Expliquer le calcul du spectre : \texttt{fft}, \texttt{fftfreq}, \texttt{fftshift}, normalisation. Quelle est la résolution ?
> Acquis : 1,5 ; partiel : 0,75 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : question.
> Attendu : $f_k=kf_e/N$, $\Delta f=f_e/N=1/T$ ; amplitude $=2|S_k|/N$ pour $f>0$.
> Détail des points : 0,5 : axe des fréquences ; 0,5 : fftshift ; 0,5 : normalisation ou résolution.
>
> **$\square$ PR4 (Programmation, 1 pt)**
>
> Montrer la démodulation. Comment est réalisé le passe-bas ? Quelle coupure ?
> Acquis : 1 ; partiel : 0,5 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : question.
> Attendu : Produit par $2\sin(2\pi f_pt)$ puis passe-bas (RIF, Butterworth ou masque en fréquence), coupure justifiée.
> Détail des points : 0,5 : produit ; 0,5 : filtre et coupure.
>
> **$\square$ GR2 (Graphiques, 1,5 pt)**
>
> Spectres avant et après multiplication par la porteuse : identifier chaque raie.
> Acquis : 1,5 ; partiel : 0,75 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : présentation.
> Attendu : Avant : 1600, 2000, 2400 Hz. Après : continu, 400 Hz, puis 3600, 4000, 4400 Hz.
> Détail des points : 0,5 : axes ; 0,5 : raies avant ; 0,5 : raies après.
>
> **$\square$ GR3 (Graphiques, 1 pt)**
>
> \texttt{data\_02} et \texttt{data\_03} : comment montrez-vous que la démodulation a réussi ?
> Acquis : 1 ; partiel : 0,5 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : présentation.
> Attendu : Spectre ramené en bande de base ; pour \texttt{data\_03}, trois bandes identifiées à 12, 24, 36 kHz.
> Détail des points : 0,5 : figure ; 0,5 : interprétation.


**G3.** N3 Avancé : 4 points.

> [!tip]- 💡 Coup de pouce
> Pour les groupes à l'aise : départage le haut de la grille.


> [!success]- ✅ Correction
> Total du niveau : \underline{\hspace{1cm}} / 4.


> [!example]- 📝 Solution détaillée
> **$\square$ PR5 (Programmation, 0,5 pt)**
>
> Comment générez-vous un signal modulé pour tester votre code ?
> Acquis : 0,5 ; partiel : 0,25 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : code à l'écran ou question.
> Attendu : \texttt{t = np.arange(N)/fe} ; fonction avec paramètres ; spectre comparé à la théorie.
> Détail des points : 0,5 si le test compare aux raies prévues.
>
> **$\square$ PR6 (Programmation, 1 pt)**
>
> Épreuve en direct : prévoir puis exécuter.
> Acquis : 1 ; partiel : 0,5 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : question.
> Attendu : Modification réussie et interprétée.
> Détail des points : 0,5 : modification ; 0,5 : interprétation.
>
> **$\square$ PJ3 (Projet, 1,5 pt)**
>
> Critiquez vos résultats : quelles hypothèses sont fragiles ?
> Acquis : 1,5 ; partiel : 0,75 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : présentation ou question.
> Attendu : Phase supposée nulle, fréquence supposée exacte, filtre et coupure choisis à la main.
> Détail des points : 0,5 par critique pertinente et expliquée, trois au maximum.
>
> **$\square$ PJ4 (Projet, 1 pt)**
>
> Comment améliorer ? Deux pistes et leur validation.
> Acquis : 1 ; partiel : 0,5 ; non acquis : 0. Note : \underline{\hspace{1cm}}
> À observer : présentation ou question.
> Attendu : Démodulation en quadrature, suivi de phase, meilleur filtre, ajustement de l'enveloppe.
> Détail des points : 0,5 : deux pistes ; 0,5 : validation.


**GT.** Report des points par partie du barème.

> [!tip]- 💡 Coup de pouce
> Additionner les trois niveaux.


> [!success]- ✅ Correction
> Total sur 20.


> [!example]- 📝 Solution détaillée
> **Physique (/5)**
>
> N1 : \underline{\hspace{1cm}} / 2 ; N2 : \underline{\hspace{1cm}} / 3 ; N3 : \underline{\hspace{1cm}} / 0 ; total : \underline{\hspace{1cm}} / 5.
>
> **Programmation (/6)**
>
> N1 : \underline{\hspace{1cm}} / 2 ; N2 : \underline{\hspace{1cm}} / 2,5 ; N3 : \underline{\hspace{1cm}} / 1,5 ; total : \underline{\hspace{1cm}} / 6.
>
> **Graphiques (/4)**
>
> N1 : \underline{\hspace{1cm}} / 1,5 ; N2 : \underline{\hspace{1cm}} / 2,5 ; N3 : \underline{\hspace{1cm}} / 0 ; total : \underline{\hspace{1cm}} / 4.
>
> **Projet (/5)**
>
> N1 : \underline{\hspace{1cm}} / 2,5 ; N2 : \underline{\hspace{1cm}} / 0 ; N3 : \underline{\hspace{1cm}} / 2,5 ; total : \underline{\hspace{1cm}} / 5.
>
> **Note finale**
>
> Groupe : \underline{\hspace{3cm}} Note : \underline{\hspace{1cm}} / 20. Modulation individuelle : \underline{\hspace{3cm}}


> [!note]- 🔗 Liens avec d'autres disciplines
> **Évaluation**
>
> Grille critériée.


> [!warning]- 🪤 Écueils classiques
> **Question non posée**
>
> Ne pas mettre 0 d'office : juger sur la présentation et le code, ou retirer la ligne et ramener la note sur 20.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Niveaux 1 et 2 entièrement acquis : 16 sur 20.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex1-guide-de-l-examinateur-deroule-grille-sur-20-aide-memoire-des-valeurs|Exercice 1 — Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex3-retours-et-echanges-5-minutes-deroule-phrases-pretes-cas-particuliers|Exercice 3 — Retours et échanges (5 minutes) : déroulé, phrases prêtes, cas particuliers]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex4-physique-et-mathematiques-de-la-modulation-d-amplitude-5-points|Exercice 4 — Physique et mathématiques de la modulation d'amplitude (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex5-programme-et-methodes-numeriques-6-points|Exercice 5 — Programme et méthodes numériques (6 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex6-graphiques-points-de-controle-et-questions-4-points|Exercice 6 — Graphiques : points de contrôle et questions (4 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex7-projet-presentation-resultats-critique-et-ameliorations-5-points|Exercice 7 — Projet : présentation, résultats, critique et améliorations (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex8-questions-de-niveau-ens-x-bonus-hors-bareme|Exercice 8 — Questions de niveau ENS / X (bonus, hors barème)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/etape-2-spectre-d-un-signal-module-en-amplitude/ex1-spectre-d-un-signal-module-en-amplitude-et-indice-de-modulation|Exercice 1 — Spectre d'un signal modulé en amplitude et indice de modulation]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-3-demodulation-d-un-signal-sonore/ex1-demoduler-un-signal-sonore-data-02-produit-filtrage-et-probleme-de-phase|Exercice 1 — Démoduler un signal sonore (data\_02) : produit, filtrage et problème de phase]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-4-generer-des-signaux-modules-multiplexage/ex1-generer-des-signaux-modules-et-verifier-leur-spectre|Exercice 1 — Générer des signaux modulés et vérifier leur spectre]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-4-generer-des-signaux-modules-multiplexage/ex2-un-multiplex-de-plusieurs-porteuses-data-03|Exercice 2 — Un multiplex de plusieurs porteuses (data\_03)]]

