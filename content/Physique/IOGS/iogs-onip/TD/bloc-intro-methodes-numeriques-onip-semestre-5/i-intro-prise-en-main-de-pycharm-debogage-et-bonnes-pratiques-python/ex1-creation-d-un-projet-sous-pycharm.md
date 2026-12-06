---
title: "Exercice 1 — Création d'un projet sous PyCharm"
tags:
  - td
  - bloc-intro-methodes-numeriques-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-intro-methodes-numeriques-onip-semestre-5/i-intro-prise-en-main-de-pycharm-debogage-et-bonnes-pratiques-python/index|⬅ Retour]] · <a href="/pdfs/bloc_intro_td01_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_intro_td01_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_intro_td01_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_intro_td01_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 1. Création d'un projet sous PyCharm

*⭐ Indispensable · Difficulté ●○○○○ · ⏱ 20 min · Type : Prise en main de l'outil*

Avant tout calcul scientifique, il faut un environnement de travail
fonctionnel. Cet exercice fait obtenir à chaque étudiant un projet
PyCharm associé à un interpréteur Python 3, contenant un fichier
\texttt{main.py} qui s'exécute sans erreur. Les paquets \texttt{numpy},
\texttt{matplotlib} et \texttt{scikit-learn} devront être installés dans
cet interpréteur : ils sont utilisés dès les exercices suivants.

> [!question]- 🪝 Accroche
> **Pourquoi « ça marche chez mon voisin » ?**
>
> *Durée de l'introduction : 3 min*
>
> *Deux étudiants exécutent le même script : l'un obtient un graphe, l'autre une erreur \texttt{ModuleNotFoundError}. Le code est identique. Qu'est-ce qui diffère ?*
>
> **Un résultat numérique dépend du code ET de son environnement** : version de l'interpréteur, version des bibliothèques, système. Un projet PyCharm associe un dossier de travail à un interpréteur précis ; savoir lequel est utilisé est le premier réflexe de débogage.


> [!abstract]- 🧠 À savoir avant
> **Vocabulaire : projet, interpréteur, paquet**
>
> Un **projet** PyCharm est un dossier de travail. Un
> **interpréteur** Python est le programme qui exécute le code :
> il possède ses propres bibliothèques installées (\texttt{numpy},
> \texttt{matplotlib}, ...). Un même poste peut avoir plusieurs
> interpréteurs (système, Anaconda, environnements virtuels), chacun
> avec son propre jeu de paquets installés indépendamment des autres.


> [!info]- 🎯 Ce que tu sauras faire
> **Obtenir un environnement de travail fonctionnel**
>
> Savoir créer un projet PyCharm, lui associer un interpréteur Python 3
> valide, exécuter un script et lire la sortie dans la console.
>
> **Découvrir le débogueur**
>
> Repérer les raccourcis essentiels : exécuter (Maj+F10), déboguer
> (Maj+F9), poser un point d'arrêt (Ctrl+F8) — utilisés dans tous les
> exercices suivants de ce bloc.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Sécuriser le reste de la séance**
>
> Les problèmes d'interpréteur mal configuré bloquent tout le reste de
> la séance : il faut circuler activement dans les 10 premières
> minutes et valider un interpréteur fonctionnel pour chaque étudiant
> avant de lancer les exercices de code.


> [!tip]- 📖 Rappel de cours
> **Déroulement attendu**
>
> 1. Lancer PyCharm puis \texttt{File > New Project}.
> 2. Renseigner \texttt{Location} : un dossier dédié et vide, sans
>     espace ni accent dans le chemin, hors OneDrive ou lecteur réseau.
> 3. Interpréteur : choisir « Previously configured » s'il existe
>     déjà, sinon \texttt{Add Interpreter > Add Local Interpreter >
>     System Interpreter} et choisir un Python 3 (par ex. Anaconda 3).
> 4. Cocher « Create a main.py welcome script » puis \texttt{Create}.
> 5. Exécuter \texttt{main.py} (Maj+F10) et observer la sortie dans
>     l'onglet \texttt{Run}.
>
>
> Résultat attendu : l'interpréteur s'affiche en bas à droite de la
> fenêtre (« Python 3.x »), et \texttt{main.py} s'exécute avec une
> sortie visible.
>
> **Où PyCharm va-t-il chercher les bibliothèques ?**
>
> Quand le code contient \texttt{import numpy}, PyCharm cherche le
> paquet \texttt{numpy} uniquement dans l'interpréteur associé au
> projet courant — jamais dans un autre interpréteur du même poste.
> C'est pour cette raison qu'un même paquet peut être « installé » sur
> la machine et pourtant introuvable dans un projet particulier.


**q1.** Où PyCharm va-t-il chercher les bibliothèques quand vous écrivez
\texttt{import numpy} ? Quelle est la différence entre le projet
PyCharm et l'interpréteur Python ?

> [!tip]- 💡 Coup de pouce
> Un projet est un dossier ; un interpréteur est un exécutable Python
> avec ses propres paquets installés à côté de lui, indépendamment du
> dossier de travail.


> [!success]- ✅ Correction
> L'interpréteur, pas le projet, détermine les paquets disponibles.


> [!example]- 📝 Solution détaillée
> **Projet vs interpréteur**
>
> Le projet ne contient que le code source et sa configuration
> (fichiers \texttt{.idea}). Les bibliothèques Python sont
> installées à l'intérieur de l'interpréteur choisi (dossier
> \texttt{site-packages}). Deux projets peuvent donc partager le
> même interpréteur (et les mêmes paquets), ou au contraire
> utiliser des interpréteurs différents avec des jeux de paquets
> totalement indépendants.


**q2.** Que se passerait-il si deux projets avaient besoin de deux versions
différentes d'une même bibliothèque ?

> [!tip]- 💡 Coup de pouce
> Un interpréteur ne peut avoir qu'une seule version installée d'un
> paquet donné à la fois.


> [!success]- ✅ Correction
> Il faut deux interpréteurs distincts (ex. deux environnements virtuels).


> [!example]- 📝 Solution détaillée
> **Isolation par environnement virtuel**
>
> Un même interpréteur ne peut contenir qu'une seule version d'un
> paquet donné. Pour faire cohabiter deux versions différentes, il
> faut créer deux environnements virtuels distincts (un par
> projet), chacun avec sa propre version installée : c'est
> précisément le rôle des \texttt{venv}, introduits en
> prolongement de cet exercice.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Reproductibilité scientifique**
>
> Figer les versions (\texttt{pip freeze > requirements.txt}) est l'équivalent numérique de consigner le protocole expérimental et le matériel utilisé.
>
> **Sécurité informatique**
>
> \texttt{pip install} exécute du code téléchargé : n'installer que des paquets connus, depuis l'index officiel, en vérifiant l'orthographe du nom (attaques par « typosquatting »).


> [!warning]- 🪤 Écueils classiques
> **Aucun interpréteur configuré**
>
> Symptôme : bandeau « No Python interpreter configured for the
> project ». Cause : aucun interpréteur sélectionné à la création, ou
> projet ouvert depuis un dossier existant. Remède : \texttt{File >
> Settings > Project > Python Interpreter > Add Interpreter}.
>
> **Module introuvable malgré l'installation**
>
> \texttt{ModuleNotFoundError: No module named 'numpy'} signifie que le
> paquet n'est pas installé dans l'interpréteur *sélectionné*
> (souvent un autre Python que celui où l'étudiant a fait
> \texttt{pip install}). Utiliser la fenêtre \texttt{Python Packages}
> de PyCharm, ou \texttt{python -m pip install numpy matplotlib
> scikit-learn} avec l'interpréteur du projet.
>
> **Projet imbriqué dans le mauvais dossier**
>
> Si l'étudiant saisit un chemin déjà existant, PyCharm peut créer un
> sous-dossier supplémentaire : faire vérifier l'arborescence dans le
> panneau \texttt{Project}.


> [!tip]- 🎙️ Conseils d'animation
> **Un exercice de mise en route, pas un test**
>
> Les incidents techniques sont normaux et ne doivent pas être perçus
> comme un échec. Profiter de cet exercice pour montrer les raccourcis
> utiles : Maj+F10 (exécuter), Maj+F9 (déboguer), Ctrl+F8 (point
> d'arrêt), Alt+Entrée (correction rapide), Ctrl+Alt+L (reformater).


> [!success]- 🏁 Bilan pédagogique
> **Un environnement fiable avant tout**
>
> Un projet mal configuré (mauvais interpréteur, paquets manquants)
> produit des erreurs qui n'ont rien à voir avec la logique du
> programme : toujours vérifier l'environnement avant de chercher un
> bug dans le code lui-même.

