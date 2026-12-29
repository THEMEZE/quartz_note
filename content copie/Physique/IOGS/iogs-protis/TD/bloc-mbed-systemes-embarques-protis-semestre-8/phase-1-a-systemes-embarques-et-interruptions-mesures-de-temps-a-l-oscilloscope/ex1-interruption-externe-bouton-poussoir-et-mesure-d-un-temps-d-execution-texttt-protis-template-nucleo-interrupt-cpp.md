---
title: "Exercice 1 — Interruption externe : bouton-poussoir et mesure d'un temps d'exécution (\\texttt{PROTIS\\_TEMPLATE\\_NUCLEO\\_INTERRUPT.CPP})"
tags:
  - td
  - bloc-mbed-systemes-embarques-protis-semestre-8
---

[[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-a-systemes-embarques-et-interruptions-mesures-de-temps-a-l-oscilloscope/index|⬅ Retour]] · <a href="/pdfs/td02_Protis_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td02_Protis_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td02_Protis_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td02_Protis_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a> · <a href="/pdfs/S6_IntNum_TP_Intro_MBED_uvision.pdf" target="_blank" rel="noopener">📄 Introduction</a> · <a href="/pdfs/S8_ProTIS_TP_Intro_MBED_uvision.pdf" target="_blank" rel="noopener">📄 Sujet</a>

### Exercice 1. Interruption externe : bouton-poussoir et mesure d'un temps d'exécution (\texttt{PROTIS\_TEMPLATE\_NUCLEO\_INTERRUPT.CPP})

*⭐ Indispensable · Difficulté ●●○○○ · ⏱ 60 min · Type : Test, documentation et caractérisation temporelle d'un code fourni*

On fournit \texttt{PROTIS\_TEMPLATE\_NUCLEO\_INTERRUPT.CPP}, un programme
MBED-OS 6 pour la carte TUNIS (Nucléo L476RG) : un appui sur le
bouton bleu de la carte (broche \texttt{PC\_13}, actif à l'état bas)
déclenche une *routine d'interruption* qui inverse la sortie
\texttt{outS1}, incrémente un compteur, affiche un message sur la console
série et encadre cet affichage par une impulsion sur \texttt{outS2}. Il
faut identifier les éléments mis en œuvre, visualiser \texttt{S1} et
\texttt{S2} à l'oscilloscope, décrire le fonctionnement (organigramme,
chronogramme), documenter le code (l'en-tête fourni est un
*gabarit à compléter*) et proposer un protocole de mesure d'un temps
d'exécution ou de répétition.

> [!question]- 🪝 Accroche
> **Combien de temps dure un \texttt{printf} ?**
>
> *Durée de l'introduction : 3 min*
>
> *Une instruction C tient en une ligne. Combien de temps le microcontrôleur la met-il à s'exécuter : une nanoseconde, une microseconde, une milliseconde ? Comment le savoir sans modifier le programme ?*
>
> **On mesure un temps d'exécution avec une sortie numérique** : on la met à 1 juste avant l'instruction et à 0 juste après ; la **largeur de l'impulsion** observée à l'oscilloscope est la durée de l'instruction (plus celle, négligeable et constante, de l'écriture de la broche).


> [!abstract]- 🧠 À savoir avant
> **Entrées/sorties numériques et interruptions**
>
> \texttt{DigitalOut}, \texttt{InterruptIn}, notion de routine
> d'interruption (ISR) vues en remise à niveau (TP de prise en main
> MBED, exercices sur les sorties numériques et les interruptions
> externes).
>
> **Console série**
>
> Utilisation de TeraTerm (ou équivalent) : choisir le port COM de la
> Nucléo et la **même vitesse (bauds)** que celle configurée dans
> le projet MBED.


> [!info]- 🎯 Ce que tu sauras faire
> **Tester une application sur carte à microcontrôleur**
>
> Compiler, téléverser et observer le comportement réel : LED/sortie,
> console série, oscilloscope.
>
> **Mesurer un temps d'exécution**
>
> Utiliser une sortie numérique comme « marqueur » et lire une durée
> à l'oscilloscope.
>
> **Documenter son code**
>
> Compléter l'en-tête (rôle du programme en 2 lignes, brochage,
> carte testée, auteur) et commenter les parties significatives.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Installer la démarche qualité du module**
>
> Le gabarit d'en-tête (rôle, brochage, carte testée, auteur, base de
> code) est la référence pour *tous* les codes rendus dans ProTIS.
> Vérifier dès cette séance que les binômes le remplissent réellement
> (la ligne « explain in 2 lines... » n'est volontairement pas remplie).


> [!tip]- 📖 Rappel de cours
> **Code fourni (extrait, hors en-tête)**
>
> \begin{verbatim}
> #include "mbed.h"
>
> DigitalOut outS1(PA_4);
> DigitalOut outS2(PA_5);
> InterruptIn inBP(PC_13);    // bouton bleu de la Nucleo
>
> int counter = 0;            // nombre d'appuis
>
> void increment_cpt() {
>     outS1 = !outS1;
>     counter++;
>     outS2 = 1;
>     printf("Button OK : %d \r\n", counter);
>     outS2 = 0;
> }
>
> int main()
> {
>     printf("ProTIS / LEnsE \n");
>     inBP.fall(&increment_cpt);   // interruption sur front descendant
>     while (true)
>     {
>         wait_us(10);             // boucle principale « vide »
>     }
> }
> \end{verbatim}
>
> **Éléments mis en œuvre**
>
> - **Sorties numériques** \texttt{outS1} (\texttt{PA\_4},
>     sortie BNC \texttt{S1} de la carte TUNIS) et \texttt{outS2}
>     (\texttt{PA\_5}, sortie BNC \texttt{S2}).
> - **Entrée à interruption** \texttt{inBP} (\texttt{PC\_13}) :
>     \texttt{InterruptIn}, ici sur front *descendant*
>     (\texttt{fall}) car le bouton est actif à l'état bas.
> - **Routine d'interruption** \texttt{increment\_cpt()} :
>     exécutée automatiquement à chaque front descendant.
> - **Variable globale** \texttt{counter}, partagée entre
>     la routine et le reste du programme.
> - **Console série** via \texttt{printf}.
> - **Boucle principale** qui n'effectue aucune tâche utile :
>     tout le travail se fait « sur événement ».
>
> **Chronogramme attendu**
>
> À chaque appui : \texttt{S1} change d'état (un appui sur deux la
> met à 1, l'autre à 0 : sa période est donc celle de *deux*
> appuis) ; \texttt{S2} émet une impulsion dont la largeur est la
> durée de l'appel à \texttt{printf}, plus celle de l'écriture de la
> broche (négligeable). Entre deux appuis, rien ne bouge : le
> microcontrôleur n'exécute que la boucle vide.
> \begin{verbatim}
> Bouton   ‾‾‾‾‾‾\_______/‾‾‾‾‾‾‾‾‾‾‾‾‾\_____/‾‾‾‾‾
> S1       ______/‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾\_________
> S2       ______|‾|______________________|‾|______   (largeur = durée printf)
> \end{verbatim}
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


**q1.** Quels sont les éléments mis en œuvre dans ce programme (entrées,
sorties, interruption, variables, périphériques de communication) ?
À quel moment est appelée la fonction \texttt{increment\_cpt()} ?

> [!tip]- 💡 Coup de pouce
> Repérer les types MBED (\texttt{DigitalOut}, \texttt{InterruptIn}),
> la ligne \texttt{inBP.fall(...)} et le contenu de la boucle
> \texttt{while(true)}.


> [!success]- ✅ Correction
> À chaque front descendant sur PC_13 (appui sur le bouton), indépendamment de la boucle principale.


> [!example]- 📝 Solution détaillée
> **Inventaire**
>
> Deux sorties numériques (\texttt{outS1}, \texttt{outS2}), une
> entrée à interruption (\texttt{inBP}), une routine
> d'interruption, une variable globale (\texttt{counter}) et la
> liaison série (\texttt{printf}). La routine est enregistrée par
> \texttt{inBP.fall(\&increment\_cpt)} et appelée par le
> matériel à *chaque front descendant* de \texttt{PC\_13} ;
> la boucle \texttt{while} ne l'appelle jamais.


**q2.** Visualiser \texttt{S1} et \texttt{S2} à l'oscilloscope pour un
appui, puis pour plusieurs appuis. Décrire le fonctionnement par un
organigramme et un chronogramme.

> [!tip]- 💡 Coup de pouce
> Déclencher sur le front montant de \texttt{S2}, en mode monocoup
> (*single*) pour capturer un appui isolé.


> [!success]- ✅ Correction
> S1 bascule à chaque appui ; S2 émet une impulsion dont la largeur est la durée du printf.


> [!example]- 📝 Solution détaillée
> **Organigramme**
>
> \begin{verbatim}
> Initialisation : printf("ProTIS / LEnsE"), inBP.fall(&increment_cpt)
>         |
>         v
> Boucle infinie : wait_us(10)  <---------------------+
>         |                                            |
> [front descendant sur PC_13] --> ISR :               |
>                                  S1 = !S1            |
>                                  counter++           |
>                                  S2 = 1              |
>                                  printf(...)         |
>                                  S2 = 0 -------------+ (retour boucle)
> \end{verbatim}


**q3.** Compléter l'en-tête du fichier (rôle du programme en 2 lignes,
brochage, carte testée) et commenter le code.

> [!tip]- 💡 Coup de pouce
> La ligne \texttt{This code (explain in 2 lines ...)} doit être
> remplacée par une description du *rôle* du programme, pas de
> son fonctionnement ligne à ligne.


> [!success]- ✅ Correction
> En-tête complété : rôle, brochage, carte, auteur ; commentaires sur chaque bloc.


> [!example]- 📝 Solution détaillée
> **En-tête proposé**
>
> \begin{verbatim}
> /*
>  *  Interruption externe sur le bouton de la carte Nucleo.
>  *  A chaque appui : inversion de S1, comptage et affichage du
>  *  nombre d'appuis ; S2 encadre l'affichage (mesure de duree).
>  *****************************************************************
>  *  Pinout :
>  *      - outS1 (PA_4) / Sortie du systeme (basculee a chaque appui)
>  *      - outS2 (PA_5) / Sortie de mesure du temps d'execution
>  *      - inBP  (PC_13) / Bouton bleu, actif a l'etat BAS,
>  *                        mode interruption sur front descendant
>  *****************************************************************
>  *  Teste avec carte Nucleo L476RG + TUNIS / Mbed OS 6
>  *****************************************************************
>  *  Auteur : (binome) - Creation : (date)
>  */
> \end{verbatim}
> Dans le corps du programme : un commentaire par déclaration
> (rôle de chaque variable), un commentaire expliquant pourquoi
> \texttt{fall} (bouton actif à l'état bas), un commentaire sur la
> boucle vide (« tout se passe en interruption »).


**q4.** Proposer un protocole de mesure (a) de la durée d'exécution d'une
instruction ou d'un bloc d'instructions, (b) du temps de répétition
d'une action.

> [!tip]- 💡 Coup de pouce
> Une sortie numérique mise à 1 avant et à 0 après le bloc à mesurer
> est le marqueur ; quel paramètre de l'oscilloscope lit-on ?


> [!success]- ✅ Correction
> (a) Largeur d'impulsion d'une sortie qui encadre le bloc ; (b) période d'une sortie qui bascule à chaque exécution.


> [!example]- 📝 Solution détaillée
> **Protocole**
>
> **(a) Durée d'exécution.** Mettre une sortie à 1 juste
> avant, à 0 juste après le bloc ; mesurer la largeur de l'impulsion
> ; répéter la mesure (au moins 10 fois) pour estimer la dispersion
> ; mesurer aussi une impulsion « à vide » (deux écritures
> consécutives, sans bloc entre elles) pour estimer le coût de
> l'écriture de la broche elle-même et le retrancher.
> **(b) Répétition.** Faire basculer une sortie à chaque
> exécution de l'action ; la période du signal vaut deux fois le
> temps de répétition ; mesurer sur plusieurs périodes pour
> moyenner la gigue (*jitter*).


> [!note]- 🔗 Liens avec d'autres disciplines
> **Électronique**
>
> Les rebonds d'un contact mécanique sont des oscillations amorties
> de quelques millisecondes qui créent plusieurs fronts ; ils se
> traitent par un filtre RC matériel ou par un anti-rebond logiciel
> (temps mort après le premier front).
>
> **Informatique**
>
> Une variable partagée entre une routine d'interruption et le
> programme principal doit être déclarée \texttt{volatile} pour que
> le compilateur ne l'optimise pas, et ses accès doivent rester
> atomiques.


> [!warning]- 🪤 Écueils classiques
> **Confondre la période de S1 et le temps entre appuis**
>
> \texttt{S1} bascule à *chaque* appui : une période complète
> correspond à *deux* appuis. Faire dessiner le chronogramme
> avant de mesurer.
>
> **Compteur qui saute de plusieurs unités**
>
> Les rebonds mécaniques génèrent plusieurs fronts descendants par
> appui. Observer le bouton à l'oscilloscope avant de conclure à un
> bug du code. Le bouton bleu de la Nucléo comporte un filtrage
> matériel, qui peut être insuffisant : ne pas le supposer parfait.
>
> **\texttt{printf} dans une routine d'interruption**
>
> Le code fourni le fait pour des besoins de mesure, mais c'est en
> général déconseillé : une ISR doit être très courte (changer un
> drapeau, copier une valeur). Les affichages se font dans la boucle
> principale à partir d'un drapeau positionné par l'ISR. Le
> comportement exact de \texttt{printf} en interruption dépend du
> profil MBED-OS (bare-metal ou RTOS complet).
>
> **Console muette**
>
> Aucun message : vérifier le port COM, la vitesse (bauds) de TeraTerm
> par rapport à celle du projet, et l'appui sur Reset après téléversement.


> [!tip]- 🎙️ Conseils d'animation
> **Faire prédire avant de mesurer**
>
> Demander à chaque binôme d'estimer la durée du \texttt{printf} (ordre
> de grandeur : µs, ms ou dizaines de ms ?) avant de brancher
> l'oscilloscope. L'écart avec la mesure est le vrai apprentissage de
> la séance.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Une interruption exécute une routine courte sur événement ; une
> sortie numérique encadrant une instruction transforme un temps
> d'exécution en largeur d'impulsion mesurable à l'oscilloscope ;
> tout code rendu porte un en-tête complété et des commentaires utiles.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex5-interruptions-sur-evenements-externes-scrutation-contre-interruption|Exercice 5 — Interruptions sur événements externes : scrutation contre interruption]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex6-sorties-modulees-en-largeur-d-impulsion-pwm-variation-de-luminosite-d-une-led|Exercice 6 — Sorties modulées en largeur d'impulsion (PWM) : variation de luminosité d'une LED]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-c-pilotage-d-un-composant-de-puissance-moteur-a-courant-continu-ou-bandeau-de-leds-rgb/ex1-pilotage-en-vitesse-d-un-moteur-a-courant-continu-par-pont-en-h-pololu-4843-encodeur-en-quadrature|Exercice 1 — Pilotage en vitesse d'un moteur à courant continu par pont en H (Pololu 4843, encodeur en quadrature)]]

