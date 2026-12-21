---
title: "Exercice 4 — Physique et mathématiques de la modulation d'amplitude (5 points)"
tags:
  - td
  - bloc-am-modulation-d-amplitude-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/index|⬅ Retour]] · <a href="/pdfs/bloc_am_oral_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_am_oral_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_am_oral_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_am_oral_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 4. Physique et mathématiques de la modulation d'amplitude (5 points)

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 6 · Type : évaluation orale de projet*

Cinq questions notées (total 5 points) : spectre, indice de modulation, démodulation, porteuse supprimée, échantillonnage.

> [!question]- 🪝 Accroche
> **Pourquoi moduler ?**
>
> *Durée de l'introduction : 1 min*
>
> *Comment faire passer plusieurs conversations sur un même canal ?*
>
> **En plaçant chacune autour d'une porteuse différente :** c'est le multiplexage en fréquence.


> [!abstract]- 🧠 À savoir avant
> **Trigonométrie**
>
> Produit de sinus.


> [!info]- 🎯 Ce que tu sauras faire
> **Prévoir un spectre**
>
> Dessiner les raies avant de calculer la FFT.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Faire dessiner**
>
> Un spectre au brouillon vaut mieux qu'une formule récitée.


**PH1.** [N1, 1 pt] Établir le spectre de $s(t)=A_p(1+m\cos2\pi f_mt)\sin2\pi f_pt$.

> [!tip]- 💡 Coup de pouce
> Développer le produit $\cos\times\sin$.


> [!success]- ✅ Correction
> Raies à $f_p$ (amplitude $A_p$) et $f_p\pm f_m$ (amplitude $mA_p/2$) ; bande $2f_m$.


> [!example]- 📝 Solution détaillée
> **Démonstration**
>
> $s=A_p\sin\omega_pt+\frac{mA_p}{2}[\sin(\omega_p+\omega_m)t+\sin(\omega_p-\omega_m)t]$.
>
> **Piège de l'énoncé**
>
> Il écrit $s=m(t)\,p(t)$ (porteuse supprimée) puis $(Km+1)p$ (porteuse conservée) : deux modulations différentes. Demander laquelle correspond à chaque fichier.
>
> **Notation**
>
> 0,5 : trois fréquences ; 0,5 : amplitudes.


**PH2.** [N1, 1 pt] Qu'est-ce que l'indice de modulation ? Deux façons de le mesurer. Que se passe-t-il s'il dépasse 1 ?

> [!tip]- 💡 Coup de pouce
> Regarder les raies, puis l'enveloppe.


> [!success]- ✅ Correction
> $m=2A_{\rm lat}/A_p=(V_{\max}-V_{\min})/(V_{\max}+V_{\min})$ ; au-delà de 1, surmodulation.


> [!example]- 📝 Solution détaillée
> **Réponse détaillée**
>
> Sur \texttt{data\_01} : $m=2\times0{,}125/0{,}50=0{,}50$. Si $m>1$, $1+m\cos$ change de signe : la porteuse s'inverse et un détecteur d'enveloppe déforme le message.
>
> **Piège**
>
> Lire les extrema sur des valeurs bruyantes et quantifiées (pas de $0{,}04$ V) : selon la méthode on trouve de $0{,}43$ à $0{,}55$ au lieu de $0{,}50$.
>
> **Notation**
>
> 0,5 : une mesure correcte ; 0,5 : surmodulation.


**PH3.** [N2, 1,5 pt] Expliquer la démodulation synchrone. Pourquoi filtrer ? Que se passe-t-il si la porteuse locale est déphasée ?

> [!tip]- 💡 Coup de pouce
> Calculer $\sin(\omega t)\sin(\omega t+\varphi)$.


> [!success]- ✅ Correction
> $s\cdot\sin(\omega_pt+\varphi)=\frac{m(t)}{2}[\cos\varphi-\cos(2\omega_pt+\varphi)]$ ; le passe-bas garde $\frac m2\cos\varphi$.


> [!example]- 📝 Solution détaillée
> **Réponse détaillée**
>
> Il faut couper entre la fréquence maximale du message et $2f_p$ moins cette fréquence. Facteur 2 à compenser. Pour $\varphi=\pi/2$, le message disparaît.
>
> **Piège**
>
> Croire que la multiplication seule suffit : il reste les composantes autour de $2f_p$.
>
> **Notation**
>
> 0,5 : translation de spectre ; 0,5 : filtre ; 0,5 : rôle de la phase.


**PH4.** [N2, 1 pt] Dans \texttt{data\_02}, où est la porteuse ? Comment la trouver ?

> [!tip]- 💡 Coup de pouce
> Y a-t-il une raie au centre de la bande ?


> [!success]- ✅ Correction
> Pas de raie : porteuse supprimée, à $6000$ Hz, centre de symétrie des deux bandes latérales.


> [!example]- 📝 Solution détaillée
> **Réponse détaillée**
>
> L'énergie est entre environ 4,8 et 7,2 kHz. Les deux bandes sont images l'une de l'autre autour de $f_p$. Sans porteuse, on ne peut pas utiliser un simple détecteur d'enveloppe.
>
> **Piège**
>
> Prendre le plus grand pic du spectre comme porteuse. L'énoncé annonce une modulante sinusoïdale alors que le signal occupe une large bande : le faire remarquer par les élèves.
>
> **Notation**
>
> 0,5 : absence de raie ; 0,5 : méthode pour trouver la porteuse.


**PH5.** [N2, 0,5 pt] Quelle condition sur $f_e$ ? Que voit-on si elle n'est pas respectée ?

> [!tip]- 💡 Coup de pouce
> Porteuse à 20 kHz échantillonnée à 30 kHz.


> [!success]- ✅ Correction
> $f_e>2f_{\max}$ ; sinon repliement : ici une raie apparaît à 10 kHz.


> [!example]- 📝 Solution détaillée
> **Notation**
>
> 0,25 : critère de Shannon ; 0,25 : exemple de repliement.


**PH6.** [Bonus] Quelle part de la puissance porte l'information quand m = 0,5 ?

> [!tip]- 💡 Coup de pouce
> Comparer les carrés des amplitudes.


> [!success]- ✅ Correction
> $m^2/(2+m^2)\approx11\,\%$.


> [!example]- 📝 Solution détaillée
> **Conséquence**
>
> C'est la raison de supprimer la porteuse, au prix d'une démodulation plus délicate.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Télécommunications**
>
> Radio AM, multiplexage en fréquence.


> [!warning]- 🪤 Écueils classiques
> **Modulante et porteuse**
>
> La porteuse est la fréquence élevée ($f_p$) ; l'information est dans la modulante.
>
> **Fréquence négative**
>
> Le spectre d'un signal réel est symétrique : $|S(-f)|=|S(f)|$.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Multiplier par une porteuse translate le spectre de $\pm f_p$.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex1-guide-de-l-examinateur-deroule-grille-sur-20-aide-memoire-des-valeurs|Exercice 1 — Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex2-grille-de-notation-par-niveau-sur-20|Exercice 2 — Grille de notation par niveau (sur 20)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex3-retours-et-echanges-5-minutes-deroule-phrases-pretes-cas-particuliers|Exercice 3 — Retours et échanges (5 minutes) : déroulé, phrases prêtes, cas particuliers]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex5-programme-et-methodes-numeriques-6-points|Exercice 5 — Programme et méthodes numériques (6 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex6-graphiques-points-de-controle-et-questions-4-points|Exercice 6 — Graphiques : points de contrôle et questions (4 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex7-projet-presentation-resultats-critique-et-ameliorations-5-points|Exercice 7 — Projet : présentation, résultats, critique et améliorations (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex8-questions-de-niveau-ens-x-bonus-hors-bareme|Exercice 8 — Questions de niveau ENS / X (bonus, hors barème)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/etape-2-spectre-d-un-signal-module-en-amplitude/ex1-spectre-d-un-signal-module-en-amplitude-et-indice-de-modulation|Exercice 1 — Spectre d'un signal modulé en amplitude et indice de modulation]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-3-demodulation-d-un-signal-sonore/ex1-demoduler-un-signal-sonore-data-02-produit-filtrage-et-probleme-de-phase|Exercice 1 — Démoduler un signal sonore (data\_02) : produit, filtrage et problème de phase]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-4-generer-des-signaux-modules-multiplexage/ex1-generer-des-signaux-modules-et-verifier-leur-spectre|Exercice 1 — Générer des signaux modulés et vérifier leur spectre]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-4-generer-des-signaux-modules-multiplexage/ex2-un-multiplex-de-plusieurs-porteuses-data-03|Exercice 2 — Un multiplex de plusieurs porteuses (data\_03)]]

