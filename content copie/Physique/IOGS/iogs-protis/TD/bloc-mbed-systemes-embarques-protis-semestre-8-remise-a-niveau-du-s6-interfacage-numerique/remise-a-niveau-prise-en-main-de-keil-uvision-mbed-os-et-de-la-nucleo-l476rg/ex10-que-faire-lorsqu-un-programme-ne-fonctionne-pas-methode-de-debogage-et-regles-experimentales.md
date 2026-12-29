---
title: "Exercice 10 — Que faire lorsqu'un programme ne fonctionne pas ? Méthode de débogage et règles expérimentales"
tags:
  - td
  - bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique
---

[[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/index|⬅ Retour]] · <a href="/pdfs/td01_Protis_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td01_Protis_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td01_Protis_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td01_Protis_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 10. Que faire lorsqu'un programme ne fonctionne pas ? Méthode de débogage et règles expérimentales *(facultatif)*

*⭐ Indispensable · Difficulté ●●○○○ · ⏱ 30 min · Type : Méthode*

Un programme embarqué peut être faux à plusieurs niveaux : compilation,
transfert, câblage, configuration des broches, logique. Cet exercice donne
une méthode de diagnostic et des règles expérimentales à appliquer à chaque
séance, et sert de base aux entrées du « tableau des astuces ».

> [!question]- 🪝 Accroche
> **Chercher au bon endroit**
>
> *Durée de l'introduction : 3 min*
>
> *La LED ne s'allume pas. Le bug est-il dans le code, dans le câblage ou dans la carte ? Par où commencez-vous ?*
>
> **On localise un défaut en testant une couche à la fois** : alimentation et USB, compilation, transfert, configuration des broches, câblage, logique du programme.


> [!abstract]- 🧠 À savoir avant
> **Exercices de prise en main**
>
> Ils fournissent les cas de défaut classiques.


> [!info]- 🎯 Ce que tu sauras faire
> **Diagnostiquer méthodiquement**
>
> Symptôme, hypothèse, test.
>
> **Appliquer des règles de sécurité expérimentale**
>
> Tension, masse commune, câblage.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Transformer en astuces**
>
> Chaque ligne du tableau de diagnostic peut devenir une entrée du « tableau des astuces et bonnes pratiques ».


> [!tip]- 📖 Rappel de cours
> **Tableau de diagnostic**
>
> \begin{center}
> \begin{tabular}{p{4.2cm}p{9cm}}
> \hline
> Problème & Vérifications \\
> \hline
> Erreur de compilation & syntaxe, accolades, \texttt{\#include}, bibliothèque Mbed \\
> Carte non détectée & câble USB (données et pas seulement charge), ST-LINK, pilotes \\
> LED toujours éteinte & broche, déclaration, câblage, résistance, sens de la LED \\
> Valeur analogique incorrecte & masse commune, tension d'entrée dans $[0\,;3{,}3]$ V, broche \\
> PWM absent & broche compatible PWM, période configurée \\
> Console série vide & port COM, débit (bauds), Reset \\
> Programme bloqué & boucle infinie, attente dans une interruption \\
> \hline
> \end{tabular}
> \end{center}
>
> **Règles expérimentales**
>
> 1. Ne jamais connecter directement une entrée STM32 à une tension de $5$ V.
> 2. Toujours vérifier la masse commune entre les équipements.
> 3. Vérifier le câblage avant d'alimenter le montage.
> 4. Utiliser l'oscilloscope pour vérifier les signaux PWM et les périodes d'échantillonnage.
> 5. Séparer acquisition, traitement et commande dans le programme.
>
> **Anti-rebond et routines courtes**
>
> Une routine d'interruption doit être très courte : pas de \texttt{printf}, pas d'attente. Pour un bouton, on lève un drapeau \texttt{volatile} dans la routine et on traite dans la boucle principale ; gérer les rebonds pour une application réelle.


**q1.** Pour chaque ligne du tableau de diagnostic, proposer le test qui confirmerait la cause.

> [!tip]- 💡 Coup de pouce
> Un test par hypothèse.


> [!success]- ✅ Correction
> Test simple et rapide.


> [!example]- 📝 Solution détaillée
> **Exemples**
>
> LED éteinte : tester la LED seule sur 3,3 V avec la résistance ; PWM absent : observer la broche à l'oscilloscope ; analogique faux : mesurer la tension avec un multimètre.


**q2.** Transformer deux de ces lignes en entrées du tableau des astuces.

> [!tip]- 💡 Coup de pouce
> Reprendre la structure de l'exercice sur les astuces.


> [!success]- ✅ Correction
> Deux entrées complètes.


> [!example]- 📝 Solution détaillée
> **Exemple**
>
> Titre, symptôme, cause vérifiée, astuce, preuve : par exemple « entrée analogique stable à 0 : masse non commune ».


> [!note]- 🔗 Liens avec d'autres disciplines
> **Informatique**
>
> Reproduire, isoler, corriger, tester.


> [!warning]- 🪤 Écueils classiques
> **Modifier plusieurs choses à la fois**
>
> On ne sait plus ce qui a corrigé le défaut.
>
> **Incriminer le matériel trop vite**
>
> Vérifier d'abord le code et le câblage.


> [!tip]- 🎙️ Conseils d'animation
> **Fournir des défauts volontaires**
>
> Préparer quelques programmes ou câblages défectueux et faire diagnostiquer par les binômes.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Une couche à la fois, une modification à la fois, et on note le résultat.

