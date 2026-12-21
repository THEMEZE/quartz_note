---
title: "Exercice 1 — Pilotage en vitesse d'un moteur à courant continu par pont en H (Pololu 4843, encodeur en quadrature)"
tags:
  - td
  - bloc-mbed-systemes-embarques-protis-semestre-8
---

[[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-c-pilotage-d-un-composant-de-puissance-moteur-a-courant-continu-ou-bandeau-de-leds-rgb/index|⬅ Retour]] · <a href="/pdfs/td04_Protis_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td04_Protis_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td04_Protis_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td04_Protis_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 1. Pilotage en vitesse d'un moteur à courant continu par pont en H (Pololu 4843, encodeur en quadrature)

*Difficulté ●●●●○ · ⏱ 120 min · Type : Câblage, programmation et caractérisation d'un étage de puissance*

On veut piloter un moteur à courant continu en vitesse, dans les deux
sens, avec le pont en H de la carte TUNIS. La vitesse est imposée par une
tension analogique (entrée \texttt{E1} par exemple) ; le sens est choisi
par le bouton-poussoir de la carte Nucléo. Il faut câbler le moteur,
écrire le programme de pilotage, tester le système, afficher et
commenter les signaux A et B de l'encodeur (recopiés sur les sorties
BNC \texttt{S1} et \texttt{S2}) et réaliser le schéma fonctionnel du
dispositif. Cet exercice est à traiter à la place de celui sur le bandeau
de LEDs RGB selon l'élément de puissance attribué.

> [!question]- 🪝 Accroche
> **Pourquoi ne pas brancher le moteur sur la carte ?**
>
> *Durée de l'introduction : 4 min*
>
> *Une broche de la Nucléo délivre quelques milliampères sous $3{,}3$ V. Un moteur 12 V consomme des centaines de milliampères au démarrage. Comment commander l'un avec l'autre ?*
>
> **Un étage de puissance adapte tension et courant** : la carte ne fournit que de l'information (signaux logiques) ; le pont en H, alimenté par une source séparée, commute le courant du moteur. Piloter par **PWM** permet de régler la puissance moyenne sans perte linéaire.


> [!abstract]- 🧠 À savoir avant
> **Sorties PWM**
>
> \texttt{PwmOut}, période et rapport cyclique (TP de prise en main).
>
> **Interruptions externes**
>
> \texttt{InterruptIn} sur fronts montants et descendants, pour lire
> l'encodeur.


> [!info]- 🎯 Ce que tu sauras faire
> **Piloter la vitesse d'un moteur par PWM**
>
> Faire correspondre la tension de consigne au rapport cyclique et
> le sens de rotation à celle des deux entrées du pont qui reçoit la PWM.
>
> **Utiliser un étage de puissance**
>
> Comprendre le rôle du pont en H, de l'alimentation séparée et de
> la masse commune.
>
> **Exploiter un encodeur en quadrature**
>
> Observer les signaux A et B, déterminer le sens et la vitesse.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Sécurité et alimentation**
>
> Alimentation maximale du moteur : $12$ V, à brancher sur le
> connecteur d'alimentation de la carte (alimentation de laboratoire à
> limitation de courant). Mettre l'alimentation hors tension pour
> tout câblage.
>
> **Points à vérifier sur la carte avant la séance**
>
> (1) D'après le schéma de la carte, les entrées \texttt{E1}/\texttt{E2}
> sont couplées par un condensateur : une tension continue appliquée au
> BNC est bloquée. Pour une consigne continue de vitesse, utiliser un
> potentiomètre branché directement sur \texttt{A0}. (2) La tension
> d'alimentation de l'encodeur et les niveaux de ses sorties sont à
> confronter aux entrées $3{,}3$ V de la Nucléo : sujet et
> documentation Pololu indiquent des plages d'alimentation
> différentes. Vérifier le câblage fourni par le connecteur de la carte.


> [!tip]- 📖 Rappel de cours
> **Affectation des broches (carte TUNIS)**
>
> \begin{center}
> \begin{tabular}{lll}
> \hline
> Fonction & Repère & Broche Nucléo \\
> \hline
> PWM entrée 1 du pont & PWM1 & \texttt{PB\_6} / D10 \\
> PWM entrée 2 du pont & PWM2 & \texttt{PC\_7} / D9 \\
> Défaut du pont & EF & \texttt{PA\_7} / D11 \\
> Encodeur voie A & SA & \texttt{PB\_8} / D15 \\
> Encodeur voie B & SB & \texttt{PB\_9} / D14 \\
> Consigne de vitesse & E1 & \texttt{PA\_0} / A0 \\
> Recopie voies A, B & S1, S2 & \texttt{PA\_4}, \texttt{PA\_5} \\
> \hline
> \end{tabular}
> \end{center}
>
> **Principe du pont en H**
>
> Le pont est commandé par deux entrées logiques (\texttt{IN1},
> \texttt{IN2}, ici \texttt{PWM1} et \texttt{PWM2}). En appliquant une
> PWM sur une entrée et en maintenant l'autre à $0$, le moteur tourne
> dans un sens avec une tension moyenne proportionnelle au rapport
> cyclique ; en échangeant les rôles, il tourne dans l'autre sens. La
> table de vérité exacte (freinage, roue libre, défaut) se lit dans la
> documentation du circuit de la carte (TLE5205-2).
>
> **Encodeur en quadrature**
>
> Deux voies A et B décalées d'un quart de période : sur un front
> de A, le niveau de B indique le sens. Résolution selon le mode de
> comptage : $4\times$ (fronts montants et descendants des deux
> voies), $2\times$ ou $1\times$.
> Avec le rapport de réduction $20{,}4$ et $48$ comptes par tour de
> moteur en comptage $4\times$ (valeur à confirmer dans la
> documentation Pololu) :
> $$N_{\rm tour}=48\times20{,}4\approx979$$
> comptes par tour de l'arbre de sortie, soit une résolution
> angulaire de $360/979\approx0{,}37^\circ$.
>
> **Code de principe**
>
> \begin{verbatim}
> #include "mbed.h"
>
> PwmOut      pwm1(PB_6);          // entree IN1 du pont
> PwmOut      pwm2(PC_7);          // entree IN2 du pont
> AnalogIn    inE1(PA_0);          // consigne de vitesse
> InterruptIn inBP(PC_13);         // bouton : sens de rotation
> InterruptIn encA(PB_8);          // voie A de l'encodeur
> DigitalIn   encB(PB_9);          // voie B
> DigitalOut  outS1(PA_4);         // recopie voie A
> DigitalOut  outS2(PA_5);         // recopie voie B
> Ticker      tik;
>
> volatile bool  sens = true;      // true : sens 1
> volatile long  comptes = 0;      // position de l'encodeur
>
> void change_sens() { sens = !sens; }
>
> void isr_enc() {                 // front de A (montant ou descendant)
>     outS1 = encA;  outS2 = encB;
>     if (encA == encB) comptes++; else comptes--;
> }
>
> void commande() {                // toutes les 20 ms
>     float rc = inE1.read();      // rapport cyclique 0..1
>     if (sens) { pwm2.write(0.0f); pwm1.write(rc); }
>     else      { pwm1.write(0.0f); pwm2.write(rc); }
> }
>
> int main() {
>     pwm1.period_us(50);          // 20 kHz
>     pwm2.period_us(50);
>     inBP.fall(&change_sens);
>     encA.rise(&isr_enc);
>     encA.fall(&isr_enc);
>     tik.attach(&commande, 20ms);
>     while (true) { wait_us(10); }
> }
> \end{verbatim}
> Le sens de comptage dépend du câblage : inverser le test
> \texttt{encA == encB} si le signe est opposé au sens physique. Un
> changement de sens à pleine vitesse est brutal : ajouter une
> rampe ou un temps d'arrêt (voir approfondissement).


**q1.** Câbler le moteur sur la carte TUNIS (alimentation, pont en H,
encodeur) et dessiner le schéma fonctionnel du dispositif.

> [!tip]- 💡 Coup de pouce
> Blocs : consigne, bouton, microcontrôleur, pont en H, moteur,
> encodeur, alimentation de puissance.


> [!success]- ✅ Correction
> Schéma : consigne/bouton → Nucléo → PWM1/PWM2 → pont en H (12 V) → moteur → encodeur → SA/SB → Nucléo.


> [!example]- 📝 Solution détaillée
> **Schéma fonctionnel**
>
> \begin{verbatim}
> E1 (consigne) --\
>                  >--> Nucleo --PWM1/PWM2--> Pont en H --> Moteur
> Bouton (sens) --/      ^                     ^   (12 V)     |
>                        |                     |              v
>                        +------ SA, SB <------+--- Encodeur -+
> \end{verbatim}
> Les fils d'alimentation du moteur sont repérés par les couleurs
> rouge et noir de la documentation, les voies A et B de
> l'encodeur par les fils jaune et blanc.


**q2.** Réaliser le programme de pilotage (vitesse par \texttt{E1}, sens par
le bouton) puis tester le système et rédiger un rapport de test.

> [!tip]- 💡 Coup de pouce
> Une PWM sur l'entrée correspondant au sens choisi et $0$ sur
> l'autre.


> [!success]- ✅ Correction
> Voir code de principe ; le rapport indique les essais, résultats et écarts.


> [!example]- 📝 Solution détaillée
> **Rapport de test**
>
> Pour chaque essai : consigne, sens, vitesse mesurée
> (tr/min) ; tracer la vitesse en fonction du rapport cyclique ;
> repérer la zone morte et la saturation. Commenter la linéarité.


**q3.** Afficher et commenter les signaux A et B de l'encodeur pour les
deux sens de rotation.

> [!tip]- 💡 Coup de pouce
> Sur un front montant de A, quel est le niveau de B dans chaque
> sens ?


> [!success]- ✅ Correction
> Les voies sont déphasées de 90° ; l'ordre des fronts s'inverse avec le sens.


> [!example]- 📝 Solution détaillée
> **Commentaire**
>
> Dans un sens, B est à l'état haut sur le front montant de A ;
> dans l'autre sens, B est à l'état bas. La période mesurée donne
> la vitesse : $f_A=12\times n_{\rm sortie}\times20{,}4/60$
> pour $n_{\rm sortie}$ en tr/min.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Électronique de puissance**
>
> Le pont en H est un hacheur quatre quadrants ; la masse commune
> entre la partie logique et l'alimentation de puissance est
> indispensable à la référence des signaux de commande.
>
> **Automatique**
>
> Cet exercice est une *commande en boucle ouverte* ; l'encodeur
> permet de fermer la boucle (asservissement de vitesse ou de
> position) dans la suite du projet.


> [!warning]- 🪤 Écueils classiques
> **Moteur qui ne démarre pas à faible rapport cyclique**
>
> Les frottements secs imposent un seuil de tension : le moteur ne
> tourne qu'à partir d'un rapport cyclique minimal (zone morte).
>
> **Alimentation de puissance non commune avec la logique**
>
> Sans masse commune, les signaux de commande n'ont pas de référence.
>
> **Inversion brutale du sens**
>
> Fait appel à un courant de crête élevé et peut faire déclencher la
> limitation de l'alimentation ou le défaut (\texttt{EF}) du pont.
>
> **Comptage faussé**
>
> Les routines d'interruption de l'encodeur doivent rester très
> courtes ; ne pas y mettre de \texttt{printf}. Une variable partagée
> est \texttt{volatile}.


> [!tip]- 🎙️ Conseils d'animation
> **Valider par étapes**
>
> (1) Moteur seul, rapport cyclique fixe ; (2) ajout de la consigne
> \texttt{E1} ; (3) ajout du bouton ; (4) ajout de l'encodeur. Un
> binôme qui câble tout d'un coup ne sait pas localiser le défaut.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> La carte commande, le pont en H alimente : la vitesse se règle par
> le rapport cyclique, le sens par l'entrée du pont qui reçoit la PWM ;
> l'encodeur en quadrature donne le sens et la vitesse par comptage.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex6-sorties-modulees-en-largeur-d-impulsion-pwm-variation-de-luminosite-d-une-led|Exercice 6 — Sorties modulées en largeur d'impulsion (PWM) : variation de luminosité d'une LED]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex9-application-integree-regler-la-luminosite-d-une-led-avec-un-potentiometre-acquisition-traitement-commande|Exercice 9 — Application intégrée : régler la luminosité d'une LED avec un potentiomètre (acquisition, traitement, commande)]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-c-pilotage-d-un-composant-de-puissance-moteur-a-courant-continu-ou-bandeau-de-leds-rgb/ex2-pilotage-d-un-bandeau-de-leds-rgb-12-v-par-transistors-mosfet-irl540-et-pwm|Exercice 2 — Pilotage d'un bandeau de LEDs RGB 12 V par transistors MOSFET IRL540 et PWM]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-d-premier-systeme-du-capteur-analogique-au-moteur/ex1-premier-systeme-piloter-le-moteur-a-courant-continu-a-partir-d-une-grandeur-physique-mesuree-par-le-capteur-analogique|Exercice 1 — Premier système : piloter le moteur à courant continu à partir d'une grandeur physique mesurée par le capteur analogique]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex5-interruptions-sur-evenements-externes-scrutation-contre-interruption|Exercice 5 — Interruptions sur événements externes : scrutation contre interruption]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-a-systemes-embarques-et-interruptions-mesures-de-temps-a-l-oscilloscope/ex1-interruption-externe-bouton-poussoir-et-mesure-d-un-temps-d-execution-texttt-protis-template-nucleo-interrupt-cpp|Exercice 1 — Interruption externe : bouton-poussoir et mesure d'un temps d'exécution (\texttt{PROTIS\_TEMPLATE\_NUCLEO\_INTERRUPT.CPP})]]

