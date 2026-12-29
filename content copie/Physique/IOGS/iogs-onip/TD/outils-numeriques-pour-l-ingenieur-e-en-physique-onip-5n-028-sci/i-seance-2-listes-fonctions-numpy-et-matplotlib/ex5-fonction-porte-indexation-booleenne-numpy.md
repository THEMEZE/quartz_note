---
title: "Exercice 5 — Fonction porte : indexation booléenne Numpy"
tags:
  - td
  - outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci
---

[[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-2-listes-fonctions-numpy-et-matplotlib/index|⬅ Retour]] · <a href="/pdfs/bloc_intro_td02_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_intro_td02_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_intro_td02_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_intro_td02_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 5. Fonction porte : indexation booléenne Numpy

*⭐ Indispensable · Difficulté ●●○○○ · ⏱ 15 min · Type : Application directe*

1. Créer une fonction \texttt{porte} qui renvoie un vecteur de booléens
   à partir d'un vecteur \texttt{v\_in} : vrai si \texttt{v\_in} est
   compris entre \texttt{min} et \texttt{max}, faux sinon.
   \texttt{v\_in}, \texttt{min} et \texttt{max} sont des paramètres. \\
2. Tester cette fonction.

> [!question]- 🪝 Accroche
> **Sélectionner sans boucle**
>
> *Durée de l'introduction : 3 min*
>
> *Comment mettre à zéro tous les échantillons d'un signal en dehors d'un intervalle $[a,b]$ sans écrire de boucle ?*
>
> **Un masque booléen est un tableau de \texttt{True/False}** de même forme que les données : \texttt{s[(t >= a) \& (t <= b)]} sélectionne, \texttt{np.where} remplace. L'opérateur \& est prioritaire sur les comparaisons : les **parenthèses sont obligatoires**.


> [!abstract]- 🧠 À savoir avant
> **Opérateurs logiques vs opérateurs Numpy bit à bit**
>
> Les opérateurs Python \texttt{and}/\texttt{or}/\texttt{not}
> n'opèrent que sur un seul booléen. Sur un tableau Numpy de plusieurs
> éléments, il faut utiliser les opérateurs bit à bit \texttt{\&} (et),
> \texttt{|} (ou) et \texttt{\textasciitilde} (non), qui s'appliquent
> élément par élément.


> [!info]- 🎯 Ce que tu sauras faire
> **Combiner des comparaisons Numpy**
>
> Construire un masque booléen combinant deux comparaisons avec
> \texttt{\&}, en parenthésant chaque comparaison individuellement.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Prévenir un piège Numpy classique**
>
> Exercice court mais dense en pièges (\texttt{and}/\texttt{\&},
> priorité des opérateurs) qui reviendront dans tout usage ultérieur de
> Numpy : bien insister ici plutôt que de laisser les étudiants buter
> dessus plus tard sans en comprendre l'origine.


> [!tip]- 📖 Rappel de cours
> **Solution commentée**
>
> \begin{verbatim}
> import numpy as np
>
> def porte(v_in: np.ndarray, v_min: float, v_max: float) -> np.ndarray:
>     """Renvoie un vecteur de booleens : True la ou
>     v_min <= v_in <= v_max, False ailleurs."""
>     # (v_in >= v_min) cree un tableau de booleens, teste ELEMENT
>     # PAR ELEMENT sur tout le vecteur, sans boucle explicite.
>     # L'operateur logique ET s'ecrit '&' (pas 'and').
>     return (v_in >= v_min) & (v_in <= v_max)
>
>
> v_in = np.linspace(-5, 5, 11)
> resultat = porte(v_in, -2, 3)
>
> print("v_in     :", v_in)
> print("porte    :", resultat)
> print("Elements retenus :", v_in[resultat])   # indexation booleenne
> \end{verbatim}
> Sur \texttt{v\_in = np.linspace(-5, 5, 11)}, \texttt{porte(v\_in, -2,
> 3)} renvoie \texttt{True} pour les valeurs de $-2$ à $3$ incluses.


> [!note]- 🧮 Outils mathématiques
> **Fonction porte et indicatrice**
>
> $\Pi_T(t)=\mathbf 1_{[-T/2,T/2]}(t)$. Sa transformée de Fourier est $\widehat{\Pi}_T(f)=T\,\mathrm{sinc}(\pi fT)$ avec $\mathrm{sinc}(x)=\sin x/x$ ; premier zéro en $f=1/T$.


**q1.** Écrire \texttt{porte(v\_in, v\_min, v\_max)} et la tester sur
\texttt{v\_in = np.linspace(-5, 5, 11)} avec \texttt{v\_min=-2},
\texttt{v\_max=3}.

> [!tip]- 💡 Coup de pouce
> Combinez deux comparaisons Numpy avec l'opérateur bit à bit adapté,
> en parenthésant chaque comparaison.


> [!success]- ✅ Correction
> \texttt{return (v\_in >= v\_min) \& (v\_in <= v\_max)}


> [!example]- 📝 Solution détaillée
> **Implémentation et test**
>
> \texttt{porte(v\_in, -2, 3)} renvoie \texttt{True} pour les
> éléments de $-2$ à $3$ inclus, \texttt{False} ailleurs. On peut
> récupérer directement les valeurs concernées avec
> \texttt{v\_in[porte(v\_in, -2, 3)]} (indexation booléenne).


**q2.** Que se passe-t-il si l'on utilise \texttt{and} au lieu de
\texttt{\&} ? Pourquoi cette erreur n'apparaît-elle pas avec un seul
flottant ?

> [!tip]- 💡 Coup de pouce
> \texttt{and} exige de convertir chaque opérande en un seul booléen.


> [!success]- ✅ Correction
> ValueError : ambiguïté de la valeur de vérité d'un tableau de plusieurs éléments.


> [!example]- 📝 Solution détaillée
> **Explication**
>
> \texttt{and} tente de convertir chacun de ses deux opérandes en
> un unique \texttt{bool} Python. Pour un seul flottant, la
> comparaison renvoie un unique booléen, sans ambiguïté. Pour un
> tableau Numpy de plusieurs éléments, la comparaison renvoie un
> tableau de plusieurs booléens : Python ne sait pas lequel choisir
> pour représenter « la » valeur de vérité de tout le tableau, d'où
> l'exception \texttt{ValueError}.


**q3.** Comment écrire l'inverse de la fonction porte (vrai en dehors de
l'intervalle) ?

> [!tip]- 💡 Coup de pouce
> L'opérateur \texttt{\textasciitilde} inverse un tableau de
> booléens.


> [!success]- ✅ Correction
> \texttt{\textasciitilde{}porte(v\_in, v\_min, v\_max)}, ou \texttt{(v\_in < v\_min) | (v\_in > v\_max)}.


> [!example]- 📝 Solution détaillée
> **Deux écritures équivalentes**
>
> On peut soit inverser le résultat de \texttt{porte} avec
> \texttt{\textasciitilde porte(v\_in, v\_min, v\_max)}, soit
> écrire directement la condition complémentaire :
> \texttt{(v\_in < v\_min) | (v\_in > v\_max)}. Les deux
> expressions sont équivalentes par les lois de De Morgan.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Optique**
>
> La porte modélise une fente ou une pupille ; sa transformée est la figure de diffraction de Fraunhofer en $\mathrm{sinc}^2$ (en intensité).


> [!warning]- 🪤 Écueils classiques
> **Utiliser \texttt{and} au lieu de \texttt{\&}**
>
> \texttt{(v\_in >= v\_min) and (v\_in <= v\_max)} lève
> \texttt{ValueError: the truth value of an array with more than one
> element is ambiguous} : Python ne sait pas convertir un tableau de
> plusieurs booléens en un seul booléen avec \texttt{and}/\texttt{or}.
> Cette erreur n'apparaît pas avec un seul flottant, seulement avec un
> tableau de plusieurs éléments — bonne occasion d'expliquer la
> différence entre opérateurs logiques Python et opérateurs Numpy bit à
> bit.
>
> **Oublier les parenthèses**
>
> \texttt{\&} a une priorité plus élevée que \texttt{>=} en Python :
> sans parenthèses autour de chaque comparaison
> (\texttt{v\_in >= v\_min \& v\_in <= v\_max}), le résultat est faux
> ou provoque une erreur. Toujours parenthéser chaque comparaison
> individuellement avant de les combiner avec \texttt{\&} ou \texttt{|}.


> [!success]- 🏁 Bilan pédagogique
> **and/or ne fonctionnent pas sur des tableaux**
>
> Sur un tableau Numpy de plusieurs éléments, utiliser \texttt{\&}/
> \texttt{|} (jamais \texttt{and}/\texttt{or}), avec des parenthèses
> explicites autour de chaque comparaison individuelle.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-2-listes-fonctions-numpy-et-matplotlib/ex3-generation-d-un-vecteur-avec-numpy-vectorisation|Exercice 3 — Génération d'un vecteur avec Numpy : vectorisation]] · [[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-2-listes-fonctions-numpy-et-matplotlib/ex4-generation-de-signaux-et-affichage-avec-matplotlib|Exercice 4 — Génération de signaux et affichage avec matplotlib]] · [[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-2-listes-fonctions-numpy-et-matplotlib/ex7-equation-du-second-degre-reels-puis-complexes|Exercice 7 — Équation du second degré : réels puis complexes]]

