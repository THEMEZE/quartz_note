---
title: "Exercice 1 — Comprendre la chaîne de développement, la carte Nucléo L476RG et son brochage"
tags:
  - td
  - bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique
---

[[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/index|⬅ Retour]] · <a href="/pdfs/td01_Protis_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td01_Protis_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td01_Protis_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td01_Protis_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 1. Comprendre la chaîne de développement, la carte Nucléo L476RG et son brochage *(facultatif)*

*⭐ Indispensable · Difficulté ●○○○○ · ⏱ 30 min · Type : Culture technique et lecture de documentation*

Avant de programmer, il faut savoir qui fait quoi : l'IDE Keil uVision, le
compilateur, la bibliothèque Mbed OS, le programmateur ST-LINK intégré, le
microcontrôleur STM32L476RG et ses broches. On apprend aussi à faire la
correspondance entre le nom « Arduino » d'une broche (\texttt{D13},
\texttt{A0}...) et son nom physique (\texttt{PA\_5}, \texttt{PA\_0}...).

> [!question]- 🪝 Accroche
> **Du clavier à la LED**
>
> *Durée de l'introduction : 3 min*
>
> *Entre la touche que vous tapez dans l'éditeur et la LED qui s'allume, combien d'étapes et d'objets interviennent ?*
>
> **Une chaîne complète** relie le code C/C++ au composant : éditeur et compilateur (PC) $\to$ fichier binaire $\to$ ST-LINK (USB) $\to$ microcontrôleur $\to$ broches $\to$ composants électroniques.


> [!abstract]- 🧠 À savoir avant
> **Notions de C/C++**
>
> Fiche de remise à niveau.


> [!info]- 🎯 Ce que tu sauras faire
> **Décrire la chaîne de développement**
>
> Nommer chaque élément et son rôle.
>
> **Lire un brochage**
>
> Passer de \texttt{D13} à \texttt{PA\_5}.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Fiche pédagogique adaptée d'un document de synthèse**
>
> Le contenu de ce point de cours s'inspire d'une synthèse générée par un assistant IA puis confrontée aux sujets du LEnsE. Les éléments de la carte (brochage, mémoire) sont à confirmer dans la documentation STMicroelectronics (UM1724) ; l'extension du fichier binaire dans ce module est \texttt{.bin} (voir TP).


> [!tip]- 📖 Rappel de cours
> **Chaîne de développement**
>
> \begin{verbatim}
> Keil uVision      ecriture du code C/C++ (main.cpp)
>      |
> Compilateur       code -> instructions machine (ARM Cortex-M4)
>      |
> Fichier binaire   *.bin (ici) pour le STM32
>      |
> ST-LINK (USB)     transfert (et debogage) ; la carte apparait comme un disque
>      |
> STM32L476RG       execution du programme
>      |
> Entrees/Sorties   LED, boutons, capteurs, moteurs...
> \end{verbatim}
>
> **Rôle de chaque élément**
>
> \begin{center}
> \begin{tabular}{ll}
> \hline
> Élément & Rôle \\
> \hline
> Keil µVision & écrire, compiler et déboguer \\
> Mbed OS & fournir des fonctions pour contrôler le matériel \\
> STM32L476RG & exécuter les instructions \\
> ST-LINK & programmer et déboguer la carte \\
> GPIO & communiquer avec les composants électroniques \\
> USB & alimenter et communiquer avec l'ordinateur \\
> \hline
> \end{tabular}
> \end{center}
>
> **Carte Nucléo-64 L476RG**
>
> Microcontrôleur STM32L476RG (ARM Cortex-M4), logique $3{,}3$ V, ST-LINK
> intégré, connecteurs compatibles Arduino Uno et Morpho. Les entrées ne
> doivent recevoir ni plus de $3{,}3$ V ni moins de $0$ V (un $5$ V peut les
> endommager).
>
> **Broches utiles**
>
> \begin{center}
> \begin{tabular}{lll}
> \hline
> Fonction & Arduino & STM32 \\
> \hline
> LED intégrée LD2 & D13 & \texttt{PA\_5} \\
> Bouton utilisateur B1 & -- & \texttt{PC\_13} \\
> Entrée analogique & A0, A1 & \texttt{PA\_0}, \texttt{PA\_1} \\
> Sortie PWM & D10 & \texttt{PB\_6} \\
> UART TX / RX & D1 / D0 & \texttt{PA\_2} / \texttt{PA\_3} \\
> I²C SDA / SCL & D14 / D15 & \texttt{PB\_9} / \texttt{PB\_8} \\
> \hline
> \end{tabular}
> \end{center}
> Sur la carte TUNIS, \texttt{PB\_8}/\texttt{PB\_9} servent aux voies A/B
> de l'encodeur et \texttt{PA\_5} aux sorties \texttt{S2} et à la LED.
>
> **Classes MBED principales**
>
> \begin{center}
> \begin{tabular}{ll}
> \hline
> Classe & Fonction \\
> \hline
> \texttt{DigitalOut} / \texttt{DigitalIn} & sortie / entrée numérique \\
> \texttt{AnalogIn} / \texttt{AnalogOut} & lecture / écriture analogique \\
> \texttt{PwmOut} & sortie modulée en largeur d'impulsion \\
> \texttt{InterruptIn} & interruption externe \\
> \texttt{Ticker} & événement périodique \\
> \texttt{Timer} & mesure du temps \\
> \texttt{Thread} & exécution concurrente \\
> \hline
> \end{tabular}
> \end{center}
>
> **Organisation d'un projet Mbed**
>
> \begin{verbatim}
> Mon_Projet/
>   Mon_Projet.uvprojx     fichier projet Keil
>   main.cpp               code a ecrire (le plus important)
>   mbed_config.h
>   mbed-os/               drivers, hal, platform, rtos
>   libs/
>   Objects/               fichiers objets et executable
> \end{verbatim}
> Opérations utiles dans uVision : ouvrir un projet (File, Open Project),
> compiler (F7), reconstruire tout (Rebuild), programmer (Download),
> démarrer le débogage, exécuter (F5), pas à pas (Step), point d'arrêt.
> Les intitulés varient selon la version.


**q1.** Décrire le rôle de Keil, de Mbed OS, du ST-LINK et du STM32L476RG en une phrase chacun.

> [!tip]- 💡 Coup de pouce
> Voir le tableau de rôles.


> [!success]- ✅ Correction
> Un rôle par élément.


> [!example]- 📝 Solution détaillée
> **Réponse**
>
> Keil écrit/compile/débogue ; Mbed OS offre les fonctions de contrôle du matériel ; le ST-LINK programme et débogue via USB ; le STM32 exécute le programme.


**q2.** Retrouver dans le brochage la broche de la LED LD2 et celle du bouton B1.

> [!tip]- 💡 Coup de pouce
> Table des broches utiles.


> [!success]- ✅ Correction
> PA_5 et PC_13.


> [!example]- 📝 Solution détaillée
> **Réponse**
>
> LD2 est sur \texttt{PA\_5} (D13) ; B1 sur \texttt{PC\_13}.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Informatique**
>
> Chaîne de compilation croisée, abstraction du matériel (HAL).


> [!warning]- 🪤 Écueils classiques
> **Confondre nom Arduino et nom STM32**
>
> Le code MBED accepte les deux (\texttt{D13} et \texttt{PA\_5} désignent la même broche) ; la documentation et les schémas utilisent l'un ou l'autre.
>
> **Oublier que la LD2 partage une broche**
>
> LD2 est sur \texttt{PA\_5} : elle ne peut pas servir en même temps que la sortie \texttt{S2} de la carte TUNIS.


> [!tip]- 🎙️ Conseils d'animation
> **Faire retrouver les éléments sur la carte réelle**
>
> Poser la carte sur la table et faire nommer chaque élément.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Keil écrit et compile, Mbed abstrait le matériel, ST-LINK transfère, le STM32 exécute ; une broche a un nom Arduino et un nom STM32.

