---
title: "Exercice 7 — Acquérir des données analogiques : potentiomètre et convertisseur analogique-numérique"
tags:
  - td
  - bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique
---

[[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/index|⬅ Retour]] · <a href="/pdfs/td01_Protis_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td01_Protis_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td01_Protis_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td01_Protis_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 7. Acquérir des données analogiques : potentiomètre et convertisseur analogique-numérique *(facultatif)*

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 45 min · Type : Câblage, test de code fourni et programmation*

On câble un potentiomètre de $10$ k$\Omega$ entre $0$ et $3{,}3$ V, on
teste \texttt{analog\_in.cpp} (potentiomètre sur l'entrée \texttt{A0}), on
visualise les messages \texttt{printf} dans TeraTerm, puis on règle la
luminosité de la LED sur \texttt{D7} avec la valeur convertie.

> [!question]- 🪝 Accroche
> **De la tension au nombre**
>
> *Durée de l'introduction : 3 min*
>
> *Un potentiomètre délivre une tension continue entre $0$ et $3{,}3$ V. Comment un circuit qui ne comprend que des $0$ et des $1$ peut-il la mesurer ?*
>
> **Un convertisseur analogique-numérique (ADC)** compare la tension à $2^n$ niveaux. L'ADC de la Nucléo L476RG a $12$ bits : $4096$ niveaux sur $0$–$3{,}3$ V.


> [!abstract]- 🧠 À savoir avant
> **PWM**
>
> Exercice précédent.


> [!info]- 🎯 Ce que tu sauras faire
> **Lire une entrée analogique**
>
> \texttt{AnalogIn} et \texttt{read()}.
>
> **Attention aux types**
>
> \texttt{read()} renvoie un \texttt{float} entre $0$ et $1$.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Alimentation du potentiomètre**
>
> On peut utiliser la sortie $3{,}3$ V et la masse de la Nucléo pour l'alimenter ; vérifier que la broche centrale varie de $0$ à $3{,}3$ V.


> [!tip]- 📖 Rappel de cours
> **Câblage**
>
> Broches 1 et 3 du potentiomètre entre $0$ V et $3{,}3$ V ; curseur (broche 2) sur \texttt{A0}.
>
> **Lecture**
>
> \begin{verbatim}
> AnalogIn pot(A0);
> float val = pot.read();           // entre 0.0 et 1.0
> printf("Vin = %.3f V\r\n", val * 3.3f);
> \end{verbatim}
> Quantum : $q=3{,}3/4096\approx0{,}81$ mV.
>
> **Programme demandé**
>
> \begin{verbatim}
> #include "mbed.h"
> AnalogIn pot(A0);
> PwmOut   led(D7);
>
> int main() {
>     led.period_us(1000);
>     while (true) {
>         led.write(pot.read());       // float : valeur entre 0 et 1
>         thread_sleep_for(20);
>     }
> }
> \end{verbatim}


**q1.** Expliquer le fonctionnement de \texttt{analog\_in.cpp}.

> [!tip]- 💡 Coup de pouce
> Lecture, normalisation, affichage.


> [!success]- ✅ Correction
> Lecture périodique de l'ADC et affichage sur la console.


> [!example]- 📝 Solution détaillée
> **Explication**
>
> Le programme lit la tension d'\texttt{A0}, la convertit en nombre normalisé et l'affiche à intervalle régulier.


**q2.** Régler la luminosité de la LED avec le potentiomètre.

> [!tip]- 💡 Coup de pouce
> Comparer les domaines de \texttt{read()} et de \texttt{write()}.


> [!success]- ✅ Correction
> led.write(pot.read()).


> [!example]- 📝 Solution détaillée
> **Programme**
>
> Les deux fonctions utilisent le même domaine $[0\,;1]$ : on transmet la valeur directement, en conservant le type \texttt{float}.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Métrologie**
>
> Quantification : erreur maximale $\pm q/2$.


> [!warning]- 🪤 Écueils classiques
> **Type entier**
>
> Stocker \texttt{read()} dans un \texttt{int} donne toujours $0$ (troncature) sauf à pleine échelle.
>
> **Tension hors plage**
>
> Les entrées n'acceptent pas de tension inférieure à $0$ ou supérieure à $3{,}3$ V.


> [!tip]- 🎙️ Conseils d'animation
> **Montrer l'erreur de type**
>
> Remplacer \texttt{float} par \texttt{int} et faire constater.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> \texttt{read()} $\in[0\,;1]$ ; tension $=\text{read}\times3{,}3$ ; attention à \texttt{int} contre \texttt{float}.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex9-application-integree-regler-la-luminosite-d-une-led-avec-un-potentiometre-acquisition-traitement-commande|Exercice 9 — Application intégrée : régler la luminosité d'une LED avec un potentiomètre (acquisition, traitement, commande)]]

