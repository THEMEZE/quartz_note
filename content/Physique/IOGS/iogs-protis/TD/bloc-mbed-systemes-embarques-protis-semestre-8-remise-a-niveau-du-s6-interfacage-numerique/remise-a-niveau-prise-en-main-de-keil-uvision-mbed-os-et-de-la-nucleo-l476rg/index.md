---
title: "Remise à niveau — Prise en main de Keil uVision, MBED-OS et de la Nucléo L476RG"
tags:
  - td
  - bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique
---

[[physique/IOGS/iogs-protis/index|⬅ Projet Technique et Interfaçage Systèmes (ProTIS) — Systèmes embarqués MBED / STM32]]

> [!info] ℹ️ Bloc MBED — Systèmes embarqués / ProTIS, Semestre 8 (remise à niveau du S6 Interfaçage Numérique)
> Séance 1


<a href="/pdfs/td01_Protis_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td01_Protis_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td01_Protis_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td01_Protis_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

> [!question]- 🪝 Accroche
> **Du code à la LED en une séance**
>
> *Durée de l'introduction : 5 min*
>
> *Au début de la séance vous ne savez pas faire clignoter une LED ; à la fin vous réglez sa luminosité avec un potentiomètre et vous la pilotez par interruption. Quelles briques faut-il ?*
>
> **Sept briques suffisent** : sortie numérique, entrée numérique, interruption externe, PWM, entrée analogique, Ticker, et la structure initialisation + boucle infinie. Tout le reste du module les combine.

> [!abstract]- 🧠 À savoir avant
> **Notions de C/C++**
>
> Variables, types (\texttt{int} contre \texttt{float}), fonctions, \texttt{printf} : fiche de remise à niveau du S6.
>
> **Électronique de base**
>
> Loi d'Ohm, LED et résistance de protection, tension $3{,}3$ V logique.

> [!info]- 🎯 Ce que tu sauras faire
> **Faire fonctionner la chaîne complète**
>
> Ouvrir, compiler, téléverser, observer sur la carte et la console.
>
> **Maîtriser les 7 briques MBED**
>
> \texttt{DigitalOut}, \texttt{DigitalIn}, \texttt{InterruptIn}, \texttt{PwmOut}, \texttt{AnalogIn}, \texttt{Ticker}, \texttt{printf}.
>
> **Diagnostiquer**
>
> Appliquer la méthode de débogage couche par couche.

> [!tip]- 📖 Rappel de cours
> **Structure type d'un programme embarqué**
>
> Déclarations hors fonction $\to$ routines d'interruption courtes $\to$ \texttt{main} : initialisation puis boucle infinie (acquisition, traitement, commande).
>
> **Choisir entre scrutation et interruption**
>
> Scrutation : simple, réactivité liée à la boucle. Interruption : réaction en quelques µs, routine très courte, variables partagées \texttt{volatile}.
>
> **Valeurs à retenir**
>
> ADC $12$ bits : quantum $3{,}3/4096\approx0{,}81$ mV ; PWM : valeur moyenne $=RC\times3{,}3$ V ; $R_{LED}>(V_{DD}-V_F)/I_{F\max}$.


## Exercices

- [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex1-comprendre-la-chaine-de-developpement-la-carte-nucleo-l476rg-et-son-brochage|Exercice 1 — Comprendre la chaîne de développement, la carte Nucléo L476RG et son brochage]]
- [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex2-tester-un-premier-programme-projet-keil-uvision-compilation-et-televersement-blinky|Exercice 2 — Tester un premier programme : projet Keil uVision, compilation et téléversement (Blinky)]]
- [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex3-piloter-des-sorties-numeriques-led-et-resistance-de-protection|Exercice 3 — Piloter des sorties numériques : LED et résistance de protection]]
- [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex4-acquerir-des-donnees-numeriques-boutons-poussoirs|Exercice 4 — Acquérir des données numériques : boutons-poussoirs]]
- [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex5-interruptions-sur-evenements-externes-scrutation-contre-interruption|Exercice 5 — Interruptions sur événements externes : scrutation contre interruption]]
- [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex6-sorties-modulees-en-largeur-d-impulsion-pwm-variation-de-luminosite-d-une-led|Exercice 6 — Sorties modulées en largeur d'impulsion (PWM) : variation de luminosité d'une LED]]
- [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex7-acquerir-des-donnees-analogiques-potentiometre-et-convertisseur-analogique-numerique|Exercice 7 — Acquérir des données analogiques : potentiomètre et convertisseur analogique-numérique]]
- [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex8-interruptions-sur-evenements-internes-le-texttt-ticker|Exercice 8 — Interruptions sur événements internes : le \texttt{Ticker}]]
- [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex9-application-integree-regler-la-luminosite-d-une-led-avec-un-potentiometre-acquisition-traitement-commande|Exercice 9 — Application intégrée : régler la luminosité d'une LED avec un potentiomètre (acquisition, traitement, commande)]]
- [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex10-que-faire-lorsqu-un-programme-ne-fonctionne-pas-methode-de-debogage-et-regles-experimentales|Exercice 10 — Que faire lorsqu'un programme ne fonctionne pas ? Méthode de débogage et règles expérimentales]]

> [!warning]- 🪤 Écueils classiques
> **Câbler avant de calculer**
>
> Résistance de LED non dimensionnée, bouton non vérifié à $0$/$3{,}3$ V.
>
> **\texttt{int} à la place de \texttt{float}**
>
> La lecture analogique vaut alors $0$.
>
> **Tout traiter dans l'interruption**
>
> \texttt{printf} ou attente dans une ISR.

> [!success]- 🏁 Bilan pédagogique
> **À retenir du TP**
>
> Initialisation + boucle, 7 briques MBED, scrutation contre interruption, PWM et ADC en $[0\,;1]$, débogage méthodique.

