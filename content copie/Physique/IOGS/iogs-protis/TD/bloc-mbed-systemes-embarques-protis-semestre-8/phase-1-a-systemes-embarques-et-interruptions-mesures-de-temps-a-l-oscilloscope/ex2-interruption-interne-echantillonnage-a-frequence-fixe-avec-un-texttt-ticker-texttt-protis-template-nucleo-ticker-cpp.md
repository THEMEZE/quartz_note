---
title: "Exercice 2 — Interruption interne : échantillonnage à fréquence fixe avec un \\texttt{Ticker} (\\texttt{PROTIS\\_TEMPLATE\\_NUCLEO\\_TICKER.CPP})"
tags:
  - td
  - bloc-mbed-systemes-embarques-protis-semestre-8
---

[[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-a-systemes-embarques-et-interruptions-mesures-de-temps-a-l-oscilloscope/index|⬅ Retour]] · <a href="/pdfs/td02_Protis_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td02_Protis_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td02_Protis_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td02_Protis_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a> · <a href="/pdfs/S6_IntNum_TP_Intro_MBED_uvision.pdf" target="_blank" rel="noopener">📄 Introduction</a> · <a href="/pdfs/S8_ProTIS_TP_Intro_MBED_uvision.pdf" target="_blank" rel="noopener">📄 Sujet</a>

### Exercice 2. Interruption interne : échantillonnage à fréquence fixe avec un \texttt{Ticker} (\texttt{PROTIS\_TEMPLATE\_NUCLEO\_TICKER.CPP})

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 75 min · Type : Test, documentation et caractérisation temporelle d'un code fourni*

On fournit \texttt{PROTIS\_TEMPLATE\_NUCLEO\_TICKER.CPP} : un
\texttt{Ticker} appelle toutes les 200 ms une routine
\texttt{sampling()} qui convertit la tension présente sur l'entrée
analogique \texttt{A0} (\texttt{PA\_0}, entrée \texttt{E1} de la
carte TUNIS), compte les mesures et affiche la valeur sur la console
série. Les signaux \texttt{S1} (bascule à chaque mesure) et \texttt{S2}
(encadre l'affichage) permettent de caractériser le système à
l'oscilloscope. Il faut documenter le code, afficher la tension en
volts plutôt que la valeur brute, décrire la méthode de mesure de la
fréquence d'échantillonnage, déterminer la fréquence maximale atteignable
et évaluer l'impact de l'affichage.

> [!question]- 🪝 Accroche
> **Qui donne le tempo ?**
>
> *Durée de l'introduction : 3 min*
>
> *Un voltmètre numérique affiche 5 mesures par seconde. Qui décide du moment exact de chaque mesure : le programme principal, ou autre chose ? Que se passerait-il si l'on demandait 100 000 mesures par seconde ?*
>
> **Un échantillonnage régulier exige un déclencheur matériel** : le \texttt{Ticker} s'appuie sur un temporisateur (*timer*) du microcontrôleur et appelle la routine à intervalle fixe, quoi que fasse le programme principal. La contrainte : **la routine doit se terminer avant l'échéance suivante**, sinon la fréquence réelle est dégradée.


> [!abstract]- 🧠 À savoir avant
> **Interruption externe (exercice précédent)**
>
> Routine d'interruption, sorties \texttt{S1} et \texttt{S2} comme
> marqueurs temporels, console série.
>
> **Conversion analogique-numérique**
>
> Le convertisseur de la Nucléo L476RG a une résolution de 12 bits ;
> \texttt{AnalogIn::read()} renvoie un flottant normalisé dans
> $[0\,;1]$ ; la pleine échelle correspond à la tension d'alimentation
> analogique, ici $3{,}3$ V.


> [!info]- 🎯 Ce que tu sauras faire
> **Échantillonner à fréquence fixe**
>
> Relier la période du \texttt{Ticker} à la fréquence d'échantillonnage
> $f_e = 1/T_e$ et la mesurer à l'oscilloscope.
>
> **Convertir une valeur brute en grandeur physique**
>
> Passer du flottant $[0\,;1]$ à une tension en volts et en afficher
> la valeur sur la console.
>
> **Mettre en évidence une limite de performance**
>
> Déterminer expérimentalement la fréquence d'échantillonnage maximale
> et identifier l'instruction qui la limite.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Le \texttt{printf} est le coupable habituel**
>
> La durée d'une routine d'échantillonnage est le plus souvent
> dominée par l'affichage série, pas par la conversion. Faire
> mesurer les deux (avec et sans \texttt{printf}) pour que les
> étudiants constatent l'écart d'au moins un ordre de grandeur.
>
> **Entrées de la carte TUNIS**
>
> D'après le schéma de la carte, les entrées \texttt{E1}/\texttt{E2}
> (connecteurs BNC) sont couplées par un condensateur de $1\,\mu$F et
> polarisées par un pont $100\,\text{k}\Omega / 100\,\text{k}\Omega$ vers
> $3{,}3$ V : au repos la tension vaut environ $1{,}65$ V (valeur
> lue $\approx0{,}5$) et une composante continue appliquée au BNC est
> bloquée (fréquence de coupure $\approx3$ Hz). À vérifier sur la
> carte avant la séance ; pour mesurer une tension continue, se brancher
> directement sur la broche \texttt{A0}.


> [!tip]- 📖 Rappel de cours
> **Code fourni (extrait, hors en-tête)**
>
> \begin{verbatim}
> #include "mbed.h"
>
> DigitalOut outS1(PA_4);
> DigitalOut outS2(PA_5);
> InterruptIn inBP(PC_13);    // declare mais non utilise ici
> AnalogIn inE1(PA_0);
>
> Ticker tik;
>
> int   counter = 0;          // nombre de mesures effectuees
> float analog_value = 0;     // derniere valeur lue, entre 0.0 et 1.0
>
> void sampling() {
>     outS1 = !outS1;
>     analog_value = inE1.read();
>     counter++;
>     outS2 = 1;
>     printf("Measure [%d] = %lf \r\n", counter, analog_value);
>     outS2 = 0;
> }
>
> int main()
> {
>     printf("ProTIS / LEnsE \n");
>     tik.attach(&sampling, 200ms);   // appel toutes les 200 ms
>     while (true)
>     {
>         wait_us(10);
>     }
> }
> \end{verbatim}
>
> **Chronogramme attendu**
>
> Le \texttt{Ticker} déclenche \texttt{sampling()} toutes les
> $T_e=200$ ms, soit $f_e=5$ Hz. \texttt{S1} change d'état à chaque
> appel : c'est un signal carré de période $2T_e=400$ ms (2,5 Hz).
> \texttt{S2} émet une impulsion par appel, de largeur égale à la durée
> du \texttt{printf}.
> \begin{verbatim}
> Ticker   |      |      |      |      |      |     (T_e = 200 ms)
> S1       ______/‾‾‾‾‾‾‾\_______/‾‾‾‾‾‾‾\______    (periode 2 T_e)
> S2       ______|‾|______|‾|______|‾|______|‾|__    (largeur = duree printf)
> \end{verbatim}
>
> **Valeur brute et tension**
>
> \texttt{read()} renvoie $a=N/4095$ où $N$ est le mot de 12 bits
> converti ; la tension vaut
> $$V_{\rm in} = a\times V_{\rm ref},\qquad V_{\rm ref}=3{,}3\text{ V}.$$
> Le quantum (plus petit écart distinguable) vaut
> $q=V_{\rm ref}/2^{12}\approx0{,}81$ mV.
>
> **Fréquence d'échantillonnage maximale**
>
> Notons $t_{\rm routine}$ la durée de \texttt{sampling()} (lecture
> de l'ADC, bascule des sorties, affichage). La routine doit finir
> avant l'appel suivant : $T_e>t_{\rm routine}$, soit
> $$f_{e,\max}\lesssim\frac{1}{t_{\rm routine}}.$$
> Au-delà, les appels se chevauchent ou sont perdus : la fréquence
> mesurée sur \texttt{S1} cesse de suivre la consigne et la boucle
> principale n'est plus exécutée.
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


**q1.** Décrire le fonctionnement du code (organigramme et chronogramme) et
le documenter : en-tête complété et commentaires.

> [!tip]- 💡 Coup de pouce
> Distinguer ce qui se passe à l'initialisation (\texttt{attach}) de
> ce qui se répète (appel du \texttt{Ticker}).


> [!success]- ✅ Correction
> Le Ticker appelle sampling() toutes les 200 ms ; main ne fait rien.


> [!example]- 📝 Solution détaillée
> **Fonctionnement et en-tête proposé**
>
> \begin{verbatim}
> /*
>  *  Echantillonnage periodique d'une tension analogique (E1/A0)
>  *  toutes les 200 ms par un Ticker ; affichage sur console serie.
>  *****************************************************************
>  *  Pinout :
>  *      - outS1 (PA_4)  / Bascule a chaque echantillon
>  *      - outS2 (PA_5)  / Encadre l'affichage (mesure de duree)
>  *      - inE1  (PA_0)  / Entree analogique 0 - 3.3 V
>  *****************************************************************
>  */
> \end{verbatim}
> Le \texttt{Ticker} \texttt{tik} est programmé dans \texttt{main}
> (\texttt{attach}) ; il appelle ensuite \texttt{sampling()} tous
> les $200$ ms sans intervention de \texttt{main}.


**q2.** Modifier \texttt{sampling()} pour afficher la tension en volts
plutôt que la valeur brute.

> [!tip]- 💡 Coup de pouce
> \texttt{read()} est normalisé entre 0 et 1 ; quelle est la tension
> pleine échelle ?


> [!success]- ✅ Correction
> volts = analog_value * 3.3f


> [!example]- 📝 Solution détaillée
> **Code**
>
> \begin{verbatim}
> float voltage = analog_value * 3.3f;       // tension en V
> printf("Measure [%d] = %.3f V \r\n", counter, voltage);
> \end{verbatim}
> Trois décimales suffisent : le quantum de l'ADC vaut
> $0{,}81$ mV.


**q3.** Décrire une méthode de mesure de la fréquence d'échantillonnage, puis
déterminer la fréquence d'échantillonnage maximale que l'on peut
obtenir.

> [!tip]- 💡 Coup de pouce
> $T_e$ doit rester supérieur à la durée de la routine. Quelle
> instruction mesurer ?


> [!success]- ✅ Correction
> f_e = 1 / (période de S1 / 2) ; f_e,max ≈ 1 / durée de la routine.


> [!example]- 📝 Solution détaillée
> **Méthode et résultat**
>
> **Méthode** : mesurer la période de \texttt{S1} à
> l'oscilloscope ($T_{S1}=2T_e$) et calculer $f_e=2/T_{S1}$.
> **Maximum** : diminuer la période du \texttt{Ticker} jusqu'à
> ce que la période de \texttt{S1} cesse de suivre la consigne ;
> comparer avec $1/t_{\rm routine}$, où $t_{\rm routine}$ est
> mesurée avec \texttt{S2} (voir variante). Noter la valeur obtenue
> avec et sans \texttt{printf}.


**q4.** Quelle est la durée de l'affichage ? Quel est son impact sur la
fréquence maximale ?

> [!tip]- 💡 Coup de pouce
> Mesurer la largeur de \texttt{S2}, puis comparer avec la durée de la
> conversion seule.


> [!success]- ✅ Correction
> Largeur de S2 mesurée ; f_e,max chute d'au moins un ordre de grandeur avec printf.


> [!example]- 📝 Solution détaillée
> **Estimation et interprétation**
>
> Le message fait environ 25 caractères ; à
> $9600$ bauds, un caractère dure $\approx1$ ms, donc la
> transmission seule demande de l'ordre de $25$ ms, soit
> $f_{e,\max}\lesssim40$ Hz si \texttt{printf} bloque. Si
> \texttt{printf} est tamponné, la durée mesurée est plus courte,
> mais le tampon finit par se remplir si le débit de messages
> dépasse le débit de la liaison. Dans tous les cas la conversion
> seule est beaucoup plus rapide : l'affichage est le facteur
> limitant. La mesure fait foi : comparer les largeurs de
> \texttt{S2} avec et sans affichage.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Traitement du signal**
>
> Un échantillonnage à période irrégulière (gigue) équivaut à ajouter
> du bruit au signal ; il est d'autant plus gênant que le signal varie
> vite.
>
> **Systèmes temps réel**
>
> Une tâche périodique est correcte tant que son temps d'exécution
> pire cas reste inférieur à sa période (notion d'ordonnançabilité).


> [!warning]- 🪤 Écueils classiques
> **Confondre période du Ticker et période de S1**
>
> \texttt{S1} bascule à chaque appel : sa période est $2T_e$. Une
> erreur d'un facteur 2 sur $f_e$ est la plus fréquente.
>
> **Affichage de la valeur brute comme si c'était des volts**
>
> \texttt{analog\_value} est un nombre entre 0 et 1. Afficher
> \texttt{analog\_value * 3.3} pour obtenir des volts.
>
> **Tension hors plage**
>
> Les entrées de la Nucléo n'acceptent pas de tension inférieure à
> 0 V ni supérieure à 3,3 V. Un signal bipolaire d'un générateur doit
> être décalé (offset) et atténué *avant* de le brancher.
>
> **Période du Ticker plus courte que la routine**
>
> Descendre la période en dessous de la durée de la routine ne
> produit pas d'erreur : le système « décroche » silencieusement
> (\texttt{S1} ne suit plus). Comparer toujours la période mesurée à
> la consigne.


> [!tip]- 🎙️ Conseils d'animation
> **Une expérience en trois temps**
>
> (1) Mesurer $f_e$ avec le \texttt{printf} ; (2) retirer le
> \texttt{printf} et réduire la période jusqu'à décrochage ;
> (3) comparer. Le résultat est à noter dans le compte rendu avec sa
> méthode de mesure.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> $f_e=1/T_e$ est fixée par le \texttt{Ticker} tant que la routine
> est plus courte que $T_e$ ; l'affichage série limite fortement la
> fréquence ; la valeur lue est un nombre normalisé à convertir en
> volts par $V=a\times3{,}3$ V.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex8-interruptions-sur-evenements-internes-le-texttt-ticker|Exercice 8 — Interruptions sur événements internes : le \texttt{Ticker}]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-b-traitement-du-signal-embarque-moyenne-glissante-capteur-analogique/ex1-moyenne-glissante-sur-10-echantillons-acquisition-filtrage-et-restitution-analogique|Exercice 1 — Moyenne glissante sur 10 échantillons : acquisition, filtrage et restitution analogique]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-b-traitement-du-signal-embarque-moyenne-glissante-capteur-analogique/ex2-capteur-analogique-acquisition-a-intervalle-regulier-avec-moyennage-sur-n-points|Exercice 2 — Capteur analogique : acquisition à intervalle régulier avec moyennage sur $N$ points]]

