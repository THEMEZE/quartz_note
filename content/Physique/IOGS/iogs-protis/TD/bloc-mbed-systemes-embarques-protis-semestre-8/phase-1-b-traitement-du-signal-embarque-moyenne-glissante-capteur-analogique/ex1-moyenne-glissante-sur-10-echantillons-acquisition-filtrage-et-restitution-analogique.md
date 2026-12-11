---
title: "Exercice 1 — Moyenne glissante sur 10 échantillons : acquisition, filtrage et restitution analogique"
tags:
  - td
  - bloc-mbed-systemes-embarques-protis-semestre-8
---

[[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-b-traitement-du-signal-embarque-moyenne-glissante-capteur-analogique/index|⬅ Retour]] · <a href="/pdfs/td03_Protis_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td03_Protis_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td03_Protis_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td03_Protis_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 1. Moyenne glissante sur 10 échantillons : acquisition, filtrage et restitution analogique

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 90 min · Type : Conception, test et caractérisation d'un traitement numérique embarqué*

À partir du code d'échantillonnage à \texttt{Ticker} de l'exercice précédent,
réaliser un dispositif embarqué qui calcule la *moyenne glissante de
10 échantillons* d'un signal analogique appliqué à \texttt{E1} et restitue
le résultat sous forme analogique sur la sortie \texttt{S1} (convertisseur
numérique-analogique). Il faut décrire le fonctionnement, documenter le
code, rédiger le protocole de test permettant de valider le système
(réponses fréquentielle, indicielle et impulsionnelle) et analyser
brièvement les résultats.

> [!question]- 🪝 Accroche
> **Lisser sans condensateur**
>
> *Durée de l'introduction : 4 min*
>
> *Un signal analogique bruité peut être lissé par un filtre RC. Comment obtenir un effet comparable avec seulement un microcontrôleur, sans ajouter de composant ?*
>
> **Un filtre peut être un simple calcul** : remplacer chaque échantillon par la moyenne des $N$ derniers atténue les variations rapides, et la fréquence de coupure se règle en changeant $N$ ou $f_e$ — sans toucher au matériel.


> [!abstract]- 🧠 À savoir avant
> **Échantillonnage à fréquence fixe**
>
> \texttt{Ticker}, \texttt{AnalogIn}, durée d'une routine d'interruption
> (exercice précédent).
>
> **Sortie analogique**
>
> \texttt{AnalogOut} (DAC 12 bits) ; \texttt{write()} prend une valeur
> normalisée dans $[0\,;1]$.


> [!info]- 🎯 Ce que tu sauras faire
> **Réaliser un traitement numérique simple sur un signal**
>
> Écrire un filtre à moyenne glissante utilisant un tampon circulaire
> et l'exécuter à fréquence fixe.
>
> **Caractériser un système**
>
> Mesurer sa réponse en fréquence, sa réponse indicielle et sa réponse
> impulsionnelle, et les comparer à la théorie.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Conflit de broches avec le gabarit**
>
> Dans les codes gabarits, \texttt{S1} (\texttt{PA\_4}) est une
> \texttt{DigitalOut} servant à la mesure de temps. Ici \texttt{PA\_4}
> doit devenir un \texttt{AnalogOut}. Les marqueurs temporels
> devront être déplacés sur une autre broche libre (par exemple
> \texttt{PA\_5} pour \texttt{S2}, en se rappelant que la LED1 de la
> Nucléo y est reliée). C'est un exemple concret d'affectation de
> broches à documenter dans l'en-tête.
>
> **Couplages de la carte TUNIS**
>
> D'après le schéma, entrées et sorties BNC de la carte sont couplées
> par des condensateurs de $1\,\mu$F : seule la partie variable du
> signal est transmise, et la valeur moyenne en entrée est ramenée à
> $1{,}65$ V. Une réponse indicielle avec un créneau de très basse
> fréquence (< 20 Hz) sera donc déformée par le couplage et non par le
> filtre numérique : utiliser un créneau de fréquence assez élevée
> devant $3$ Hz. À vérifier sur la carte.


> [!tip]- 📖 Rappel de cours
> **Moyenne glissante**
>
> La sortie à l'instant $n$ est la moyenne des $N$ dernières entrées :
> $$y[n]=\frac{1}{N}\sum_{k=0}^{N-1}x[n-k].$$
> Équation de récurrence équivalente, qui évite de resommer à chaque
> échantillon :
> $$y[n]=y[n-1]+\frac{x[n]-x[n-N]}{N}.$$
>
> **Réponses théoriques ($N=10$)**
>
> - **Impulsionnelle** : $N$ échantillons égaux à $1/N=0{,}1$,
>     puis des zéros.
> - **Indicielle** : rampe linéaire sur $N$ échantillons
>     (durée $NT_e$), puis palier à la valeur finale.
> - **Fréquentielle** :
>     $$|H(f)|=\left|\frac{\sin(\pi N f/f_e)}{N\sin(\pi f/f_e)}\right|.$$
>     Annulations aux fréquences $f=k\,f_e/N$ ; fréquence de coupure
>     à $-3$ dB $f_c\approx0{,}445\,f_e/N$ ; retard de groupe
>     $(N-1)T_e/2=4{,}5\,T_e$.
>
>
> Pour $f_e=1$ kHz et $N=10$ : première annulation à $100$ Hz,
> $f_c\approx44$ Hz, retard $4{,}5$ ms.
>
> **Code de principe (tampon circulaire)**
>
> \begin{verbatim}
> #include "mbed.h"
>
> #define N 10                       // taille de la fenetre
>
> AnalogIn  inE1(PA_0);              // entree E1
> AnalogOut outS1(PA_4);             // sortie analogique S1 (DAC1)
> DigitalOut marker(PA_5);           // marqueur de duree (S2)
>
> Ticker tik;
>
> float buffer[N] = {0};             // tampon circulaire
> int   idx = 0;                     // indice d'ecriture
> float sum = 0;                     // somme courante
>
> void sampling() {
>     marker = 1;
>     float x = inE1.read();         // nouvel echantillon [0 ; 1]
>     sum += x - buffer[idx];        // met a jour la somme
>     buffer[idx] = x;
>     idx = (idx + 1) % N;
>     outS1.write(sum / N);          // moyenne vers le DAC
>     marker = 0;
> }
>
> int main() {
>     tik.attach(&sampling, 1ms);    // f_e = 1 kHz
>     while (true) { wait_us(10); }
> }
> \end{verbatim}


**q1.** Écrire le programme réalisant la moyenne glissante de 10
échantillons de \texttt{E1}, restituée sur \texttt{S1}. Décrire son
fonctionnement par un organigramme ou un chronogramme et le
documenter.

> [!tip]- 💡 Coup de pouce
> Garder en mémoire les 10 derniers échantillons dans un tableau
> parcouru circulairement, et la somme courante pour éviter de tout
> recalculer.


> [!success]- ✅ Correction
> Voir le code de principe : tampon circulaire + somme courante dans la routine du Ticker.


> [!example]- 📝 Solution détaillée
> **Fonctionnement**
>
> À chaque échéance du \texttt{Ticker} : lecture de $x$ ;
> soustraction de la plus ancienne valeur et ajout de la nouvelle
> dans la somme ; avance de l'indice circulaire ; écriture de
> $\text{somme}/N$ sur le DAC. La boucle principale est vide.
> Chronogramme : une impulsion du marqueur toutes les $T_e$ ; la
> sortie varie par paliers de durée $T_e$.


**q2.** Rédiger le protocole de test permettant de valider le système
(réponses en fréquence, indicielle et impulsionnelle).

> [!tip]- 💡 Coup de pouce
> Pour chaque test : signal d'entrée, grandeur à mesurer, valeur
> théorique attendue et critère de validation.


> [!success]- ✅ Correction
> Tableau protocole : entrée, mesure, valeur attendue, critère.


> [!example]- 📝 Solution détaillée
> **Protocole sous forme de tableau**
>
> \begin{center}
> \begin{tabular}{lll}
> \hline
> Test & Mesure & Attendu ($N=10$, $f_e=1$ kHz) \\
> \hline
> Fréquentiel & $|H|$ à 10 fréquences & $f_c\approx44$ Hz ; annulations à 100, 200, 300 Hz \\
> Indiciel & temps de montée & $NT_e=10$ ms \\
> Impulsionnel & hauteur et largeur du palier & $1/N$ et $NT_e$ \\
> Temps de calcul & largeur du marqueur & $\ll T_e=1$ ms \\
> \hline
> \end{tabular}
> \end{center}


**q3.** Rédiger une analyse succincte des résultats : écarts à la théorie
et causes possibles.

> [!tip]- 💡 Coup de pouce
> Penser au couplage capacitif de la carte, à la quantification, à la
> précision réelle de $f_e$ et au retard dû au DAC.


> [!success]- ✅ Correction
> Écarts liés aux couplages, à la précision de f_e et à la quantification.


> [!example]- 📝 Solution détaillée
> **Éléments d'analyse**
>
> Comparer $f_c$ mesurée et théorique ; si elle est inférieure à la
> théorie, suspecter une $f_e$ réellement plus basse (vérifier la
> période de \texttt{S1} ou du marqueur). Un gain inférieur à 1 en
> basse fréquence trahit le filtre passe-haut de la carte. Les
> pics secondaires de $|H|$ au-delà de la première annulation sont
> caractéristiques de la moyenne glissante (lobes secondaires
> à $-13$ dB environ).


> [!note]- 🔗 Liens avec d'autres disciplines
> **Traitement du signal**
>
> La moyenne glissante est un filtre RIF (réponse impulsionnelle
> finie) dont le gabarit est un sinus cardinal périodique
> (noyau de Dirichlet).
>
> **Métrologie**
>
> Moyenner $N$ mesures indépendantes diminue l'écart-type du bruit
> blanc d'un facteur $\sqrt N$ (soit $\approx3{,}2$ pour $N=10$).


> [!warning]- 🪤 Écueils classiques
> **Oublier de décaler le signal d'entrée**
>
> Un GBF bipolaire écrête ou détériore l'entrée de la Nucléo. Vérifier
> à l'oscilloscope que la tension reste dans $[0\,;3{,}3]$ V
> *avant* de brancher.
>
> **Conflit sur PA\_4**
>
> Garder le \texttt{DigitalOut outS1(PA\_4)} du gabarit en plus de
> \texttt{AnalogOut outS1(PA\_4)} : la même broche déclarée deux fois
> produit un comportement incohérent.
>
> **Fréquence d'échantillonnage non vérifiée**
>
> Tester la réponse en fréquence en supposant $f_e=1$ kHz sans l'avoir
> mesurée : une erreur sur $f_e$ décale toute la courbe.
>
> **Mauvais type de variable**
>
> Calculer la moyenne avec des entiers : la division entière tronque
> et fausse le résultat. Utiliser des \texttt{float}.


> [!tip]- 🎙️ Conseils d'animation
> **Prédire la courbe avant de mesurer**
>
> Faire tracer par chaque binôme la courbe $|H|$ théorique pour
> $N=10$, avec $f_e=1$ kHz, avant les mesures : annulations à $100$,
> $200$, $300$ Hz.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Une moyenne glissante se programme avec un tampon circulaire et se
> caractérise comme tout système : réponses indicielle,
> impulsionnelle et fréquentielle ; son compromis lissage / retard se
> règle par $N$ et $f_e$.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex8-interruptions-sur-evenements-internes-le-texttt-ticker|Exercice 8 — Interruptions sur événements internes : le \texttt{Ticker}]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-a-systemes-embarques-et-interruptions-mesures-de-temps-a-l-oscilloscope/ex2-interruption-interne-echantillonnage-a-frequence-fixe-avec-un-texttt-ticker-texttt-protis-template-nucleo-ticker-cpp|Exercice 2 — Interruption interne : échantillonnage à fréquence fixe avec un \texttt{Ticker} (\texttt{PROTIS\_TEMPLATE\_NUCLEO\_TICKER.CPP})]] · [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-b-traitement-du-signal-embarque-moyenne-glissante-capteur-analogique/ex2-capteur-analogique-acquisition-a-intervalle-regulier-avec-moyennage-sur-n-points|Exercice 2 — Capteur analogique : acquisition à intervalle régulier avec moyennage sur $N$ points]]

