---
title: "Phase 1-C — Pilotage d'un composant de puissance (moteur à courant continu ou bandeau de LEDs RGB)"
tags:
  - td
  - bloc-mbed-systemes-embarques-protis-semestre-8
---

[[physique/IOGS/iogs-protis/index|⬅ Projet Technique et Interfaçage Systèmes (ProTIS) — Systèmes embarqués MBED / STM32]]

> [!info] ℹ️ Bloc MBED — Systèmes embarqués / ProTIS, Semestre 8
> Séance 3


<a href="/pdfs/td04_Protis_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td04_Protis_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td04_Protis_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td04_Protis_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

> [!question]- 🪝 Accroche
> **La carte pense, l'étage de puissance agit**
>
> *Durée de l'introduction : 5 min*
>
> *Une broche donne quelques mA sous $3{,}3$ V ; un moteur ou un bandeau demande des centaines de mA sous $12$ V. Comment les relier ?*
>
> **Un étage de puissance adapte tension et courant** : pont en H pour le moteur, MOSFET pour le bandeau ; la PWM règle la puissance moyenne.

> [!abstract]- 🧠 À savoir avant
> **PWM et interruptions**
>
> Exercices de la phase 1.
>
> **Notions d'électronique de puissance**
>
> Alimentation séparée, masse commune, MOSFET en commutation.

> [!info]- 🎯 Ce que tu sauras faire
> **Câbler et piloter un composant de puissance**
>
> Choisir C1 (moteur) ou C2 (bandeau).
>
> **Comprendre le rôle de l'étage de puissance**
>
> Adaptation de niveau et amplification de courant.
>
> **Rédiger un rapport de test et un schéma fonctionnel**
>
> Essais, résultats, écarts.

> [!tip]- 📖 Rappel de cours
> **Moteur**
>
> PWM sur une entrée du pont, l'autre à $0$ ; sens par échange ; encodeur en quadrature : $\omega=2\pi\Delta c/(N_{\rm tour}\Delta t)$.
>
> **Bandeau**
>
> $I=P/U\approx0{,}58$ A/m à pleine puissance ; MOSFET commandé en tension ; $R_{GS}$ vers la masse.
>
> **Règles communes**
>
> Masse commune, alimentation limitée en courant, câblage hors tension.


## Exercices

- [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-c-pilotage-d-un-composant-de-puissance-moteur-a-courant-continu-ou-bandeau-de-leds-rgb/ex1-pilotage-en-vitesse-d-un-moteur-a-courant-continu-par-pont-en-h-pololu-4843-encodeur-en-quadrature|Exercice 1 — Pilotage en vitesse d'un moteur à courant continu par pont en H (Pololu 4843, encodeur en quadrature)]]
- [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-c-pilotage-d-un-composant-de-puissance-moteur-a-courant-continu-ou-bandeau-de-leds-rgb/ex2-pilotage-d-un-bandeau-de-leds-rgb-12-v-par-transistors-mosfet-irl540-et-pwm|Exercice 2 — Pilotage d'un bandeau de LEDs RGB 12 V par transistors MOSFET IRL540 et PWM]]

> [!warning]- 🪤 Écueils classiques
> **Masses non reliées**
>
> Pas de référence de commande.
>
> **Charge branchée sur la Nucléo**
>
> Destruction de la broche.
>
> **Changement de sens brutal**
>
> Appel de courant, défaut du pont.

> [!success]- 🏁 Bilan pédagogique
> **À retenir du TP**
>
> La carte commande, l'étage de puissance alimente ; la PWM règle la puissance moyenne ; une mesure (encodeur, courant) permet de valider.

