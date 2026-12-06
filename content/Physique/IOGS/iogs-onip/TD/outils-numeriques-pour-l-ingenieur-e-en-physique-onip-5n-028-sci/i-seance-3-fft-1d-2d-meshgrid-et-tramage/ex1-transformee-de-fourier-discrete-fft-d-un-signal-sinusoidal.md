---
title: "Exercice 1 — Transformée de Fourier discrète (FFT) d'un signal sinusoïdal"
tags:
  - td
  - outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci
---

[[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-3-fft-1d-2d-meshgrid-et-tramage/index|⬅ Retour]] · <a href="/pdfs/bloc_intro_td03_ONIP1_enonce.pdf" target="_blank" rel="noopener">📄 Énoncé</a> · <a href="/pdfs/bloc_intro_td03_ONIP1_aides.pdf" target="_blank" rel="noopener">📄 Aides</a> · <a href="/pdfs/bloc_intro_td03_ONIP1_corrige.pdf" target="_blank" rel="noopener">📄 Corrigé</a> · <a href="/pdfs/bloc_intro_td03_ONIP1_fiche.pdf" target="_blank" rel="noopener">📄 Fiche enseignant</a>

### Exercice 1. Transformée de Fourier discrète (FFT) d'un signal sinusoïdal

*⭐ Indispensable · Difficulté ●●●○○ · ⏱ 45 min · Type : Application longue, exercice charnière du bloc*

1. Créer une fonction générant une sinusoïde (amplitude, fréquence,
   vecteur temps en paramètres). \\
2. Générer un signal sinusoïdal de fréquence 200 Hz, période
   d'échantillonnage 300 µs, sur un intervalle de temps de 0.1 s. \\
3. Afficher ce signal. \\
4. Calculer la TF discrète du signal (algorithme FFT). \\
5. Afficher le résultat (parties réelle et imaginaire). Titre, axes,
   légende. Préciser le rôle de \texttt{np.fft.fftshift()}. \\
6. Reconstruire l'axe des fréquences. \\
7. Afficher le module de la TF discrète. Est-ce le résultat voulu ?

> [!question]- 🪝 Accroche
> **De quelle fréquence est fait ce signal ?**
>
> *Durée de l'introduction : 5 min*
>
> *On vous donne 334 échantillons d'un signal à 3333 Hz. Comment trouver sa fréquence, et avec quelle précision ?*
>
> **La FFT décompose le signal sur des exponentielles de fréquences $f_k=k/(NT_e)$.** La résolution est $\Delta f=1/(NT_e)$, inverse de la durée **effectivement** échantillonnée : ici $N=334$ donne $\Delta f=9{,}98$ Hz et non $10$ Hz.


> [!abstract]- 🧠 À savoir avant
> **FFT et ordre naturel des fréquences**
>
> \texttt{np.fft.fft} calcule la Transformée de Fourier Discrète via
> l'algorithme FFT (rapide, $O(N\log N)$), un résultat de $N$ nombres
> complexes. Par défaut, l'ordre de sortie place d'abord les
> fréquences *positives* croissantes, puis les fréquences
> *négatives* croissantes : la fréquence nulle est donc en tout
> début de tableau, pas au centre.
>
> **Symétrie hermitienne d'un signal réel**
>
> Le spectre d'un signal réel (non complexe) vérifie
> $\mathrm{TF}(-f) = \overline{\mathrm{TF}(f)}$ : il est toujours
> symétrique par rapport à 0 Hz. Deux pics symétriques pour une
> sinusoïde pure sont donc normaux et attendus, pas une erreur.


> [!info]- 🎯 Ce que tu sauras faire
> **Manipuler fftshift et l'axe des fréquences ensemble**
>
> Comprendre que \texttt{fftshift} doit être appliqué IDENTIQUEMENT à
> la TF et à l'axe des fréquences (\texttt{fftfreq}), sinon les deux
> courbes ne sont plus alignées indice par indice.
>
> **Relier résolution fréquentielle et durée du signal**
>
> Retenir que la résolution fréquentielle du spectre vaut
> $\Delta f=1/(NT_e)$, c'est-à-dire l'inverse de la durée **effectivement
> échantillonnée** ($NT_e$, qui peut différer légèrement de la durée
> demandée : ici $N=334$ donne $NT_e=0{,}1002$ s et $\Delta f=9{,}98$ Hz),
> indépendamment du nombre de points ou de $T_e$ pris séparément.


> [!info]- 🧑‍🏫 Objectifs pédagogiques
> **Exercice charnière du bloc 1**
>
> La FFT sera réutilisée telle quelle en 2D dans \texttt{bloc1\_td03\_ex03}.
> Bien faire manipuler \texttt{fftshift} ET l'axe des fréquences
> ensemble : c'est le point le plus souvent source d'erreur
> silencieuse (le graphique s'affiche sans erreur Python, mais avec un
> axe décalé).


> [!tip]- 📖 Rappel de cours
> **Génération du signal et FFT (extrait commenté)**
>
> \begin{verbatim}
> import numpy as np
> import matplotlib.pyplot as plt
>
> def generate_sine_signal(amplitude, frequency, time_vector):
>     """Genere un signal sinusoidal."""
>     return amplitude * np.sin(2 * np.pi * frequency * time_vector)
>
> frequency = 200          # Hz
> Te = 300e-6              # 300 microsecondes
> duration = 0.1           # s
> amplitude = 3
>
> # np.arange(0, duration, Te) : N decoule de Te et duration, cohérent
> # avec l'enonce qui donne Te et la duree plutot qu'un nombre de points.
> time_vector = np.arange(0, duration, Te)
> N = len(time_vector)   # ~334 points (a l'arrondi flottant pres)
>
> signal = generate_sine_signal(amplitude, frequency, time_vector)
>
> # np.fft.fft calcule la TFD via l'algorithme FFT : resultat COMPLEXE,
> # de meme taille N que le signal d'entree.
> TF = np.fft.fft(signal)
> \end{verbatim}
>
> **fftshift et reconstruction de l'axe des fréquences**
>
> \begin{verbatim}
> # fftshift replace la frequence nulle au CENTRE du tableau, et les
> # frequences dans l'ordre croissant de gauche a droite : un simple
> # rearrangement d'affichage, qui ne change ni les valeurs ni leur
> # interpretation physique.
> TF_shifted = np.fft.fftshift(TF)
>
> # fftfreq(N, Te) donne le vecteur des frequences correspondant a
> # CHAQUE case du resultat de fft, dans le MEME ordre naturel : il
> # faut donc lui appliquer EXACTEMENT le meme fftshift que TF.
> freq_axis = np.fft.fftfreq(N, d=Te)
> freq_axis_shifted = np.fft.fftshift(freq_axis)
>
> plt.figure()
> plt.plot(freq_axis_shifted, np.real(TF_shifted), label="Partie reelle")
> plt.plot(freq_axis_shifted, np.imag(TF_shifted), label="Partie imaginaire")
> plt.xlabel("Frequence (Hz)"); plt.ylabel("Amplitude de la TF")
> plt.legend(); plt.grid(); plt.show()
> \end{verbatim}
>
> **Module de la TF et interprétation**
>
> \begin{verbatim}
> module_TF = np.abs(TF_shifted)
>
> plt.figure()
> plt.plot(freq_axis_shifted, module_TF)
> plt.xlim(-1000, 1000)   # zoom pour bien voir les deux pics
> plt.xlabel("Frequence (Hz)"); plt.ylabel("Module de la TF")
> plt.grid(); plt.show()
>
> # pic cherché sur les fréquences POSITIVES (argmax sur tout l'axe
> # peut renvoyer -f : le spectre d'un signal réel est symétrique)
> positive = freq_axis_shifted > 0
> pic = freq_axis_shifted[positive][np.argmax(module_TF[positive])]
> df = 1 / (N * Te)      # résolution réelle : 1/(N Te), pas 1/duration
> print(f"Frequence du plus grand pic detecte : {pic:.1f} Hz")
> print(f"Resolution frequentielle 1/(N Te) : {df:.2f} Hz")
> \end{verbatim}
> Résultat observé : deux pics symétriques détectés à environ
> $\pm 200$ Hz (pic exact mesuré : $199{,}6$ Hz, indice 20 ; la
> résolution vaut $1/(NT_e)=9{,}98$ Hz, et $200$ Hz correspondrait à
> l'indice $20{,}04$).


> [!note]- 🧮 Outils mathématiques
> **Transformée de Fourier discrète**
>
> $X_k=\sum_{n=0}^{N-1}x_n\,e^{-2\pi i kn/N}$, $f_k=k/(NT_e)$. Pour $x$ réel : $X_{N-k}=\overline{X_k}$ (symétrie hermitienne), donc le spectre est symétrique en module. Une sinusoïde d'amplitude $A$ de fréquence exactement sur la grille donne $|X_k|=AN/2$ aux indices $\pm k$ : l'**amplitude de raie est proportionnelle à $N$**. Relation de Parseval : $\sum_n|x_n|^2=\frac1N\sum_k|X_k|^2$.


**q1.** Écrire \texttt{generate\_sine\_signal(amplitude, frequency,
time\_vector)}, puis générer le signal demandé (200 Hz,
$T_e = 300\,\mu s$, durée 0,1 s) et l'afficher.

> [!tip]- 💡 Coup de pouce
> \texttt{time\_vector = np.arange(0, duration, Te)} ; le nombre de
> points $N$ en découle, il n'est pas fixé a priori.


> [!success]- ✅ Correction
> \texttt{signal = amplitude * np.sin(2*pi*frequency*time\_vector)} ; N $\approx$ 334 points.


> [!example]- 📝 Solution détaillée
> **Génération**
>
> Avec \texttt{duration=0.1} s et \texttt{Te=300e-6} s, on obtient
> $N \approx 334$ points (peut varier de 1 point selon les
> arrondis flottants). Le signal tracé montre bien une sinusoïde
> de fréquence 200 Hz sur l'intervalle de 0,1 s.


**q2.** Calculer la TF du signal, puis afficher ses parties réelle et
imaginaire après \texttt{fftshift}. À quoi sert
\texttt{np.fft.fftshift()} ?

> [!tip]- 💡 Coup de pouce
> Comparez l'ordre des fréquences renvoyé par défaut par
> \texttt{np.fft.fft} à un ordre « naturel » croissant de $-f_{max}$ à
> $+f_{max}$.


> [!success]- ✅ Correction
> fftshift replace la fréquence nulle au centre du tableau, pour un affichage plus lisible.


> [!example]- 📝 Solution détaillée
> **Rôle de fftshift**
>
> Par défaut, \texttt{np.fft.fft} renvoie d'abord les fréquences
> positives croissantes, puis les négatives croissantes : la
> fréquence nulle est donc en tout début de tableau.
> \texttt{np.fft.fftshift} réordonne ce tableau pour placer 0 Hz
> au centre et les fréquences dans l'ordre croissant de gauche à
> droite — un simple réarrangement d'affichage, sans effet sur les
> valeurs elles-mêmes.


**q3.** Reconstruire l'axe des fréquences correspondant à \texttt{TF}, puis
afficher le module de la TF. Le résultat est-il celui attendu ?

> [!tip]- 💡 Coup de pouce
> \texttt{np.fft.fftfreq(N, d=Te)} doit recevoir le même
> \texttt{fftshift} que \texttt{TF} pour rester aligné avec elle.


> [!success]- ✅ Correction
> Deux pics symétriques à environ ±200 Hz : résultat attendu pour un signal réel.


> [!example]- 📝 Solution détaillée
> **Interprétation**
>
> On retrouve bien deux pics, situés (à la résolution
> fréquentielle près, ici 9,98 Hz) à environ $+200$ Hz et $-200$ Hz
> (pics mesurés en $\pm199{,}6$ Hz, indice 20),
> cohérents avec la fréquence du signal généré. La présence de
> deux pics symétriques est normale : un signal réel a toujours un
> spectre symétrique par rapport à 0 Hz. Le pic n'est pas
> exactement à 200 Hz mais au multiple de la résolution
> fréquentielle le plus proche, ce qui relie directement la
> résolution du spectre à la durée du signal analysé
> ($1/(NT_e)=9{,}98$ Hz ici), et non au nombre de points ni à
> $T_e$ seuls. La TF d'un sinus est dominée par sa partie
> imaginaire, mais comme la fenêtre $[0,T]$ n'est pas centrée en
> $t=0$ et ne contient pas un nombre entier de périodes, la partie
> réelle n'est pas nulle (mesuré : $\max|\mathrm{Re}|=62$ contre
> $\max|\mathrm{Im}|=495$).


> [!note]- 🔗 Liens avec d'autres disciplines
> **Optique de Fourier**
>
> Le champ lointain d'une ouverture est la TF 2D du champ dans l'ouverture : le même outil sert au traitement du signal et à l'optique ondulatoire.


> [!warning]- 🪤 Écueils classiques
> **fftshift appliqué à un seul des deux tableaux**
>
> Appliquer \texttt{fftshift} à \texttt{TF} mais pas à
> \texttt{freq\_axis} (ou l'inverse) : le pic semble alors apparaître à
> une fréquence incorrecte sur le graphique. Vérifier explicitement
> que les deux \texttt{fftshift} sont bien présents, l'un à côté de
> l'autre dans le code.
>
> **Ne pas comprendre pourquoi il y a deux pics**
>
> Rappeler la symétrie hermitienne du spectre d'un signal réel :
> $\mathrm{TF}(-f) = \overline{\mathrm{TF}(f)}$.
>
> **Nombre de points 'bizarre'**
>
> \texttt{np.arange(0, duration, Te)} génère parfois 333 ou 334 points
> au lieu d'une valeur ronde : effet d'arrondi flottant sur la borne
> supérieure de \texttt{arange}, sans conséquence sur le raisonnement
> physique.


> [!success]- 🏁 Bilan pédagogique
> **Ce qu'il faut retenir**
>
> Un signal réel a un spectre symétrique : deux pics, pas un seul,
> pour une sinusoïde pure. La résolution fréquentielle d'un spectre
> dépend de la **durée totale** du signal analysé ($1/\text{durée}$),
> pas du nombre de points seul. \texttt{fftshift} doit toujours être
> appliqué de façon cohérente entre le spectre et son axe des
> fréquences associé.


> [!note] 🔗 Voir aussi
> [[physique/IOGS/iogs-onip/TD/outils-numeriques-pour-l-ingenieur-e-en-physique-onip-5n-028-sci/i-seance-3-fft-1d-2d-meshgrid-et-tramage/ex3-trame-2d-sinusoidale-orientee-et-fft-2d|Exercice 3 — Trame 2D sinusoïdale orientée et FFT 2D]]

