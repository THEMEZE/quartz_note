---
title: "Exercice 1 — Tenir un journal de bord / cahier de laboratoire en binôme"
tags:
  - td
  - bloc-mbed-systemes-embarques-protis-semestre-8-cadre-du-module-8p-151-sci
---

[[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-cadre-du-module-8p-151-sci/demarche-projet-protis-journal-de-bord-astuces-bilan-et-cahier-des-charges/index|⬅ Retour]]

### Exercice 1. Tenir un journal de bord / cahier de laboratoire en binôme

*⭐ Indispensable · Difficulté ●○○○○ · ⏱ 20 min (en continu) · Type : Démarche projet*

Pendant les deux séances de prise en main technique, chaque binôme tient un
cahier de laboratoire (ou journal de bord) dont il choisit le format. C'est un
outil *interne* au binôme puis à l'équipe : il contient la trame
chronologique des expériences et tests, les protocoles de mesure et de
réglage avec les codes écrits, et les résultats appuyés par des mesures et
relevés précis. Il sert de base au bilan individuel et aux phases suivantes.

> [!question]- 🪝 Accroche
> **Retrouver ce qu'on a fait il y a trois semaines**
>
> *Durée de l'introduction : 3 min*
>
> *Dans trois semaines, vous voudrez réutiliser le réglage de l'oscilloscope qui a marché aujourd'hui. Qu'aurez-vous noté pour le retrouver ?*
>
> **Un résultat sans protocole n'est pas reproductible** : le journal de bord garde la trace de ce qui a été fait, comment, avec quel résultat, et pourquoi on a changé de direction.


> [!abstract]- 🧠 À savoir avant
> **Exercices de prise en main MBED**
>
> Au moins l'un des exercices de la phase 1 à documenter.


> [!info]- 🎯 Ce que tu sauras faire
> **Rédiger une trace exploitable**
>
> Date, objectif, protocole, mesure, résultat, conclusion, lien vers le code.
>
> **Choisir un format adapté**
>
> Papier, carnet numérique, dépôt de fichiers : le format est libre, la rigueur non.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Ne pas imposer de format**
>
> Le format est au choix du binôme ; vérifier le contenu (chronologie, protocoles, codes, résultats chiffrés) plutôt que la forme. Passer dans les binômes en milieu de séance pour lire une page au hasard.


> [!tip]- 📖 Rappel de cours
> **Contenu attendu**
>
> - **Trame chronologique** des expériences et tests réalisés ;
> - **Protocoles** de mesure et de réglage utilisés, et **codes**
>     écrits au cours de la séance ;
> - **Résultats** appuyés par des mesures et relevés précis
>     (valeurs avec unités, copies d'écran d'oscilloscope, extraits de console).
>
> **Modèle d'entrée de journal**
>
> \begin{verbatim}
> Date / heure      : 2026-xx-xx 14h35
> Objectif          : mesurer la duree du printf dans l'ISR (TP02 ex01)
> Materiel/Reglages : Nucleo + TUNIS ; sonde x10 sur S2 ; trigger front montant
>                     voie 2 ; base de temps 5 ms/div ; console 9600 bauds
> Protocole         : 1) charger interrupt_template.cpp  2) 10 appuis
>                     3) mesure auto "largeur +" sur S2
> Resultat          : 10 mesures entre ... et ... ms (copie d'ecran : fig_12.png)
> Analyse           : ordre de grandeur coherent avec 25 caracteres a 9600 bauds
> Probleme / suite  : compteur qui saute -> rebonds ? a verifier a l'oscillo
> Code              : lien vers le fichier + version
> \end{verbatim}


**q1.** Rédiger l'entrée de journal correspondant à votre premier test de compilation et de téléversement.

> [!tip]- 💡 Coup de pouce
> Reprendre le modèle d'entrée.


> [!success]- ✅ Correction
> Date, objectif, matériel, protocole, résultat, suite.


> [!example]- 📝 Solution détaillée
> **Entrée rédigée**
>
> Une entrée complète indique la version du projet de base utilisée, les étapes suivies, l'observation (LED, console) et les éventuels problèmes (Reset nécessaire, USB rebranché).


**q2.** Quelles informations manque-t-il dans une capture d'oscilloscope collée sans légende ?

> [!tip]- 💡 Coup de pouce
> Penser aux réglages et au signal visualisé.


> [!success]- ✅ Correction
> Voie, calibre, base de temps, signal et condition de mesure.


> [!example]- 📝 Solution détaillée
> **Réponse**
>
> Sans voie, calibres, base de temps, point de test et condition (programme, valeur imposée), la capture ne permet ni de refaire la mesure ni de la comparer.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Métrologie**
>
> Un résultat se donne avec son unité, ses conditions et son incertitude.
>
> **Gestion de projet**
>
> Le journal alimente l'espace de travail collaboratif des phases 2 et 3.


> [!warning]- 🪤 Écueils classiques
> **Journal rédigé à la fin**
>
> Souvenirs approximatifs, valeurs inventées : noter au fil de l'eau.
>
> **Résultats sans conditions**
>
> Une valeur sans réglage associé est inexploitable.
>
> **Seul le succès est noté**
>
> Les échecs et leurs causes sont l'essentiel du savoir acquis.


> [!tip]- 🎙️ Conseils d'animation
> **Une entrée modèle en début de séance**
>
> Faire écrire collectivement la première entrée (la compilation du projet de base).


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Chronologie, protocole, code, résultat chiffré : le journal est l'outil interne qui rend le travail reproductible.

