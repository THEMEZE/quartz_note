---
title: "Exercice 6 — Sorties modulées en largeur d'impulsion (PWM) : variation de luminosité d'une LED"
tags:
  - td
  - bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique
---

[[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/index|⬅ Retour]] · <a href="/pdfs/td01_Protis_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td01_Protis_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td01_Protis_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td01_Protis_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 6. Sorties modulées en largeur d'impulsion (PWM) : variation de luminosité d'une LED *(facultatif)*

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 30 min · Type : Test de code fourni et programmation*

On teste \texttt{pwm\_fade.cpp} (exemple du LEnsE), on visualise à
l'oscilloscope le signal appliqué à la LED, on explique le principe de
fonctionnement, puis on réalise un programme qui règle la luminosité d'une
LED sur \texttt{D7} avec deux boutons-poussoirs sur \texttt{D10} et
\texttt{D11} (augmenter / diminuer), uniquement par interruptions.

> [!question]- 🪝 Accroche
> **Dimmer sans diviser la tension**
>
> *Durée de l'introduction : 3 min*
>
> *Comment faire varier la luminosité d'une LED à partir d'une sortie qui ne vaut que $0$ ou $3{,}3$ V ?*
>
> **En allumant et éteignant très vite** : une PWM est un signal rectangulaire de période fixe $T$ et de rapport cyclique $RC=t_h/T$ réglable. L'œil moyenne : la luminosité perçue suit le rapport cyclique.


> [!abstract]- 🧠 À savoir avant
> **Interruptions externes**
>
> Exercice précédent.


> [!info]- 🎯 Ce que tu sauras faire
> **Générer une PWM**
>
> \texttt{PwmOut}, \texttt{period()}, \texttt{write()}.
>
> **Relier rapport cyclique et valeur moyenne**
>
> $\bar V=RC\times V_{DD}$.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Broches compatibles**
>
> Toutes les broches ne génèrent pas de PWM : choisir une broche portant la mention PWM sur le brochage de la carte (par exemple \texttt{PA\_7}).


> [!tip]- 📖 Rappel de cours
> **PWM**
>
> Signal rectangulaire de fréquence $1/T$ fixe, de rapport cyclique
> $RC=t_h/T\in[0\,;1]$. Valeur moyenne $\bar V=RC\times3{,}3$ V.
> Exemple : $T=10$ ms (100 Hz), $RC=0{,}4$ : $t_h=4$ ms.
> \begin{verbatim}
> PwmOut ma_mli(PA_7);
> ma_mli.period(0.01);        // F = 100 Hz
> ma_mli.write(0.4);          // RC = 40 %
> \end{verbatim}
>
> **Programme demandé**
>
> \begin{verbatim}
> #include "mbed.h"
> PwmOut      led(D7);
> InterruptIn swPlus(D10), swMoins(D11);
> volatile float rc = 0.5f;
>
> void plus_ISR()  { if (rc < 0.95f) rc += 0.05f; led.write(rc); }
> void moins_ISR() { if (rc > 0.05f) rc -= 0.05f; led.write(rc); }
>
> int main() {
>     led.period_us(1000);     // 1 kHz : pas de scintillement
>     led.write(rc);
>     swPlus.fall(&plus_ISR);
>     swMoins.fall(&moins_ISR);
>     while (true) { }
> }
> \end{verbatim}


**q1.** Tester \texttt{pwm\_fade.cpp}, visualiser le signal sur la LED et expliquer le principe de fonctionnement.

> [!tip]- 💡 Coup de pouce
> Observer l'évolution du rapport cyclique au cours du temps.


> [!success]- ✅ Correction
> Le rapport cyclique varie progressivement : la luminosité moyenne aussi.


> [!example]- 📝 Solution détaillée
> **Principe**
>
> Le programme fait varier progressivement le rapport cyclique d'une PWM de fréquence constante ; à l'oscilloscope on voit la largeur des impulsions évoluer et la valeur moyenne suivre. L'œil ne perçoit que la moyenne.


**q2.** Réaliser le programme de réglage de luminosité par deux boutons.

> [!tip]- 💡 Coup de pouce
> Borner le rapport cyclique entre 0 et 1.


> [!success]- ✅ Correction
> Voir le programme demandé.


> [!example]- 📝 Solution détaillée
> **Programme**
>
> Chaque bouton ajuste le rapport cyclique d'un pas de $0{,}05$ dans sa routine d'interruption.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Électronique**
>
> Une PWM filtrée par un passe-bas RC donne une tension continue proportionnelle au rapport cyclique (convertisseur numérique-analogique rudimentaire).


> [!warning]- 🪤 Écueils classiques
> **Fréquence trop basse**
>
> Scintillement visible sous $\approx50$ Hz.
>
> **Bornes du rapport cyclique**
>
> Dépasser $1$ ou passer sous $0$ : borner la valeur.
>
> **Broche sans PWM**
>
> Aucun signal généré : choisir une broche PWM.


> [!tip]- 🎙️ Conseils d'animation
> **Faire prédire la valeur moyenne**
>
> Demander la tension moyenne avant la mesure.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> $RC=t_h/T$ ; valeur moyenne $=RC\times V_{DD}$ ; la PWM règle une puissance moyenne avec des sorties tout-ou-rien.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex9-application-integree-regler-la-luminosite-d-une-led-avec-un-potentiometre-acquisition-traitement-commande|Exercice 9 — Application intégrée : régler la luminosité d'une LED avec un potentiomètre (acquisition, traitement, commande)]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-c-pilotage-d-un-composant-de-puissance-moteur-a-courant-continu-ou-bandeau-de-leds-rgb/ex1-pilotage-en-vitesse-d-un-moteur-a-courant-continu-par-pont-en-h-pololu-4843-encodeur-en-quadrature|Exercice 1 — Pilotage en vitesse d'un moteur à courant continu par pont en H (Pololu 4843, encodeur en quadrature)]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-c-pilotage-d-un-composant-de-puissance-moteur-a-courant-continu-ou-bandeau-de-leds-rgb/ex2-pilotage-d-un-bandeau-de-leds-rgb-12-v-par-transistors-mosfet-irl540-et-pwm|Exercice 2 — Pilotage d'un bandeau de LEDs RGB 12 V par transistors MOSFET IRL540 et PWM]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-d-premier-systeme-du-capteur-analogique-au-moteur/ex1-premier-systeme-piloter-le-moteur-a-courant-continu-a-partir-d-une-grandeur-physique-mesuree-par-le-capteur-analogique|Exercice 1 — Premier système : piloter le moteur à courant continu à partir d'une grandeur physique mesurée par le capteur analogique]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex5-interruptions-sur-evenements-externes-scrutation-contre-interruption|Exercice 5 — Interruptions sur événements externes : scrutation contre interruption]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-a-systemes-embarques-et-interruptions-mesures-de-temps-a-l-oscilloscope/ex1-interruption-externe-bouton-poussoir-et-mesure-d-un-temps-d-execution-texttt-protis-template-nucleo-interrupt-cpp|Exercice 1 — Interruption externe : bouton-poussoir et mesure d'un temps d'exécution (\texttt{PROTIS\_TEMPLATE\_NUCLEO\_INTERRUPT.CPP})]]

