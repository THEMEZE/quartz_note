---
title: "Phase 1-D — Premier système : du capteur analogique au moteur"
tags:
  - td
  - bloc-mbed-systemes-embarques-protis-semestre-8
---

[[physique/IOGS/iogs-protis/index|⬅ Projet Technique et Interfaçage Systèmes (ProTIS) — Systèmes embarqués MBED / STM32]]

> [!info] ℹ️ Bloc MBED — Systèmes embarqués / ProTIS, Semestre 8
> Séance 4


<a href="/pdfs/td05_Protis_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td05_Protis_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td05_Protis_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td05_Protis_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

> [!question]- 🪝 Accroche
> **Assembler des briques testées**
>
> *Durée de l'introduction : 5 min*
>
> *Chaque brique marche seule ; ensemble, rien ne marche. Pourquoi, et comment l'éviter ?*
>
> **Spécifier avant de coder** : description fonctionnelle, cas d'utilisation, loi de commande explicite, tests aux bornes.

> [!abstract]- 🧠 À savoir avant
> **Acquisition moyennée du capteur**
>
> TP03.
>
> **Pilotage du moteur ou de l'actionneur**
>
> TP04.

> [!info]- 🎯 Ce que tu sauras faire
> **Décrire un système**
>
> Fonctions, entrées/sorties, scénario.
>
> **Définir et coder une loi de commande**
>
> Fonction pure, saturations.
>
> **Valider**
>
> Tests nominaux, bornes, hors plage, changement de sens.

> [!tip]- 📖 Rappel de cours
> **Chaîne du système**
>
> Acquisition $\to$ loi $\to$ commande ; séparer lecture, calcul et écriture.
>
> **Loi linéaire saturée**
>
> $\alpha=\min\!\big(1,\max(0,(G-G_{\min})/(G_{\max}-G_{\min}))\big)$.


## Exercices

- [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-d-premier-systeme-du-capteur-analogique-au-moteur/ex1-premier-systeme-piloter-le-moteur-a-courant-continu-a-partir-d-une-grandeur-physique-mesuree-par-le-capteur-analogique|Exercice 1 — Premier système : piloter le moteur à courant continu à partir d'une grandeur physique mesurée par le capteur analogique]]

> [!warning]- 🪤 Écueils classiques
> **Coder avant de spécifier**
>
> Code intestable.
>
> **Tester uniquement le nominal**
>
> Les défauts sont aux bornes.

> [!success]- 🏁 Bilan pédagogique
> **À retenir du TP**
>
> Spécification, loi explicite, séparation des responsabilités dans le code, protocole de test complet.

