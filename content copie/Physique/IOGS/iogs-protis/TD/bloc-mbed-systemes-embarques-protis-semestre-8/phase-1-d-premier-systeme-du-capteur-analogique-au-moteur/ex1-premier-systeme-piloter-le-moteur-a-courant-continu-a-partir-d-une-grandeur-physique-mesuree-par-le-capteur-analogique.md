---
title: "Exercice 1 — Premier système : piloter le moteur à courant continu à partir d'une grandeur physique mesurée par le capteur analogique"
tags:
  - td
  - bloc-mbed-systemes-embarques-protis-semestre-8
---

[[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-d-premier-systeme-du-capteur-analogique-au-moteur/index|⬅ Retour]] · <a href="/pdfs/td05_Protis_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td05_Protis_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td05_Protis_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td05_Protis_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 1. Premier système : piloter le moteur à courant continu à partir d'une grandeur physique mesurée par le capteur analogique

*⭐ Indispensable · Difficulté ●●●●○ · ⏱ 150 min · Type : Intégration, documentation et validation d'un système complet*

À partir du capteur analogique tiré au hasard, on doit piloter le moteur
à courant continu des exercices précédents en fonction d'une grandeur
physique issue de ce capteur (position angulaire, température,
distance...). Il faut décrire le fonctionnement du système par une
description fonctionnelle et un cas d'utilisation, documenter le code,
rédiger le protocole de test validant le système et analyser
brièvement les résultats.

> [!question]- 🪝 Accroche
> **Du capteur à l'actionneur**
>
> *Durée de l'introduction : 3 min*
>
> *Un ventilateur qui s'accélère quand la température monte, un volet qui suit la luminosité : quelles briques communes retrouve-t-on dans tous ces systèmes ?*
>
> **Un système embarqué est une chaîne** : acquisition (capteur + conversion) $\to$ traitement (loi de commande) $\to$ restitution (actionneur). Chaque brique a été testée seule ; le travail est de les assembler, de définir la loi qui les relie et de **spécifier le comportement attendu avant de coder**.


> [!abstract]- 🧠 À savoir avant
> **Acquisition moyennée du capteur**
>
> Exercice « capteur analogique, moyenne sur $N$ points » : loi
> $V=f(G)$ et choix de $N$.
>
> **Pilotage du moteur**
>
> Exercice « moteur à courant continu » (ou, si le bandeau a été
> attribué, adaptation de la loi à un autre actionneur) : vitesse par
> PWM, sens par bouton.


> [!info]- 🎯 Ce que tu sauras faire
> **Spécifier avant de coder**
>
> Écrire la description fonctionnelle (entrées, sorties, fonctions)
> et un cas d'utilisation (acteur, scénario, résultat attendu).
>
> **Définir une loi de commande**
>
> Relier la grandeur physique à la consigne du moteur par une loi
> explicite (linéaire, par seuils, saturée).
>
> **Valider un système complet**
>
> Écrire et exécuter un protocole de test couvrant les cas nominaux
> et les cas limites.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Évaluer la démarche autant que le résultat**
>
> Les capteurs étant différents d'un binôme à l'autre, comparer les
> livrables à leur propre spécification et non à un résultat unique ;
> l'exercice est le premier livrable évalué de la phase.
>
> **Cohérence des alimentations et des niveaux**
>
> Vérifier, avant la mise sous tension, que le capteur ne délivre pas
> plus de $3{,}3$ V sur l'entrée de la Nucléo et que le moteur est
> alimenté par une source limitée en courant.


> [!tip]- 📖 Rappel de cours
> **Exemples de lois de commande**
>
> \begin{center}
> \begin{tabular}{lll}
> \hline
> Capteur & Grandeur $G$ & Loi proposée \\
> \hline
> Potentiomètre & angle $\theta$ & vitesse $\propto\theta$ \\
> Température & $T$ & vitesse croissante au-dessus d'un seuil $T_0$ \\
> Distance & $d$ & vitesse décroissante quand l'objet s'approche, arrêt sous $d_{\min}$ \\
> Luminosité & $E$ & sens selon que $E$ est au-dessus ou en dessous d'un seuil \\
> \hline
> \end{tabular}
> \end{center}
> Dans tous les cas, définir : domaine d'entrée valide
> $[G_{\min};G_{\max}]$, rapport cyclique $\alpha\in[0;1]$ et
> comportement hors domaine.
>
> **Description fonctionnelle**
>
> \begin{verbatim}
> Fonction principale : faire varier la vitesse du moteur selon G.
>   FP1  Mesurer G         (capteur + ADC + moyenne sur N points)
>   FP2  Calculer alpha    (loi de commande, saturation)
>   FP3  Commander moteur  (PWM1/PWM2 + pont en H)
>   FS1  Choisir le sens   (bouton de la Nucleo)
>   FS2  Afficher G et alpha (console serie)
> Contraintes : Te = ..., N = ..., alimentation moteur <= 12 V,
>               entree analogique 0 - 3,3 V.
> \end{verbatim}
>
> **Cas d'utilisation (modèle à compléter)**
>
> \begin{verbatim}
> Acteur        : utilisateur (modifie la grandeur physique, appuie sur le bouton)
> Prerequis     : systeme alimente, moteur branche, capteur dans sa plage
> Scenario nominal :
>   1. L'utilisateur fait varier G de G_min a G_max.
>   2. Le systeme mesure G toutes les ... ms (moyenne sur N points).
>   3. Le systeme calcule alpha = f(G) et met a jour la PWM.
>   4. Le moteur accelere / ralentit en consequence.
>   5. L'utilisateur appuie sur le bouton : le sens s'inverse.
> Scenarios alternatifs : G hors plage (capteur debranche), appui
>   pendant la rotation rapide, G qui varie plus vite que la mesure.
> Resultat attendu : vitesse proportionnelle a ...
> \end{verbatim}
>
> **Structure de code conseillée**
>
> \begin{verbatim}
> Ticker (Te)    : lecture ADC + somme sur N points (ISR courte)
> main (boucle)  : si mesure prete -> calcule G, alpha ; met a jour PWM ;
>                  affiche
> InterruptIn BP : inverse le sens (ISR courte, anti-rebond si besoin)
> Fonctions      : lire_capteur(), loi_commande(G), appliquer_pwm(alpha, sens)
> \end{verbatim}
> Séparer le calcul (\texttt{loi\_commande}, fonction pure, testable
> sans matériel) de l'écriture sur les broches.


**q1.** Décrire le fonctionnement du système par une description
fonctionnelle et un cas d'utilisation.

> [!tip]- 💡 Coup de pouce
> Entrées, sorties, fonctions, contraintes ; puis le scénario
> nominal pas à pas, et au moins deux scénarios alternatifs.


> [!success]- ✅ Correction
> Description fonctionnelle (FP/FS) et cas d'utilisation renseignés pour le capteur attribué.


> [!example]- 📝 Solution détaillée
> **Éléments attendus**
>
> Compléter les modèles du cours avec les valeurs propres au
> capteur : plage de $G$, fréquence d'échantillonnage, $N$, loi
> $\alpha=f(G)$, comportement hors plage.


**q2.** Écrire le programme, le documenter (en-tête, commentaires) et
mesurer à l'oscilloscope la durée de la routine d'acquisition.

> [!tip]- 💡 Coup de pouce
> Reprendre le marqueur \texttt{S2} des exercices précédents.


> [!success]- ✅ Correction
> Programme structuré en Ticker, boucle, ISR bouton ; durée de routine ≪ T_e.


> [!example]- 📝 Solution détaillée
> **Critère**
>
> La durée mesurée de la routine d'échantillonnage doit rester très
> inférieure à $T_e$ (par exemple moins de $10\,\%$) : sinon, déplacer
> des calculs ou l'affichage dans la boucle principale.


**q3.** Rédiger le protocole de test validant le système et une analyse
succincte des résultats.

> [!tip]- 💡 Coup de pouce
> Pour chaque test : condition initiale, action, résultat attendu,
> résultat observé, verdict.


> [!success]- ✅ Correction
> Tableau de tests : nominal, bornes, hors plage, changement de sens.


> [!example]- 📝 Solution détaillée
> **Modèle de tableau de tests**
>
> \begin{center}
> \begin{tabular}{llll}
> \hline
> Test & Action & Attendu & Observé \\
> \hline
> T1 nominal & $G$ de $G_{\min}$ à $G_{\max}$ & $\alpha$ suit la loi & \\
> T2 bornes & $G=G_{\min}$, $G=G_{\max}$ & arrêt / pleine vitesse & \\
> T3 hors plage & capteur débranché & $\alpha$ saturé, pas d'emballement & \\
> T4 sens & appui bouton en rotation & sens inversé sans défaut & \\
> T5 temps & échelon sur $G$ & temps de réaction $<\dots$ ms & \\
> \hline
> \end{tabular}
> \end{center}


> [!note]- 🔗 Liens avec d'autres disciplines
> **Ingénierie système**
>
> Cahier des charges $\to$ description fonctionnelle $\to$ conception
> $\to$ tests de validation : le protocole de test est écrit à partir
> du cahier des charges, pas à partir du code.
>
> **Automatique**
>
> Distinction entre commande en boucle ouverte (ici) et en boucle
> fermée (avec l'encodeur) ; notions de précision, rapidité, stabilité.


> [!warning]- 🪤 Écueils classiques
> **Coder avant d'avoir spécifié**
>
> Absence de loi explicite, comportement hors plage non prévu,
> fonctions mélangeant mesure, calcul et commande : le code devient
> intestable.
>
> **Test uniquement du cas nominal**
>
> Les défauts apparaissent aux bornes : capteur débranché, valeur
> saturée, changement de sens à pleine vitesse.
>
> **Documentation du code oubliée**
>
> En-tête incomplet (brochage, rôle, carte testée) ou fichier sans
> commentaires : à refuser dès cette séance.
>
> **Boucle principale bloquée**
>
> \texttt{wait} de longue durée dans \texttt{main} qui retarde la mise
> à jour de la PWM ; privilégier les interruptions et les drapeaux.


> [!tip]- 🎙️ Conseils d'animation
> **Faire présenter la loi avant le code**
>
> Demander à chaque binôme de dessiner la courbe $\alpha=f(G)$ au
> tableau avant de les laisser coder.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Un système se spécifie (description fonctionnelle, cas
> d'utilisation), se code en séparant acquisition, loi et commande,
> et se valide par un protocole couvrant cas nominaux et cas limites.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-b-traitement-du-signal-embarque-moyenne-glissante-capteur-analogique/ex2-capteur-analogique-acquisition-a-intervalle-regulier-avec-moyennage-sur-n-points|Exercice 2 — Capteur analogique : acquisition à intervalle régulier avec moyennage sur $N$ points]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex6-sorties-modulees-en-largeur-d-impulsion-pwm-variation-de-luminosite-d-une-led|Exercice 6 — Sorties modulées en largeur d'impulsion (PWM) : variation de luminosité d'une LED]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex9-application-integree-regler-la-luminosite-d-une-led-avec-un-potentiometre-acquisition-traitement-commande|Exercice 9 — Application intégrée : régler la luminosité d'une LED avec un potentiomètre (acquisition, traitement, commande)]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-c-pilotage-d-un-composant-de-puissance-moteur-a-courant-continu-ou-bandeau-de-leds-rgb/ex1-pilotage-en-vitesse-d-un-moteur-a-courant-continu-par-pont-en-h-pololu-4843-encodeur-en-quadrature|Exercice 1 — Pilotage en vitesse d'un moteur à courant continu par pont en H (Pololu 4843, encodeur en quadrature)]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-c-pilotage-d-un-composant-de-puissance-moteur-a-courant-continu-ou-bandeau-de-leds-rgb/ex2-pilotage-d-un-bandeau-de-leds-rgb-12-v-par-transistors-mosfet-irl540-et-pwm|Exercice 2 — Pilotage d'un bandeau de LEDs RGB 12 V par transistors MOSFET IRL540 et PWM]]

