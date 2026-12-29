---
title: "Exercice 2 — Décoder un signal sonore encodé en Base64 (data\\_02.txt)"
tags:
  - td
  - bloc-am-modulation-d-amplitude-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-1-lire-des-fichiers-de-donnees-csv-d-oscilloscope-binaire-base64/index|⬅ Retour]] · <a href="/pdfs/bloc_am_td01_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_am_td01_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_am_td01_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_am_td01_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a> · <a href="/pdfs/ONIP_Bloc_Intro.pdf" target="_blank" rel="noopener">📄 Introduction</a> · <a href="/pdfs/5N-ONIP-bloc1_sujet_1_fr.pdf" target="_blank" rel="noopener">📄 Sujet 1</a> · <a href="/pdfs/5N-ONIP-bloc1_sujet_1_fr_correction.pdf" target="_blank" rel="noopener">📄 Correction 1 </a>

### Exercice 2. Décoder un signal sonore encodé en Base64 (data\_02.txt)

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 50 min · Type : traitement de données instrumentales*

Les fichiers \texttt{data\_02.txt} et \texttt{data\_02\_fr.txt} contiennent un signal sonore modulé en amplitude, échantillonné à 24 kHz sur 16 bits, **encodé en Base64**. Il faut retrouver le vecteur d'entiers à partir du texte.

> [!question]- 🪝 Accroche
> **Du texte… au son**
>
> *Durée de l'introduction : 3 min*
>
> *Un fichier texte de 483 ko peut contenir 7,5 secondes de son. Comment du son tient-il dans un fichier texte ?*
>
> **Une donnée binaire peut toujours être transportée sous forme de texte** (courriel, JSON, page web) en la ré-encodant avec un alphabet de 64 caractères : c'est le Base64. Le prix : $+33\,\%$ de taille.


> [!abstract]- 🧠 À savoir avant
> **Types Numpy**
>
> \texttt{dtype}, entiers signés, conversion \texttt{astype} (Bloc 1, séance 2, exercice sur les matrices).


> [!info]- 🎯 Ce que tu sauras faire
> **Décoder**
>
> Passer d'un texte Base64 à un tableau \texttt{int16} avec \texttt{base64.b64decode} et \texttt{np.frombuffer}.
>
> **Diagnostiquer un fichier corrompu**
>
> Reconnaître et traiter un padding manquant et un nombre impair d'octets.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Anomalies des fichiers fournis**
>
> \texttt{data\_03.txt} n'a pas son padding \texttt{=} (erreur \texttt{Incorrect padding}) et \texttt{data\_02\_fr.txt} se décode en un nombre **impair** d'octets (177\,879), ce qui est impossible pour de l'\texttt{int16}. Ce sont des anomalies de **données**, pas des erreurs d'étudiants : à connaître avant la séance.


> [!tip]- 📖 Rappel de cours
> **Principe du Base64**
>
> Trois octets (24 bits) sont réécrits en quatre caractères de 6 bits parmi 64 symboles imprimables : le texte est $4/3$ plus long que les données. Si le nombre d'octets n'est pas multiple de 3, on complète par un ou deux \texttt{=} (padding).
>
> **Entiers 16 bits**
>
> Chaque échantillon occupe 2 octets, en ordre **petit-boutiste** (little-endian) dans un fichier WAV : \texttt{dtype='<i2'}. Plage : $[-32768,32767]$.


**Q1.** Décoder \texttt{data\_02.txt} en un vecteur d'entiers 16 bits. Quelle est la durée du signal ?

> [!tip]- 💡 Coup de pouce
> L'énoncé donne la fréquence d'échantillonnage (24 kHz) et le format (16 bits). \texttt{np.frombuffer(octets, np.int16)} interprète des octets comme des entiers.


> [!success]- ✅ Correction
> $N=181\,248$ échantillons, durée $181\,248/24\,000=7{,}552$ s.


> [!example]- 📝 Solution détaillée
> **Code et vérification**
>
> \begin{verbatim}
> x = decode_base64_int16("data_02.txt")      # voir am_utils.py
> print(x.size / 24000)                       # 7.552 s
> print(x.min(), x.max(), x.mean())           # -13137 14316 -0.1
> \end{verbatim}
> La moyenne quasi nulle est attendue : un signal audio modulé n'a pas de composante continue.


**Q2.** Décoder \texttt{data\_02\_fr.txt}. Que constate-t-on sur le nombre d'octets ? Que décider ?

> [!tip]- 💡 Coup de pouce
> Après \texttt{b64decode}, comparer \texttt{len(donnees) \% 2} à zéro. Que peut-on faire d'un octet de trop ?


> [!success]- ✅ Correction
> 177\,879 octets (impair) : on ignore le dernier octet, d'où $88\,939$ échantillons ($3{,}706$ s).


> [!example]- 📝 Solution détaillée
> **Décision documentée**
>
> Un dernier octet isolé ne peut former un échantillon de 16 bits : le fichier est tronqué ou mal écrit. Supprimer ce seul octet perd moins de $1/177\,879$ des données et n'altère pas le reste (les échantillons précédents sont intacts car on compte depuis le début). **Il faut le signaler dans le compte rendu**, pas le taire.


**Q3.** Décoder \texttt{data\_03.txt} : \texttt{b64decode} lève une erreur. Corriger et comparer au CSV \texttt{data\_03.csv}.

> [!tip]- 💡 Coup de pouce
> Message : \texttt{Incorrect padding}. Combien de caractères y a-t-il modulo 4 ?


> [!success]- ✅ Correction
> Rétablir \texttt{==}. Le décodage donne $47\,552$ échantillons ($0{,}297$ s), **identiques** aux $47\,552$ premiers échantillons du CSV.


> [!example]- 📝 Solution détaillée
> **Constat**
>
> \texttt{np.array\_equal(xt, x\_csv[:xt.size])} renvoie \texttt{True} : le fichier texte est le **début** du CSV, dont la durée est 2 s à 160 kHz (320\,000 points). Le sujet décrit \texttt{data\_03.txt} comme « un ensemble de signaux » : si l'on veut les 2 s, il faut utiliser le CSV. À signaler à l'équipe pédagogique.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Informatique**
>
> Base64 est omniprésent : pièces jointes de courriels, jetons d'authentification, images intégrées dans les pages web.
>
> **Sécurité informatique**
>
> Base64 est un **encodage**, pas un chiffrement : il ne protège rien.


> [!warning]- 🪤 Écueils classiques
> **Oublier \texttt{.strip()}**
>
> Le saut de ligne final n'est pas un caractère Base64 valide pour certaines versions ; il décale aussi le calcul du padding.
>
> **Confondre octets et échantillons**
>
> Un échantillon int16 = 2 octets : $N_{\rm éch}=N_{\rm octets}/2$.


> [!tip]- 🎙️ Conseils d'animation
> **Un fichier qui « ne devrait pas » exister**
>
> Laisser les étudiants découvrir seuls que 177\,879 est impair, puis leur demander quelle hypothèse expliquerait ce fait (fichier tronqué) et ce qu'ils décident de faire ; l'important est de **signaler** la décision.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Décoder = Base64 puis \texttt{frombuffer} avec le bon \texttt{dtype} ; contrôler le résultat par sa durée, sa plage et sa moyenne ; signaler toute anomalie de format.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-am-modulation-d-amplitude-onip-semestre-5/ii-am-etape-1-lire-des-fichiers-de-donnees-csv-d-oscilloscope-binaire-base64/ex1-lire-l-export-csv-d-un-oscilloscope-data-01-csv|Exercice 1 — Lire l'export CSV d'un oscilloscope (data\_01.csv)]]

