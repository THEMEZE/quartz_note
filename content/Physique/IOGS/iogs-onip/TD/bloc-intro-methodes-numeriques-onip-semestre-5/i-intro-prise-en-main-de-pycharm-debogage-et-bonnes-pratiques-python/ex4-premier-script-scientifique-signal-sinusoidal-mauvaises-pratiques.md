---
title: "Exercice 4 — Premier script scientifique : signal sinusoïdal (mauvaises pratiques)"
tags:
  - td
  - bloc-intro-methodes-numeriques-onip-semestre-5
---

[[physique/IOGS/iogs-onip/TD/bloc-intro-methodes-numeriques-onip-semestre-5/i-intro-prise-en-main-de-pycharm-debogage-et-bonnes-pratiques-python/index|⬅ Retour]] · <a href="/pdfs/bloc_intro_td01_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_intro_td01_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_intro_td01_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_intro_td01_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 4. Premier script scientifique : signal sinusoïdal (mauvaises pratiques)

*⭐ Indispensable · Difficulté ●●○○○ · ⏱ 35 min · Type : Premier exemple scientifique + refactoring*

On fournit \texttt{first\_try.py}, dont l'en-tête annonce lui-même :
« This code shows bad programming behaviors ». Le script plante avec
\texttt{NameError: name 'plt' is not defined} après avoir affiché 101
valeurs. Au-delà du bug d'import, un second défaut, purement physique
celui-là, se cache dans le choix de l'échantillonnage temporel : c'est
lui qui doit être identifié en priorité.

> [!question]- 🪝 Accroche
> **Un signal à 850 Hz qui disparaît**
>
> *Durée de l'introduction : 5 min*
>
> *On échantillonne une sinusoïde de 850 Hz avec un vecteur temps de 101 points entre 0 et 50 s. Que voit-on ? Pourquoi un programme qui s'exécute sans erreur peut-il afficher un résultat sans aucun sens physique ?*
>
> **Échantillonner, c'est ne regarder le signal qu'aux instants $t_k=kT_e$.** Ici $T_e=0{,}5$ s soit $f_e=2$ Hz $\ll 2\times 850$ Hz : le critère de Shannon est massivement violé. Comme $850$ est multiple de $f_e$, toutes les valeurs échantillonnées valent $\sin(850\pi k)=0$ : le signal « disparaît ».


> [!abstract]- 🧠 À savoir avant
> **Critère de Nyquist-Shannon**
>
> Pour reconstruire correctement un signal sinusoïdal de fréquence
> $f$ à partir de ses échantillons, il faut échantillonner à une
> fréquence $f_e$ telle que $f_e > 2f$. En deçà, le signal reconstruit
> est un artefact (repliement de spectre, ou *aliasing*) qui ne
> ressemble en rien au signal réel.


> [!info]- 🎯 Ce que tu sauras faire
> **Identifier un bug d'import**
>
> Lire un traceback Python et localiser précisément l'import manquant
> responsable de la \texttt{NameError}.
>
> **Diagnostiquer une erreur physique, pas seulement syntaxique**
>
> Comprendre qu'un code qui s'exécute sans erreur peut néanmoins
> produire un résultat physiquement absurde si l'échantillonnage n'est
> pas cohérent avec le signal étudié.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Deux erreurs qui se compensent en apparence**
>
> Avec $\pi$ exact, tous les échantillons du signal original tombent
> (à $10^{-9}$ près) sur des multiples de la période : le signal
> vaudrait quasiment 0 partout. C'est uniquement l'approximation
> \texttt{3.14} qui produit une courbe non nulle d'allure plausible :
> deux erreurs indépendantes se combinent pour fabriquer un résultat
> trompeur. Utile pour montrer qu'une courbe qui « a l'air de
> marcher » ne prouve rien.


> [!tip]- 📖 Rappel de cours
> **Code original fourni (\texttt{first\_try.py})**
>
> \begin{verbatim}
> import numpy as nu
>
> def fonctionA(a, b, c):
>     return a * nu.sin(2*3.14 * b * c)
>
>
> if __name__ == '__main__':
>     a1=20
>     b1=850
>     c1=nu.linspace(0,50, 101)
>
>     r1 = fonctionA(a1, b1, c1)
>     print(r1)
>
>     plt.figure()
>     plt.plot(c1, r1)
>     plt.show()
> \end{verbatim}
>
> **Bug B1 — import manquant**
>
> \texttt{plt} est utilisé mais \texttt{import matplotlib.pyplot as
> plt} est absent : \texttt{NameError}. Le \texttt{print(r1)} s'exécute
> AVANT l'erreur, donc l'étudiant voit d'abord 101 valeurs, puis le
> plantage à la ligne \texttt{plt.figure()}.
>
> **Bug B2 — échantillonnage physiquement absurde (le plus important)**
>
> \texttt{c1 = linspace(0, 50, 101)} donne un pas de 0,5 s, donc une
> fréquence d'échantillonnage $f_e = 2$ Hz, pour un signal de 850 Hz :
> le critère de Nyquist ($f_e > 1700$ Hz) est massivement violé. La
> courbe tracée est un artefact d'aliasing, sans rapport avec une vraie
> sinusoïde à 850 Hz.
>
> **Bug B3 — approximation 3.14 de pi**
>
> L'utilisation de \texttt{3.14} au lieu de \texttt{np.pi} introduit
> une erreur relative d'environ $5 \times 10^{-4}$ sur la phase, qui
> devient énorme lorsque $2\pi f t$ est grand — c'est cette
> approximation, combinée au bug B2, qui produit une courbe d'amplitude
> 20 non nulle au lieu d'un signal quasiment constant à zéro.
>
> **Code corrigé et documenté (\texttt{first\_try.py})**
>
> \begin{verbatim}
> import numpy as np
> import numpy.typing as npt
> import matplotlib.pyplot as plt
>
>
> def generate_sine_signal(
>     amplitude: float,
>     frequency: float,
>     time: npt.NDArray[np.float64]
> ) -> npt.NDArray[np.float64]:
>     """Genere un signal sinusoidal."""
>     return amplitude * np.sin(2 * np.pi * frequency * time)
>
>
> if __name__ == '__main__':
>     amplitude = 20
>     frequency = 850
>
>     # Fenetre courte (10 ms) et beaucoup de points :
>     # pas = 1 microseconde, soit fe = 1 MHz >> 2 x 850 Hz.
>     time = np.linspace(0, 0.01, 10001)
>
>     signal = generate_sine_signal(amplitude, frequency, time)
>
>     print(f"Amplitude : {amplitude}")
>     print(f"Frequence : {frequency} Hz")
>     print(f"Nombre de points : {len(time)}")
>
>     plt.figure()
>     plt.plot(time, signal)
>     plt.xlabel("Temps (s)")
>     plt.ylabel("Amplitude")
>     plt.title("Signal sinusoidal")
>     plt.grid()
>     plt.show()
> \end{verbatim}


> [!note]- 🧮 Outils mathématiques
> **Critère de Shannon–Nyquist et repliement**
>
> Un signal de fréquence maximale $f_{\max}$ est reconstructible si $f_e>2f_{\max}$ (inégalité **stricte**). Sinon, une fréquence $f$ apparaît à la fréquence repliée $f_{\rm app}=|f-n f_e|$ où $n$ est l'entier le plus proche de $f/f_e$ : $\sin(2\pi f t_k)=\sin(2\pi(f-nf_e)t_k)$ car $e^{2\pi i n f_e t_k}=e^{2\pi i nk}=1$.
>
> **Erreur de phase due à $3{,}14$ au lieu de $\pi$**
>
> $\dfrac{\pi-3{,}14}{\pi}\approx5{,}1\times10^{-4}$. Cette erreur relative est multipliée par la phase $2\pi f t$ : pour $t=50$ s et $f=850$ Hz, la phase vaut $\sim 2{,}7\times10^5$ rad et l'erreur de phase $\sim 1{,}4\times10^2$ rad. Une constante approchée n'est donc pas anodine dès que les phases sont grandes.


**q1.** Exécuter \texttt{first\_try.py}. Quelle erreur apparaît, et à quelle
ligne ? Corriger ce premier problème.

> [!tip]- 💡 Coup de pouce
> Le message d'erreur nomme précisément le symbole non défini.


> [!success]- ✅ Correction
> NameError: name 'plt' is not defined ; il manque l'import de matplotlib.pyplot.


> [!example]- 📝 Solution détaillée
> **Diagnostic et correctif**
>
> Le traceback indique \texttt{NameError: name 'plt' is not
> defined} à la ligne \texttt{plt.figure()}. Le fichier utilise
> \texttt{plt} sans jamais l'importer : il faut ajouter
> \texttt{import matplotlib.pyplot as plt} en tête de fichier.


**q2.** Une fois \texttt{plt} importé, le script s'exécute sans erreur.
Calculer la fréquence d'échantillonnage réellement utilisée
(\texttt{c1 = np.linspace(0, 50, 101)}) et la comparer au critère de
Nyquist pour un signal de 850 Hz. Conclure sur la validité de la
courbe affichée.

> [!tip]- 💡 Coup de pouce
> 101 points sur 50 secondes donnent 100 intervalles : quel est le pas
> temporel, puis la fréquence d'échantillonnage associée ?


> [!success]- ✅ Correction
> fe = 2 Hz, très inférieure à 2×850 = 1700 Hz requis : le critère de Nyquist n'est pas respecté.


> [!example]- 📝 Solution détaillée
> **Calcul et diagnostic physique**
>
> Le pas temporel est $T_e = 50/100 = 0{,}5$ s, soit
> $f_e = 1/T_e = 2$ Hz. Le critère de Nyquist exige
> $f_e > 2 \times 850 = 1700$ Hz : il est massivement violé (par un
> facteur supérieur à 800). La courbe affichée est donc un artefact
> de repliement de spectre, sans rapport avec une véritable
> sinusoïde à 850 Hz, même si le script ne lève plus aucune
> erreur Python.


**q3.** Proposer un nouveau vecteur temps qui respecte largement le critère
de Nyquist pour un signal de 850 Hz, et réécrire le script en
corrigeant également le nom de fonction, les variables et
l'utilisation de \texttt{np.pi} à la place de \texttt{3.14}.

> [!tip]- 💡 Coup de pouce
> Choisir une fenêtre temporelle courte (quelques millisecondes) et un
> grand nombre de points, plutôt qu'une longue fenêtre peu échantillonnée.


> [!success]- ✅ Correction
> time = np.linspace(0, 0.01, 10001) donne fe = 1 MHz, largement suffisant.


> [!example]- 📝 Solution détaillée
> **Correction complète**
>
> En choisissant \texttt{time = np.linspace(0, 0.01, 10001)}, le
> pas devient $1\,\mu s$, soit $f_e = 1$ MHz, très largement
> supérieur au minimum de 1700 Hz exigé par Nyquist : la courbe
> affichée montre alors environ 8,5 périodes d'une véritable
> sinusoïde à 850 Hz sur 10 ms, conforme à l'amplitude de 20
> annoncée.


> [!note]- 🔗 Liens avec d'autres disciplines
> **Optique et imagerie**
>
> Le même phénomène sur un capteur : une mire plus fine que deux pixels produit des franges de moiré fausses.
>
> **Audio et acquisition**
>
> Les cartes son échantillonnent à 44,1 kHz parce que l'oreille s'arrête vers 20 kHz.


> [!warning]- 🪤 Écueils classiques
> **Noms de variables opaques**
>
> \texttt{fonctionA, a, b, c, a1, b1, c1, r1} ne permettent pas de
> savoir que \texttt{c} est le temps ou \texttt{b} la fréquence : faire
> renommer systématiquement avant même de corriger le bug physique.
>
> **Erreur d'unités sur les fréquences**
>
> Une confusion fréquente consiste à ne pas distinguer la fréquence du
> signal (850 Hz) de la fréquence d'échantillonnage déduite du vecteur
> temps : bien faire calculer explicitement $f_e = 1/T_e$ à partir du
> pas du vecteur temps avant toute conclusion.


> [!tip]- 🎙️ Conseils d'animation
> **Faire chercher le bug physique en second**
>
> Le bug d'import (B1) est trivial à corriger et masque le vrai enjeu
> pédagogique de l'exercice. Une fois \texttt{plt} importé, la courbe
> s'affiche *sans erreur Python* : c'est le moment de demander
> « cette courbe est-elle plausible pour un signal à 850 Hz ? » plutôt
> que de considérer l'exercice terminé.


> [!success]- 🏁 Bilan pédagogique
> **Un code sans erreur peut être physiquement faux**
>
> Un script qui s'exécute sans lever d'exception ne garantit rien sur
> la validité physique de son résultat. Toujours vérifier l'ordre de
> grandeur (ici, le nombre de points par période du signal) avant de
> faire confiance à un tracé.

