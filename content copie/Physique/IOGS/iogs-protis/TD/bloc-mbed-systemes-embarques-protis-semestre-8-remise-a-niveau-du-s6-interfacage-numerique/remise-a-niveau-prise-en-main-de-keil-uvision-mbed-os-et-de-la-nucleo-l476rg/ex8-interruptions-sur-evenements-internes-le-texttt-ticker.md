---
title: "Exercice 8 — Interruptions sur événements internes : le \\texttt{Ticker}"
tags:
  - td
  - bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique
---

[[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/index|⬅ Retour]] · <a href="/pdfs/td01_Protis_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td01_Protis_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td01_Protis_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td01_Protis_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 8. Interruptions sur événements internes : le \texttt{Ticker} *(facultatif)*

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 30 min · Type : Test de code fourni et programmation*

On teste \texttt{interrupt\_on\_ticker.cpp} (exemple du LEnsE), on explique
son fonctionnement en traçant des chronogrammes, puis on active ou
désactive l'action périodique par un bouton-poussoir, uniquement par
interruptions.

> [!question]- 🪝 Accroche
> **Le métronome du microcontrôleur**
>
> *Durée de l'introduction : 3 min*
>
> *Comment exécuter une action exactement toutes les $0{,}5$ s sans que la boucle principale ait besoin de compter le temps ?*
>
> **Le \texttt{Ticker} est un temporisateur matériel** : il déclenche une interruption à intervalle régulier, indépendamment de la boucle principale.


> [!abstract]- 🧠 À savoir avant
> **Interruptions externes**
>
> Exercice précédent.


> [!info]- 🎯 Ce que tu sauras faire
> **Programmer une action périodique**
>
> Déclarer un \texttt{Ticker}, lui attacher une routine et une période.
>
> **Tracer un chronogramme**
>
> Représenter événements, routine et sorties dans le temps.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Syntaxe de la période**
>
> Le sujet de remise à niveau utilise une durée en secondes (flottant) ; les versions récentes de MBED-OS 6 préfèrent une durée typée (par exemple \texttt{500ms}, comme dans les gabarits ProTIS). Les deux écritures sont à connaître.


> [!tip]- 📖 Rappel de cours
> **Mise en œuvre**
>
> \begin{verbatim}
> Ticker tik;                       // hors de toute fonction
> DigitalOut led1(D10);
>
> void tik_ISR(void) {
>     bool led_state = led1;
>     led1 = !led_state;
> }
>
> int main() {
>     tik.attach(&tik_ISR, 500ms);  // ou 0.5 (secondes) selon la version
>     while (true) { }
> }
> \end{verbatim}
> La LED change d'état toutes les $0{,}5$ s : période de clignotement
> $1$ s.
>
> **Programme demandé (activer/désactiver)**
>
> \begin{verbatim}
> #include "mbed.h"
> Ticker      tik;
> InterruptIn sw(D7);
> DigitalOut  led(D10);
> volatile bool actif = false;
>
> void tik_ISR()  { led = !led; }
> void sw_ISR()   {
>     actif = !actif;
>     if (actif) tik.attach(&tik_ISR, 500ms);
>     else       tik.detach();
> }
>
> int main() {
>     sw.fall(&sw_ISR);
>     while (true) { }
> }
> \end{verbatim}
>
> **Variante recommandée : drapeau levé par le Ticker**
>
> Même principe pour le \texttt{Ticker} : la routine ne fait que lever un
> drapeau (ou accumuler une mesure) ; l'affichage est fait dans \texttt{main}.
> \begin{verbatim}
> Ticker horloge;
> volatile bool evenement = false;
>
> void tick() { evenement = true; }
>
> int main() {
>     horloge.attach(&tick, 500ms);     // toutes les 0,5 s
>     while (true) {
>         if (evenement) {
>             evenement = false;
>             /* traitement : lecture ADC, calcul, affichage... */
>         }
>         thread_sleep_for(10);
>     }
> }
> \end{verbatim}
> Condition : la durée du traitement doit rester inférieure à la période du
> \texttt{Ticker}, sinon des événements sont fusionnés (le drapeau est déjà levé).


**q1.** Tester et expliquer \texttt{interrupt\_on\_ticker.cpp} en traçant les chronogrammes.

> [!tip]- 💡 Coup de pouce
> Tracer sur un même axe le ticker et l'état de la LED.


> [!success]- ✅ Correction
> La LED bascule toutes les 0,5 s.


> [!example]- 📝 Solution détaillée
> **Explication**
>
> Le ticker appelle \texttt{tik\_ISR()} toutes les $0{,}5$ s ; elle inverse la LED ; la boucle principale n'intervient pas.


**q2.** Activer ou désactiver l'action périodique par un bouton, uniquement par interruptions.

> [!tip]- 💡 Coup de pouce
> Utiliser \texttt{attach} et \texttt{detach}.


> [!success]- ✅ Correction
> Voir le programme demandé.


> [!example]- 📝 Solution détaillée
> **Programme**
>
> Le bouton bascule un drapeau et attache ou détache le ticker.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Temps réel**
>
> Une tâche périodique doit terminer avant l'échéance suivante.


> [!warning]- 🪤 Écueils classiques
> **Période trop courte**
>
> Routine plus longue que la période : le système décroche.
>
> **Oublier \texttt{detach}**
>
> La routine continue d'être appelée.


> [!tip]- 🎙️ Conseils d'animation
> **Faire tracer le chronogramme avant de coder**
>
> Ticker, bouton, LED sur la même échelle de temps.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> \texttt{Ticker.attach(routine, période)} exécute la routine à intervalle régulier ; \texttt{detach()} l'arrête.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-a-systemes-embarques-et-interruptions-mesures-de-temps-a-l-oscilloscope/ex2-interruption-interne-echantillonnage-a-frequence-fixe-avec-un-texttt-ticker-texttt-protis-template-nucleo-ticker-cpp|Exercice 2 — Interruption interne : échantillonnage à fréquence fixe avec un \texttt{Ticker} (\texttt{PROTIS\_TEMPLATE\_NUCLEO\_TICKER.CPP})]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-b-traitement-du-signal-embarque-moyenne-glissante-capteur-analogique/ex1-moyenne-glissante-sur-10-echantillons-acquisition-filtrage-et-restitution-analogique|Exercice 1 — Moyenne glissante sur 10 échantillons : acquisition, filtrage et restitution analogique]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-b-traitement-du-signal-embarque-moyenne-glissante-capteur-analogique/ex2-capteur-analogique-acquisition-a-intervalle-regulier-avec-moyennage-sur-n-points|Exercice 2 — Capteur analogique : acquisition à intervalle régulier avec moyennage sur $N$ points]]

