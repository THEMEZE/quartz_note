---
title: "Exercice 9 — Application intégrée : régler la luminosité d'une LED avec un potentiomètre (acquisition, traitement, commande)"
tags:
  - td
  - bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique
---

[[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/index|⬅ Retour]] · <a href="/pdfs/td01_Protis_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td01_Protis_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td01_Protis_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td01_Protis_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 9. Application intégrée : régler la luminosité d'une LED avec un potentiomètre (acquisition, traitement, commande) *(facultatif)*

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 45 min · Type : Intégration*

On rassemble les notions précédentes dans un seul programme : tourner un
potentiomètre fait varier progressivement l'intensité lumineuse d'une LED.
On sépare explicitement les trois étapes d'un système embarqué : acquisition,
traitement, commande. Une extension affiche simultanément la tension
mesurée et le rapport cyclique sur la console.

> [!question]- 🪝 Accroche
> **Trois étapes, toujours les mêmes**
>
> *Durée de l'introduction : 3 min*
>
> *Un thermostat, un variateur de lumière et un régulateur de vitesse font-ils la même chose, vu de l'intérieur ?*
>
> **Tout système embarqué enchaîne acquisition, traitement, commande** : lire une entrée, calculer une consigne, mettre à jour une sortie. Les séparer dans le code rend le programme lisible et testable.


> [!abstract]- 🧠 À savoir avant
> **Entrée analogique et PWM**
>
> Exercices précédents.


> [!info]- 🎯 Ce que tu sauras faire
> **Structurer un programme en trois étapes**
>
> Acquisition / traitement / commande.
>
> **Chaîner ADC et PWM**
>
> \texttt{read()} puis \texttt{write()}, même domaine $[0\,;1]$.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Schéma fonctionnel à faire dessiner**
>
> Demander le schéma avant le code : potentiomètre $\to$ ADC $\to$ traitement $\to$ PWM $\to$ LED.


> [!tip]- 📖 Rappel de cours
> **Schéma fonctionnel**
>
> \begin{verbatim}
> POTENTIOMETRE --> ADC (AnalogIn) --> TRAITEMENT --> PWM (PwmOut) --> LED
> 0 - 3,3 V         conversion A/N     rapport cyclique  signal module   intensite
> \end{verbatim}
>
> **Code complet**
>
> \begin{verbatim}
> #include "mbed.h"
>
> AnalogIn potentiometre(A0);        // entree analogique
> PwmOut   led(D7);                  // sortie PWM (broche PWM libre)
>
> int main()
> {
>     led.period_us(1000);           // PWM a 1 kHz
>
>     float mesure, rapport_cyclique;
>     while (true)
>     {
>         mesure = potentiometre.read();   // acquisition  [0 ; 1]
>         rapport_cyclique = mesure;       // traitement (ici identite)
>         led.write(rapport_cyclique);     // commande
>         thread_sleep_for(10);
>     }
> }
> \end{verbatim}
>
> **Conversion en volts**
>
> $$V_{\rm entrée}=3{,}3\times u,\qquad u=\texttt{read()}\in[0\,;1]$$
> \begin{center}
> \begin{tabular}{cc}
> \hline
> \texttt{read()} & Tension \\
> \hline
> 0 & 0 V \\ 0,25 & 0,825 V \\ 0,50 & 1,650 V \\ 0,75 & 2,475 V \\ 1 & 3,3 V \\
> \hline
> \end{tabular}
> \end{center}
> La tension réelle de référence et les erreurs de conversion peuvent
> introduire de petits écarts.


**q1.** Écrire le programme complet et le tester avec l'oscilloscope sur la broche de la LED.

> [!tip]- 💡 Coup de pouce
> Reprendre le schéma fonctionnel.


> [!success]- ✅ Correction
> Programme ci-dessus.


> [!example]- 📝 Solution détaillée
> **Programme**
>
> Le rapport cyclique mesuré suit la position du potentiomètre.


**q2.** Ajouter l'affichage console de la tension et du rapport cyclique.

> [!tip]- 💡 Coup de pouce
> Afficher toutes les 200 ms, dans la boucle principale.


> [!success]- ✅ Correction
> printf dans la boucle.


> [!example]- 📝 Solution détaillée
> **Extension**
>
> On affiche \texttt{3.3f * mesure} et \texttt{100 * rapport\_cyclique} avec une attente de $200$ ms.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Génie logiciel**
>
> Séparer lecture, traitement et écriture facilite les tests et la réutilisation (voir exercice « premier système »).


> [!warning]- 🪤 Écueils classiques
> **Broche PWM inadaptée**
>
> Vérifier que la broche est compatible PWM (par exemple pas \texttt{PB\_6} si elle est déjà prise par le pont en H de la carte TUNIS).
>
> **Variable \texttt{int}**
>
> Le rapport cyclique doit être un \texttt{float}.


> [!tip]- 🎙️ Conseils d'animation
> **Faire modifier le traitement**
>
> Remplacer l'identité par un seuil, une inversion ou une correction gamma, pour montrer l'intérêt de la séparation.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Acquisition, traitement, commande : le traitement est le seul endroit où se trouve la loi du système.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex7-acquerir-des-donnees-analogiques-potentiometre-et-convertisseur-analogique-numerique|Exercice 7 — Acquérir des données analogiques : potentiomètre et convertisseur analogique-numérique]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex6-sorties-modulees-en-largeur-d-impulsion-pwm-variation-de-luminosite-d-une-led|Exercice 6 — Sorties modulées en largeur d'impulsion (PWM) : variation de luminosité d'une LED]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-c-pilotage-d-un-composant-de-puissance-moteur-a-courant-continu-ou-bandeau-de-leds-rgb/ex1-pilotage-en-vitesse-d-un-moteur-a-courant-continu-par-pont-en-h-pololu-4843-encodeur-en-quadrature|Exercice 1 — Pilotage en vitesse d'un moteur à courant continu par pont en H (Pololu 4843, encodeur en quadrature)]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-c-pilotage-d-un-composant-de-puissance-moteur-a-courant-continu-ou-bandeau-de-leds-rgb/ex2-pilotage-d-un-bandeau-de-leds-rgb-12-v-par-transistors-mosfet-irl540-et-pwm|Exercice 2 — Pilotage d'un bandeau de LEDs RGB 12 V par transistors MOSFET IRL540 et PWM]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-d-premier-systeme-du-capteur-analogique-au-moteur/ex1-premier-systeme-piloter-le-moteur-a-courant-continu-a-partir-d-une-grandeur-physique-mesuree-par-le-capteur-analogique|Exercice 1 — Premier système : piloter le moteur à courant continu à partir d'une grandeur physique mesurée par le capteur analogique]]

