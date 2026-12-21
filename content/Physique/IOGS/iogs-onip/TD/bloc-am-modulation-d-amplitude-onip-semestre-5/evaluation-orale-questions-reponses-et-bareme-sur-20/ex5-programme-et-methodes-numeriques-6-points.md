---
title: "Exercice 5 — Programme et méthodes numériques (6 points)"
tags:
  - td
  - bloc-am-modulation-d-amplitude-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/index|⬅ Retour]] · <a href="/pdfs/bloc_am_oral_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_am_oral_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_am_oral_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_am_oral_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 5. Programme et méthodes numériques (6 points)

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 8 · Type : évaluation orale de projet*

Questions sur **le code des élèves** (total 6 points) : lecture, décodage, FFT, démodulation, génération.

> [!question]- 🪝 Accroche
> **Lire son propre code**
>
> *Durée de l'introduction : 1 min*
>
> *Que contient ce tableau, avec quel type et quelle unité ?*
>
> **En FFT, tout dépend de $N$ et de $f_e$.**


> [!abstract]- 🧠 À savoir avant
> **Numpy**
>
> \texttt{np.fft}, \texttt{frombuffer}, \texttt{genfromtxt}.


> [!info]- 🎯 Ce que tu sauras faire
> **Expliquer et modifier**
>
> Retrouver, expliquer et transformer une ligne.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Modification en direct**
>
> Faire travailler sur une copie.


**PR1.** [N1, 1 pt] Comment lisez-vous \texttt{data\_01.csv} ? Comment obtenez-vous $f_e$ ?

> [!tip]- 💡 Coup de pouce
> Regarder la fin du fichier.


> [!success]- ✅ Correction
> Ignorer en-tête et pied de page ; $f_e=1/$\texttt{np.mean(np.diff(t))}$=25$ kHz.


> [!example]- 📝 Solution détaillée
> **Solutions valables**
>
> \texttt{genfromtxt} avec \texttt{skip\_header=3, max\_rows=4000}, \texttt{pandas.read\_csv} puis suppression des lignes invalides, ou lecture ligne à ligne.
>
> **Piège**
>
> Utiliser la colonne d'index comme temps.
>
> **Notation**
>
> 0,5 : lecture ; 0,5 : fréquence d'échantillonnage.


**PR2.** [N1, 1 pt] Comment décodez-vous le Base64 ? Pourquoi int16 ?

> [!tip]- 💡 Coup de pouce
> Que représente chaque paire d'octets ?


> [!success]- ✅ Correction
> \texttt{np.frombuffer(base64.b64decode(data), np.int16)} : échantillons signés sur 16 bits.


> [!example]- 📝 Solution détaillée
> **Détail**
>
> Base64 code 3 octets sur 4 caractères ; chaque échantillon occupe 2 octets, petit-boutiste.
>
> **Effet d'un mauvais type**
>
> \texttt{int8} : deux fois trop d'échantillons ; \texttt{uint16} : valeurs de 0 à 65535 ; gros-boutiste \texttt{>i2} : bruit.
>
> **Notation**
>
> 0,5 : principe ; 0,5 : justification du type.


**PR3.** [N2, 1,5 pt] Expliquer le calcul du spectre : \texttt{fft}, \texttt{fftfreq}, \texttt{fftshift}, normalisation. Quelle est la résolution ?

> [!tip]- 💡 Coup de pouce
> Quelle hauteur attend-on pour la porteuse, en volts ?


> [!success]- ✅ Correction
> $f_k=kf_e/N$, $\Delta f=f_e/N=1/T$ ; amplitude $=2|S_k|/N$ pour $f>0$.


> [!example]- 📝 Solution détaillée
> **Détail**
>
> La FFT (algorithme en $O(N\log N)$) calcule $S_k=\sum_n s_ne^{-2i\pi kn/N}$. \texttt{fftshift} ne fait que réordonner pour centrer $f=0$ : à appliquer au spectre **et** à l'axe.
>
> **Vérification**
>
> Sur \texttt{data\_01}, $|S|=995$ à 2000 Hz, soit $0{,}498$ V après $2/N$.
>
> **Piège**
>
> La composante continue ne se multiplie pas par 2.
>
> **Notation**
>
> 0,5 : axe des fréquences ; 0,5 : fftshift ; 0,5 : normalisation ou résolution.


**PR4.** [N2, 1 pt] Montrer la démodulation. Comment est réalisé le passe-bas ? Quelle coupure ?

> [!tip]- 💡 Coup de pouce
> Que reste-t-il si on enlève le filtre ?


> [!success]- ✅ Correction
> Produit par $2\sin(2\pi f_pt)$ puis passe-bas (RIF, Butterworth ou masque en fréquence), coupure justifiée.


> [!example]- 📝 Solution détaillée
> **Détail**
>
> Coupure de l'ordre de 1 à 1,5 kHz. Un masque « porte » dans la FFT est accepté s'il est symétrique (fréquences positives et négatives) ; il crée des oscillations de Gibbs.
>
> **Piège**
>
> Masquer seulement les fréquences positives : \texttt{ifft} renvoie un signal complexe.
>
> **Notation**
>
> 0,5 : produit ; 0,5 : filtre et coupure.


**PR5.** [N3, 0,5 pt] Comment générez-vous un signal modulé pour tester votre code ?

> [!tip]- 💡 Coup de pouce
> \texttt{linspace} et \texttt{arange} donnent-ils le même pas ?


> [!success]- ✅ Correction
> \texttt{t = np.arange(N)/fe} ; fonction avec paramètres ; spectre comparé à la théorie.


> [!example]- 📝 Solution détaillée
> **Piège**
>
> \texttt{np.linspace(0, T, N)} a un pas $T/(N-1)$ : ajouter \texttt{endpoint=False}.
>
> **Notation**
>
> 0,5 si le test compare aux raies prévues.


**PR6.** [N3, 1 pt] Épreuve en direct : prévoir puis exécuter.

> [!tip]- 💡 Coup de pouce
> La prévision se fait **avant**.


> [!success]- ✅ Correction
> Modification réussie et interprétée.


> [!example]- 📝 Solution détaillée
> **a) Remplacer sin par cos en démodulation de data\_01**
>
> La raie à 400 Hz (avec le facteur 2) passe d'environ $0{,}23$ V à $0{,}10$ V : la phase de la porteuse reçue n'est pas nulle.
>
> **b) Oublier d=Te dans fftfreq**
>
> L'axe va de $-0{,}5$ à $0{,}5$ : la porteuse est à $0{,}08=2000/25000$.
>
> **c) Jouer data\_02 démodulé à 44,1 kHz**
>
> Son plus aigu et plus court (facteur 1,84).
>
> **d) Mettre m = 1,5 dans le signal généré**
>
> L'enveloppe change de signe ; chaque raie latérale vaut 0,75 fois la porteuse.
>
> **Notation**
>
> 0,5 : modification ; 0,5 : interprétation.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Traitement du signal**
>
> Échantillonnage, filtrage, analyse spectrale.


> [!warning]- 🪤 Écueils classiques
> **Pied de page du CSV**
>
> \texttt{np.genfromtxt(..., skip\_header=3)} échoue sur \texttt{data\_01.csv} à cause des lignes \texttt{CH2 OFF}.
>
> **Base64 incomplet**
>
> \texttt{data\_03.txt} n'a pas son remplissage « = » ; \texttt{data\_02\_fr.txt} a un nombre impair d'octets.
>
> **Temps arrondi**
>
> Dans \texttt{data\_03.csv}, les instants sont arrondis à la microseconde : \texttt{1/(t[1]-t[0])} donne $166{,}7$ kHz au lieu de $160$.
>
> **Nom de colonne trompeur**
>
> « Volt(V) » contient des entiers 16 bits dans \texttt{data\_03.csv}, pas des volts.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Axe des fréquences : \texttt{np.fft.fftfreq(N, d=Te)}.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex1-guide-de-l-examinateur-deroule-grille-sur-20-aide-memoire-des-valeurs|Exercice 1 — Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex2-grille-de-notation-par-niveau-sur-20|Exercice 2 — Grille de notation par niveau (sur 20)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex3-retours-et-echanges-5-minutes-deroule-phrases-pretes-cas-particuliers|Exercice 3 — Retours et échanges (5 minutes) : déroulé, phrases prêtes, cas particuliers]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex4-physique-et-mathematiques-de-la-modulation-d-amplitude-5-points|Exercice 4 — Physique et mathématiques de la modulation d'amplitude (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex6-graphiques-points-de-controle-et-questions-4-points|Exercice 6 — Graphiques : points de contrôle et questions (4 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex7-projet-presentation-resultats-critique-et-ameliorations-5-points|Exercice 7 — Projet : présentation, résultats, critique et améliorations (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex8-questions-de-niveau-ens-x-bonus-hors-bareme|Exercice 8 — Questions de niveau ENS / X (bonus, hors barème)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/etape-2-spectre-d-un-signal-module-en-amplitude/ex1-spectre-d-un-signal-module-en-amplitude-et-indice-de-modulation|Exercice 1 — Spectre d'un signal modulé en amplitude et indice de modulation]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-3-demodulation-d-un-signal-sonore/ex1-demoduler-un-signal-sonore-data-02-produit-filtrage-et-probleme-de-phase|Exercice 1 — Démoduler un signal sonore (data\_02) : produit, filtrage et problème de phase]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-4-generer-des-signaux-modules-multiplexage/ex1-generer-des-signaux-modules-et-verifier-leur-spectre|Exercice 1 — Générer des signaux modulés et vérifier leur spectre]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-4-generer-des-signaux-modules-multiplexage/ex2-un-multiplex-de-plusieurs-porteuses-data-03|Exercice 2 — Un multiplex de plusieurs porteuses (data\_03)]]

