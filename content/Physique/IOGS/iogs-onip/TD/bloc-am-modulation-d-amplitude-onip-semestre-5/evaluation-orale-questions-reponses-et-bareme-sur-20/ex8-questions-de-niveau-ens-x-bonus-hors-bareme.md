---
title: "Exercice 8 — Questions de niveau ENS / X (bonus, hors barème)"
tags:
  - td
  - bloc-am-modulation-d-amplitude-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/index|⬅ Retour]] · <a href="/pdfs/bloc_am_oral_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_am_oral_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_am_oral_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_am_oral_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 8. Questions de niveau ENS / X (bonus, hors barème) *(facultatif)*

*Difficulté ●●●●● · ⏱ 15 · Type : évaluation orale de projet*

Pour départager les très bons binômes. Hors programme de l'énoncé.

> [!question]- 🪝 Accroche
> **Aller au fond**
>
> *Durée de l'introduction : 1 min*
>
> *Qu'est-ce que l'enveloppe d'un signal, mathématiquement ?*
>
> **Le module du signal analytique,** sous conditions.


> [!abstract]- 🧠 À savoir avant
> **Outils**
>
> Transformée de Fourier, convolution.


> [!info]- 🎯 Ce que tu sauras faire
> **Démontrer**
>
> Justifier les méthodes utilisées.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Doser**
>
> Une seule question par binôme.


**X1.** [Bonus] Démontrer que multiplier par $\cos2\pi f_pt$ translate le spectre. Et multiplier par une fenêtre ?

> [!tip]- 💡 Coup de pouce
> Théorème de convolution.


> [!success]- ✅ Correction
> $S(f)=\frac12[M(f-f_p)+M(f+f_p)]$ ; une fenêtre convolue le spectre par sa transformée (fuite spectrale).


> [!example]- 📝 Solution détaillée
> **Détail**
>
> La durée finie $T$ donne une résolution $1/T$. Sans fuite pour \texttt{data\_01} : $f_p/\Delta f=320$ et $f_m/\Delta f=64$ sont entiers. Sinon, fenêtre de Hann.


**X2.** [Bonus] Définir le signal analytique. Quand a-t-on $|s_a(t)|=|m(t)|$ ?

> [!tip]- 💡 Coup de pouce
> Théorème de Bedrosian.


> [!success]- ✅ Correction
> $s_a=s+i\mathcal H[s]$ ; vrai si le spectre de $m$ est limité à $|f|<f_p$.


> [!example]- 📝 Solution détaillée
> **Détail**
>
> Alors $\mathcal H[m\cos\omega_pt]=m\sin\omega_pt$. Avec \texttt{scipy.signal.hilbert} : erreur de $10^{-13}$ si la condition est vraie, de $33\,\%$ dans un cas où elle est violée.


**X3.** [Bonus] Dans \texttt{data\_02}, $f_e=24$ kHz et $f_p=6$ kHz : où vont les composantes à $2f_p$ après le produit ?

> [!tip]- 💡 Coup de pouce
> Comparer à la fréquence de Nyquist.


> [!success]- ✅ Correction
> $2f_p=12$ kHz $=f_e/2$ : la bande latérale supérieure se replie, mais reste loin du message.


> [!example]- 📝 Solution détaillée
> **Détail**
>
> $12+1{,}2$ kHz se replie vers $10{,}8$ kHz, éliminé par le passe-bas. Le repliement n'est gênant que s'il atteint la bande utile.


**X4.** [Bonus] Comment retrouver la phase d'une porteuse supprimée ?

> [!tip]- 💡 Coup de pouce
> Élever $z=I+iQ$ au carré.


> [!success]- ✅ Correction
> $z=m\,e^{-i\delta}$, donc $z^2=m^2e^{-2i\delta}$ : $\delta=-\arg(z^2)/2$, à $\pi$ près.


> [!example]- 📝 Solution détaillée
> **Détail**
>
> $m^2\ge0$ ne change pas de signe ; on lisse $z^2$ puis on déroule la phase. C'est le principe de la boucle de Costas. L'ambiguïté de signe est inaudible.


**X5.** [Bonus] Concevoir le passe-bas : que se passe-t-il avec une coupure « porte » parfaite ?

> [!tip]- 💡 Coup de pouce
> Réponse impulsionnelle.


> [!success]- ✅ Correction
> Un sinus cardinal infini et non causal ; la troncature donne le phénomène de Gibbs.


> [!example]- 📝 Solution détaillée
> **Détail**
>
> Filtre RIF : $h_n=(2f_c/f_e)\,\mathrm{sinc}(2f_cn/f_e)\times$ fenêtre de Hann ; phase linéaire, retard de $(L-1)/2$ échantillons.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Mathématiques**
>
> Distributions, transformée de Hilbert.


> [!warning]- 🪤 Écueils classiques
> **Bonus et barème**
>
> Aucun retrait de points.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Fenêtre, filtre et échantillonnage fixent ce que l'on peut mesurer.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex1-guide-de-l-examinateur-deroule-grille-sur-20-aide-memoire-des-valeurs|Exercice 1 — Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex2-grille-de-notation-par-niveau-sur-20|Exercice 2 — Grille de notation par niveau (sur 20)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex3-retours-et-echanges-5-minutes-deroule-phrases-pretes-cas-particuliers|Exercice 3 — Retours et échanges (5 minutes) : déroulé, phrases prêtes, cas particuliers]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex4-physique-et-mathematiques-de-la-modulation-d-amplitude-5-points|Exercice 4 — Physique et mathématiques de la modulation d'amplitude (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex5-programme-et-methodes-numeriques-6-points|Exercice 5 — Programme et méthodes numériques (6 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex6-graphiques-points-de-controle-et-questions-4-points|Exercice 6 — Graphiques : points de contrôle et questions (4 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex7-projet-presentation-resultats-critique-et-ameliorations-5-points|Exercice 7 — Projet : présentation, résultats, critique et améliorations (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/etape-2-spectre-d-un-signal-module-en-amplitude/ex1-spectre-d-un-signal-module-en-amplitude-et-indice-de-modulation|Exercice 1 — Spectre d'un signal modulé en amplitude et indice de modulation]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-3-demodulation-d-un-signal-sonore/ex1-demoduler-un-signal-sonore-data-02-produit-filtrage-et-probleme-de-phase|Exercice 1 — Démoduler un signal sonore (data\_02) : produit, filtrage et problème de phase]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-4-generer-des-signaux-modules-multiplexage/ex1-generer-des-signaux-modules-et-verifier-leur-spectre|Exercice 1 — Générer des signaux modulés et vérifier leur spectre]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-4-generer-des-signaux-modules-multiplexage/ex2-un-multiplex-de-plusieurs-porteuses-data-03|Exercice 2 — Un multiplex de plusieurs porteuses (data\_03)]]

