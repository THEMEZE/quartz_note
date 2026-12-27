---
title: QFT 09 Ponts phonons Bogoliubov et Lieb-Liniger
tags: [qft, bogoliubov, lieb-liniger, luttinger, tonks-girardeau, gue, casimir]
---

# QFT 09 — Ponts : phonons de Bogoliubov, Lieb–Liniger, GUE

> [!abstract] En bref
> - Gaz de Bose faiblement interagissant : transformation de Bogoliubov exacte $E_k=\sqrt{\varepsilon_k(\varepsilon_k+2g\rho)}\to c|k|$, $c=\sqrt{g\rho/m}$ ; phonon = Goldstone de $U(1)$.
> - Basse énergie : liquide de Luttinger, $K=\pi/\sqrt\gamma$ (faible couplage), Casimir $-\pi\hbar c/6L$, spectre de Haldane.
> - Tonks–Girardeau piégé = **GUE** : $|\Psi_F|^2=\Delta^2e^{-\sum x^2}/Z_N$ (vérifié $10^{-13}$), semi-cercle.
> - **Ne pas confondre** positions $x_i$ (≃ valeurs propres GUE), rapidités de Bethe $k_j$ et valeurs propres aléatoires.
> - Erreur corrigée : attribution des exposants de Calogero–Sutherland ($\lambda=1\leftrightarrow$ GUE, pas $\lambda=2$).

## 1. Gaz de Bose et phonon de Bogoliubov

Lieb–Liniger : $\hat H=\int\big(\frac1{2m}\partial_x\hat\psi^\dagger\partial_x\hat\psi+\frac g2\hat\psi^\dagger\hat\psi^\dagger\hat\psi\hat\psi\big)dx$, $g>0$ ; en unités $\hbar=2m=1$ : $g=2\bar c$, $\gamma=\bar c/\rho$, $\rho=N/L$. Sur l'anneau $\hat\psi=L^{-1/2}\sum_ka_ke^{ikx}$, $\varepsilon_k=k^2/2m$. Seconde quantification : [[QFT 04 Espace de Fock CCR CAR]] ; modèle de départ et champ moyen : [[GHD 01 Quantification et champ moyen]].

> [!info] Théorème (Bogoliubov)
> Avec $a_0\to\sqrt{N_0}\simeq\sqrt{\rho L}$ et termes quadratiques en $a_{k\neq0}$ :
> $$\hat H\simeq E_c+\sum_{k\neq0}\Big[(\varepsilon_k+g\rho)a_k^\dagger a_k+\tfrac{g\rho}2(a_ka_{-k}+a_k^\dagger a_{-k}^\dagger)\Big].$$
> La transformation $a_k=\cosh\theta_k\,b_k-\sinh\theta_k\,b_{-k}^\dagger$, $\tanh2\theta_k=\frac{g\rho}{\varepsilon_k+g\rho}$ est canonique et
> $$\hat H\simeq E_c'+\sum_{k\neq0}E_kb_k^\dagger b_k,\qquad E_k=\sqrt{\varepsilon_k(\varepsilon_k+2g\rho)}\ \xrightarrow{k\to0}\ c|k|,\ c=\sqrt{g\rho/m}.$$

> [!success]- Preuve
> $[a_k,a_k^\dagger]=\cosh^2-\sinh^2=1$ ; $[a_k,a_{-k}]=-\cosh\sinh+\cosh\sinh=0$ ($\theta_k=\theta_{-k}$). Avec $A=\varepsilon_k+g\rho$, $B=g\rho$ : coefficient de $b_kb_{-k}$ : $\frac12(B\cosh2\theta-A\sinh2\theta)=0$ ssi $\tanh2\theta=B/A$ (possible car $B<A$) ; coefficient de $b^\dagger b$ : $A\cosh2\theta-B\sinh2\theta=\sqrt{A^2-B^2}=\sqrt{\varepsilon_k^2+2g\rho\varepsilon_k}$. Vérifié numériquement (formule + valeurs propres de $\begin{pmatrix}A&B\\-B&-A\end{pmatrix}$ = $\pm\sqrt{A^2-B^2}$). $k\to0$ : $E_k\simeq\sqrt{2g\rho k^2/2m}$.

**Corollaire (Goldstone, Luttinger).** Spectre linéaire $\omega=c|k|$ comme la ligne continue de [[QFT 03 Ligne continue et champ scalaire]] avec $\mu\to m\rho$, $\alpha=\mu c^2=g\rho^2$ ; en unités $\hbar=2m=1$ : $c=2\sqrt{\bar c\rho}=2\rho\sqrt\gamma$. Paramètre de Luttinger $K=\pi\hbar\rho/(mc)=\pi/\sqrt\gamma$ (faible couplage), $K\to1$ pour $\gamma\to\infty$. Le mode $k\to0$ est le Goldstone de la brisure (approchée) de $U(1)$ ([[QFT 08 Jauge Higgs et Weinberg-Salam]]).

> [!tip]- Validité en 1D
> Mermin–Wagner–Hohenberg : pas de condensat à longue portée en 1D, seulement un quasi-ordre algébrique. Bogoliubov reste valable pour $\gamma\ll1$ aux échelles inférieures à la longueur de cohérence de phase. (Énoncé de mémoire, non vérifié.)

## 2. Énergie à taille finie (Casimir, Luttinger)

Pour un système linéaire de vitesse $c$ sur un anneau $L$ : $E_0(L)=Le_\infty-\frac{\pi\hbar c\,\mathsf c}{6L}+o(L^{-1})$, $\mathsf c=1$ (un boson ; régularisation $\zeta$ : $2\times\frac12\cdot\frac{2\pi c}L\zeta(-1)=-\frac{\pi c}{6L}$ ; Blöte–Cardy–Nightingale/Affleck, cité de mémoire). Niveaux de Haldane (cité de mémoire, non vérifié à la source) :
$$E_{\Delta N,J}-E_0=\frac{2\pi\hbar c}L\Big[\frac{(\Delta N)^2}{4K}+KJ^2\Big]+\frac{2\pi\hbar c}L(n_++n_-)+o(L^{-1}),$$
$\Delta N\in\mathbb Z$ (nombre de particules), $J\in\mathbb Z$ (courant), $n_\pm\in\mathbb N$ (phonons de chiralité $\pm$, $|k|=2\pi n/L$). Contrôle à $K=1$ (fermions libres) : $\frac{2\pi v}L\frac{\Delta N^2}4=\frac{\pi v\Delta N^2}{2L}$ ✓.

**Température finie.** Gaz de phonons thermique : $u=\frac{\pi(k_BT)^2}{6\hbar c}$, $C=\frac{\pi k_B^2\mathsf cT}{3\hbar c}L$ (formule de Blöte–Cardy–Nightingale ; l'intégrale de Bose vérifiée numériquement). Mode de calcul : [[QFT 02 Oscillateur et phonons]].

## 3. Tonks–Girardeau piégé = GUE

$\gamma\to\infty$ : correspondance de Girardeau $|\Psi_B|=|\Psi_F|$. Piège harmonique, $\hbar=m=\Omega=1$ : état fondamental = déterminant de Slater des $N$ premières fonctions d'Hermite ([[QFT 02 Oscillateur et phonons]], [[Maths 05 Fourier et mecanique quantique]]).

> [!info] Théorème (TG piégé = GUE)
> $\Psi_F=\frac1{\sqrt{N!}}\det[\varphi_{j-1}(x_i)]$ et
> $$|\Psi_F(x_1,\dots,x_N)|^2=\frac1{Z_N}\prod_{i<j}(x_i-x_j)^2e^{-\sum x_i^2},\qquad Z_N=(2\pi)^{N/2}2^{-N^2/2}\prod_{j=1}^Nj!\;=\pi^{N/2}2^{-N(N-1)/2}\prod_{j=1}^Nj!.$$
> C'est la loi jointe des valeurs propres du GUE (poids $e^{-x^2}$). Après $x=\sqrt{2N}\,y$ la densité à une particule tend vers le demi-cercle $\frac2\pi\sqrt{1-y^2}$ sur $[-1,1]$.

> [!success]- Preuve
> $\varphi_n=(2^nn!\sqrt\pi)^{-1/2}H_ne^{-x^2/2}$, $H_n$ de coefficient dominant $2^n$. Opérations sur les colonnes : $\det[H_{j-1}(x_i)]=2^{N(N-1)/2}\prod_{i<j}(x_j-x_i)$ (Vandermonde). Constante : $\frac1{N!}\frac{2^{N(N-1)}}{\prod_{n<N}2^nn!\pi^{1/2}}=\frac{2^{N(N-1)/2}}{\pi^{N/2}\prod_{j\le N}j!}$ = $1/Z_N$ (les deux écritures de $Z_N$ coïncident). Vérifié numériquement pour $N=2..5$ (erreur relative $\le2\cdot10^{-13}$). Semi-cercle : théorème de Wigner (Mehta, cité). Voir [[GHD 08 Matrices aleatoires et Hermite]] et [[Livre RH3 Matrices aleatoires et corps finis]].
> Contrôle numérique du bord : valeur propre max d'un GUE $N=60$ : $0{,}94\sqrt{2N}$ (convergence lente en $N^{-2/3}$, pas une contradiction ; le commentaire « $\sim1$ » du script est optimiste).

> [!warning]- Ne pas confondre positions, rapidités, valeurs propres
> Dans le théorème, les $x_i$ sont des **positions** dans un piège. Les **rapidités** de Bethe $k_j$ d'un gaz non piégé vérifient $k_jL=2\pi I_j-\sum_{l\neq j}2\arctan\frac{k_j-k_l}{\bar c}$ ($I_j$ entiers ou demi-entiers selon la parité de $N$) ; pour $\bar c\to\infty$, $k_j=2\pi I_j/L$ est un **cristal**, pas un ensemble de matrices aléatoires. Détails : [[GHD 02 Ansatz de Bethe et limite thermodynamique]], [[Maths 06 Fourier ponts vers Bethe]].

> [!warning]- Correction : Calogero–Sutherland
> La source écrit : fondamental $\prod|x_i-x_j|^\lambda$, « $\lambda=1$ : fermions libres/TG ; $\lambda=2$ : GUE ». **Incohérent** avec le théorème ci-dessus (TG piégé = GUE, $|\Psi|=|\Delta|^1$). Avec $|\Psi_0|^2=\prod|x_i-x_j|^{2\lambda}=\prod|x_i-x_j|^\beta$ : $\lambda=1$ ($\beta=2$) = fermions libres **et** GUE ; $\lambda=\frac12$ : GOE ($\beta=1$) ; $\lambda=2$ : GSE ($\beta=4$).

## 4. Pistes

- **GHD et phonons.** La GHD ([[GHD 06 Hydrodynamique generalisee]]) est une dynamique de bord $\rho_p(x,t)$ ; le champ de phonon de [[QFT 03 Ligne continue et champ scalaire]] décrit ses fluctuations linéarisées autour d'un état stationnaire homogène. Lien rigoureux avec Bogoliubov/GGE : problème ouvert pour un état général ([[GHD 04 TBA GGE et susceptibilites]], [[GHD 05 Fluctuations]]).
- **Diffusion à deux corps.** $S(k,k')=\frac{k-k'-i\bar c}{k-k'+i\bar c}$, $|S|=1$ (unitarité à deux corps) ; $S\to-1$ ($\bar c\to\infty$, fermions) et $S\to+1$ ($\bar c\to0$, bosons libres). Contact avec [[QFT 07 Matrice S et diffusion]] (unitarité de $S$ ; la source cite le critère de Cook, qui ne s'applique pas ici : il concerne l'existence des opérateurs de Møller).
- **Casimir et Virasoro.** $E_0=-\frac{2\pi}L\frac{\mathsf c}{12}$ pour les deux chiralités.

## Voir aussi
[[QFT 02 Oscillateur et phonons]] · [[QFT 03 Ligne continue et champ scalaire]] · [[QFT 04 Espace de Fock CCR CAR]] · [[QFT 08 Jauge Higgs et Weinberg-Salam]] · [[GHD 01 Quantification et champ moyen]] · [[GHD 02 Ansatz de Bethe et limite thermodynamique]] · [[GHD 08 Matrices aleatoires et Hermite]] · [[Livre RH3 Matrices aleatoires et corps finis]]

> [!warning]- Erreurs corrigées dans les sources
> 1. **Calogero–Sutherland** : $\lambda=1$ ↔ $\beta=2$ (GUE = TG) ; la source met GUE en $\lambda=2$.
> 2. Précision : les deux écritures de $Z_N$ sont égales (vérifié) ; la source ne le dit pas.
> 3. P4 : « unitaire comme au théorème de Cook » — imprécis ; il s'agit simplement de $|S|=1$.
> 4. `val/chk_gue.py` : commentaire « attendu ~1 » pour le bord du spectre : à $N=60$ on trouve $0{,}94$ (effet de taille finie), pas un défaut.
> Non vérifiés (de mémoire) : Haldane, Blöte–Cardy–Nightingale/Affleck, Mermin–Wagner–Hohenberg, valeur de $K$ en Tonks (seulement la limite $K\to1$ cohérente avec le contrôle fermions libres).
