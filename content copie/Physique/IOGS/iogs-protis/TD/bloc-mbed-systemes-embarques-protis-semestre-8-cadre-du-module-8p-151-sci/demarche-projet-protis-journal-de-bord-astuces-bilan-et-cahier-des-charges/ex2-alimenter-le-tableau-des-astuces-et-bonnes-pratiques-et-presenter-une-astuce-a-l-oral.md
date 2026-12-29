---
title: "Exercice 2 — Alimenter le « tableau des astuces et bonnes pratiques » et présenter une astuce à l'oral"
tags:
  - td
  - bloc-mbed-systemes-embarques-protis-semestre-8-cadre-du-module-8p-151-sci
---

[[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-cadre-du-module-8p-151-sci/demarche-projet-protis-journal-de-bord-astuces-bilan-et-cahier-des-charges/index|⬅ Retour]]

### Exercice 2. Alimenter le « tableau des astuces et bonnes pratiques » et présenter une astuce à l'oral

*⭐ Indispensable · Difficulté ●○○○○ · ⏱ 20 min par séance · Type : Capitalisation collective*

À la fin de chaque séance de la phase 1, chaque binôme ajoute au moins un
élément au « tableau des astuces et bonnes pratiques » commun à la promotion.
À la fin de la séance 1, chaque binôme présente une astuce à l'oral. Cet
exercice apprend à formuler un savoir-faire de façon réutilisable par les
autres.

> [!question]- 🪝 Accroche
> **Ce que j'aurais aimé savoir ce matin**
>
> *Durée de l'introduction : 3 min*
>
> *Quelle information auriez-vous voulu avoir avant de perdre 30 minutes sur un problème ?*
>
> **Une astuce bien formulée fait gagner du temps à toute la promotion** : elle décrit le symptôme, la cause, la solution et la preuve que ça marche.


> [!abstract]- 🧠 À savoir avant
> **Avoir rencontré un problème**
>
> Une difficulté résolue pendant la séance.


> [!info]- 🎯 Ce que tu sauras faire
> **Formuler une astuce réutilisable**
>
> Contexte, symptôme, cause, remède, preuve.
>
> **Présenter en 1 à 2 minutes**
>
> Dire l'essentiel, montrer une trace.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Vérifier avant publication**
>
> Contrôler que l'astuce est exacte avant de l'ajouter au tableau commun : une astuce fausse se propage.
>
> **Exemples pour amorcer**
>
> Si la salle hésite, projeter les exemples du cours (rebonds, couplage des entrées de la carte, marqueur de temps).


> [!tip]- 📖 Rappel de cours
> **Structure d'une entrée du tableau**
>
> \begin{verbatim}
> Titre       : court et cherchable
> Contexte    : materiel, logiciel, version (ex. Mbed OS 6.17, Keil uVision)
> Symptome    : ce qu'on observe
> Cause       : ce qui l'explique (verifiee)
> Astuce      : ce qu'il faut faire
> Preuve      : mesure, capture, extrait de code
> Limites     : quand l'astuce ne s'applique pas
> Auteurs/date
> \end{verbatim}
>
> **Exemples d'astuces issues de la phase 1**
>
> - **Console muette** : vérifier que la vitesse (bauds) du terminal est celle du projet, puis appuyer sur Reset.
> - **Mesurer une instruction** : encadrer par une sortie à 1/0 et lire la largeur d'impulsion à l'oscilloscope.
> - **Valeur analogique toujours 0** : le résultat de \texttt{read()} est un \texttt{float} ; ne pas le ranger dans un \texttt{int}.
> - **Entrée BNC de la carte TUNIS** : couplage capacitif, une tension continue ne passe pas.
> - **Fichier \texttt{.bin} qui disparaît** : normal, c'est le téléversement.


**q1.** Choisir une difficulté rencontrée en séance et la transformer en entrée du tableau.

> [!tip]- 💡 Coup de pouce
> Utiliser la structure titre/contexte/symptôme/cause/astuce/preuve.


> [!success]- ✅ Correction
> Entrée complète et vérifiée.


> [!example]- 📝 Solution détaillée
> **Entrée type**
>
> Exemple : titre « Compteur qui augmente de plus de 1 par appui » ; contexte : interruption sur le bouton ; symptôme : sauts du compteur ; cause : rebonds du contact, vérifiés à l'oscilloscope ; astuce : ignorer les fronts pendant 20 à 50 ms ; preuve : capture du bouton.


**q2.** Préparer une présentation orale d'une minute de cette astuce.

> [!tip]- 💡 Coup de pouce
> Une phrase pour le problème, une pour l'astuce, une trace.


> [!success]- ✅ Correction
> Plan en trois temps.


> [!example]- 📝 Solution détaillée
> **Plan**
>
> Problème (symptôme), explication (cause), solution (astuce) avec la capture ou l'extrait de code qui le prouve.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Gestion de projet**
>
> Capitalisation des retours d'expérience.
>
> **Communication**
>
> Formuler un problème technique en peu de mots.


> [!warning]- 🪤 Écueils classiques
> **Astuce vague**
>
> « Attention au câblage » n'apprend rien : préciser quoi, pourquoi, comment vérifier.
>
> **Cause non vérifiée**
>
> Ne pas publier une explication supposée.
>
> **Doublons**
>
> Lire le tableau avant d'ajouter.


> [!tip]- 🎙️ Conseils d'animation
> **Tour de table de fin de séance**
>
> Chaque binôme lit son astuce en 1 minute ; la promotion peut compléter ou corriger.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Symptôme, cause vérifiée, astuce, preuve : une astuce est un petit protocole réutilisable.

