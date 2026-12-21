---
title: "Phase 1-B — Traitement du signal embarqué (moyenne glissante, capteur analogique)"
tags:
  - td
  - bloc-mbed-systemes-embarques-protis-semestre-8
---

[[physique/IOGS/iogs-protis/index|⬅ Projet Technique et Interfaçage Systèmes (ProTIS) — Systèmes embarqués MBED / STM32]]

> [!info] ℹ️ Bloc MBED — Systèmes embarqués / ProTIS, Semestre 8
> Séance 2


<a href="/pdfs/td03_Protis_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/td03_Protis_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/td03_Protis_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/td03_Protis_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

> [!question]- 🪝 Accroche
> **Le filtre est un calcul**
>
> *Durée de l'introduction : 5 min*
>
> *Un signal est bruité : faut-il ajouter un composant ? Que change un nombre de points $N$ choisi dans le code ?*
>
> **Un traitement numérique se règle sans toucher au matériel** : $N$ et $f_e$ fixent le lissage et le retard. On le valide comme tout système : réponses fréquentielle, indicielle, impulsionnelle.

> [!abstract]- 🧠 À savoir avant
> **Ticker, AnalogIn, AnalogOut**
>
> Exercices de la phase 1-A.
>
> **Notions de filtrage**
>
> Réponse en fréquence, fréquence de coupure, retard.

> [!info]- 🎯 Ce que tu sauras faire
> **Programmer un filtre à moyenne glissante**
>
> Tampon circulaire et somme courante.
>
> **Caractériser un système**
>
> Protocole de test, comparaison à la théorie.
>
> **Mesurer une grandeur physique**
>
> Étalonnage, moyennage, répétabilité.

> [!tip]- 📖 Rappel de cours
> **Moyenne glissante**
>
> $y[n]=\frac1N\sum x[n-k]$ ; $f_c\approx0{,}445f_e/N$ ; annulations en $kf_e/N$ ; retard $(N-1)T_e/2$.
>
> **Moyennage**
>
> Bruit blanc : $\sigma_{\bar V}=\sigma/\sqrt N$ ; mise à jour tous les $NT_e$.
>
> **Conflit de broches**
>
> \texttt{PA\_4} est un DAC sur la carte TUNIS : déplacer les marqueurs de temps.


## Exercices

- [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-b-traitement-du-signal-embarque-moyenne-glissante-capteur-analogique/ex1-moyenne-glissante-sur-10-echantillons-acquisition-filtrage-et-restitution-analogique|Exercice 1 — Moyenne glissante sur 10 échantillons : acquisition, filtrage et restitution analogique]]
- [[physique/IOGS/iogs-protis/TD/bloc-mbed-systemes-embarques-protis-semestre-8/phase-1-b-traitement-du-signal-embarque-moyenne-glissante-capteur-analogique/ex2-capteur-analogique-acquisition-a-intervalle-regulier-avec-moyennage-sur-n-points|Exercice 2 — Capteur analogique : acquisition à intervalle régulier avec moyennage sur $N$ points]]

> [!warning]- 🪤 Écueils classiques
> **Régime transitoire**
>
> Les $N-1$ premières sorties sont fausses.
>
> **Division entière**
>
> Utiliser des \texttt{float}.
>
> **Couplage de la carte**
>
> Il déforme les essais à très basse fréquence.

> [!success]- 🏁 Bilan pédagogique
> **À retenir du TP**
>
> Tampon circulaire, compromis lissage/retard, protocole de caractérisation en trois réponses, mesure validée par étalonnage.

