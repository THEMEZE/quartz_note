---
title: "Exercice 2 — Capteur analogique : acquisition à intervalle régulier avec moyennage sur $N$ points"
tags:
  - td
  - bloc-mbed-systemes-embarques-protis-semestre-8
---

[[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-b-traitement-du-signal-embarque-moyenne-glissante-capteur-analogique/index|⬅ Retour]] · <a href="/pdfs/td03_Protis_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td03_Protis_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td03_Protis_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td03_Protis_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 2. Capteur analogique : acquisition à intervalle régulier avec moyennage sur $N$ points

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 75 min · Type : Mise en œuvre d'un capteur et validation métrologique*

On dispose d'un capteur analogique tiré au sort (position angulaire,
température, distance, luminosité...). Il faut en faire l'acquisition à
intervalle régulier, en moyennant sur $N$ points, convertir la valeur
en grandeur physique et l'afficher sur la console série. On rédige le
protocole de test validant le système et une analyse succincte des
résultats.

> [!question]- 🪝 Accroche
> **Une tension n'est pas une température**
>
> *Durée de l'introduction : 3 min*
>
> *Le microcontrôleur lit $0{,}62$. Est-ce chaud, loin, ou incliné ? Que faut-il savoir du capteur pour répondre ?*
>
> **Une mesure est une chaîne** : grandeur physique $\to$ tension (loi du capteur) $\to$ mot numérique (ADC) $\to$ grandeur physique (loi inverse). Il faut connaître la loi du capteur (documentation) et l'**étalonner** par quelques points de référence.


> [!abstract]- 🧠 À savoir avant
> **Échantillonnage par Ticker et affichage**
>
> Exercices précédents : \texttt{Ticker}, \texttt{AnalogIn}, conversion
> de la valeur normalisée en volts.
>
> **Documentation du capteur**
>
> Plage d'alimentation (ne pas dépasser $3{,}3$ V sur l'entrée de la
> Nucléo), plage de sortie, loi $V=f(\text{grandeur})$ et sensibilité.


> [!info]- 🎯 Ce que tu sauras faire
> **Mesurer une grandeur physique**
>
> Convertir la tension lue en grandeur physique et la mettre en
> forme (unité, décimales cohérentes).
>
> **Réduire le bruit par moyennage**
>
> Choisir $N$ en fonction du bruit observé et de la vitesse de
> variation de la grandeur.
>
> **Valider une mesure**
>
> Comparer à une référence, estimer répétabilité et incertitude.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Capteurs et alimentation**
>
> Vérifier avant toute connexion la tension maximale que le capteur
> peut délivrer : une sortie référencée à $5$ V détruit l'entrée de
> la Nucléo ; au besoin, ajouter un pont diviseur.


> [!tip]- 📖 Rappel de cours
> **Moyenne sur $N$ points**
>
> $$\bar V=\frac1N\sum_{i=1}^{N}V_i,\qquad
> \sigma_{\bar V}=\frac{\sigma_V}{\sqrt N}\ \text{(bruit blanc non corrélé).}$$
> L'acquisition de $N$ points à la cadence $f_e$ dure $NT_e$ : la
> période de mise à jour de la mesure est donc $NT_e$ (si la moyenne
> est recalculée par blocs) ; la grandeur doit varier peu pendant
> cette durée.
>
> **Code de principe (moyenne par blocs)**
>
> \begin{verbatim}
> #include "mbed.h"
>
> #define N 16                        // points par moyenne
>
> AnalogIn inCapteur(PA_0);           // capteur sur E1 / A0
> Ticker   tik;
>
> volatile float sum = 0;
> volatile int   nb = 0;
> volatile bool  ready = false;
> volatile float mean_v = 0;          // moyenne en [0 ; 1]
>
> void sampling() {
>     sum += inCapteur.read();
>     if (++nb == N) {                // bloc complet
>         mean_v = sum / N;
>         sum = 0; nb = 0;
>         ready = true;
>     }
> }
>
> int main() {
>     tik.attach(&sampling, 10ms);    // f_e = 100 Hz
>     while (true) {
>         if (ready) {
>             ready = false;
>             float volts = mean_v * 3.3f;
>             printf("V = %.3f V\r\n", volts);
>             // grandeur = a * volts + b  (etalonnage)
>         }
>     }
> }
> \end{verbatim}
> L'affichage est fait dans la boucle principale (pas dans la
> routine d'interruption), à l'aide d'un drapeau \texttt{ready}.


**q1.** Écrire le programme d'acquisition à intervalle régulier avec
moyennage sur $N$ points et affichage en grandeur physique pour le
capteur tiré au sort.

> [!tip]- 💡 Coup de pouce
> Mettre dans la routine du \texttt{Ticker} uniquement la lecture et
> la somme ; faire l'affichage dans \texttt{main}.


> [!success]- ✅ Correction
> Voir le code de principe ; adapter la loi de conversion au capteur.


> [!example]- 📝 Solution détaillée
> **Conversion en grandeur physique**
>
> Après étalonnage $V=aG+b$, la grandeur vaut
> $G=(V-b)/a$ ; dans le code remplacer le commentaire par
> \texttt{float g = (volts - b) / a;} et afficher avec l'unité.


**q2.** Rédiger le protocole de test validant le système.

> [!tip]- 💡 Coup de pouce
> Une grandeur de référence connue, des mesures répétées, une
> comparaison à l'incertitude attendue.


> [!success]- ✅ Correction
> Étalonnage, bruit, temps de réponse, répétabilité.


> [!example]- 📝 Solution détaillée
> **Protocole**
>
> Reprendre les quatre étapes de la section « Protocole de test »
> en indiquant pour chacune la grandeur d'entrée, la mesure
> effectuée, la valeur attendue et le critère d'acceptation
> (par exemple : écart à la référence inférieur à l'incertitude
> du capteur).


**q3.** Rédiger une analyse succincte des résultats obtenus.

> [!tip]- 💡 Coup de pouce
> Comparer l'écart-type observé avec $\sigma/\sqrt N$ et discuter le
> choix de $N$.


> [!success]- ✅ Correction
> Bruit réduit en 1/√N ; N choisi selon la dynamique de la grandeur.


> [!example]- 📝 Solution détaillée
> **Éléments d'analyse**
>
> Indiquer pour chaque $N$ testé l'écart-type, le gain par
> rapport à $N=1$ et le temps de réponse ; conclure sur le $N$
> retenu et justifier par la dynamique du phénomène mesuré.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Métrologie**
>
> On distingue la *répétabilité* (dispersion à conditions
> identiques) de la *justesse* (écart à la valeur vraie) :
> le moyennage améliore la première, pas la seconde.
>
> **Capteurs**
>
> La sensibilité du capteur (V par unité de grandeur) fixe la
> résolution : résolution = quantum / sensibilité.


> [!warning]- 🪤 Écueils classiques
> **Moyenne calculée avec des entiers**
>
> \texttt{int} pour la somme de valeurs normalisées donne $0$ : utiliser
> \texttt{float}.
>
> **Affichage dans la routine d'interruption**
>
> Ralentit l'échantillonnage et peut fausser la fréquence : afficher
> dans la boucle principale.
>
> **Variable partagée sans \texttt{volatile}**
>
> Le drapeau \texttt{ready} peut ne jamais être vu comme modifié si
> la variable n'est pas \texttt{volatile}.
>
> **Fausse précision**
>
> Afficher $0{,}123456$ V alors que le quantum est $0{,}8$ mV : trois
> décimales suffisent.


> [!tip]- 🎙️ Conseils d'animation
> **Chaque capteur a sa loi**
>
> Les capteurs étant tirés au sort, imposer une fiche d'une demi-page :
> principe, plage, loi $V=f(G)$, tension de sortie maximale, câblage.
> Cette fiche sera réutilisée dans l'exercice « premier système ».


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Mesurer = chaîne capteur-ADC-calcul ; moyenner sur $N$ points réduit
> le bruit en $1/\sqrt N$ au prix de la réactivité ; la mesure se
> valide par étalonnage et répétabilité.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex8-interruptions-sur-evenements-internes-le-texttt-ticker|Exercice 8 — Interruptions sur événements internes : le \texttt{Ticker}]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-a-systemes-embarques-et-interruptions-mesures-de-temps-a-l-oscilloscope/ex2-interruption-interne-echantillonnage-a-frequence-fixe-avec-un-texttt-ticker-texttt-protis-template-nucleo-ticker-cpp|Exercice 2 — Interruption interne : échantillonnage à fréquence fixe avec un \texttt{Ticker} (\texttt{PROTIS\_TEMPLATE\_NUCLEO\_TICKER.CPP})]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-b-traitement-du-signal-embarque-moyenne-glissante-capteur-analogique/ex1-moyenne-glissante-sur-10-echantillons-acquisition-filtrage-et-restitution-analogique|Exercice 1 — Moyenne glissante sur 10 échantillons : acquisition, filtrage et restitution analogique]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-d-premier-systeme-du-capteur-analogique-au-moteur/ex1-premier-systeme-piloter-le-moteur-a-courant-continu-a-partir-d-une-grandeur-physique-mesuree-par-le-capteur-analogique|Exercice 1 — Premier système : piloter le moteur à courant continu à partir d'une grandeur physique mesurée par le capteur analogique]]

