---
title: "Exercice 5 — Interruptions sur événements externes : scrutation contre interruption"
tags:
  - td
  - bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique
---

[[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/index|⬅ Retour]] · <a href="/pdfs/td01_Protis_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td01_Protis_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td01_Protis_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td01_Protis_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 5. Interruptions sur événements externes : scrutation contre interruption *(facultatif)*

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 45 min · Type : Test de code fourni et programmation*

On teste le code \texttt{interrupt\_on\_input.cpp} (disponible sur le site
du LEnsE, rubrique « Exemples MBED pour STM32 »), qui inverse une LED à
chaque front descendant d'une entrée. Puis on réalise un programme qui
allume une LED avec un premier interrupteur (\texttt{D7}) et l'éteint avec
un second (\texttt{D6}), en utilisant *uniquement* le principe
d'interruption.

> [!question]- 🪝 Accroche
> **Surveiller sans regarder**
>
> *Durée de l'introduction : 3 min*
>
> *Un agent de sécurité peut vérifier une porte toutes les minutes, ou être prévenu par une alarme quand elle s'ouvre. Quelle méthode réagit le plus vite ? Laquelle laisse le temps de faire autre chose ?*
>
> **Une interruption retourne l'initiative au matériel** : un événement sur une broche interrompt le programme principal, exécute une routine courte, puis le programme reprend où il s'était arrêté.


> [!abstract]- 🧠 À savoir avant
> **Entrées/sorties numériques**
>
> Exercices précédents.


> [!info]- 🎯 Ce que tu sauras faire
> **Distinguer scrutation et interruption**
>
> Avantages, limites, cas d'usage.
>
> **Écrire une routine d'interruption**
>
> Déclarer un \texttt{InterruptIn}, associer une routine à un front montant ou descendant.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Document de référence**
>
> Les interruptions et le temps réel sont détaillés dans le tutoriel en ligne « polling, interrupts, RTOS » du LEnsE, à consulter avant la séance.


> [!tip]- 📖 Rappel de cours
> **Scrutation (polling)**
>
> Le programme interroge périodiquement les périphériques. Réaction lente si la boucle est longue, microcontrôleur monopolisé.
>
> **Interruption**
>
> Signal envoyé au microcontrôleur pour lui faire interrompre le programme principal et traiter une tâche prioritaire ; reprise ensuite là où le programme s'était arrêté. Permet de réagir vite à un événement externe sans scrutation permanente.
>
> **Mise en œuvre**
>
> \begin{verbatim}
> InterruptIn sw1(PA_8);         // hors de toute fonction
> DigitalOut  led1(D10);
>
> void sw_ISR(void) {            // routine d'interruption : pas de retour
>     bool led_state = led1;
>     led1 = !led_state;
> }
>
> int main() {
>     sw1.fall(&sw_ISR);         // front descendant (ou sw1.rise(...) : montant)
>     while (true) { }           // la boucle ne fait rien
> }
> \end{verbatim}
> Les deux modes \texttt{rise} et \texttt{fall} peuvent être utilisés
> ensemble, avec des routines identiques ou différentes.
>
> **Variante recommandée : drapeau et traitement dans la boucle principale**
>
> Version recommandée : la routine ne fait que lever un drapeau
> \texttt{volatile} ; le traitement (affichage, calcul) se fait dans la
> boucle principale. La routine reste de l'ordre de la microseconde, ce qui
> évite de retarder les autres événements.
> \begin{verbatim}
> InterruptIn bouton(PC_13, PullUp);
> DigitalOut  led(LED1);
> volatile bool changement = false;     // drapeau partage ISR / main
>
> void appui() { changement = true; }   // ISR : tres courte
>
> int main() {
>     bouton.fall(&appui);              // front descendant (bouton actif bas)
>     while (true) {
>         if (changement) {             // traitement dans la boucle
>             changement = false;
>             led = !led;
>             printf("Appui detecte\r\n");
>         }
>         thread_sleep_for(10);
>     }
> }
> \end{verbatim}
> Les codes du dossier \texttt{codes/} utilisent cette structure
> partout où l'affichage n'est pas l'objet de la mesure.


**q1.** Tester \texttt{interrupt\_on\_input.cpp}. À quel moment la fonction \texttt{sw\_ISR()} est-elle appelée ?

> [!tip]- 💡 Coup de pouce
> Regarder la ligne \texttt{sw1.fall(\&sw\_ISR)}.


> [!success]- ✅ Correction
> À chaque front descendant sur l'entrée PA_8.


> [!example]- 📝 Solution détaillée
> **Réponse**
>
> La fonction est appelée automatiquement par le matériel à chaque front descendant sur \texttt{PA\_8}, quel que soit ce que fait la boucle principale ; elle lit l'état de la LED puis l'inverse.


**q2.** Réaliser le programme à deux interrupteurs (allumer / éteindre) uniquement par interruptions.

> [!tip]- 💡 Coup de pouce
> Une routine par bouton.


> [!success]- ✅ Correction
> Voir le programme demandé.


> [!example]- 📝 Solution détaillée
> **Programme**
>
> Chaque bouton a sa routine ; la boucle principale reste vide.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Informatique**
>
> Une routine d'interruption doit être courte et ne pas bloquer ; les variables partagées avec le programme principal sont \texttt{volatile}.


> [!warning]- 🪤 Écueils classiques
> **Routine trop longue**
>
> Un \texttt{printf} ou une attente dans la routine retarde tout le reste.
>
> **Rebonds**
>
> Un appui peut déclencher plusieurs interruptions.
>
> **Mauvais front**
>
> Un bouton actif à l'état bas déclenche sur front descendant à l'appui et montant au relâchement.


> [!tip]- 🎙️ Conseils d'animation
> **Tester le comportement avec une attente longue**
>
> Ajouter \texttt{thread\_sleep\_for(5000)} dans la boucle et constater que la LED réagit immédiatement.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> \texttt{InterruptIn} + \texttt{rise}/\texttt{fall} + routine courte : le matériel déclenche, le programme principal est libre.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex6-sorties-modulees-en-largeur-d-impulsion-pwm-variation-de-luminosite-d-une-led|Exercice 6 — Sorties modulées en largeur d'impulsion (PWM) : variation de luminosité d'une LED]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-a-systemes-embarques-et-interruptions-mesures-de-temps-a-l-oscilloscope/ex1-interruption-externe-bouton-poussoir-et-mesure-d-un-temps-d-execution-texttt-protis-template-nucleo-interrupt-cpp|Exercice 1 — Interruption externe : bouton-poussoir et mesure d'un temps d'exécution (\texttt{PROTIS\_TEMPLATE\_NUCLEO\_INTERRUPT.CPP})]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-c-pilotage-d-un-composant-de-puissance-moteur-a-courant-continu-ou-bandeau-de-leds-rgb/ex1-pilotage-en-vitesse-d-un-moteur-a-courant-continu-par-pont-en-h-pololu-4843-encodeur-en-quadrature|Exercice 1 — Pilotage en vitesse d'un moteur à courant continu par pont en H (Pololu 4843, encodeur en quadrature)]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex4-acquerir-des-donnees-numeriques-boutons-poussoirs|Exercice 4 — Acquérir des données numériques : boutons-poussoirs]]

