---
title: "Exercice 2 — Pilotage d'un bandeau de LEDs RGB 12 V par transistors MOSFET IRL540 et PWM"
tags:
  - td
  - bloc-mbed-systemes-embarques-protis-semestre-8
---

[[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-c-pilotage-d-un-composant-de-puissance-moteur-a-courant-continu-ou-bandeau-de-leds-rgb/index|⬅ Retour]] · <a href="/pdfs/td04_Protis_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td04_Protis_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td04_Protis_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td04_Protis_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 2. Pilotage d'un bandeau de LEDs RGB 12 V par transistors MOSFET IRL540 et PWM

*Difficulté ●●●○○ · ⏱ 90 min · Type : Câblage, programmation et caractérisation d'un étage de puissance*

On veut piloter la couleur d'un bandeau de LEDs RGB (12 V) à l'aide de
transistors MOSFET de type IRL540. L'intensité de chaque couleur est
imposée par une tension analogique (entrées \texttt{E1}, \texttt{E2}
par exemple). Il faut câbler le bandeau avec un étage de puissance,
réaliser le programme de pilotage, tester le système, rédiger un
rapport de test et réaliser le schéma fonctionnel. Cet exercice
remplace celui sur le moteur selon l'élément de puissance attribué.

> [!question]- 🪝 Accroche
> **Un interrupteur commandé en tension**
>
> *Durée de l'introduction : 3 min*
>
> *Pour dimmer une LED de $12$ V à partir d'une broche à $3{,}3$ V, peut-on faire varier la tension de sortie de la broche ? Que faire à la place ?*
>
> **On ne fait pas varier la tension, on découpe** : le MOSFET se comporte comme un interrupteur fermé ou ouvert ; la PWM règle la fraction du temps où la LED est allumée, donc la puissance moyenne. L'œil, qui moyenne les variations rapides, perçoit une intensité proportionnelle au rapport cyclique.


> [!abstract]- 🧠 À savoir avant
> **Sorties PWM**
>
> \texttt{PwmOut} : fréquence et rapport cyclique.
>
> **Transistor MOSFET**
>
> Grille (G), drain (D), source (S) ; commande en tension
> $V_{GS}$ ; conduction entre D et S au-delà d'un seuil.


> [!info]- 🎯 Ce que tu sauras faire
> **Adapter tension et courant**
>
> Comprendre pourquoi une broche $3{,}3$ V ne peut pas piloter
> directement une charge $12$ V à courant élevé.
>
> **Piloter trois voies indépendantes**
>
> Assigner une sortie PWM et une consigne à chaque couleur.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Nombre de sorties PWM**
>
> La carte TUNIS ne présente que deux PWM dédiées (\texttt{PWM1} sur
> \texttt{PB\_6}, \texttt{PWM2} sur \texttt{PC\_7}) pour trois
> couleurs et deux entrées analogiques : la troisième voie
> (\texttt{PWM} sur une autre broche libre compatible PWM, par
> exemple \texttt{PB\_10}) et sa consigne (potentiomètre, ou
> combinaison de \texttt{E1} et \texttt{E2}) font partie du travail
> de conception.
>
> **Valeurs à vérifier dans la documentation IRL540**
>
> Seuil de grille, résistance à l'état passant à $V_{GS}=3{,}3$ V,
> puissance dissipée. Vérifier que le courant du bandeau utilisé est
> compatible avec un pilotage à $3{,}3$ V.


> [!tip]- 📖 Rappel de cours
> **Schéma d'une voie**
>
> \begin{verbatim}
>       +12 V
>         |
>   bandeau (LED + resistance integree)
>         |
>         D
> PWM --- G   IRL540
>   |     S
>  R_GS   |
>   |     |
>  GND---GND (masse commune avec la Nucleo)
> \end{verbatim}
> $R_{GS}$ (de l'ordre de la dizaine de k$\Omega$) maintient la
> grille à $0$ V lorsque la broche est en haute impédance (au
> démarrage), pour que le bandeau soit éteint. Les masses de la
> Nucléo et de l'alimentation $12$ V sont reliées.
>
> **Ordre de grandeur du courant**
>
> À pleine puissance un bandeau trichrome consomme $7$ W par mètre
> sous $12$ V :
> $$I=\frac{P}{U}=\frac{7}{12}\approx0{,}58\ \text{A par mètre}$$
> répartis entre les trois couleurs (de l'ordre de $0{,}2$ A par
> couleur et par mètre si la répartition est uniforme ; à
> confirmer par mesure). La broche de la Nucléo n'en fournit qu'une
> infime fraction : d'où le MOSFET.
>
> **Code de principe**
>
> \begin{verbatim}
> #include "mbed.h"
>
> PwmOut   pwmR(PB_6);        // PWM1 : rouge
> PwmOut   pwmG(PC_7);        // PWM2 : vert
> PwmOut   pwmB(PB_10);       // 3e PWM : bleu
> AnalogIn inE1(PA_0);        // consigne rouge
> AnalogIn inE2(PA_1);        // consigne vert
> AnalogIn inPot(PB_0);       // consigne bleu (potentiometre sur A3)
> Ticker   tik;
>
> void update() {
>     pwmR.write(inE1.read());
>     pwmG.write(inE2.read());
>     pwmB.write(inPot.read());
> }
>
> int main() {
>     pwmR.period_us(1000);   // 1 kHz : pas de scintillement visible
>     pwmG.period_us(1000);
>     pwmB.period_us(1000);
>     tik.attach(&update, 20ms);
>     while (true) { wait_us(10); }
> }
> \end{verbatim}
> Attention : \texttt{PA\_4} et \texttt{PA\_5} sont les sorties
> \texttt{S1} et \texttt{S2} de la carte TUNIS : choisir pour la
> troisième consigne une broche libre (ici \texttt{PB\_0}, entrée
> analogique A3).


**q1.** Câbler le bandeau à l'aide d'un étage de puissance (un MOSFET par
couleur) et dessiner le schéma fonctionnel du dispositif.

> [!tip]- 💡 Coup de pouce
> Blocs : consignes, Nucléo, PWM, MOSFET, bandeau, alimentation
> $12$ V ; masse commune.


> [!success]- ✅ Correction
> Consignes → Nucléo → PWM (3 voies) → MOSFET IRL540 → bandeau 12 V.


> [!example]- 📝 Solution détaillée
> **Schéma fonctionnel**
>
> \begin{verbatim}
> E1, E2, pot --> Nucleo --PWM R,V,B--> IRL540 x3 --> Bandeau RGB
>                                          ^              ^
>                                        GND commun     +12 V
> \end{verbatim}


**q2.** Réaliser le programme de pilotage, tester le système et rédiger un
rapport de test.

> [!tip]- 💡 Coup de pouce
> Tester une couleur à la fois, puis les mélanges.


> [!success]- ✅ Correction
> Voir code de principe ; rapport : essais, résultats, écarts.


> [!example]- 📝 Solution détaillée
> **Rapport de test**
>
> Pour chaque couleur : relation consigne $\to$ rapport cyclique
> (oscilloscope sur la grille) $\to$ intensité perçue. Mesurer le
> courant d'alimentation à pleine puissance et le comparer à
> $0{,}58$ A par mètre de bandeau.


**q3.** Pourquoi un MOSFET est-il nécessaire entre la Nucléo et le bandeau ?

> [!tip]- 💡 Coup de pouce
> Comparer la tension et le courant demandés par le bandeau à ce que
> fournit une broche.


> [!success]- ✅ Correction
> La broche fournit 3,3 V et quelques mA ; le bandeau demande 12 V et plusieurs centaines de mA.


> [!example]- 📝 Solution détaillée
> **Adaptation de niveau et amplification**
>
> Le MOSFET adapte le niveau (commande $3{,}3$ V, charge $12$ V) et
> amplifie le courant (la grille ne consomme presque pas de
> courant statique, le drain en conduit plusieurs centaines de
> mA). Il agit comme un interrupteur dont la commande est
> isolée en courant de la charge.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Électronique de puissance**
>
> Le MOSFET en commutation dissipe peu : à l'état passant sa
> résistance est faible, à l'état bloqué le courant est nul.
>
> **Photométrie**
>
> Le flux lumineux moyen est proportionnel au courant moyen donc au
> rapport cyclique, tant que le rendement de la LED ne dépend pas du
> courant instantané.


> [!warning]- 🪤 Écueils classiques
> **Masses non reliées**
>
> Si la masse de l'alimentation $12$ V n'est pas reliée à celle de
> la Nucléo, le MOSFET ne reçoit pas de $V_{GS}$ défini.
>
> **Bandeau branché directement sur la Nucléo**
>
> Risque de détruire la broche : une broche ne délivre que quelques
> milliampères et ne supporte pas $12$ V.
>
> **Absence de résistance de grille à la masse**
>
> Au démarrage, grille flottante : le bandeau peut s'allumer
> aléatoirement.
>
> **Fréquence PWM trop basse**
>
> Scintillement visible ou perturbation de la caméra du téléphone
> (bandes sombres) à des fréquences faibles.


> [!tip]- 🎙️ Conseils d'animation
> **Un test à un canal d'abord**
>
> Faire valider une voie complète (câblage, programme, mesures) avant
> de dupliquer pour les deux autres.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Un MOSFET est un interrupteur commandé en tension ; la PWM règle la
> puissance moyenne ; la masse commune et la résistance de grille à
> la masse sont indispensables.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex6-sorties-modulees-en-largeur-d-impulsion-pwm-variation-de-luminosite-d-une-led|Exercice 6 — Sorties modulées en largeur d'impulsion (PWM) : variation de luminosité d'une LED]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex9-application-integree-regler-la-luminosite-d-une-led-avec-un-potentiometre-acquisition-traitement-commande|Exercice 9 — Application intégrée : régler la luminosité d'une LED avec un potentiomètre (acquisition, traitement, commande)]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-c-pilotage-d-un-composant-de-puissance-moteur-a-courant-continu-ou-bandeau-de-leds-rgb/ex1-pilotage-en-vitesse-d-un-moteur-a-courant-continu-par-pont-en-h-pololu-4843-encodeur-en-quadrature|Exercice 1 — Pilotage en vitesse d'un moteur à courant continu par pont en H (Pololu 4843, encodeur en quadrature)]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-d-premier-systeme-du-capteur-analogique-au-moteur/ex1-premier-systeme-piloter-le-moteur-a-courant-continu-a-partir-d-une-grandeur-physique-mesuree-par-le-capteur-analogique|Exercice 1 — Premier système : piloter le moteur à courant continu à partir d'une grandeur physique mesurée par le capteur analogique]]

