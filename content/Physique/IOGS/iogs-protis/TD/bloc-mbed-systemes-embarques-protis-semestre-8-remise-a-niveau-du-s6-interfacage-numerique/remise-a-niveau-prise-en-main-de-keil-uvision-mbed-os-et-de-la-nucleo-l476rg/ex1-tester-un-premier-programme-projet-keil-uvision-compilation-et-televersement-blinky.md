---
title: "Exercice 1 — Tester un premier programme : projet Keil uVision, compilation et téléversement (Blinky)"
tags:
  - td
  - bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique
---

[[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/index|⬅ Retour]] · <a href="/pdfs/td01_Protis_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td01_Protis_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td01_Protis_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td01_Protis_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 1. Tester un premier programme : projet Keil uVision, compilation et téléversement (Blinky) *(facultatif)*

*⭐ Indispensable · Difficulté ●○○○○ · ⏱ 30 min · Type : Prise en main de l'outil*

On part du projet de base \texttt{hello-L476RG} (archive pré-compilée du
site du LEnsE), qui fait clignoter la LED \texttt{LD2} de la carte
Nucléo et affiche un message sur la console série. Il faut ouvrir le
projet dans Keil uVision, le compiler, téléverser le binaire sur la carte
et identifier la structure d'un programme embarqué : une initialisation
puis une boucle infinie.

> [!question]- 🪝 Accroche
> **Un programme qui ne termine jamais**
>
> *Durée de l'introduction : 3 min*
>
> *Sur un ordinateur, un programme s'arrête quand il a fini. Que fait un microcontrôleur lorsqu'il a terminé de lire ses entrées et de mettre à jour ses sorties ?*
>
> **Un programme embarqué ne se termine pas** : après une initialisation exécutée une fois, une boucle infinie lit les entrées, calcule et met à jour les sorties. Toute interruption vient s'insérer dans ce cycle.


> [!abstract]- 🧠 À savoir avant
> **Lecture de code C/C++**
>
> Variables, fonctions, \texttt{\#include}, \texttt{printf} (fiche « notions de C » de la remise à niveau).


> [!info]- 🎯 Ce que tu sauras faire
> **Compiler et téléverser**
>
> Ouvrir le projet \texttt{*.uvprojx}, compiler, copier le fichier \texttt{*.bin} sur le disque amovible vu par l'ordinateur.
>
> **Reconnaître la structure d'un programme embarqué**
>
> Distinguer initialisation, boucle infinie et routines d'interruption.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Éviter les blocages de début de séance**
>
> La première compilation est longue (toutes les bibliothèques sont compilées). Prévenir les étudiants pour qu'ils ne relancent pas la compilation. Penser à l'appui sur Reset et au débranchement/rebranchement du câble USB si le programme ne démarre pas.


> [!tip]- 📖 Rappel de cours
> **Programme de base**
>
> \begin{verbatim}
> #include "mbed.h"
>
> #define WAIT_TIME_MS 500
> DigitalOut led_ld2(LED1);          // LED1 = LED LD2 de la Nucleo
>
> int main()
> {
>     printf("Hello L476RG - LEnsE !! \r\n");
>
>     while (1)
>     {
>         led_ld2 = !led_ld2;        // inverse l'etat de la LED
>         thread_sleep_for(WAIT_TIME_MS);
>     }
> }
> \end{verbatim}
>
> **Structure du code**
>
> - **Initialisation** : exécutée une fois à la mise sous tension
>     ou à l'appui sur Reset (bouton noir) : déclarations des entrées/sorties,
>     premier \texttt{printf}.
> - **Boucle infinie** : lire les entrées, calculer, mettre à
>     jour les sorties.
> - **Routines d'interruption** (optionnelles) : exécutées sur
>     événement (voir exercices suivants).
>
> **Du code au binaire**
>
> La compilation vérifie la syntaxe et produit un fichier binaire
> \texttt{*.bin}. La carte Nucléo est vue comme un support de stockage
> amovible : déposer le \texttt{.bin} dessus le fait automatiquement
> téléverser dans le microcontrôleur (le fichier disparaît du support, une LED clignote
> près du port USB).


**q1.** Compiler le projet de base, le téléverser et décrire ce que l'on observe (carte et console série).

> [!tip]- 💡 Coup de pouce
> Chercher la LED nommée LD2 sur la carte et ouvrir un terminal série configuré pour le port de la Nucléo.


> [!success]- ✅ Correction
> La LED LD2 clignote à 1 Hz ; le message d'accueil s'affiche.


> [!example]- 📝 Solution détaillée
> **Observation**
>
> La LED \texttt{LD2} (\texttt{LED1}) s'allume et s'éteint toutes les $500$ ms ; le message \texttt{Hello L476RG - LEnsE !!} est visible sur la console.


**q2.** Identifier dans le code l'initialisation et la boucle infinie. Que fait \texttt{thread\_sleep\_for} ?

> [!tip]- 💡 Coup de pouce
> L'initialisation est avant le \texttt{while}.


> [!success]- ✅ Correction
> \texttt{thread\_sleep\_for(500)} suspend l'exécution 500 ms.


> [!example]- 📝 Solution détaillée
> **Structure**
>
> Initialisation : déclaration de \texttt{led\_ld2} et premier \texttt{printf}. Boucle infinie : le \texttt{while(1)} inverse la LED puis attend $500$ ms. \texttt{thread\_sleep\_for} met le programme en attente pendant la durée donnée en millisecondes, sans exécuter d'autre tâche utile ici.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Informatique**
>
> Compilation croisée : le code est compilé sur un PC pour une architecture différente (ARM Cortex-M) et exécuté sur la carte.


> [!warning]- 🪤 Écueils classiques
> **Fichier \texttt{.bin} qui n'apparaît pas**
>
> Le fichier disparaît automatiquement après le transfert ; c'est normal. Vérifier le clignotement de la LED USB de la carte.
>
> **Compilation interrompue**
>
> La première compilation est longue : attendre la fin avant de conclure à un blocage.


> [!tip]- 🎙️ Conseils d'animation
> **Laisser le temps d'installation**
>
> Cette étape sert à dépanner les postes ; ne pas la raccourcir.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Un programme embarqué = initialisation + boucle infinie (+ interruptions) ; compiler produit un \texttt{.bin} déposé sur la carte.

