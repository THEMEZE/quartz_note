---
title: "Exercice 4 — Acquérir des données numériques : boutons-poussoirs"
tags:
  - td
  - bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique
---

[[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/index|⬅ Retour]] · <a href="/pdfs/td01_Protis_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td01_Protis_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td01_Protis_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td01_Protis_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 4. Acquérir des données numériques : boutons-poussoirs *(facultatif)*

*⭐ Indispensable · Difficulté ●●○○○ · ⏱ 45 min · Type : Câblage et programmation*

Câbler deux boutons-poussoirs sur les entrées \texttt{D6} et \texttt{D7}
et réaliser un programme qui allume chacune des deux LEDs de l'exercice
précédent à l'aide d'un bouton (un bouton par LED), par scrutation de
l'état des entrées.

> [!question]- 🪝 Accroche
> **Que lit une broche d'entrée ?**
>
> *Durée de l'introduction : 3 min*
>
> *Un bouton relâché est-il à $0$ ou à $1$ ? Qui le décide ?*
>
> **Une entrée numérique lit un niveau de tension** : au-dessus d'un seuil, $1$, sinon $0$. Une entrée laissée « en l'air » flotte : le montage doit imposer un niveau au repos (résistance de rappel).


> [!abstract]- 🧠 À savoir avant
> **Sorties numériques**
>
> Exercice précédent.


> [!info]- 🎯 Ce que tu sauras faire
> **Lire une entrée numérique**
>
> \texttt{DigitalIn} et lecture dans une variable.
>
> **Vérifier un montage avant de le connecter**
>
> Contrôler à l'oscilloscope ou au voltmètre que la sortie du bouton vaut bien $0$ et $3{,}3$ V avant de la relier à la carte.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Schéma de câblage**
>
> Le schéma de câblage de référence est donné sur le sujet (figure). Le niveau au repos dépend du câblage (résistance vers $0$ ou $3{,}3$ V) : faire expliciter par chaque binôme le niveau actif.


> [!tip]- 📖 Rappel de cours
> **Déclaration et lecture**
>
> \begin{verbatim}
> DigitalIn sw1(PA_8);        // D7
> int bpVal = sw1;            // 1 ou 0 selon l'etat de l'entree
> \end{verbatim}
>
> **Scrutation (polling)**
>
> Le programme interroge périodiquement l'entrée dans la boucle principale. Simple, mais la réactivité dépend de la durée de la boucle et le microcontrôleur est monopolisé par la lecture.


**q1.** Câbler les boutons et vérifier leur sortie à l'oscilloscope.

> [!tip]- 💡 Coup de pouce
> Observer la tension de sortie lorsque le bouton est enfoncé et relâché.


> [!success]- ✅ Correction
> 0 V et 3,3 V.


> [!example]- 📝 Solution détaillée
> **Contrôle**
>
> La sortie doit prendre les niveaux $0$ et $3{,}3$ V sans dépasser cette plage.


**q2.** Réaliser le programme qui allume chaque LED avec son bouton.

> [!tip]- 💡 Coup de pouce
> Une variable ou directement l'affectation.


> [!success]- ✅ Correction
> Voir le programme demandé.


> [!example]- 📝 Solution détaillée
> **Programme**
>
> Lecture de chaque entrée dans la boucle et recopie sur la LED associée.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Électronique**
>
> Résistance de rappel (pull-up / pull-down) : fixe le niveau d'une entrée au repos.


> [!warning]- 🪤 Écueils classiques
> **Entrée flottante**
>
> Entrée non reliée à un niveau défini : valeurs aléatoires.
>
> **Logique inversée**
>
> Bouton actif à l'état bas non pris en compte.


> [!tip]- 🎙️ Conseils d'animation
> **Faire mesurer avant de brancher**
>
> Réflexe de vérification de tout montage avant de le relier à la carte.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> \texttt{DigitalIn} lit un niveau 0/1 ; vérifier le niveau actif ; la scrutation est simple mais consomme tout le temps du microcontrôleur.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-remise-a-niveau-du-s6-interfacage-numerique/remise-a-niveau-prise-en-main-de-keil-uvision-mbed-os-et-de-la-nucleo-l476rg/ex5-interruptions-sur-evenements-externes-scrutation-contre-interruption|Exercice 5 — Interruptions sur événements externes : scrutation contre interruption]]

