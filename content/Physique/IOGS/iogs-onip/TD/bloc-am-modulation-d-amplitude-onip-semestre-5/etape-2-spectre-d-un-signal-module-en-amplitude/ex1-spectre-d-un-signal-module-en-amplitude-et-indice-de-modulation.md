---
title: "Exercice 1 — Spectre d'un signal modulé en amplitude et indice de modulation"
tags:
  - td
  - bloc-am-modulation-d-amplitude-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/etape-2-spectre-d-un-signal-module-en-amplitude/index|⬅ Retour]] · <a href="/pdfs/bloc_am_td02_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_am_td02_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_am_td02_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_am_td02_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 1. Spectre d'un signal modulé en amplitude et indice de modulation

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 70 min · Type : traitement de données instrumentales*

On exploite \texttt{data\_01.csv}, lu à l'exercice précédent. Le GBF produit $s(t)=(1+K\,m(t))\,A_p\sin(2\pi f_pt)$. À partir du spectre, déterminer la fréquence de la porteuse, celle de la modulante et l'**indice de modulation**, puis le confirmer par une seconde méthode indépendante.

> [!question]- 🪝 Accroche
> **Lire un spectre comme un technicien de l'émission**
>
> *Durée de l'introduction : 5 min*
>
> *Sur le spectre, trois raies. Laquelle contient l'information ? Laquelle ne sert qu'à transporter ?*
>
> **L'information est dans les raies latérales, la porteuse ne fait que « porter ».** La hauteur relative des raies latérales mesure la profondeur de modulation : $m_{\rm idx}=2A_{\rm lat}/A_p$.


> [!abstract]- 🧠 À savoir avant
> **FFT**
>
> \texttt{np.fft.fft}, \texttt{fftfreq}, résolution $1/(NT_e)$, amplitude de raie $\propto N$ (Bloc 1, séance 3).
>
> **Moindres carrés**
>
> Régression linéaire (Bloc 1, séance 1).


> [!info]- 🎯 Ce que tu sauras faire
> **Spectre calibré**
>
> Normaliser la FFT pour lire directement l'amplitude des raies en volts.
>
> **Deux méthodes, un résultat**
>
> Obtenir $m$ par le spectre et par l'enveloppe, et expliquer un éventuel désaccord.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Le piège de l'enveloppe**
>
> La méthode « lire $V_{\max}$ et $V_{\min}$ sur le graphe » est classique mais fragile : avec bruit et quantification de $0{,}04$ V, elle sous- ou sur-estime $m$ de 10 à 15 \%. Le script présente volontairement trois estimations de l'enveloppe pour que les étudiants voient la différence entre une méthode correcte et une méthode biaisée.


> [!tip]- 📖 Rappel de cours
> **Spectre d'un signal AM**
>
> Pour $m(t)=\cos(2\pi f_mt)$ : $s(t)=A_p\sin(\omega_pt)+\dfrac{KA_p}{2}\big[\sin((\omega_p+\omega_m)t)+\sin((\omega_p-\omega_m)t)\big]$. Trois raies : $f_p$ (amplitude $A_p$) et $f_p\pm f_m$ (amplitude $KA_p/2$ chacune).
>
> **Indice de modulation**
>
> $m_{\rm idx}=2A_{\rm lat}/A_p$ (spectre) $=(E_{\max}-E_{\min})/(E_{\max}+E_{\min})$ (enveloppe). Si $m_{\rm idx}>1$ : surmodulation, l'enveloppe change de signe et un détecteur d'enveloppe est faux.
>
> **Échantillonnage cohérent**
>
> Si la fenêtre contient un nombre **entier** de périodes de chaque composante, chaque raie tombe exactement sur un point de la grille de la FFT et il n'y a pas de fuite. Ici $f_p/\Delta f=320{,}00$ et $f_m/\Delta f=64{,}01$ : c'est le cas.


> [!note]- 🧮 Outils mathématiques
> **Produit de sinusoïdes**
>
> $\sin a\,\cos b=\tfrac12[\sin(a+b)+\sin(a-b)]$ : multiplier la porteuse par la modulante **translate** le spectre de la modulante autour de $\pm f_p$.
>
> **Ajustement linéaire d'une enveloppe sinusoïdale**
>
> $E(t)=a_0+a_1\cos\omega_mt+b_1\sin\omega_mt$ est linéaire en $(a_0,a_1,b_1)$ : moindres carrés \texttt{np.linalg.lstsq}. Alors $A_p=a_0$ et $m_{\rm idx}=\sqrt{a_1^2+b_1^2}/a_0$.


**Q1.** Calculer le spectre d'amplitude de \texttt{data\_01} (calibré en volts) et l'afficher entre 0 et 4 kHz avec des axes légendés.

> [!tip]- 💡 Coup de pouce
> \texttt{np.fft.rfft} pour un signal réel. Pour lire directement l'amplitude, diviser par $N/2$ (sauf la composante continue). L'axe des fréquences : \texttt{np.fft.rfftfreq(N, Te)}.


> [!success]- ✅ Correction
> Trois raies à $2000$, $1600$ et $2400$ Hz de $0{,}498$, $0{,}125$ et $0{,}125$ V ; résolution $6{,}25$ Hz.


> [!example]- 📝 Solution détaillée
> **Lecture**
>
> La porteuse est la plus grande raie hors continu. Les deux raies latérales sont symétriques de part et d'autre : $2000\pm400$ Hz, donc $f_m=400$ Hz. Pas d'autre raie notable : le fond est à moins de $0{,}005$ V (bruit).


**Q2.** Déterminer l'indice de modulation à partir du spectre.

> [!tip]- 💡 Coup de pouce
> Exprimer l'amplitude d'une raie latérale en fonction de $K$ et $A_p$ en développant $(1+K\cos\omega_mt)\sin\omega_pt$.


> [!success]- ✅ Correction
> $m_{\rm idx}=2\times\tfrac12(0{,}1249+0{,}1247)/0{,}4978=0{,}501$.


> [!example]- 📝 Solution détaillée
> **Démonstration**
>
> $\cos\omega_mt\sin\omega_pt=\tfrac12[\sin(\omega_p+\omega_m)t+\sin(\omega_p-\omega_m)t]$ donc chaque raie latérale vaut $KA_p/2$ et $m_{\rm idx}=2A_{\rm lat}/A_p$. Application numérique avec la moyenne des deux raies : $0{,}501$. **Précision** : les amplitudes sont lues à $\pm0{,}003$ V près (plancher de bruit), soit $\Delta m/m\approx2\,\%$.


**Q3.** Retrouver $m_{\rm idx}$ par l'enveloppe temporelle. Comparer au résultat du spectre et expliquer les écarts éventuels.

> [!tip]- 💡 Coup de pouce
> Trois approches : (a) maximum par bloc ; (b) module de $I+jQ$ après démodulation ; (c) ajustement de $E(t)$ sur $1,\cos,\sin$ à $f_m$. Lesquelles sont biaisées par le bruit ?


> [!success]- ✅ Correction
> (a) $0{,}429$ ; (b) $0{,}546$ (extrema) ; (c) $0{,}501$ (ajustement).


> [!example]- 📝 Solution détaillée
> **Interprétation des écarts**
>
> (a) Sur un bloc de 25 points (1 ms) l'enveloppe varie ; le maximum retient le bord haut du bloc, donc surestime le minimum de l'enveloppe : $m$ sous-estimé de 14 \%. (b) Les extrema d'une enveloppe bruitée sont biaisés vers l'extérieur ($E_{\max}$ trop grand, $E_{\min}$ trop petit) : $m$ surestimé de 9 \%. (c) L'ajustement par moindres carrés utilise les 3500 points de l'enveloppe et moyenne le bruit : $m=0{,}501$, soit $0{,}1\,\%$ du résultat spectral. **Leçon** : pour estimer un paramètre, ajuster un modèle plutôt que lire des extrema.


**Q4.** Vérifier que la fenêtre d'observation contient un nombre entier de périodes de la porteuse et de la modulante. Quelle conséquence sur le spectre ?

> [!tip]- 💡 Coup de pouce
> Calculer $f_p/\Delta f$ et $f_m/\Delta f$.


> [!success]- ✅ Correction
> $f_p/\Delta f=320{,}00$ ; $f_m/\Delta f=64{,}01$ : entiers aux arrondis près.


> [!example]- 📝 Solution détaillée
> **Conséquence**
>
> Chaque raie est une raie fine unique de la FFT : les amplitudes lues sont exactes et il n'y a pas de fuite vers les bins voisins ; on mesure d'ailleurs des voisins à $0{,}004$ V (niveau de bruit). Si ce n'était pas le cas, on perdrait jusqu'à 36 \% de l'amplitude en fenêtre rectangulaire.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Radiodiffusion**
>
> La radio AM utilise exactement ce schéma (porteuse en kHz ou MHz, voix de bande passante $\sim5$ kHz).
>
> **Optique**
>
> La modulation d'intensité d'un laser par une onde sinusoïdale produit les mêmes raies latérales : c'est la base de la détection hétérodyne.


> [!warning]- 🪤 Écueils classiques
> **Oublier la normalisation**
>
> \texttt{np.abs(np.fft.fft(x))} donne $AN/2=0{,}4978\times4000/2=995{,}6$ pour la porteuse et non $0{,}4978$ V : le spectre doit être divisé par $N/2$.
>
> **Lire $m$ sur le graphe temporel**
>
> Faire constater que $V_{\max}=0{,}80$ V et $V_{\min}$ à lire sont difficiles à estimer à l'œil sur 4000 points quantifiés.
>
> **Confondre $f_p\pm f_m$ avec $f_m$**
>
> Les raies sont à $1600$ et $2400$ Hz, la modulante est à $(2400-1600)/2=400$ Hz.


> [!tip]- 🎙️ Conseils d'animation
> **Demander la prédiction**
>
> Avant de calculer la FFT, faire prédire aux binômes le nombre et les positions des raies d'un signal $(1+K\cos\omega_mt)\sin\omega_pt$.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Le spectre d'un signal AM contient la porteuse et deux bandes latérales ; l'indice de modulation se lit sur leur rapport d'amplitude, $m_{\rm idx}=2A_{\rm lat}/A_p$ ; toute estimation par extrema est biaisée en présence de bruit.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex1-guide-de-l-examinateur-deroule-grille-sur-20-aide-memoire-des-valeurs|Exercice 1 — Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex2-grille-de-notation-par-niveau-sur-20|Exercice 2 — Grille de notation par niveau (sur 20)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex3-retours-et-echanges-5-minutes-deroule-phrases-pretes-cas-particuliers|Exercice 3 — Retours et échanges (5 minutes) : déroulé, phrases prêtes, cas particuliers]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex4-physique-et-mathematiques-de-la-modulation-d-amplitude-5-points|Exercice 4 — Physique et mathématiques de la modulation d'amplitude (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex5-programme-et-methodes-numeriques-6-points|Exercice 5 — Programme et méthodes numériques (6 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex6-graphiques-points-de-controle-et-questions-4-points|Exercice 6 — Graphiques : points de contrôle et questions (4 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex7-projet-presentation-resultats-critique-et-ameliorations-5-points|Exercice 7 — Projet : présentation, résultats, critique et améliorations (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex8-questions-de-niveau-ens-x-bonus-hors-bareme|Exercice 8 — Questions de niveau ENS / X (bonus, hors barème)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-3-demodulation-d-un-signal-sonore/ex1-demoduler-un-signal-sonore-data-02-produit-filtrage-et-probleme-de-phase|Exercice 1 — Démoduler un signal sonore (data\_02) : produit, filtrage et problème de phase]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-4-generer-des-signaux-modules-multiplexage/ex1-generer-des-signaux-modules-et-verifier-leur-spectre|Exercice 1 — Générer des signaux modulés et vérifier leur spectre]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-4-generer-des-signaux-modules-multiplexage/ex2-un-multiplex-de-plusieurs-porteuses-data-03|Exercice 2 — Un multiplex de plusieurs porteuses (data\_03)]]

