---
title: "Exercice 1 — Démoduler un signal sonore (data\\_02) : produit, filtrage et problème de phase"
tags:
  - td
  - bloc-am-modulation-d-amplitude-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-3-demodulation-d-un-signal-sonore/index|⬅ Retour]] · <a href="/pdfs/bloc_am_td03_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_am_td03_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_am_td03_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_am_td03_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 1. Démoduler un signal sonore (data\_02) : produit, filtrage et problème de phase

*⭐ Indispensable · Difficulté ●●●●○ · ⏱ 100 min · Type : traitement de données instrumentales*

Le signal de \texttt{data\_02.txt} est un message sonore modulé en amplitude sur une porteuse. Le démoduler consiste à le multiplier par la porteuse puis à filtrer la partie haute du spectre. On cherche d'abord la fréquence de la porteuse, puis on réalise la démodulation, on vérifie son résultat et on fabrique un fichier WAV.

> [!question]- 🪝 Accroche
> **Pourquoi mon son disparaît-il ?**
>
> *Durée de l'introduction : 5 min*
>
> *Vous multipliez par $\sin(2\pi\cdot6000\,t)$ puis vous filtrez : le son est correct au début puis s'éteint peu à peu. Avez-vous fait une erreur ?*
>
> **Non, mais votre oscillateur local n'est pas synchronisé avec l'émetteur.** L'amplitude démodulée est multipliée par $\cos\varphi(t)$, et $\varphi(t)$ dérive lentement ($+1{,}59$ rad sur la durée du fichier) : le message passe du plein niveau à un niveau quasi nul.


> [!abstract]- 🧠 À savoir avant
> **Exercices précédents**
>
> Décodage (TD01), spectre calibré (TD02). Produit de sinusoïdes : $\sin a\sin b=\tfrac12[\cos(a-b)-\cos(a+b)]$.
>
> **Filtrage**
>
> Notion de filtre passe-bas, de fréquence de coupure et de réponse impulsionnelle (cours de signal).


> [!info]- 🎯 Ce que tu sauras faire
> **Trouver la porteuse**
>
> La repérer même quand sa raie est absente (porteuse supprimée), grâce à la symétrie du spectre.
>
> **Démoduler et valider**
>
> Multiplier, filtrer, contrôler le spectre avant et après, écrire un WAV.
>
> **Comprendre l'effet de la phase**
>
> Expliquer pourquoi une démodulation à phase fixe fait « s'évanouir » le message et comment y remédier.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Mesures à connaître avant la séance**
>
> Porteuse : $6000{,}00$ Hz (symétrie) ; fréquence réelle $6000{,}033$ Hz (écart relatif $5{,}6\times10^{-6}$) ; dérive de phase $+1{,}59$ rad sur $7{,}55$ s. Avec la méthode à phase fixe, le niveau démodulé est correct au début (rapport $1{,}00$ avec la méthode cohérente) puis **décroît régulièrement** jusqu'à $0{,}09$ dans la dernière fenêtre de $0{,}5$ s. La majorité des binômes obtiendra un son qui s'éteint progressivement : **ce n'est pas une erreur de code**. Je ne peux pas écouter le contenu du message ; l'enseignant doit l'écouter lui-même avant la séance.


> [!tip]- 📖 Rappel de cours
> **Démodulation synchrone**
>
> Pour $s(t)=m(t)\sin(\omega_pt)$ : $s(t)\cdot2\sin(\omega_pt)=m(t)[1-\cos(2\omega_pt)]$. Le terme en $2f_p$ est éliminé par un passe-bas de coupure $f_c$ avec $B<f_c<2f_p-B$ ($B$ = largeur du message) ; il reste $m(t)$.
>
> **Erreur de phase**
>
> Si la porteuse locale est déphasée de $\varphi$ : $s\cdot2\sin(\omega_pt+\varphi)\to m(t)\cos\varphi$. Pour $\varphi=\pi/2$ le message disparaît. Si la fréquence est décalée de $\Delta f$, $\varphi(t)=\varphi_0+2\pi\Delta ft$ : le niveau fluctue comme $\cos\varphi(t)$.
>
> **Voies I et Q**
>
> En mélangeant avec $\cos$ et avec $\sin$ on obtient $z=I+jQ=m(t)e^{-j\varphi(t)}$. L'enveloppe $|z|=|m|$ ne dépend pas de la phase, mais perd le **signe** de $m$.


> [!note]- 🧮 Outils mathématiques
> **Produit-somme**
>
> $\sin a\sin b=\tfrac12[\cos(a-b)-\cos(a+b)]$ : le produit de deux sinusoïdes donne un terme à la différence (basse fréquence) et un terme à la somme ($2f_p$).
>
> **Filtre passe-bas RIF à fenêtre**
>
> Réponse idéale $h[n]=\dfrac{2f_c}{f_e}\mathrm{sinc}\!\Big(\dfrac{2f_c(n-M)}{f_e}\Big)$, tronquée à $2M+1$ points et pondérée par une fenêtre de Hann. La fréquence \texttt{f\_cut} est le point à $-6$ dB (gain $1/2$). Réponse **mesurée** de \texttt{lowpass\_fir} avec $401$ coefficients à $24$ kHz et $f_{\rm cut}=1{,}5$ kHz : $-3$ dB à $1474$ Hz, $-6$ dB à $1500$ Hz, $-40$ dB à $1591$ Hz, $-60$ dB à $1700$ Hz, $-110$ dB à $3$ kHz.
>
> **Estimation de la phase par le carré**
>
> $z^2=m^2e^{-2j\varphi}$ : l'amplitude $m^2\ge0$ ne change jamais de signe, donc la moyenne glissante de $z^2$ ne s'annule pas et son argument vaut $-2\varphi(t)$. L'estimation est ambiguë à $\pi$ près : le signe global du message est indéterminé (sans conséquence pour l'écoute).


**Q1.** Afficher le spectre de \texttt{data\_02}. Où est la porteuse ? Voit-on une raie à cette fréquence ?

> [!tip]- 💡 Coup de pouce
> Le spectre est-il symétrique autour d'une fréquence ? Mesurer la corrélation entre le spectre et son image miroir autour d'un $f_c$ candidat.


> [!success]- ✅ Correction
> Spectre symétrique autour de $6000{,}00$ Hz ; pas de raie à $6000$ Hz : porteuse supprimée.


> [!example]- 📝 Solution détaillée
> **Méthode**
>
> Pour $s=m\cos(\omega_ct)$ avec $m$ réel, $|S(f_c+u)|=|S(f_c-u)|$. On balaie $f_c$ de $5800$ à $6200$ Hz par pas de $0{,}05$ Hz et on retient le maximum de corrélation normalisée entre $|S(f_c+u)|$ et $|S(f_c-u)|$ : $f_c=6000{,}00$ Hz, corrélation $0{,}965$. La raie en $6000$ Hz vaut $5{,}0$ contre $111{,}8$ pour le maximum : le signal est de type $m(t)p(t)$ (comme dans le rappel du sujet), sans terme « $+1$ ».


**Q2.** Multiplier \texttt{data\_02} par une porteuse locale, tracer le spectre du produit et identifier les deux zones.

> [!tip]- 💡 Coup de pouce
> Où se trouvent les composantes après multiplication par $\sin(2\pi f_pt)$ ? Utiliser le produit-somme.


> [!success]- ✅ Correction
> Une zone en bande de base ($0$–$1{,}2$ kHz) et une zone autour de $12$ kHz.


> [!example]- 📝 Solution détaillée
> **Lecture**
>
> Chaque bande latérale est translatée de $\pm f_p$ : l'énergie initialement à $f_p\pm B$ va à $0\pm B$ (bande de base) et à $2f_p\pm B$ autour de $12$ kHz. **Attention** : $2f_p=12$ kHz est exactement la fréquence de Nyquist $f_e/2$ ; la composante à $12$ kHz se replie donc sur elle-même (les fréquences $12+u$ apparaissent à $12-u$) mais reste dans la zone $10$–$12$ kHz, très loin de la bande de base : le passe-bas la rejette de la même façon. Entre les deux zones ($1{,}5$ à $10$ kHz), le spectre est quasi vide.


**Q3.** Filtrer le produit par un passe-bas. Choisir la fréquence de coupure et justifier.

> [!tip]- 💡 Coup de pouce
> La coupure doit laisser passer toute la bande du message et rejeter la zone à $2f_p$. Quelle est la demi-largeur du message ?


> [!success]- ✅ Correction
> $f_c=1{,}5$ kHz : $1{,}2<1{,}5\ll10{,}8$.


> [!example]- 📝 Solution détaillée
> **Justification et réalisation**
>
> La demi-bande du message est $1{,}2$ kHz ($95\,\%$ de l'énergie), la zone indésirable commence à $\sim10{,}8$ kHz ; toute coupure entre $1{,}3$ et $\sim9$ kHz convient. On prend $1{,}5$ kHz pour garder une marge sur la transition : le gain est de $-3$ dB à $1474$ Hz et de $-40$ dB dès $1591$ Hz (401 coefficients, mesure de la réponse en fréquence). Réalisation : \texttt{lowpass\_fir(x, 24000, 1500, numtaps=401)}.


**Q4.** Écouter le résultat. Qu'observe-t-on sur le niveau au cours du temps ? Interpréter.

> [!tip]- 💡 Coup de pouce
> Calculer la valeur efficace par fenêtres de $0{,}5$ s. La porteuse locale est-elle en phase avec l'émetteur ?


> [!success]- ✅ Correction
> Le niveau est plein au début (rapport $1{,}00$) puis décroît jusqu'à $0{,}09$ en fin de fichier : erreur de phase dérivante.


> [!example]- 📝 Solution détaillée
> **Mesures**
>
> Rapport rms(méthode à phase fixe)/rms(méthode cohérente) par fenêtre de $0{,}5$ s : $1{,}00$, $1{,}00$, $0{,}96$, $0{,}92$, $0{,}89$, $0{,}86$, $0{,}75$, $0{,}70$, $0{,}63$, $0{,}55$, $0{,}49$, $0{,}36$, $0{,}31$, $0{,}13$, $0{,}09$ (une fenêtre silencieuse exclue : $14$ sur $15$ exploitables). Corrélation locale avec la référence cohérente : $+1{,}00$ partout (même forme d'onde) sauf une fenêtre silencieuse. Interprétation : $\varphi(t)\approx2\pi\Delta ft$ avec $\Delta f=+0{,}033$ Hz (porteuse locale initialement en phase puis qui dérive vers la quadrature), voir approfondissement.


**Q5.** Corriger le problème de phase et écrire le fichier WAV de sortie. Comparer \texttt{data\_02} et \texttt{data\_02\_fr}.

> [!tip]- 💡 Coup de pouce
> Mélanger avec $\cos$ ET $\sin$ pour obtenir $I$ et $Q$ ; que vaut $\arg(z^2)$ ? Écrire le WAV avec \texttt{scipy.io.wavfile.write} en \texttt{int16}.


> [!success]- ✅ Correction
> Fréquences réelles : $6000{,}033$ Hz ($+1{,}59$ rad sur $7{,}55$ s) et $5999{,}768$ Hz ($-5{,}41$ rad sur $3{,}71$ s) ; résidus en quadrature $2{,}9\,\%$ et $0{,}6\,\%$.


> [!example]- 📝 Solution détaillée
> **Résultats**
>
> \begin{verbatim}
> message, df, residu = coherent_demodulation(s, 24000, 6000.0, 1500.0)
> write_wav("data_02_demodule.wav", message, 24000)
> \end{verbatim}
> \texttt{data\_02} : $\Delta f=+0{,}0334$ Hz. \texttt{data\_02\_fr} : $\Delta f=-0{,}2324$ Hz et la méthode à phase fixe donne des corrélations locales $+1{,}00$, $+1{,}00$ puis $-1{,}00$, $-1{,}00$ : la forme d'onde est correcte mais la **polarité s'inverse** quand $\cos\varphi$ change de signe (inaudible en soi, mais fatal pour un signal numérique). Écriture du WAV : normalisation à $0{,}9$ de la pleine échelle pour éviter l'écrêtage.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Radiocommunications**
>
> Les récepteurs AM à porteuse supprimée (BLU/SSB) reconstruisent localement la porteuse : l'erreur de phase et de fréquence est le principal défaut.
>
> **Optique**
>
> Un détecteur synchrone (lock-in) mesure l'amplitude d'un signal faible en le multipliant par une référence : même principe, filtre passe-bas très étroit.


> [!warning]- 🪤 Écueils classiques
> **Oublier le facteur 2**
>
> $s\cdot\sin(\omega t)=\tfrac12m(1-\cos2\omega t)$ : sans le facteur 2 le niveau est divisé par 2. Sans conséquence pour l'écoute, mais faux pour une mesure.
>
> **Croire que l'enveloppe suffit**
>
> L'enveloppe $|z|$ est $|m|$ : redressement double alternance, donc distorsion (doublement apparent des fréquences du message).
>
> **Filtre trop étroit**
>
> Une coupure à $500$ Hz amputerait le message (bande occupée $\pm1{,}2$ kHz) : le son serait étouffé.


> [!tip]- 🎙️ Conseils d'animation
> **Faire comparer**
>
> Faire tracer sur un même graphe le résultat (A) à phase fixe, (B) enveloppe, (C) cohérent, puis demander laquelle est correcte et pourquoi. Sur \texttt{data\_02}, (A) est correct en **forme** (corrélation locale $+1{,}00$) mais son niveau varie.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Démoduler = multiplier par une porteuse **synchrone** puis filtrer ; une erreur de phase multiplie le message par $\cos\varphi$ ; une erreur de fréquence rend ce facteur variable dans le temps ; la voie en quadrature et le suivi de phase résolvent le problème.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/etape-2-spectre-d-un-signal-module-en-amplitude/ex1-spectre-d-un-signal-module-en-amplitude-et-indice-de-modulation|Exercice 1 — Spectre d'un signal modulé en amplitude et indice de modulation]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-4-generer-des-signaux-modules-multiplexage/ex1-generer-des-signaux-modules-et-verifier-leur-spectre|Exercice 1 — Générer des signaux modulés et vérifier leur spectre]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-4-generer-des-signaux-modules-multiplexage/ex2-un-multiplex-de-plusieurs-porteuses-data-03|Exercice 2 — Un multiplex de plusieurs porteuses (data\_03)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex1-guide-de-l-examinateur-deroule-grille-sur-20-aide-memoire-des-valeurs|Exercice 1 — Guide de l'examinateur : déroulé, grille sur 20, aide-mémoire des valeurs]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex2-grille-de-notation-par-niveau-sur-20|Exercice 2 — Grille de notation par niveau (sur 20)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex3-retours-et-echanges-5-minutes-deroule-phrases-pretes-cas-particuliers|Exercice 3 — Retours et échanges (5 minutes) : déroulé, phrases prêtes, cas particuliers]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex4-physique-et-mathematiques-de-la-modulation-d-amplitude-5-points|Exercice 4 — Physique et mathématiques de la modulation d'amplitude (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex5-programme-et-methodes-numeriques-6-points|Exercice 5 — Programme et méthodes numériques (6 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex6-graphiques-points-de-controle-et-questions-4-points|Exercice 6 — Graphiques : points de contrôle et questions (4 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex7-projet-presentation-resultats-critique-et-ameliorations-5-points|Exercice 7 — Projet : présentation, résultats, critique et améliorations (5 points)]] · [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/evaluation-orale-questions-reponses-et-bareme-sur-20/ex8-questions-de-niveau-ens-x-bonus-hors-bareme|Exercice 8 — Questions de niveau ENS / X (bonus, hors barème)]]

