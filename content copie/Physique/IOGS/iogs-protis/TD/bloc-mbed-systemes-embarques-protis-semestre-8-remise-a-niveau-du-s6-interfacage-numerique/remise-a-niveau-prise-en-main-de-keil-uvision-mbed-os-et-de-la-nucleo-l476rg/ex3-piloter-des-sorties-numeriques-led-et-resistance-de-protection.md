---
title: "Exercice 3 — Piloter des sorties numériques : LED et résistance de protection"
tags:
  - td
  - bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique
---

[[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/index|⬅ Retour]] · <a href="/pdfs/td01_Protis_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td01_Protis_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td01_Protis_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td01_Protis_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 3. Piloter des sorties numériques : LED et résistance de protection *(facultatif)*

*⭐ Indispensable · Difficulté ●●○○○ · ⏱ 45 min · Type : Câblage et programmation*

Câbler deux LEDs rouges sur les sorties \texttt{D10} (\texttt{PB\_6}) et
\texttt{D11}, dimensionner leur résistance de protection et réaliser un
programme qui les allume de manière complémentaire chaque seconde.

> [!question]- 🪝 Accroche
> **Une LED sans résistance ?**
>
> *Durée de l'introduction : 3 min*
>
> *Une LED branchée directement entre une broche à $3{,}3$ V et la masse : que se passe-t-il ?*
>
> **Une LED n'est pas limitée en courant par elle-même** : au-delà de sa tension de seuil $V_F$ le courant croît très vite. La résistance de protection impose le courant : $R=(V_{DD}-V_F)/I_F$.


> [!abstract]- 🧠 À savoir avant
> **Loi d'Ohm et tension de seuil d'une LED**
>
> Documentation technique de la LED : $V_F$ et $I_{F\max}$.


> [!info]- 🎯 Ce que tu sauras faire
> **Dimensionner une résistance de protection**
>
> Appliquer $R_{LED}>(V_{DD}-V_F)/I_{F\max}$ avec $V_{DD}=3{,}3$ V.
>
> **Configurer une broche en sortie**
>
> Déclarer un \texttt{DigitalOut} et lui affecter 0 ou 1.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Vérifier le câblage avant mise sous tension**
>
> Contrôler le sens de la LED et la présence de la résistance avant de brancher la carte. Les broches de la Nucléo n'acceptent que de faibles courants : vérifier la limite par broche dans la documentation du STM32L476.


> [!tip]- 📖 Rappel de cours
> **Nom d'une broche**
>
> Format \texttt{PX\_N} : \texttt{X} port (A, B...), \texttt{N} numéro de la broche. \texttt{D10} correspond à \texttt{PB\_6}. Toute broche est utilisable en entrée ou sortie numérique (0 ou 1, ou \texttt{HIGH}/\texttt{LOW}).
>
> **Dimensionnement**
>
> $$R_{LED}>\frac{V_{DD}-V_F}{I_{F\max}}$$
> Exemple : LED rouge, $V_F\approx2$ V, $I_F=10$ mA :
> $R>(3{,}3-2)/0{,}010=130\ \Omega$ ; on choisit $220\ \Omega$, ce qui donne
> $I=(3{,}3-2)/220\approx5{,}9$ mA (valeurs à confirmer dans la
> documentation de la LED utilisée).
>
> **Programmation**
>
> \begin{verbatim}
> DigitalOut led1(PB_6);       // declaration hors de toute fonction
> DigitalOut led2(PB_7);       // exemple pour la 2e LED (a adapter a D11)
>
> led1 = 1;                    // etat haut
> led2 = 0;                    // etat bas
> \end{verbatim}


**q1.** Calculer la résistance de protection pour la LED fournie.

> [!tip]- 💡 Coup de pouce
> Relever $V_F$ et $I_{F\max}$ dans la documentation.


> [!success]- ✅ Correction
> R > (3,3 − V_F) / I_Fmax ; valeur normalisée supérieure.


> [!example]- 📝 Solution détaillée
> **Calcul**
>
> Voir l'exemple : $R>130\ \Omega$ pour une LED rouge à $10$ mA ; $220\ \Omega$ convient.


**q2.** Réaliser le programme allumant deux LEDs de façon complémentaire chaque seconde.

> [!tip]- 💡 Coup de pouce
> Initialiser une LED à 1 et l'autre à 0, puis inverser les deux à chaque tour de boucle.


> [!success]- ✅ Correction
> Voir le programme demandé.


> [!example]- 📝 Solution détaillée
> **Programme**
>
> Les deux sorties sont inversées au même instant, après une attente de $1$ s ; l'une est allumée quand l'autre est éteinte.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Électronique**
>
> Une diode conduit au-delà de sa tension de seuil et se comporte alors comme une source de tension quasi constante $V_F$ : c'est la résistance qui fixe le courant.


> [!warning]- 🪤 Écueils classiques
> **Pas de résistance de protection**
>
> Risque de détruire la LED ou la broche.
>
> **LED inversée**
>
> Une LED est polarisée : l'anode côté résistance/broche, la cathode à la masse.


> [!tip]- 🎙️ Conseils d'animation
> **Faire calculer avant de câbler**
>
> Chaque binôme calcule $R$ pour sa LED à partir de la documentation.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Une broche se déclare avec \texttt{DigitalOut} et se pilote par 0/1 ; une LED se protège par $R>(V_{DD}-V_F)/I_{F\max}$.

