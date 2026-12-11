---
title: "Exercice 4 — Préparer le projet : tirage au sort, cahier des charges et sobriété énergétique"
tags:
  - td
  - bloc-mbed-systemes-embarques-protis-semestre-8-cadre-du-module-8p-151-sci
---

[[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8-cadre-du-module-8p-151-sci/demarche-projet-protis-journal-de-bord-astuces-bilan-et-cahier-des-charges/index|⬅ Retour]]

### Exercice 4. Préparer le projet : tirage au sort, cahier des charges et sobriété énergétique

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 60 min · Type : Conception*

En fin de phase 1 on tire au sort les éléments du prototype : un capteur
analogique, un capteur numérique, un actionneur (au minimum) et une
contrainte d'utilisation, et l'on constitue les équipes de quatre. Le
prototype doit répondre à des contraintes de sobriété énergétique et
technologique (robustesse, faible impact environnemental, optimisation des
ressources, alignement avec les besoins, ré-emploi). Cet exercice prépare le
rapport technique : décomposition en sous-fonctions, scénario d'usage, et
premier chiffrage de la consommation.

> [!question]- 🪝 Accroche
> **Faire plus avec moins**
>
> *Durée de l'introduction : 3 min*
>
> *Un capteur de température qui tourne sur batterie pendant un an : à quoi doit-il renoncer ? Et si l'on remplaçait la mesure continue par une mesure par minute ?*
>
> **La sobriété est une contrainte de conception** : on ne l'ajoute pas à la fin. Elle se chiffre (puissance, durée de fonctionnement, ressources) et se vérifie par une mesure.


> [!abstract]- 🧠 À savoir avant
> **Exercices de la phase 1**
>
> Acquisition, traitement, commande par PWM.


> [!info]- 🎯 Ce que tu sauras faire
> **Décomposer un système en sous-fonctions**
>
> Grandeurs d'entrée et de sortie de chaque sous-fonction.
>
> **Chiffrer une consommation**
>
> $E=P\,t$, courant moyen, autonomie.
>
> **Écrire un scénario d'usage**
>
> Acteur, contexte, déroulé, contrainte.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Rapport technique de la phase 4**
>
> Il contient : objectifs et démarche, scénario d'usage, objectif technique chiffré (consommation, recyclage, performances), décomposition en sous-fonctions avec grandeurs d'entrée/sortie, solution et résultats de test pour chaque sous-fonction, tests d'intégration, bilan et perspectives. C'est un document de partage, réutilisable par un autre groupe.
>
> **Priorité du module**
>
> Les performances techniques du prototype ne sont pas le critère principal : la démarche, la documentation et l'analyse comptent davantage.


> [!tip]- 📖 Rappel de cours
> **Éléments du prototype**
>
> \begin{verbatim}
> Prototype = 1 capteur analogique + 1 capteur numerique + 1 actionneur (au minimum)
>             + 1 contrainte d'utilisation (tiree au hasard)
>             + contraintes de sobriete energetique / technologique
> Criteres de sobriete : robustesse/fiabilite, faible impact environnemental,
>                        optimisation des ressources, alignement avec les besoins,
>                        re-emploi.
> \end{verbatim}
>
> **Décomposition en sous-fonctions (modèle)**
>
> \begin{verbatim}
> FP : <fonction principale du prototype>
>  SF1 Acquerir G_analog   : entree = grandeur physique ; sortie = tension 0-3,3 V
>  SF2 Acquerir etat_num   : entree = etat logique ; sortie = niveau 0/1
>  SF3 Decider             : entrees = G_analog, etat_num ; sortie = consigne
>  SF4 Actionner           : entree = consigne ; sortie = effet physique
>  SF5 Alimenter / veille  : budget energetique
>  SF6 Communiquer/afficher (optionnel)
> \end{verbatim}
>
> **Budget énergétique**
>
> Courant moyen d'un système alternant mesure et veille, avec un rapport
> cyclique d'activité $\alpha$ :
> $$I_{\rm moy}=\alpha\,I_{\rm actif}+(1-\alpha)\,I_{\rm veille},\qquad
> \text{autonomie}=\frac{C_{\rm batterie}}{I_{\rm moy}}.$$
> Réduire $\alpha$ (mesurer moins souvent), couper les périphériques
> inutilisés, ou choisir un mode basse consommation du microcontrôleur sont
> les leviers principaux. Les courants réels se *mesurent* (ampèremètre en série) ; les valeurs de la documentation donnent des ordres de grandeur.


**q1.** Pour le capteur analogique, le capteur numérique et l'actionneur tirés au sort, remplir la décomposition en sous-fonctions avec grandeurs d'entrée et de sortie.

> [!tip]- 💡 Coup de pouce
> Une sous-fonction par élément tiré, plus une fonction de décision.


> [!success]- ✅ Correction
> Tableau complet.


> [!example]- 📝 Solution détaillée
> **Modèle**
>
> Chaque ligne : sous-fonction, entrée, sortie, test de validation. Exemple : acquérir la température : entrée 0–50 °C, sortie 0–3,3 V ; test : trois points de référence.


**q2.** Écrire un scénario d'usage (acteur, contexte, déroulé, contrainte d'utilisation) et estimer un budget énergétique avec hypothèses.

> [!tip]- 💡 Coup de pouce
> Partir de la contrainte d'utilisation tirée au sort.


> [!success]- ✅ Correction
> Scénario puis chiffrage.


> [!example]- 📝 Solution détaillée
> **Démarche**
>
> Le scénario fixe la fréquence de mesure nécessaire ; le budget la traduit en courant moyen et en autonomie, avec les hypothèses et la méthode de mesure à venir.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Développement durable**
>
> Fiabilité, ré-emploi et réparabilité réduisent l'impact autant que la consommation d'énergie.
>
> **Ingénierie système**
>
> Du cahier des charges aux tests de validation.


> [!warning]- 🪤 Écueils classiques
> **Cahier des charges sans valeurs**
>
> « Faible consommation » sans objectif chiffré n'est pas vérifiable.
>
> **Sous-fonctions non indépendantes**
>
> Chaque sous-fonction doit être testable seule.
>
> **Oublier l'usage**
>
> Un prototype qui répond au capteur tiré au sort mais pas au besoin ne répond pas à la contrainte d'utilisation.


> [!tip]- 🎙️ Conseils d'animation
> **Raconter l'usage avant de choisir la technique**
>
> Chaque équipe raconte une utilisation en deux minutes avant toute décision technique.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Spécifier avec des valeurs, décomposer en sous-fonctions testables, chiffrer et mesurer la consommation : la démarche prime sur la performance.

