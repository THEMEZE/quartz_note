---
title: "Exercice 1 — Générer des signaux modulés et vérifier leur spectre"
tags:
  - td
  - bloc-am-modulation-d-amplitude-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-4-generer-des-signaux-modules-multiplexage/index|⬅ Retour]] · <a href="/pdfs/bloc_am_td04_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_am_td04_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_am_td04_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_am_td04_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 1. Générer des signaux modulés et vérifier leur spectre

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 60 min · Type : traitement de données instrumentales*

On génère des signaux AM (avec porteuse puis à porteuse supprimée), on prédit leur spectre analytiquement et on le compare à la FFT, on étudie la surmodulation et le repliement.

> [!question]- 🪝 Accroche
> **Prédire un spectre sans calculer de FFT**
>
> *Durée de l'introduction : 3 min*
>
> *Je module une porteuse de $20$ kHz par un ton de $500$ Hz à $60\,\%$. Combien de raies, où, de quelle hauteur ?*
>
> **Trois raies : $20{,}0$ kHz ($A_p$) et $19{,}5$ et $20{,}5$ kHz ($0{,}3A_p$).** La FFT doit retrouver exactement ces valeurs : c'est le test de validité du code de génération.


> [!abstract]- 🧠 À savoir avant
> **Spectre calibré**
>
> TD02 : amplitude de raie lue en volts, échantillonnage cohérent.


> [!info]- 🎯 Ce que tu sauras faire
> **Prédire avant de calculer**
>
> Écrire le spectre attendu et le comparer à la mesure, avec un critère numérique.
>
> **Choisir $f_e$ et $N$**
>
> Rendre la fenêtre cohérente et respecter Shannon.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Critère de réussite**
>
> Les étudiants doivent obtenir des écarts de l'ordre de $10^{-15}$ V entre théorie et mesure avec une fenêtre cohérente (c'est une conséquence de l'arithmétique flottante, pas un hasard). Un écart de l'ordre de $10^{-2}$ signale une fenêtre non cohérente.


> [!tip]- 📖 Rappel de cours
> **AM avec porteuse**
>
> $s=(1+K\cos\omega_mt)A_p\sin\omega_pt$ : raies en $f_p$ ($A_p$) et $f_p\pm f_m$ ($KA_p/2$). Condition de non-surmodulation : $K\le1$.
>
> **Porteuse supprimée (DSB-SC)**
>
> $s=\cos\omega_mt\cdot A_p\sin\omega_pt$ : deux raies de hauteur $A_p/2$ en $f_p\pm f_m$ et **aucune** en $f_p$. Même largeur de bande, mais toute la puissance est dans l'information.
>
> **Repliement**
>
> Si $f_p+f_m>f_e/2$ les raies se replient : $f_p=20$ kHz échantillonné à $30$ kHz apparaît à $10$ kHz.


> [!note]- 🧮 Outils mathématiques
> **Modulante à deux tons**
>
> $m=a_1\cos\omega_1t+a_2\cos\omega_2t$ donne cinq raies : $f_p$ et $f_p\pm f_1$, $f_p\pm f_2$ de hauteurs $A_p$, $KA_pa_1/2$, $KA_pa_2/2$. Par linéarité en $m$.


**Q1.** Écrire une fonction \texttt{generate\_am(t, fp, Ap, fm, K, with\_carrier)}. Choisir $f_e$ et $N$ pour $f_p=20$ kHz, $f_m=500$ Hz.

> [!tip]- 💡 Coup de pouce
> Shannon impose $f_e>2(f_p+f_m)$. Pour une fenêtre cohérente, $N/f_e$ doit être un multiple de $1/f_p$ et de $1/f_m$.


> [!success]- ✅ Correction
> $f_e=160$ kHz, $N=16\,000$, $\Delta f=10$ Hz.


> [!example]- 📝 Solution détaillée
> **Fonction**
>
> \begin{verbatim}
> def generate_am(t, fp, Ap, fm, K, with_carrier=True):
>     message = np.cos(2 * np.pi * fm * t)
>     carrier = Ap * np.sin(2 * np.pi * fp * t)
>     return ((1 + K * message) if with_carrier else message) * carrier
> \end{verbatim}


**Q2.** Prédire puis mesurer le spectre pour $A_p=2$ V, $K=0{,}6$. Comparer.

> [!tip]- 💡 Coup de pouce
> Développer le produit pour trouver les trois raies ; mesurer avec \texttt{amplitude\_spectrum}.


> [!success]- ✅ Correction
> Théorie : $2{,}0000$, $0{,}6000$, $0{,}6000$ V ; mesure identique à $10^{-15}$ V près.


> [!example]- 📝 Solution détaillée
> **Comparaison**
>
> Écarts : $8{,}9\times10^{-16}$, $2{,}0\times10^{-15}$ et $4{,}3\times10^{-15}$ V. Ces valeurs sont de l'ordre de l'erreur d'arrondi de la FFT ($\varepsilon\sqrt{\log_2N}\,\|x\|\sim10^{-15}$), ce qui prouve que le modèle et le code sont exacts.


**Q3.** Générer le même signal sans porteuse. Que devient le spectre ?

> [!tip]- 💡 Coup de pouce
> Comparer le produit à celui de la question précédente en supprimant le terme $1$.


> [!success]- ✅ Correction
> Deux raies de $1{,}0000$ V ($A_p/2$) en $19{,}5$ et $20{,}5$ kHz ; raie en $20$ kHz $\approx7\times10^{-16}$ V.


> [!example]- 📝 Solution détaillée
> **Interprétation**
>
> $\cos\omega_mt\cdot A_p\sin\omega_pt=\tfrac{A_p}2[\sin(\omega_p+\omega_m)t+\sin(\omega_p-\omega_m)t]$ : plus de porteuse. Pour le récepteur, c'est le type de signal de \texttt{data\_02} et \texttt{data\_03}.


**Q4.** Étudier $K=0{,}5$, $1{,}0$, $1{,}5$ : valeur minimale de $(1+Km)A_p$ et conséquences.

> [!tip]- 💡 Coup de pouce
> Le minimum de $\cos$ vaut $-1$.


> [!success]- ✅ Correction
> $+1{,}00$ V, $0{,}00$ V, $-1{,}00$ V : surmodulation pour $K>1$.


> [!example]- 📝 Solution détaillée
> **Conséquence**
>
> Pour $K>1$ l'enveloppe $(1+Km)A_p$ devient négative : la porteuse est inversée en phase, l'enveloppe visible est $|1+Km|A_p$ et ne reproduit plus $m(t)$ (distorsion : redressement sur la partie négative).


**Q5.** Que se passe-t-il pour $f_p=20$ kHz échantillonné à $30$ kHz ?

> [!tip]- 💡 Coup de pouce
> Appliquer la formule de repliement $|f-nf_e|$.


> [!success]- ✅ Correction
> Pic à $10$ kHz $=|20-30|$ kHz.


> [!example]- 📝 Solution détaillée
> **Repliement**
>
> La FFT donne un pic à $10\,000$ Hz au lieu de $20\,000$ Hz : $f_p\to|f_p-f_e|$. Ni le code ni la FFT n'indiquent d'erreur : seul le raisonnement sur $f_e>2(f_p+f_m)$ protège.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Électronique**
>
> Le multiplieur analogique (mélangeur) réalise exactement le produit $m(t)p(t)$ ; son défaut principal est la fuite de la porteuse (isolation finie).
>
> **Acoustique**
>
> Les battements entre deux notes proches ont le même spectre à deux raies qu'une modulation d'amplitude.


> [!warning]- 🪤 Écueils classiques
> **Fenêtre non cohérente**
>
> Avec $N=15\,000$ points ($\Delta f=10{,}67$ Hz) et $f_p=20\,000$ Hz, la raie tombe entre deux bins et sa hauteur est sous-estimée ; l'étudiant croit alors son code faux.
>
> **Confondre $K$ et $m_{\rm idx}$**
>
> Si l'amplitude de $m(t)$ n'est pas 1, l'indice est $K\times$ amplitude de $m$.


> [!tip]- 🎙️ Conseils d'animation
> **Rendre l'échec visible**
>
> Faire générer le cas $f_p=20$ kHz, $f_e=30$ kHz et demander où est la raie avant de la tracer.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> On valide un générateur de signal en comparant son spectre à la prédiction ; une fenêtre cohérente rend la comparaison exacte ; la surmodulation et le repliement sont deux limites de validité du modèle.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/etape-2-spectre-d-un-signal-module-en-amplitude/ex1-spectre-d-un-signal-module-en-amplitude-et-indice-de-modulation|Exercice 1 — Spectre d'un signal modulé en amplitude et indice de modulation]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-3-demodulation-d-un-signal-sonore/ex1-demoduler-un-signal-sonore-data-02-produit-filtrage-et-probleme-de-phase|Exercice 1 — Démoduler un signal sonore (data\_02) : produit, filtrage et problème de phase]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-4-generer-des-signaux-modules-multiplexage/ex2-un-multiplex-de-plusieurs-porteuses-data-03|Exercice 2 — Un multiplex de plusieurs porteuses (data\_03)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex1-guide-de-l-examinateur-deroule-grille-sur-20-aide-memoire-des-valeurs|Exercice 1 — Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex2-grille-de-notation-par-niveau-sur-20|Exercice 2 — Grille de notation par niveau (sur 20)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex3-retours-et-echanges-5-minutes-deroule-phrases-pretes-cas-particuliers|Exercice 3 — Retours et échanges (5 minutes) : déroulé, phrases prêtes, cas particuliers]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex4-physique-et-mathematiques-de-la-modulation-d-amplitude-5-points|Exercice 4 — Physique et mathématiques de la modulation d'amplitude (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex5-programme-et-methodes-numeriques-6-points|Exercice 5 — Programme et méthodes numériques (6 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex6-graphiques-points-de-controle-et-questions-4-points|Exercice 6 — Graphiques : points de contrôle et questions (4 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex7-projet-presentation-resultats-critique-et-ameliorations-5-points|Exercice 7 — Projet : présentation, résultats, critique et améliorations (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex8-questions-de-niveau-ens-x-bonus-hors-bareme|Exercice 8 — Questions de niveau ENS / X (bonus, hors barème)]]

