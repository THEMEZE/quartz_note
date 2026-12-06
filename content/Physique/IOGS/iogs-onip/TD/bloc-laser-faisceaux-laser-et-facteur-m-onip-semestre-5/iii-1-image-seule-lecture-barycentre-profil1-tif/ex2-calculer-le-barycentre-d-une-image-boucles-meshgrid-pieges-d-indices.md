---
title: "Exercice 2 — Calculer le barycentre d'une image (boucles, meshgrid, pièges d'indices)"
tags:
  - td
  - bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-1-image-seule-lecture-barycentre-profil1-tif/index|⬅ Retour]] · <a href="/pdfs/bloc_laser_td01_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_laser_td01_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_laser_td01_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_laser_td01_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 2. Calculer le barycentre d'une image (boucles, meshgrid, pièges d'indices)

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 70 min · Type : traitement de données instrumentales*

Le barycentre de l'image est le point moyen pondéré par l'intensité : c'est le centre du faisceau. On le calcule de trois façons (double boucle, \texttt{meshgrid}, \texttt{np.average}), on compare au résultat de la formule **littérale** de l'énoncé et on trace les droites $x=x_{\rm bary}$ et $y=y_{\rm bary}$ sur l'image.

> [!question]- 🪝 Accroche
> **Où est le centre d'une tache lumineuse ?**
>
> *Durée de l'introduction : 3 min*
>
> *Si un coin de l'image contient un peu de lumière parasite, le centre calculé reste-t-il le centre du faisceau ?*
>
> **Non : le barycentre est une moyenne pondérée, il subit toute lumière, même faible, qui est loin du centre.** C'est l'objet de l'analyse critique (TD04).


> [!abstract]- 🧠 À savoir avant
> **Exercice précédent**
>
> Lecture d'image.
>
> **Meshgrid**
>
> \texttt{np.meshgrid} : Bloc 1, séance 3.


> [!info]- 🎯 Ce que tu sauras faire
> **Vectoriser un calcul d'image**
>
> Passer d'une double boucle à \texttt{meshgrid} et vérifier l'égalité des résultats.
>
> **Détecter une convention incohérente**
>
> Voir qu'une formule recopiée sans contrôle donne des axes inversés.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **L'erreur de l'énoncé**
>
> La formule donnée écrit $x_{\rm bary}=\sum_j\sum_i i\,I(i,j)/\sum I$ où $i$ est l'indice de **ligne** ($1\ldots n$) : appliquée littéralement, elle donne une coordonnée de ligne notée $x$ et une origine à 1. Pour \texttt{Profil1} : $266{,}059$ au lieu de $240{,}886$ (colonne) ; et $241{,}886$ au lieu de $265{,}059$. L'étape 5 (tracer les droites et vérifier qu'elles se coupent au barycentre) permet aux étudiants de **détecter** l'erreur : à encourager plutôt qu'à corriger d'emblée.


> [!tip]- 📖 Rappel de cours
> **Définition**
>
> Pour une image $I(x,y)$ discrète : $x_{\rm bary}=\dfrac{\sum_{y}\sum_{x}x\,I(x,y)}{\sum_y\sum_xI(x,y)}$, de même pour $y_{\rm bary}$. C'est le centre de masse d'une plaque de densité $I$.
>
> **Meshgrid**
>
> \texttt{X, Y = np.meshgrid(np.arange(nx), np.arange(ny))} fournit deux tableaux de forme $(n_y,n_x)$ avec \texttt{X[i,j] = j} (colonne) et \texttt{Y[i,j] = i} (ligne). Alors \texttt{(X*image).sum()/image.sum()} est $x_{\rm bary}$.


> [!note]- 🧮 Outils mathématiques
> **Moyenne pondérée et centre de masse**
>
> $x_{\rm bary}=\sum_kx_kw_k/\sum_kw_k$ avec $w_k=I_k\ge0$. Propriété utile : le barycentre est **linéaire** en $I$ ; pour $I\to I+c$ (fond constant), $x_{\rm bary}\to\dfrac{S\,x_{\rm bary}+c\,N\,x_{\rm centre}}{S+cN}$ où $S=\sum I$, $N$ nombre de pixels et $x_{\rm centre}=249{,}5$.


**Q3.** Calculer les coordonnées du barycentre $(x_{\rm bary},y_{\rm bary})$ en pixels par trois méthodes.

> [!tip]- 💡 Coup de pouce
> Une double boucle d'abord, puis \texttt{np.meshgrid}. Quel tableau contient les indices de colonne ?


> [!success]- ✅ Correction
> $(240{,}886;\,265{,}059)$ px par les trois méthodes.


> [!example]- 📝 Solution détaillée
> **Comparaison**
>
> Double boucle, \texttt{meshgrid} et \texttt{np.average} coïncident à $10^{-9}$ px. La formule littérale de l'énoncé donne $(266{,}059;\,241{,}886)$ : les deux coordonnées sont échangées et décalées de $1$.


**Q5.** Tracer sur l'image les droites $x=x_{\rm bary}$ et $y=y_{\rm bary}$. Se coupent-elles au barycentre du faisceau ?

> [!tip]- 💡 Coup de pouce
> \texttt{plt.axvline(x=...)} trace une droite verticale, c'est-à-dire à $x$ constant. Si les droites croisent le faisceau en dehors du maximum, que soupçonner ?


> [!success]- ✅ Correction
> Oui avec $(240{,}9;\,265{,}1)$ ; non avec les valeurs de la formule littérale.


> [!example]- 📝 Solution détaillée
> **Diagnostic visuel**
>
> Avec $x_{\rm bary}=266{,}06$ (formule littérale), la droite verticale passe à $25$ px à droite du centre du faisceau, et la droite horizontale à $23$ px au-dessus : le point d'intersection est hors du maximum. Ce contrôle visuel est la seule validation de l'étape 3 ; une erreur sur les axes passe inaperçue d'un test purement numérique.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Mécanique**
>
> Même formule que le centre de masse d'un solide de densité $\rho(x,y)$.
>
> **Statistiques**
>
> Le barycentre est la moyenne d'une loi de probabilité $p(x,y)=I/\sum I$ ; les variances de la même loi fourniront le D4$\sigma$ (TD04).


> [!warning]- 🪤 Écueils classiques
> **Recopier la formule de l'énoncé**
>
> Les étudiants qui appliquent $\sum i\,I(i,j)$ obtiennent $x_{\rm bary}=266{,}06$ et tracent \texttt{plt.axvline(266)} : la droite verticale est à côté du faisceau. Question à poser : « quel indice parcourt les colonnes ? ».
>
> **Origine à 1**
>
> Python indexe depuis $0$ ; la formule (indices de $1$ à $n$) décale le résultat de $+1$ px.
>
> **Entiers non signés**
>
> \texttt{(X*image)} avec \texttt{image} en \texttt{uint16} et \texttt{X} en entiers peut dépasser $65\,535$ : convertir en flottant avant.


> [!tip]- 🎙️ Conseils d'animation
> **Laisser l'erreur apparaître**
>
> Ne pas signaler la convention de l'énoncé : le tracé de l'étape 5 est conçu pour la révéler. Prévoir 10 minutes de discussion.


> [!success]- 🏁 Bilan pédagogique
> **À retenir**
>
> Un barycentre se calcule en une ligne avec \texttt{meshgrid} ; $x$ est l'indice de colonne ; on valide un calcul en traçant le résultat ; une formule d'énoncé doit être testée, pas crue.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-1-image-seule-lecture-barycentre-profil1-tif/ex1-lire-data-csv-et-une-image-de-camera-profil1-tif|Exercice 1 — Lire data.csv et une image de caméra (Profil1.tif)]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-3-ensemble-des-15-images-rayons-w-z-et-facteur-m/ex1-traiter-les-15-images-rayons-w-x-z-et-w-y-z|Exercice 1 — Traiter les 15 images : rayons $w_x(z)$ et $w_y(z)$]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex1-analyse-critique-fond-non-nul-et-faisceau-elliptique-incline|Exercice 1 — Analyse critique : fond non nul et faisceau elliptique incliné]] · [[physique/IOGS/iogs-onip/TD/bloc-laser-faisceaux-laser-et-facteur-m-onip-semestre-5/iii-4-analyse-critique-d4-modes-de-laguerre-gauss/ex2-pour-aller-plus-loin-la-methode-d4-sigma-avec-orientation-de-l-ellipse|Exercice 2 — Pour aller plus loin : la méthode D4$\sigma$ avec orientation de l'ellipse]]

