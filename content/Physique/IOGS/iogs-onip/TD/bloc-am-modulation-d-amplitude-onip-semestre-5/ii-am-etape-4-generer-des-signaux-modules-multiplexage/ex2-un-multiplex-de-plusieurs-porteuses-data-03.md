---
title: "Exercice 2 — Un multiplex de plusieurs porteuses (data\\_03)"
tags:
  - td
  - bloc-am-modulation-d-amplitude-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-4-generer-des-signaux-modules-multiplexage/index|⬅ Retour]] · <a href="/pdfs/bloc_am_td04_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_am_td04_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_am_td04_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_am_td04_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 2. Un multiplex de plusieurs porteuses (data\_03)

*Difficulté ●●●●○ · ⏱ 90 min · Type : traitement de données instrumentales*

\texttt{data\_03.csv} contient plusieurs signaux modulés en amplitude par des porteuses différentes, échantillonnés à $160$ kHz et transmis simultanément sur le même canal (multiplexage fréquentiel). Identifier les porteuses, démoduler chaque canal et décrire les messages.

> [!question]- 🪝 Accroche
> **Trois radios sur un seul fil**
>
> *Durée de l'introduction : 4 min*
>
> *Un seul câble transporte trois messages. Comment les retrouver sans qu'ils se mélangent ?*
>
> **Chacun est translaté vers sa propre bande de fréquences.** Un filtrage (ici implicite dans le passe-bas après démodulation) sélectionne le canal voulu parmi les autres.


> [!abstract]- 🧠 À savoir avant
> **Démodulation cohérente**
>
> TD03.


> [!info]- 🎯 Ce que tu sauras faire
> **Repérer les canaux**
>
> Trouver les bandes occupées et les porteuses supprimées.
>
> **Séparer sans diaphonie**
>
> Choisir fréquences de coupure et de sous-échantillonnage cohérentes.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Données à connaître**
>
> \texttt{data\_03.txt} est le **début** ($0{,}297$ s, vérifié échantillon par échantillon) du CSV de $2$ s ; les messages sont non stationnaires et je ne peux pas les écouter : seuls les tons dominants mesurés sont donnés. La colonne \texttt{Volt(V)} contient des **entiers** (échantillons int16) : l'étiquette est trompeuse.


> [!tip]- 📖 Rappel de cours
> **Multiplexage fréquentiel (FDM)**
>
> Chaque message occupe une bande autour de sa porteuse ; il n'y a pas de recouvrement si l'espacement des porteuses dépasse la largeur d'une bande : ici $12$ kHz d'espacement pour $\sim3$ kHz de bande utile.
>
> **Choix de $f_e$**
>
> Avec $f_{\max}\approx36$ kHz $+$ demi-bande, $f_e=160$ kHz $>2\times38$ kHz respecte Shannon avec large marge.


> [!note]- 🧮 Outils mathématiques
> **Linéarité**
>
> Le multiplex est une somme $s=\sum_k m_k(t)\cos(\omega_kt+\theta_k)$. Démoduler à $\omega_j$ donne $m_j/2$ plus des termes à $\omega_k\pm\omega_j$ ($\ge12$ kHz) éliminés par le passe-bas, tant que les bandes ne se recouvrent pas.


**Q1.** Charger \texttt{data\_03.csv} et \texttt{data\_03.txt}. Quelle relation entre les deux ?

> [!tip]- 💡 Coup de pouce
> Décoder le texte (attention au padding) et comparer au début du CSV avec \texttt{np.array\_equal}.


> [!success]- ✅ Correction
> Le TXT donne $47\,552$ échantillons identiques aux $47\,552$ premiers du CSV ($320\,000$ points, $2$ s).


> [!example]- 📝 Solution détaillée
> **Conséquence**
>
> On travaille sur le CSV, plus long et donc de meilleure résolution fréquentielle ($0{,}5$ Hz contre $3{,}4$ Hz). Le fichier TXT seul ne contient que $0{,}297$ s de signal.


**Q2.** Combien de canaux, autour de quelles fréquences ?

> [!tip]- 💡 Coup de pouce
> Calculer la part d'énergie par bande de $1$ kHz ; il n'y a pas de raie de porteuse.


> [!success]- ✅ Correction
> Trois canaux centrés à $12$, $24$ et $36$ kHz.


> [!example]- 📝 Solution détaillée
> **Résultats**
>
> Bandes d'énergie notable : $11$–$13$ kHz, $22$–$26$ kHz, $35$–$37$ kHz. Centres par symétrie : $12\,000{,}00$, $24\,000{,}00$, $36\,000{,}00$ Hz (corrélations miroir $1{,}000$, $0{,}999$, $1{,}000$).


**Q3.** Démoduler chaque canal, écrire un WAV par canal et lister les tons dominants.

> [!tip]- 💡 Coup de pouce
> Appliquer \texttt{coherent\_demodulation} avec coupure $1{,}5$ kHz, puis décimer par $10$.


> [!success]- ✅ Correction
> Voir le tableau d'interprétation physique ci-dessus.


> [!example]- 📝 Solution détaillée
> **Réserve**
>
> Les tons dominants sont des **mesures** ; ni la nature des messages (notes, parole) ni leur succession ne sont établies par la seule FFT globale. Proposer un spectrogramme pour la suite.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Télécommunications**
>
> FDM : radiodiffusion, télévision par câble, ADSL (OFDM).
>
> **Optique**
>
> Le multiplexage en longueur d'onde (WDM) des fibres optiques applique le même principe à des porteuses optiques.


> [!warning]- 🪤 Écueils classiques
> **Chercher les porteuses sur le spectre**
>
> Il n'y a pas de raie : les porteuses sont supprimées ; on les trouve par la symétrie.
>
> **Écrire un WAV à $160$ kHz**
>
> Beaucoup de lecteurs refusent cette fréquence : on sous-échantillonne à $16$ kHz après filtre anti-repliement.


> [!tip]- 🎙️ Conseils d'animation
> **Exercice facultatif**
>
> Réservé aux binômes en avance ; à traiter après le TD03. Le spectrogramme (\texttt{plt.specgram}) est un bon prolongement.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Un multiplexage fréquentiel se démultiplexe par démodulation à la porteuse de chaque canal suivie d'un passe-bas ; l'écart des porteuses et la largeur des messages déterminent la diaphonie.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/etape-2-spectre-d-un-signal-module-en-amplitude/ex1-spectre-d-un-signal-module-en-amplitude-et-indice-de-modulation|Exercice 1 — Spectre d'un signal modulé en amplitude et indice de modulation]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-3-demodulation-d-un-signal-sonore/ex1-demoduler-un-signal-sonore-data-02-produit-filtrage-et-probleme-de-phase|Exercice 1 — Démoduler un signal sonore (data\_02) : produit, filtrage et problème de phase]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-4-generer-des-signaux-modules-multiplexage/ex1-generer-des-signaux-modules-et-verifier-leur-spectre|Exercice 1 — Générer des signaux modulés et vérifier leur spectre]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex1-guide-de-l-examinateur-deroule-grille-sur-20-aide-memoire-des-valeurs|Exercice 1 — Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex2-grille-de-notation-par-niveau-sur-20|Exercice 2 — Grille de notation par niveau (sur 20)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex3-retours-et-echanges-5-minutes-deroule-phrases-pretes-cas-particuliers|Exercice 3 — Retours et échanges (5 minutes) : déroulé, phrases prêtes, cas particuliers]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex4-physique-et-mathematiques-de-la-modulation-d-amplitude-5-points|Exercice 4 — Physique et mathématiques de la modulation d'amplitude (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex5-programme-et-methodes-numeriques-6-points|Exercice 5 — Programme et méthodes numériques (6 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex6-graphiques-points-de-controle-et-questions-4-points|Exercice 6 — Graphiques : points de contrôle et questions (4 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex7-projet-presentation-resultats-critique-et-ameliorations-5-points|Exercice 7 — Projet : présentation, résultats, critique et améliorations (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex8-questions-de-niveau-ens-x-bonus-hors-bareme|Exercice 8 — Questions de niveau ENS / X (bonus, hors barème)]]

