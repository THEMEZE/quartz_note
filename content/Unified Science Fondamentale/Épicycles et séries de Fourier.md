---
title: "Épicycles et séries de Fourier : théorie"
tags:
  - Fourier
---


# Épicycles et séries de Fourier : théorie

## A. Représentation géométrique

### Paramétrisation
Une courbe plane est une application $t\mapsto (x(t),y(t))$. On l'identifie à $z(t)=x(t)+iy(t)\in\mathbb C$. Le paramètre $t$ se lit comme un temps : $z(t)$ est la position de la plume.

Un contour **fermé** vérifie $z(0)=z(1)$ : on le prolonge en une fonction 1-périodique.

### Pourquoi les nombres complexes ?
La multiplication par $e^{i\theta}$ est une rotation d'angle $\theta$. Le mouvement circulaire uniforme de rayon $R$, phase $\phi$, fréquence $k$ s'écrit en un seul terme :

$$R\,e^{i(2\pi kt+\phi)} = c\,e^{2\pi ikt},\qquad c=Re^{i\phi}.$$

Avec deux séries réelles séparées pour $x$ et $y$, on obtiendrait des oscillations le long des axes, pas des cercles. La série complexe réunit les deux.

## B. Séries de Fourier

### Coefficients
Les exponentielles $e_k(t)=e^{2\pi ikt}$ sont orthonormées pour $\langle f,g\rangle=\int_0^1 f\bar g\,dt$ :

$$\int_0^1 e^{2\pi i(k-n)t}dt=\delta_{kn}.$$

En projetant $z=\sum_k c_ke_k$ sur $e_n$, il vient

$$c_n=\int_0^1 z(t)e^{-2\pi int}dt .$$

### Fréquences positives et négatives
$k>0$ : rotation anti-horaire. $k<0$ : rotation horaire. $z$ étant complexe, il n'existe **aucun** lien imposé entre $c_k$ et $c_{-k}$ (pour un signal réel on aurait $c_{-k}=\overline{c_k}$). Les deux sont nécessaires.

**Exemple : l'ellipse.** $z=ae^{2\pi it}+be^{-2\pi it}$ donne $x=(a+b)\cos 2\pi t$ et $y=(a-b)\sin 2\pi t$. Deux cercles contrarotatifs de rayons 2 et 1 tracent une ellipse de demi-axes 3 et 1.

### Convergence
- Si $z\in L^2$, la série converge en moyenne quadratique, et l'on a l'identité de Parseval $\int_0^1|z|^2dt=\sum_k|c_k|^2$.
- Si $z$ est continue et $C^1$ par morceaux (tous nos contours), la convergence est uniforme.

### Régularité et décroissance
Une intégration par parties donne $c_k(z') = 2\pi ik\,c_k(z)$. Chaque degré de régularité apporte un facteur $1/k$ :

| Contour | $\lvert c_k\rvert$ | $\varepsilon_N$ (troncature) |
|---|---|---|
| saut (discontinu) | $O(1/k)$ | $\sim N^{-1/2}$ |
| anguleux (continu, tangente discontinue) | $O(1/k^2)$ | $\sim N^{-3/2}$ |
| lisse ($C^\infty$) | plus vite que toute puissance | très rapide |

Ces vitesses pour $\varepsilon_N$ sont celles du cas typique.

## C. Transformée de Fourier discrète

### Du continu au discret
On connaît $z_j=z(j/M)$, $j=0,\dots,M-1$. La somme de Riemann de l'intégrale donne

$$c_k=\frac1M\sum_{j=0}^{M-1}z_j\,e^{-2\pi ikj/M}.$$

### Démonstration de l'inversion
Pour $q=e^{2\pi i(j-l)/M}$, la somme géométrique $\sum_{k=0}^{M-1}q^k$ vaut $M$ si $j=l$ et $(1-q^M)/(1-q)=0$ sinon. Donc

$$\sum_{k=0}^{M-1}c_ke^{2\pi ikl/M}=\frac1M\sum_j z_j\sum_k e^{2\pi ik(l-j)/M}=z_l.$$

Avec $M$ coefficients, on repasse **exactement** par les $M$ points.

### Normalisation
NumPy calcule `fft(z)[k]` $=\sum_j z_je^{-2\pi ikj/M}$ sans facteur. On divise par $M$ : ainsi $|c_k|$ est le rayon réel du cercle et $c_0$ la moyenne des points.

### Indices et fréquences
$c_k$ est $M$-périodique : l'indice $M-k$ représente la fréquence $-k$. `np.fft.fftfreq(M, d=1/M)` donne la correspondance $0,1,\dots,M/2-1,-M/2,\dots,-1$ ($M$ pair).

Aux instants $j/M$, les fréquences $k$ et $k-M$ sont indiscernables, mais **entre** les points elles diffèrent : il faut choisir la fréquence de plus petite valeur absolue, sinon la courbe animée oscille violemment.

### Échantillonnage, Nyquist, repliement
En insérant la série continue dans la somme discrète :

$$c_k^{\text{DFT}}=\sum_{m\in\mathbb Z}c_{k+mM}.$$

Les hautes fréquences se **replient** sur les basses (aliasing). Si $z$ ne contient que des fréquences $|k|<M/2$ (fréquence de Nyquist), la DFT est exacte : c'est le théorème de Shannon. Un contour anguleux a un spectre infini, mais en $1/k^2$ : avec $M=1024$, le repliement est invisible.

### Exemple numérique ($M=4$)
Ellipse $a=2$, $b=1$ : $z=(3,\;i,\;-3,\;-i)$.

- $c_1=\frac14[3+i(-i)+(-3)(-1)+(-i)(i)]=\frac14(3+1+3+1)=2$
- $c_{-1}=\frac14[3+i(i)+(-3)(-1)+(-i)(-i)]=\frac14(3-1+3-1)=1$

### Longueur d'arc
La DFT exige des points équidistants **en $t$**, mais le choix de la courbe $t\mapsto z$ est libre : toute paramétrisation fournit une série valide, avec d'autres coefficients. On choisit $t=s/L$ (abscisse curviligne), ce qui donne $|z'(t)|=L$ constant :

- la plume avance à vitesse uniforme ;
- aucune zone n'est surreprésentée parce que le fichier y contient plus de nœuds ou de pixels ;
- le résultat ne dépend pas de la façon dont le dessin a été construit.

Ce choix n'est pas forcément optimal : densifier les zones courbées peut réduire l'erreur à $N$ fixé.

## D. Interprétation géométrique

Chaque terme $v_k(t)=c_ke^{2\pi ikt}$ est un vecteur tournant :

- **rayon** $R_k=|c_k|$ ;
- **phase** $\phi_k=\arg c_k$, l'angle à $t=0$ ;
- **fréquence** $k$, le nombre de tours par période ($\omega_k=2\pi k$) ;
- **sens** donné par le signe de $k$.

Les épicycles sont la somme vectorielle mise bout à bout : $P_0=c_0$, puis $P_n=P_{n-1}+v_{k_n}(t)$. Le cercle $n$ est centré en $P_{n-1}$. L'addition étant commutative, l'ordre de la chaîne change le dessin des cercles, jamais la position finale.

$c_0=\int_0^1z\,dt$ est le barycentre du contour (pondéré par la longueur d'arc). Il ne tourne pas : c'est le point d'ancrage, et il n'est pas compté comme un cercle.

C'est l'idée des épicycles de Ptolémée : l'analyse de Fourier montre qu'avec assez de cercles, on reproduit n'importe quelle trajectoire périodique régulière.

## E. Approximation et convergence

### Troncature
$z_N(t)=c_0+\sum_{k\in S_N}c_ke^{2\pi ikt}$, avec $|S_N|=N$. Par Parseval discret,

$$\varepsilon_N^2=\frac1M\sum_j|z_j-z_N(t_j)|^2=\sum_{k\notin S_N\cup\{0\}}|c_k|^2.$$

### Sélection
- **Amplitude** : garder les $N$ plus grands $|c_k|$. D'après la formule précédente, c'est le choix qui **minimise** $\varepsilon_N$.
- **Fréquence** ($\pm1,\pm2,\dots$) : un filtre passe-bas, qui lisse progressivement.
- **Paires** : $\pm k$ classées par $|c_k|^2+|c_{-k}|^2$, compromis qui garde les deux sens de rotation.

### Gibbs
Près d'un **saut**, la série tronquée dépasse d'environ 9 % de la hauteur du saut, quel que soit $N$ ; l'oscillation se resserre sans disparaître. Nos contours sont continus : la position n'a pas ce phénomène, mais la **tangente** saute aux angles, d'où des coins arrondis et de petites ondulations. Une sélection par amplitude peut aussi créer des ondulations irrégulières à petit $N$.

## F. Implémentation

```python
z = resample(points, M, closed)         # pas constant en longueur d'arc
z, params = normalize(z)                # centrage, rapport d'aspect conservé
c = np.fft.fft(z) / M                   # coefficients
k = np.fft.fftfreq(M, d=1/M)            # fréquences entières signées
zt = c0 + (c[sel] * np.exp(2j*np.pi*np.outer(t, k[sel]))).sum(axis=1)
pos = np.cumsum(vecteurs, axis=1)       # centres successifs des cercles
```

L'axe $y$ des images pointe vers le bas : on prend $z=x-iy$ au chargement, puis on reconvertit au rendu. Les tests (`tests/`) vérifient ces conventions sur le cercle, le cercle décalé, l'ellipse et la courbe de Lissajous $x=\sin 6\pi t$, $y=\sin 4\pi t$, pour laquelle $c_{\pm3}=\mp i/2$ et $c_{\pm2}=\pm1/2$.

La disposition « séparée » dessine la plume en $z_N(t)+\Delta$, avec $\Delta$ une translation constante : la mathématique est inchangée.

## G. Limites et améliorations

- **Plusieurs contours** : un seul est traité à la fois (`--contour`). Pistes : une machine par contour, ou un raccord invisible plume levée.
- **Courbes ouvertes** : l'aller-retour donne un signal continu et un spectre vérifiant une symétrie ; la fermeture par une corde ajoute un segment parasite.
- **Auto-intersections** : sans problème pour un chemin SVG ; en image matricielle, seul le bord externe est extrait.
- **Bruit** : il peuple les hautes fréquences. Lissage gaussien (`lissage`) ou petit $N$.
- **Images** : préférer un fond uni et un bon contraste. Un trait épais est lu comme son bord extérieur ; une squelettisation serait une extension utile.
- **Performances** : la FFT coûte $O(M\log M)$ (une fois) ; chaque image coûte $O(N)$, plus le rendu, qui domine.

## Références
- E. Stein, R. Shakarchi, *Fourier Analysis: An Introduction*, Princeton University Press, 2003.
- A. Oppenheim, R. Schafer, *Discrete-Time Signal Processing*, Pearson.
- J. Cooley, J. Tukey, « An algorithm for the machine calculation of complex Fourier series », *Math. Comp.*, 1965.
- C. Zahn, R. Roskies, « Fourier descriptors for plane closed curves », *IEEE Trans. Computers*, 1972.
- F. Kuhl, C. Giardina, « Elliptic Fourier features of a closed contour », *CGIP*, 1982.
- Documentation NumPy, module `numpy.fft`.
- 3Blue1Brown, « But what is a Fourier series? » (vidéo).
