---
title: "Exercice 7 — Équation du second degré : réels puis complexes"
tags:
  - td
  - outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci
---

[[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-2-listes-fonctions-numpy-et-matplotlib/index|⬅ Retour]] · <a href="/pdfs/bloc_intro_td02_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_intro_td02_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_intro_td02_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_intro_td02_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 7. Équation du second degré : réels puis complexes *(facultatif)*

*Difficulté ●●○○○ · ⏱ 25 min · Type : Exercice facultatif, fonctions, conditions et complexes*

On veut résoudre l'équation $a x^2 + b x + c = 0$. \\
1. Écrire une fonction \texttt{racines\_reelles(a, b, c)} pour $a$, $b$,
   $c$ réels, qui renvoie les racines réelles (aucune, une ou deux). \\
2. Écrire une fonction \texttt{racines(a, b, c)} qui renvoie toutes les
   racines dans $\mathbb{C}$ (module \texttt{cmath}), y compris lorsque
   $\Delta < 0$. \\
3. Faire fonctionner cette fonction avec $a$, $b$, $c$ eux-mêmes
   complexes, et traiter le cas $a = 0$. \\
4. Vérifier les résultats en calculant $|a x^2 + b x + c|$ pour chaque
   racine trouvée. \\
5. Écrire une version vectorisée avec Numpy, résolvant plusieurs
   équations d'un coup.

> [!question]- 🪝 Accroche
> **Une formule exacte peut donner un mauvais résultat**
>
> *Durée de l'introduction : 4 min*
>
> *Pour $x^2+10^8x+1=0$, la formule du cours donne une petite racine fausse de 25 %. Pourquoi ?*
>
> **La soustraction de deux nombres presque égaux détruit les chiffres significatifs** (annulation catastrophique). Quand $b^2\gg4ac$, $-b+\sqrt{b^2-4ac}$ soustrait deux quantités voisines.


> [!abstract]- 🧠 À savoir avant
> **Discriminant et racines**
>
> Pour $a \neq 0$, on pose $\Delta = b^2 - 4ac$. Les racines sont
> $x_\pm = \dfrac{-b \pm \sqrt{\Delta}}{2a}$, où $\sqrt{\Delta}$ désigne
> n'importe quelle racine carrée complexe de $\Delta$. Si $\Delta = 0$,
> la racine est double. Cette formule reste valable pour $a$, $b$, $c$
> complexes.
>
> **Complexes en Python**
>
> Python note $j$ l'unité imaginaire : \texttt{1j}, \texttt{3 + 2j}.
> \texttt{math.sqrt} refuse un nombre négatif, alors que
> \texttt{cmath.sqrt} accepte tout complexe.


> [!info]- 🎯 Ce que tu sauras faire
> **Structurer une fonction avec des cas**
>
> Distinguer les cas ($\Delta > 0$, $=0$, $<0$, $a = 0$) avec
> \texttt{if}/\texttt{elif}/\texttt{else}.
>
> **Manipuler les complexes**
>
> Utiliser \texttt{cmath} et comprendre que la même formule marche
> pour des coefficients complexes.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Exercice facultatif de synthèse**
>
> Réinvestit fonctions, conditions et vectorisation. La question 5
> peut être laissée aux plus rapides.


> [!tip]- 📖 Rappel de cours
> **Cas réel**
>
> \begin{verbatim}
> def racines_reelles(a, b, c):
>     """a, b, c reels avec a != 0 : renvoie les racines reelles (0, 1 ou 2)."""
>     delta = b**2 - 4 * a * c
>     if delta > 0:
>         return ((-b - delta**0.5) / (2 * a), (-b + delta**0.5) / (2 * a))
>     elif delta == 0:
>         return (-b / (2 * a),)
>     else:
>         return ()      # pas de racine reelle
> \end{verbatim}
>
> **Cas complexe général et vérification**
>
> \begin{verbatim}
> import cmath
>
> def racines(a, b, c, tol=1e-12):
>     """a, b, c reels OU complexes : renvoie toutes les racines complexes."""
>     if abs(a) < tol:                     # equation du premier degre
>         if abs(b) < tol:
>             raise ValueError("equation degeneree : a = b = 0")
>         return (-c / b,)
>     delta = b**2 - 4 * a * c
>     if abs(delta) < tol:                 # racine double
>         return (-b / (2 * a),)
>     s = cmath.sqrt(delta)                # racine carree complexe
>     return ((-b - s) / (2 * a), (-b + s) / (2 * a))
>
> def verifie(a, b, c, rac):
>     """Residu |a x^2 + b x + c| pour chaque racine (doit etre ~ 0)."""
>     return [abs(a * x**2 + b * x + c) for x in rac]
> \end{verbatim}
> Le test \texttt{abs(delta) < tol} remplace \texttt{delta == 0} :
> avec des flottants, une égalité exacte est trop fragile.
>
> **Jeu de tests**
>
> \begin{verbatim}
> tests = [(1, -3, 2),                 # deux racines reelles : 1 et 2
>          (1, 2, 1),                  # racine double : -1
>          (1, 0, 1),                  # racines imaginaires pures : +-i
>          (1, -(3 + 1j), 2 + 2j),     # coefficient complexe : 2 et 1+i
>          (1j, 1 - 3j, -2 + 2j),      # a complexe : memes racines
>          (0, 2, -4)]                 # a = 0 : x = 2
> for a, b, c in tests:
>     r = racines(a, b, c)
>     print((a, b, c), r, max(verifie(a, b, c, r)))
> \end{verbatim}
>
> **Version vectorisée avec Numpy**
>
> \begin{verbatim}
> import numpy as np
>
> def racines_np(a, b, c):
>     """Version vectorisee : a, b, c tableaux Numpy de meme forme."""
>     a, b, c = (np.asarray(t, dtype=complex) for t in (a, b, c))
>     delta = b**2 - 4 * a * c
>     s = np.sqrt(delta)                   # np.sqrt gere le complexe
>     return (-b - s) / (2 * a), (-b + s) / (2 * a)
>
> A = np.array([1, 1, 1]); B = np.array([-3, 2, 1]); C = np.array([2, 1, 1])
> r1, r2 = racines_np(A, B, C)
>
> # Comparaison avec la fonction toute faite de Numpy :
> print(np.roots([1j, 1 - 3j, -2 + 2j]))
> \end{verbatim}


> [!note]- 🧮 Outils mathématiques
> **Racines et formule stable**
>
> Racines de $ax^2+bx+c=0$ : $x_\pm=\dfrac{-b\pm\sqrt\Delta}{2a}$, $\Delta=b^2-4ac$ ; si $\Delta<0$, racines complexes conjuguées (pour $a,b,c$ réels). Relations de Viète : $x_1+x_2=-b/a$, $x_1x_2=c/a$. Formule stable : $q=-\tfrac12\big(b+\mathrm{sgn}(b)\sqrt\Delta\big)$, $x_1=q/a$, $x_2=c/q$ : on n'additionne que des quantités de même signe.


**q1.** Écrire \texttt{racines\_reelles(a, b, c)} et la tester sur
$x^2 - 3x + 2$, $x^2 + 2x + 1$ et $x^2 + x + 1$.

> [!tip]- 💡 Coup de pouce
> Trois cas selon le signe de $\Delta$ ; la racine carrée d'un réel
> positif s'écrit \texttt{delta**0.5}.


> [!success]- ✅ Correction
> Racines 1 et 2 ; racine double -1 ; aucune racine reelle.


> [!example]- 📝 Solution détaillée
> **Implémentation**
>
> Voir le code ci-dessus.


**q2.** Écrire \texttt{racines(a, b, c)} avec \texttt{cmath}, et la
tester sur $x^2 + 1$ et $x^2 + x + 1$.

> [!tip]- 💡 Coup de pouce
> Remplacer \texttt{delta**0.5} par \texttt{cmath.sqrt(delta)} :
> plus besoin de distinguer le signe de $\Delta$.


> [!success]- ✅ Correction
> x**2 + 1 : racines +i et -i ; x**2 + x + 1 : (-1 +- i*sqrt(3))/2.


> [!example]- 📝 Solution détaillée
> **Résultat**
>
> Pour $x^2 + 1$ : $\pm i$. Pour $x^2 + x + 1$ :
> $\dfrac{-1 \pm i\sqrt{3}}{2}$, soit environ $-0{,}5 \pm 0{,}866\,i$.


**q3.** Tester avec des coefficients complexes : $x^2 - (3+i)x + (2+2i) = 0$,
puis la même équation multipliée par $i$. Que constate-t-on ?
Traiter aussi $a = 0$.

> [!tip]- 💡 Coup de pouce
> Multiplier une équation par un complexe non nul ne change pas ses
> racines. Pour $a = 0$, l'équation est du premier degré.


> [!success]- ✅ Correction
> Racines 2 et 1+i dans les deux cas ; pour a = 0 : x = -c/b.


> [!example]- 📝 Solution détaillée
> **Interprétation**
>
> Les deux équations ont les mêmes racines, $2$ et $1+i$. Pour
> $a = 0$, on renvoie $-c/b$ (et on lève une erreur si aussi
> $b = 0$).


**q4.** Vérifier chaque solution en calculant $|a x^2 + b x + c|$.

> [!tip]- 💡 Coup de pouce
> Le résultat doit être nul à l'erreur d'arrondi près (de l'ordre de
> $10^{-16}$).


> [!success]- ✅ Correction
> Residus de l'ordre de 1e-16 ou nuls.


> [!example]- 📝 Solution détaillée
> **Vérification**
>
> Voir \texttt{verifie} ci-dessus : les résidus sont nuls ou de
> l'ordre de $10^{-16}$, ce qui valide les racines.


**q5.** Écrire une version vectorisée résolvant trois équations à la fois
avec des tableaux Numpy.

> [!tip]- 💡 Coup de pouce
> Convertir les entrées en complexes avec \texttt{dtype=complex} pour
> que \texttt{np.sqrt} accepte les discriminants négatifs.


> [!success]- ✅ Correction
> np.sqrt sur un tableau complexe ; comparer avec np.roots.


> [!example]- 📝 Solution détaillée
> **Implémentation**
>
> Voir \texttt{racines\_np} ci-dessus. Sans \texttt{dtype=complex},
> \texttt{np.sqrt} renverrait \texttt{nan} pour un discriminant
> négatif.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Physique**
>
> Les racines complexes décrivent un oscillateur amorti : $\Delta<0$ pour le régime pseudo-périodique de l'oscillateur harmonique amorti.


> [!warning]- 🪤 Écueils classiques
> **math.sqrt sur un nombre négatif**
>
> \texttt{math.sqrt(-1)} lève une \texttt{ValueError} : il faut
> \texttt{cmath.sqrt}.
>
> **Oublier les parenthèses autour de 2a**
>
> \texttt{-b + s / 2 * a} n'est pas \texttt{(-b + s) / (2 * a)} :
> la priorité des opérateurs donne un résultat faux sans erreur.
>
> **Tester delta == 0 avec des flottants**
>
> Un discriminant calculé peut valoir $10^{-16}$ au lieu de $0$ : utiliser
> une tolérance.
>
> **Oublier le cas a = 0**
>
> Avec $a = 0$, la division par $2a$ provoque une
> \texttt{ZeroDivisionError}.


> [!success]- 🏁 Bilan pédagogique
> **Une formule, plusieurs domaines**
>
> La formule du discriminant est la même pour des coefficients réels ou
> complexes ; seule la racine carrée doit être celle des complexes.
> Toujours vérifier une solution en la réinjectant dans l'équation.


> [!question]- 🔭 Aller plus loin — Master : Comparaison avec np.roots
> Comparer votre fonction à \texttt{np.roots([a, b, c])} sur des
> milliers de coefficients aléatoires, et tracer l'écart maximal.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-2-listes-fonctions-numpy-et-matplotlib/ex2-fonction-texttt-get-list-et-mesure-du-temps-d-execution|Exercice 2 — Fonction \texttt{get\_list} et mesure du temps d'exécution]] · [[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-2-listes-fonctions-numpy-et-matplotlib/ex3-generation-d-un-vecteur-avec-numpy-vectorisation|Exercice 3 — Génération d'un vecteur avec Numpy : vectorisation]] · [[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-2-listes-fonctions-numpy-et-matplotlib/ex4-generation-de-signaux-et-affichage-avec-matplotlib|Exercice 4 — Génération de signaux et affichage avec matplotlib]] · [[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-2-listes-fonctions-numpy-et-matplotlib/ex5-fonction-porte-indexation-booleenne-numpy|Exercice 5 — Fonction porte : indexation booléenne Numpy]]

