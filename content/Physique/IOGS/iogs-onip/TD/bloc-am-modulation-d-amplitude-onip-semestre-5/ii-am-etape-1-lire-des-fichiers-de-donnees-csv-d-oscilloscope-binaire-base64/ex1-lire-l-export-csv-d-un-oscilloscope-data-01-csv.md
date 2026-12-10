---
title: "Exercice 1 — Lire l'export CSV d'un oscilloscope (data\\_01.csv)"
tags:
  - td
  - bloc-am-modulation-d-amplitude-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-1-lire-des-fichiers-de-donnees-csv-d-oscilloscope-binaire-base64/index|⬅ Retour]] · <a href="/pdfs/bloc_am_td01_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_am_td01_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_am_td01_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_am_td01_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a> · <a href="/pdfs/ONIP_Bloc_Intro.pdf" target="_blank" rel="noopener">📄 Introduction</a> · <a href="/pdfs/5N-ONIP-bloc1_sujet_1_fr.pdf" target="_blank" rel="noopener">📄 Sujet 1</a> · <a href="/pdfs/5N-ONIP-bloc1_sujet_1_fr_correction.pdf" target="_blank" rel="noopener">📄 Correction 1 </a>

### Exercice 1. Lire l'export CSV d'un oscilloscope (data\_01.csv)

*⭐ Indispensable · Difficulté ●●○○○ · ⏱ 40 min · Type : traitement de données instrumentales*

Le fichier \texttt{data\_01.csv} est l'enregistrement d'un signal modulé en amplitude, acquis par un oscilloscope numérique. Avant toute analyse, il faut le **lire sans ambiguïté**, déterminer ses paramètres d'acquisition et l'afficher de façon scientifique (axes, unités, titre, légende).

> [!question]- 🪝 Accroche
> **Un fichier « propre » n'existe pas**
>
> *Durée de l'introduction : 4 min*
>
> *Votre collègue vous envoie l'export de son oscilloscope. La première commande \texttt{np.genfromtxt} échoue. Faut-il supprimer les lignes à la main dans le fichier ?*
>
> **Non : on ne modifie jamais la donnée brute.** Le code de lecture documente et reproduit le nettoyage ; le fichier d'origine reste la référence. Ici, une fonction qui ne garde que les lignes contenant exactement 3 nombres suffit.


> [!abstract]- 🧠 À savoir avant
> **Python de base et Numpy**
>
> Boucles, listes, \texttt{np.array}, \texttt{np.diff}, \texttt{np.mean} (Bloc 1, séances 1 et 2). Notion d'échantillonnage : $T_e$, $f_e$ (Bloc 1, séance 2).


> [!info]- 🎯 Ce que tu sauras faire
> **Lire un fichier réel et imparfait**
>
> Identifier l'en-tête et le pied de page d'un export instrumental et ne conserver que les données.
>
> **Extraire les paramètres d'acquisition**
>
> Déduire $T_e$, $f_e$, la durée $NT_e$ et la résolution de quantification à partir des seules données.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Ne pas laisser « ça plante » sans diagnostic**
>
> L'erreur de \texttt{genfromtxt} est instructive : le message désigne la ligne 4006, c'est-à-dire la première ligne du pied de page. Faire lire le message et ouvrir le fichier dans un éditeur avant d'écrire du code.


> [!tip]- 📖 Rappel de cours
> **Structure du fichier**
>
> 3 lignes d'en-tête (\texttt{\#CHANNEL:CH1}, \texttt{\#SIZE=4000} qui donne le nombre de points, puis \texttt{Index,Time(s),Volt(V)}), 4000 lignes de données à 3 colonnes (indice, temps en s, tension en V), puis des lignes parasites (\texttt{CH2 OFF}, \texttt{CH3 OFF}, \texttt{CH4 OFF}) séparées par des lignes vides. Les fins de ligne sont de type Windows (\texttt{CRLF}).
>
> **Durée d'observation**
>
> La durée est $NT_e=4000\times40\,\mu\text{s}=160$ ms et non $t_{\rm fin}-t_{\rm début}=159{,}96$ ms : un point représente un intervalle $T_e$ ; c'est $NT_e$ qui fixe la résolution spectrale $1/(NT_e)=6{,}25$ Hz.


**Q1.** Lire \texttt{data\_01.csv} avec \texttt{np.genfromtxt(..., skip\_header=3)}. Que se passe-t-il ? Expliquer le message d'erreur.

> [!tip]- 💡 Coup de pouce
> Ouvrir le fichier dans un éditeur de texte et aller à la fin. Que contiennent les dernières lignes ?


> [!success]- ✅ Correction
> \texttt{ValueError: Line \#4006 (got 1 columns instead of 3)} : la ligne 4006 est la première ligne du pied de page (\texttt{CH2 OFF}).


> [!example]- 📝 Solution détaillée
> **Diagnostic**
>
> Le fichier compte 3 lignes d'en-tête, puis 4000 lignes de données (lignes 4 à 4003), puis des lignes vides et \texttt{CH2 OFF}, \texttt{CH3 OFF}, \texttt{CH4 OFF}. \texttt{genfromtxt} attend un nombre constant de colonnes ; la première ligne à une seule colonne provoque l'erreur. Les erreurs des lignes 4006, 4008, 4010 sont les trois lignes \texttt{CHx OFF}.


**Q2.** Écrire une fonction \texttt{read\_oscilloscope\_csv(path)} qui renvoie les vecteurs temps et tension. Vérifier $N$.

> [!tip]- 💡 Coup de pouce
> Une ligne de données a exactement 3 champs séparés par des virgules, tous convertibles en nombres. Une ligne d'en-tête a 3 champs mais pas convertibles : quel mécanisme Python permet de les ignorer ?


> [!success]- ✅ Correction
> Voir le code ci-dessous : \texttt{N = 4000}.


> [!example]- 📝 Solution détaillée
> **Fonction (fichier am\_utils.py)**
>
> \begin{verbatim}
> def read_oscilloscope_csv(path, n_columns=3):
>     rows = []
>     with open(path, "r", encoding="utf-8", errors="replace") as handle:
>         for line in handle:
>             fields = line.strip().split(",")
>             if len(fields) != n_columns:
>                 continue
>             try:
>                 rows.append([float(x) for x in fields])
>             except ValueError:
>                 continue
>     data = np.array(rows)
>     return data[:, 1], data[:, 2]
> \end{verbatim}
> L'en-tête (\texttt{Index,Time(s),Volt(V)}) a bien 3 champs mais \texttt{float("Index")} lève \texttt{ValueError} : la ligne est ignorée. **Pourquoi pas \texttt{except:} nu ?** Parce qu'il masquerait aussi des erreurs de programmation ; on n'intercepte que l'exception attendue.


**Q3.** Déterminer $T_e$, $f_e$, la durée d'observation et le pas de quantification. Quelle est la résolution spectrale prévisible ?

> [!tip]- 💡 Coup de pouce
> Que vaut la différence entre deux temps consécutifs ? Est-elle strictement constante ? Pour la quantification, regarder les écarts entre valeurs de tension distinctes.


> [!success]- ✅ Correction
> $T_e=40{,}0\,\mu$s, $f_e=25{,}0$ kHz, $NT_e=160$ ms, $q=0{,}040$ V, $1/(NT_e)=6{,}25$ Hz.


> [!example]- 📝 Solution détaillée
> **Calcul et contrôle**
>
> \begin{verbatim}
> Te = np.mean(np.diff(t));  fe = 1 / Te;  duree = t.size * Te
> q = np.min(np.diff(np.unique(np.round(v, 6))))
> \end{verbatim}
> Exécution : \texttt{Te = 40.0 us}, \texttt{fe = 25.0 kHz}, écart-type des $T_e$ = $7{,}2\times10^{-18}$ s (strictement constant aux arrondis près), $q=0{,}040$ V, 39 niveaux utilisés. On vérifie par \texttt{assert} : \texttt{n == 4000} et \texttt{abs(fe - 25e3) < 1}.


**Q4.** Afficher le signal complet puis un zoom sur les 5 premières millisecondes, avec axes légendés, unités, titre et légende.

> [!tip]- 💡 Coup de pouce
> Utiliser \texttt{plt.subplots(2, 1)}. Le zoom s'obtient par un masque booléen \texttt{t < 5e-3} (Bloc 1, séance 2). Afficher des marqueurs pour voir les échantillons individuels.


> [!success]- ✅ Correction
> Le zoom montre environ 12,5 points par période de porteuse ($f_e/f_p=25000/2000$).


> [!example]- 📝 Solution détaillée
> **Lecture du graphe**
>
> Sur le signal complet, l'enveloppe oscille à 400 Hz (période $2{,}5$ ms, soit 64 périodes en $160$ ms). Sur le zoom, la porteuse de période $0{,}5$ ms est échantillonnée à $12{,}5$ points par période : assez pour une sinusoïde reconnaissable (critère de Shannon respecté avec marge $f_e/(2f_p)=6{,}25$).


> [!note]- 🔗 Liens avec d'autres disciplines
> **Instrumentation**
>
> Un oscilloscope numérique échantillonne puis quantifie : $T_e$ et le pas $q$ sont les deux « grains » de la mesure (temporel et vertical).
>
> **Reproductibilité**
>
> Documenter dans le code les particularités du format (en-tête, pied de page) est la seule façon de relire la donnée dans plusieurs années.


> [!warning]- 🪤 Écueils classiques
> **Supprimer les lignes à la main**
>
> Modifier le fichier brut détruit la traçabilité. Insister : on corrige le **code**, pas la donnée.
>
> **Lire \texttt{t[-1]-t[0]} comme durée**
>
> Donne $159{,}96$ ms au lieu de $160$ ms ; l'écart devient une erreur de $0{,}025\,\%$ sur la résolution fréquentielle, anodine ici mais conceptuellement fausse.


> [!tip]- 🎙️ Conseils d'animation
> **Faire parler l'erreur**
>
> Demander aux binômes de lire à voix haute le message d'erreur et de prédire ce qu'ils trouveront à la ligne 4006 avant d'ouvrir le fichier.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Lire une donnée réelle = diagnostiquer son format ; les paramètres d'acquisition se **déduisent** des données ; la durée est $NT_e$.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-1-lire-des-fichiers-de-donnees-csv-d-oscilloscope-binaire-base64/ex2-decoder-un-signal-sonore-encode-en-base64-data-02-txt|Exercice 2 — Décoder un signal sonore encodé en Base64 (data\_02.txt)]]

