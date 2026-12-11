---
title: "Phase 1-A — Systèmes embarqués et interruptions (mesures de temps à l'oscilloscope)"
tags:
  - td
  - bloc-mbed-systemes-embarques-protis-semestre-8
---

[[physique/IOGS/iogs-protis/index|⬅ Projet Technique et Interfaçage Systèmes (ProTIS) — Systèmes embarqués MBED / STM32]]

> [!info] ℹ️ Bloc MBED — Systèmes embarqués / ProTIS, Semestre 8
> Séance 2


<a href="/pdfs/td02_Protis_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td02_Protis_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td02_Protis_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td02_Protis_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a> · <a href="/pdfs/S6_IntNum_TP_Intro_MBED_uvision.pdf" target="_blank" rel="noopener">📄 Introduction</a> · <a href="/pdfs/S8_ProTIS_TP_Intro_MBED_uvision.pdf" target="_blank" rel="noopener">📄 Sujet</a>

> [!question]- 🪝 Accroche
> **Mesurer ce qu'on ne voit pas**
>
> *Durée de l'introduction : 5 min*
>
> *Le microcontrôleur exécute des millions d'instructions par seconde sans rien montrer. Comment savoir combien de temps prend l'une d'elles ?*
>
> **Une sortie numérique est un chronomètre** : on l'encadre autour de l'instruction et l'on lit la largeur d'impulsion à l'oscilloscope. C'est la méthode commune aux deux exercices.

> [!abstract]- 🧠 À savoir avant
> **Remise à niveau MBED**
>
> Sorties, interruptions, Ticker, ADC.
>
> **Oscilloscope**
>
> Déclenchement, mesures automatiques, curseurs.

> [!info]- 🎯 Ce que tu sauras faire
> **Mesurer des temps d'exécution et des périodes**
>
> Largeur d'impulsion, période, gigue.
>
> **Comprendre l'échantillonnage à fréquence fixe**
>
> $f_e=1/T_e$, limite $T_e>t_{\rm routine}$.
>
> **Documenter un code**
>
> En-tête ProTIS complété, commentaires.

> [!tip]- 📖 Rappel de cours
> **Protocole de mesure d'un temps**
>
> Sortie à $1$ avant, à $0$ après ; largeur de l'impulsion ; 10 mesures ; retrancher le coût de l'écriture de la broche mesuré à vide.
>
> **Échantillonnage**
>
> $f_{e,\max}\lesssim1/t_{\rm routine}$ ; le \texttt{printf} domine souvent la durée ; ADC : $V=a\times3{,}3$ V.
>
> **Entrées de la carte TUNIS**
>
> D'après le schéma : couplage capacitif $1\,\mu$F, repos à $1{,}65$ V (à vérifier sur la carte).


## Exercices

- [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-a-systemes-embarques-et-interruptions-mesures-de-temps-a-l-oscilloscope/ex1-interruption-externe-bouton-poussoir-et-mesure-d-un-temps-d-execution-texttt-protis-template-nucleo-interrupt-cpp|Exercice 1 — Interruption externe : bouton-poussoir et mesure d'un temps d'exécution (\texttt{PROTIS\_TEMPLATE\_NUCLEO\_INTERRUPT.CPP})]]
- [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-a-systemes-embarques-et-interruptions-mesures-de-temps-a-l-oscilloscope/ex2-interruption-interne-echantillonnage-a-frequence-fixe-avec-un-texttt-ticker-texttt-protis-template-nucleo-ticker-cpp|Exercice 2 — Interruption interne : échantillonnage à fréquence fixe avec un \texttt{Ticker} (\texttt{PROTIS\_TEMPLATE\_NUCLEO\_TICKER.CPP})]]

> [!warning]- 🪤 Écueils classiques
> **Facteur $2$ sur $f_e$**
>
> S1 bascule à chaque appel.
>
> **Valeur brute prise pour des volts**
>
> Multiplier par $3{,}3$.
>
> **Tension hors $[0\,;3{,}3]$ V**
>
> Décaler et atténuer le signal avant de le brancher.

> [!success]- 🏁 Bilan pédagogique
> **À retenir du TP**
>
> Un marqueur numérique transforme un temps d'exécution en largeur d'impulsion ; l'affichage série limite $f_e$ ; une ISR reste courte.

