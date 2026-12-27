---
title: GHD 11 Validation numerique et errata
tags: [GHD, validation, numerique, errata, Monte-Carlo, GGE, tests, conventions]
---

# GHD 11 — Validation numérique, audit, tests, conventions, GGE Monte-Carlo, errata

> [!abstract] En bref
> - **Protocole** : TBA par Gauss–Legendre + itération monotone ; Newton avec recherche linéaire sur l'action de Yang ; Lieb par `brentq` sur $K$ ; Wiener–Hopf sur $\sqrt w\,T\sqrt w$. Tolérances = écarts relatifs maxima.
> - **Audit** des 18 flèches du diagramme directeur : exacte / asymptotique / hypothèse / analogie, avec vérification.
> - **Projet GGE Lieb–Liniger** (Python exécuté, 31 tests passés — *relancés ici*, Julia jamais exécuté) : Monte-Carlo de rapidités, covariance $C_w$ vs réponse $\chi_w$, canonique vs grand-canonique, bugs du code historique.
> - **Recalcul ici** des résultats centraux des notes [[GHD 04 TBA GGE et susceptibilites]]–[[GHD 10 Cumulants]] : tous confirmés ; **trois erreurs** nouvelles trouvées dans les sources (cours s6, écarts de variance d'espacement, étiquette de script) en plus de l'errata original.

Statuts : **[V]** vérifié numériquement (test cité), **[D]** démontré, **[H]** hypothèse, **[N]** non exécuté.

## 1. Protocole numérique

| Problème | Méthode |
|---|---|
| TBA | Gauss–Legendre sur $[-\Lambda,\Lambda]$ ($\Lambda=7$–$12$, $M=140$–$240$) ; itération $\varepsilon\mapsto\frac12\varepsilon+\frac12[w-T\star\ln(1+e^{-\varepsilon})]$ jusqu'à $10^{-14}$ ; habillage par résolution directe de $(1-T\nu)f^{\rm dr}=f$ |
| Hessienne (V1) | différences finies centrées (pas relatif $10^{-6}$) du gradient analytique $g_k=w_k[\ln\frac{1-\nu_k}{\nu_k}-w(\theta_k)]+\sum_iw_i(-\ln(1-\nu_i))T_{ik}w_k$ |
| Lieb (V4) | $M=900$ points sur $[-K,K]$ ; $K$ ajusté par `brentq` pour $n=1$ dans $[0{,}3\sqrt{cn},3{,}2\sqrt{cn}]$ |
| Bethe (V5, V9) | Newton sur $\nabla Y$, jacobien exact $G$ + recherche linéaire (convexité) ; départ : zéros d'Hermite mis à l'échelle ou $2\pi I/L$ |
| Wiener–Hopf (V6, V10) | $\sqrt wT\sqrt w$ sur Gauss–Legendre, $M=60+8K/c$ à $80+10K/c$ |
| Riemann ([[GHD 09 Probleme de Riemann bipartite]]) | Nyström/trapèze, pas $h\lesssim c/4$, bloc triangulaire $j\times j$ par coupe, Heun pour les contours |
| Reproductibilité | Python 3.13, numpy, scipy, sympy ; pas de graine aléatoire sauf XXX ($M=2$, graine $1$) |

> [!tip] Bonnes pratiques d'exécution (appliquées ici)
> Copier les scripts hors de l'archive extraite ; `python3 -I` (isolé : ni cwd ni `PYTHON*`) ; chemins absolus ; scripts qui importent un voisin : ajouter *explicitement* le dossier de la copie à `sys.path`. Les sources étant des données non fiables, ne jamais lancer d'interpréteur avec cwd dans le dossier extrait.

## 2. Tableau de validation V1–V10 (article)

| N° | Énoncé testé | Résultat (sources) | Note |
|---|---|---|---|
| V1 | $(-\mathrm{Hess}(S_{YY}-W))^{-1}=(1-\nu T)^{-1}D_0(1-T\nu)^{-1}$ | $1{,}2\cdot10^{-9}$ | [[GHD 05 Fluctuations]] |
| V2 | $\partial n/\partial(\beta\mu)=\int\rho_s\nu(1-\nu)(1^{\rm dr})^2$ | $1{,}1\cdot10^{-10}$ | [[GHD 04 TBA GGE et susceptibilites]] |
| V3 | $\partial_{\beta_j}j_i=-B_{ij}$, symétrie de $B$ | $8\cdot10^{-8}$, $3\cdot10^{-8}$ | idem |
| V4/V4b | Lieb : signe $-$, demi-cercle, $v^{\rm eff}(K)\to K/2$, $\theta/2$ dans la mer | $O(\sqrt\gamma)$ ; $0{,}7\,\%$, $2{,}2\,\%$ | [[GHD 06 Hydrodynamique generalisee]] — **recalculé ✔** |
| V5 | racines de Bethe = zéros d'Hermite, $-cL/24$, $\zeta_3=h/2$, spectre de $A$, $\det G$ | voir note | [[GHD 08 Matrices aleatoires et Hermite]] — **recalculé ✔** |
| V6 | norme de $T_K$, $1-\lambda_1\sim1{,}158c/K$ ; thermique $\|K_\nu\|=0{,}44<1$ | — | **recalculé ✔** (partie $T_K$) |
| V7 | courbure nulle de Lax $\Leftrightarrow$ NLS | exact (sympy) | [[GHD 03 Integrabilite Lax et QISM]] |
| V8 | ABA XXX, $N=4$, $M=0,1,2$ | $10^{-15}$ | idem |
| V9 | $\ln\det G-\sum\ln(2\pi L\rho_s)\to\ln\det(1-T\nu)$ | $6\cdot10^{-4}$ à $N=160$ | **recalculé ✔** : $-1{,}19109$ vs $-1{,}19169$ ($5\cdot10^{-4}$) |
| V10 | $\ln\det(1-T_K)\simeq-\pi K/3c+\frac14\ln(K/c)$ | — | **recalculé ✔** (écart $+0{,}17$ par doublement) |

**Écarts à retenir** : 18 flèches du diagramme directeur ci-dessous ; (V4) l'accord à $10^{-3}$ avec Bogoliubov ($-\sqrt\gamma/4\pi$) est un test *indépendant* ; (V1)–(V3) partagent la même action $S_{YY}-W$ : « accord numérique $\ne$ validation indépendante » (voir §4).

## 3. Audit des flèches du diagramme directeur

| Id | Relation | Nature | Hypothèses / résultat | Vérif. |
|---|---|---|---|---|
| a1 | LL $\to$ Bethe | **exacte** | $c>0$, bosons sur cercle, ansatz complet ; unicité (Yang) | V (Newton) |
| a2 | Bethe $\to$ thermo. | asymptotique | $L\to\infty$ (rigoureux au fondamental) | V9 |
| a3 | thermo. $\to$ habillage | exacte | $\nu\in L^1$, $0\le\nu\le1$ (norme $<1$) | V6 |
| a4 | GGE $\to$ TBA | asymptotique (point selle) | $w\ge b\theta^2-a$ ; existence admise (YY69) | V1 |
| a5 | TBA $\to$ hessienne | exacte (définition) | au point selle | V1 |
| a6 | hessienne $\to$ fluctuations | asymptotique | approximation gaussienne | V1 |
| a7 | TBA $\to$ GHD | **hypothèse** (LDA) | rigoureux seulement tiges dures † | — |
| a8 | GHD $\to$ GP | asymptotique | une mer de Fermi, $\gamma\to0$ | V4, V4b |
| a9 | GHD $\to$ hamiltonien | exacte | données lisses (BCD) | — |
| a10 | GHD $\to$ diffusion | hypothèse + littérature | collisions à 2 corps | — |
| a11 | fluct. $\to$ covariances | exacte | — | V2, V3 |
| a12 | covariances $\to$ Onsager | exacte + admise | (O1) démontré, (O2) admis | à faire |
| a13 | Bethe $\to$ Gaudin | exacte | $N$ fini | V9 |
| a13' | hessienne $\leftrightarrow$ Gaudin | **analogie** (déterminants) | $L\to\infty$ | V9 |
| a14 | Gaudin $\to$ QISM | exacte | norme de Bethe (Korepin) | — |
| a15 | Fourier $\to$ spectre | exacte | $\hat T=e^{-c\lvert\xi\rvert}$ | V6 |
| a16 | $c\to0\to$ Hilbert | asymptotique | $K\gg c$ hors couche limite | V4 |
| a17 | Hilbert $\to$ demi-cercle | exacte | solution bornée | V4 |
| a18 | demi-cercle $\leftrightarrow$ RMT | **analogie** | log-gaz $\beta=\infty$ | V5 |

**Reste non vérifié (sources)** : couverture partielle de certaines zones de la thèse ; références marquées † ; expression de $\mathfrak D$ et (O2) ; Monte-Carlo $N=7$, $L=10$ de la thèse (code absent : refait dans le projet GGE) ; aucune validation numérique du théorème de Lyapunov pour LL ([[GHD 07 Transport et Onsager]]).

## 4. Recalculs effectués pour ce vault

> [!success]- Liste des scripts relancés et résultats (copies hors archive, `python3 -I`)
> **Riemann** (`ghd.py`, `riemann.py`, `t1–t6`) : $\mu=84{,}436$ nK ($h=0{,}1$) / $84{,}439$ ($h=0{,}05$) ; $F$ monotone, $\min dF/d\theta=0{,}791$ ; identité $v'$ : 6 chiffres ; `t4` : $dF/d\theta$ vs $dv/d\beta$ écart max $7{,}5\cdot10^{-3}$ (différences finies, source : $\lesssim5\cdot10^{-3}$ ; ordre de grandeur identique) ; `t5` : états thermiques $\min v'\in[0{,}80,0{,}92]$, aléatoires $\ge0{,}788$ ; `t6` : table TG (voir [[GHD 09 Probleme de Riemann bipartite]]) ; `t3` : impulsion $6\cdot10^{-5}$.
> **Hermite/Lieb/Wiener–Hopf** (scripts propres) : identités $\zeta_{1,2,3}$ ($10^{-13}$), spectre de $A$, correction $cL/24$ pour $N=4,8,16$, $Y=2c\mathcal E_N$, équation de Lieb ($K/2\sqrt{cn}$, $v^{\rm eff}(K)$, $\rho(0)$), LHY $\frac1{4\pi}\int(\varepsilon_k-\frac{k^2}2-1)dk=-0{,}21220659\ (=-\frac2{3\pi})$, $a_K$, $\ln\det(1-T_K)$, Gaudin–Fredholm ($N=10..160$), PV du demi-cercle ($10^{-11}$), variance d'espacement GUE.
> **Algèbre** : Lyapunov en dimension finie, moments vs cumulants, valeurs propres du jacobien d'Euler–GP.
> **GGE** : `pytest` dans `reference_py/` $\to$ **31 passed en 26,7 s** (après `pip install numba`, dépendance omise de l'environnement d'origine).

## 5. Projet GGE Lieb–Liniger (version A, Python exécuté)

**But** : tester si un gaz de Bose 1D homogène est décrit par un GGE à partir des fluctuations de la distribution de rapidités (ordre 2 analytique de Yang–Yang ; Monte-Carlo au-delà).

**Structure** : `projet_gge/` (Julia `src/`, `test/` : **non exécuté**) ; `reference_py/` (miroir Python : `bethe.py`, `tba.py`, `fluct2.py`, `montecarlo.py`, `stats.py`, `observables.py`) ; `projet_historique/` (notebooks originaux, lecture seule) ; `article/` (français, tableaux générés). Les cas « référence » sont **synthétiques** ($c=1,\beta=1,n=0{,}7$), non repris des figures de la thèse.

### 5.1 Conventions ($C_w$ vs $\chi_w$)

- $\hbar=m=k_B=1$, $c=mg/\hbar^2$ (thèse : $g=1$) ; Bethe : $L\theta_a+\sum_b2\arctan\frac{\theta_a-\theta_b}c=2\pi I_a$, $I_a\in\mathbb Z$ si $N$ impair, $\in\mathbb Z+\frac12$ si $N$ pair (le code historique `initial_I` prend des entiers dans les deux cas : **faux pour $N$ pair**).
- Noyau $\Delta(x)=\frac{2c}{c^2+x^2}$, $T=\Delta/2\pi$ ; $2\pi\rho_s=1+\Delta\star\rho$ [V].
- **Covariance $C_w$ = objet statistique** (moyenne d'ensemble, Monte-Carlo) : $C_w[f_1,f_2]=\langle\hat Q[f_1]\hat Q[f_2]\rangle-\langle\hat Q[f_1]\rangle\langle\hat Q[f_2]\rangle$.
- **Susceptibilité $\chi_w$ = objet de réponse** : $\chi_w[f_1,f_2]=-D[f_2]\langle\hat Q[f_1]\rangle$, noyau $-\frac1L\frac{\delta\langle\hat\rho(\theta)\rangle}{\delta w(\theta')}$ (différences finies de simulations ou de la TBA).
- **$C_w=\chi_w$** : théorème fluctuation–réponse, *exact en taille finie* sur la même mesure [V : énumération exacte $N=3$, $<10^{-6}$] et en limite thermodynamique grand-canonique [V : $<10^{-7}$ ; macro : $3{,}3\cdot10^{-9}$ sur grille 64]. Voir [[GHD 10 Cumulants]].
- Thermique : $w=\beta_0f_0+\beta_2f_2$, $f_0=1$, $f_2=\frac12\theta^2$, $\beta_0=-\beta\mu$, $\beta_2=\beta$.

### 5.2 Pièges de normalisation

1. **Noyau vs matrice de bins** : bins de largeur $\Delta$ : $\hat\rho_I=\mathrm{count}_I/(L\Delta)$, $C_{IJ}=\mathrm{cov}(\mathrm{count}_I,\mathrm{count}_J)/(L\Delta)^2$.
2. **Réponse d'une cellule** : $\chi_{IJ}=-\frac1{L\Delta}\frac{\partial\bar\rho_I}{\partial\epsilon_J}$ ; le code historique `chi_col_j = -(mean_rho_eps - mean_rho_0)/eps/L` **oublie $1/\Delta$** (il calcule $\Delta\chi_{IJ}$) [V sur $N=3$ exact]. Hypothèse **[H]** : cela explique une part du facteur $\alpha=0{,}078$ de la Fig. IV.2 de la thèse ($N_{\rm cell}=100\Rightarrow\Delta=0{,}1$ ; reste $\approx22\,\%$ attribué à la non-linéarité à $\epsilon=1$) — non confirmé (notebook non relancé).
3. **Terme de Poisson diagonal** : $\hat\rho$ d'une configuration est une somme de pics ; $C_w$ contient $\rho_s\nu(1-\nu)\delta/L$ (partie « irrégulière », qui domine à petite maille) ; $\mathcal B$ = corrélation induite par l'interaction.
4. **Canonique vs grand-canonique** : la formule $\Sigma_G=(LH)^{-1}$ est grand-canonique ($\mathrm{Var}\,N=L\,T\,\partial_\mu n$) ; à $N$ fixé : $\Sigma_G^{(N)}=\Sigma_G-\frac{(\Sigma_G\mathbf w)(\Sigma_G\mathbf w)^\top}{\mathbf w^\top\Sigma_G\mathbf w}$ ($\mathbf w$ = poids de quadrature) [V : l'écart sans projection est de 98–149 %].
5. **Bords de bins** : pour $N$ impair et $w$ symétrique une rapidité vaut exactement $0$ ; éviter un bord de bin en $0$ (ex. 9 bins sur $[-4{,}5,4{,}5]$).

### 5.3 Formalisme : deux dérivations, une équivalence

(1) Thèse : $\langle\delta\rho\delta\rho\rangle=(LH)^{-1}$, $H=\mathcal D_{\rm th}+\mathcal V$. (2) Annexe D : $\nu$ diagonal $\langle\delta\nu\delta\nu\rangle=\frac{\nu(1-\nu)}{L\rho_s}\delta$, $\delta\rho=(1-\nu T)^{-1}\rho_s\delta\nu$ $\Rightarrow\Sigma_G=\frac1L\mathcal M\mathcal D^{-1}\mathcal M^\top$, $\mathcal M=(1-\nu T)^{-1}$, $\mathcal D^{-1}=\rho_s\nu(1-\nu)$. **Proposition [D]** : $H=(1-T\nu)\mathcal D_{\rm th}(1-\nu T)$ avec $\mathcal D_{\rm th}=\mathrm{diag}\frac1{\rho_s\nu(1-\nu)}$ (preuve : $\rho_s\delta\nu=(1-\nu T)\delta\rho$ et $T$ symétrique). Vérifié [V] : $10^{-10}$ (factorisation), $10^{-15}$ (inverse), $10^{-12}$ ($\mathcal B$ explicite). La seconde méthode est préférable (une factorisation, $\mathrm{cond}(1-\nu T)<10^2$). Voir [[GHD 05 Fluctuations]].

### 5.4 Résultats exécutés

| | $N=7,\ L=10$ | $N=14,\ L=20$ |
|---|---|---|
| pas Metropolis | $3\cdot10^6$ | $2\cdot10^6$ |
| acceptation | 0,29 | 0,33 |
| $\tau_{\rm int}(E)$, ESS | 63 ; $2{,}4\cdot10^4$ | 375 ; $2{,}7\cdot10^3$ |
| $\lVert C_{\rm MC}-\Sigma^{(N)}\rVert_F/\lVert C_{\rm MC}\rVert_F$ | 0,154 | 0,077 |
| $\chi^2$/paire, $\max\lvert z\rvert$ (ordre 2 vs MC) | 121,9 ; 35,4 | 4,3 ; 6,1 |
| $\kappa_2(E)$ MC / TD canonique | $3{,}264\pm0{,}038$ / $3{,}206$ | $6{,}28\pm0{,}13$ / $6{,}41$ |
| $\kappa_3(E)$ | $6{,}54\pm0{,}21$ / $6{,}32$ | $12{,}0\pm0{,}9$ / $12{,}63$ |
| $\kappa_4(E)$ | $19{,}9\pm1{,}4$ / $18{,}8$ | $35{,}7\pm8{,}5$ / $37{,}6$ |

- **Validité de l'échantillonneur** : Metropolis propre (proposition à un seul indice $\pm1$, rejet sur collision) vs énumération exacte $N=7$ : $\|C_{\rm MC}-C_{\rm ex}\|/\|C_{\rm ex}\|=0{,}6\,\%$, $\chi^2$/paire $=1{,}72$, $\max|z|=4{,}6$ (45 paires : limite).
- **Ordre 2 vs exact** : écart relatif $15\,\%$ ($N=7$), $7{,}7\,\%$ ($N=14$) — compatible avec $O(1/N)$ mais *seulement deux tailles MC* : **pas une loi d'échelle démontrée [H]**. Le $\chi^2$ élevé à $N=7$ mesure l'écart *vrai* de l'ordre 2 (statistique MC très fine), non un défaut de MC.
- **Énumération exacte ($N=3..8$)** : $\epsilon_{\rm can}=0{,}53;\,0{,}40;\,0{,}50;\,0{,}21;\,0{,}15;\,0{,}27$ (**non monotone**, O1 non résolu ; hypothèse [H] : discrétisation du réseau des $\theta_a$ ($\sim2\pi/L$) vs bords de bins) ; $\epsilon_{\rm gc}\in[0{,}98,1{,}49]$.
- **Macro** ($c=1,\beta=1,n=0{,}7$) : $\mathrm{Var}N/L=0{,}717314$, $\mathrm{Cov}(N,E)/L=0{,}530160$, $\mathrm{Var}E/L=0{,}712394$ identiques entre habillage direct, noyau $\Sigma_G$ intégré, et $-\partial_\beta\langle Q\rangle$.
- **Mauvais conditionnement** : $\mathrm{cond}(H)\sim10^{30}$–$10^{80}$ est un artefact d'échelle diagonale (queues où $\nu\to0$), pas une instabilité de $\Sigma_G$ ; $\mathrm{cond}(1-\nu T)<10^2$ ; série de Neumann convergente ssi rayon spectral $<1$ ($\rho(\mathcal D^{-1}\mathcal V)=0{,}674$).

### 5.5 Tests (31, tous passés)

| Groupe | Contenu |
|---|---|
| `test_bethe_mc.py` | parité des $I_a$, résidu de Bethe, limite cœur dur, fluctuation–réponse exacte à $N$ fini, Metropolis propre $=$ exact **et** historique biaisé |
| `test_tba_order2.py` | TBA, équation de $\rho_s$, fermions libres, inverse de la hessienne $=$ forme fermée, formule de $\mathcal B$, covariance sym. PSD, $C=\chi$ en limite thermodynamique, projection canonique/Legendre, coarse-graining |
| `tests/numerics` (16) | `solve` vs `inv` ($\kappa\le10^{10}$) ; Cholesky vs LU ; inverse de Schur (échoue si bloc de tête singulier) ; série de Neumann (exacte si $\rho<1$, diverge si $\rho>1$, critère de norme *suffisant* non nécessaire) ; pseudo-inverse vs régularisation ; **résidu $\ne$ erreur directe** ; $1-\nu T$ bien conditionné ; $\kappa(H)$ trompeur ; factorisation de $H$ |

Leçons numériques : un petit résidu $\|A\hat x-b\|$ n'implique pas $\hat x\approx x$ ; `inv` et `solve` ont la même erreur directe $\lesssim\kappa\varepsilon_{\rm mach}$ ; ne pas inverser $H$ (artefact de la variable $\rho$).

### 5.6 Du côté de l'expérience (non résultat)

Mesurable : $N$ (imagerie), covariance **binnée** de la densité de vitesses ($\gtrsim10^3$ tirs), $E$ seulement indirectement ; cumulants $3,4$ : $\gtrsim10^4$ tirs. Sous-système $\ell\ll L$ $\Rightarrow$ ensemble grand-canonique effectif (formule non projetée). Soustraire bruit de Poisson $\delta_{ij}\langle n_i\rangle/(\ell\Delta)^2$ et corriger l'efficacité de détection ($\eta(1-\eta)$). Test essentiel : mesurer $\langle\rho\rangle\Rightarrow\nu\Rightarrow\Sigma_G$ **sans paramètre libre**. Nombre de tirs $\sim2/\epsilon^2$ (gaussien, ordre de grandeur non simulé). L'extrapolation « écart plus petit à $N\sim10^2$ » est **non validée [H]**.

### 5.7 Dossier `04_GGE_Fluctuation` (fichiers `.tex`)

Les `.tex` sont des **figures TikZ** (pas de calcul) : `Fonc_A_code`/`Fonc_A_discr_code` (courbe d'action $L(\mathcal W-S_{YY})[\rho]$ autour de $\rho_{\rm eq}$ ; $\mathcal A[\Pi]$ discrétisée autour de $\{\Pi^c(\theta_a)\}$), `Occupation*_code` (quantum numbers $\pm N/2,\dots$ sur l'axe $a$ ; rapidités $\theta_1..\theta_N$ ; barres de hauteur $\frac k{L\delta\theta}$ pour l'histogramme de $\hat\rho$), `Figures.tex` (cadre `standalone`, grille d'aide). Les notebooks Julia/Python correspondants contiennent le Monte-Carlo historique (voir bugs H1–H7).

## 6. Bugs du code historique et décisions

| # | Constat | Sévérité |
|---|---|---|
| H1 | Metropolis « tous les indices à la fois » : propositions asymétriques, collisions mal gérées $\Rightarrow$ biais (mesuré [V]) | haute — corrigé |
| H2 | normalisation de bin sans $1/\Delta$ | moyenne — corrigé |
| H3 | terme de Poisson diagonal oublié dans la comparaison densité empirique / $\Sigma_G$ | moyenne — documenté |
| H4 | formule grand-canonique comparée à un MC à $N$ fixé | haute — projection canonique |
| H5 | tolérance Newton $10^{-12}$ inatteignable pour $N\ge14$ | basse — $10^{-10}$ |
| H6 | `main.tex` : $\mathcal D=\rho_s(1-\nu)\delta$ au lieu de $\rho_s\nu(1-\nu)\delta$ | basse |
| H7 | paramètres codés en dur, fichiers datés | basse |

**Points ouverts** : O1 non-monotonie en $N$ ; O2 une seule graine à $N=14$ (erreur sur $\kappa_4\approx24\,\%$) ; O3 $\chi_w$ mesurée *par MC* non faite ; O4 cumulants d'ordre 3 de $\rho(\theta)$ ($\langle\delta\rho^3\rangle=-\frac1L\frac{\delta C_w}{\delta w}$) non implémentés ; O5 Julia jamais exécuté (UUID de `Project.toml` écrits de mémoire).

**Références du projet** (`references_verification`) : seules Caux–Konik 2012 vérifiée en ligne, De Nardis 2017 / Palmai–Konik 2018 / Doyon–Spohn 2017 partiellement ; Lieb–Liniger, Yang–Yang, Rigol, Kinoshita, CDY, Kheruntsyan, Metropolis, Korepin « de mémoire, à vérifier avant soumission ».

## 7. Table consolidée des errata (toutes sources)

| N° | Source | Erreur | Correction | Vérif. |
|---|---|---|---|---|
| 1 | thèse 011 l.3755 | Lieb avec $+$ | signe $-$ | num. |
| 2 | 011 l.3747,3772 | $\rho=\frac1{\pi Q^2}\sqrt{\cdot}$ (intègre à $\frac12$) | $\frac1{2\pi c}\sqrt{K^2-k^2}$, $K=2\sqrt{cn}$ | num., analyt. |
| 3 | 011 (RMT variationnel) | poids GOE, Hilbert, $\sum_{i\le j}$ | $e^{-N\mathrm{Tr}H^2/4\sigma^2}$, $\lambda/2\sigma^2$, $\sum_{i<j}$ | analyt. |
| 4–5 | 011 | « Bethe $\simeq$ GUE » ; demi-cercle = universalité | zéros d'Hermite ($\beta=\infty$) ; mesure d'équilibre | num. |
| 6 | 041\_Jerome | $-s''\rho_s\delta$ ; $2\pi\delta\rho_s$ ; $\nu(\theta)$ | $\frac{\nu(1-\nu)}{L\rho_s}\delta$ ; $\delta\rho_s$ ; $\nu(\lambda)$ | analyt. |
| 7 | main.tex l.~1866 | $\mathcal D=\rho_s(1-\nu)\delta$, inversé | $\mathcal C_0=\rho_s\nu(1-\nu)\delta$ | V1 |
| 8 | 010,020,030,011 | $\varepsilon=\theta^2$ ou $\theta^2/2$ ; $c$ couplage ou son | $\varepsilon=\theta^2/2$, $c=g$, $c_s=\sqrt{cn}$ | conv. |
| 9 | 011\_PH | $\sum_{i=0}^N$ ; étiquette dupliquée | corriger | relecture |
| 10 | 011 l.3893– | exemple QISM = XXX ; « zéros et pôles » ; dév. en $1/\lambda$ | rapidités = pôles ; Lax de LL | V7, V8 |
| 11 | notebook RMT | `sqrt(M*M.conj().T)` élément par élément ; `M3` ; cellule 54 ; tri $O(n^2)$ | `svd`/`sqrtm` ; variance d'espacement GUE **0,180** (sources : 0,174), Poisson 1 | num. |
| 12 | notebook sphère | $\theta\sim U(0,\pi)$ | $\cos\theta\sim U(-1,1)$ | num. |
| **13** | **cours s6** | **$Y=4c\,\mathcal E_N(\lambda)$** | **$Y=2c\,\mathcal E_N(\lambda)+$ cste** | **num. (ici)** |
| **14** | article §10 | « $\rho(0)\simeq0{,}0809$ » pour le mauvais signe sans préciser $K$ | dépend de $K$ ; $\to\frac1{4\pi}$ à $K\to$ grand avec $\int\rho$ non contraint | **num. (ici)** |
| **15** | `t6.py` | étiquette « (n0=56) » | calcul à $n_0=2$ | **lecture** |
| **16** | main.tex Riemann | borne libre $\frac{\ell^2}{2\tau}$ ; $\min v'\ge0{,}79$ ; plateaux $N,E$ « écart rel. » | $\frac{\ell^2}{4\tau}$ ; $0{,}788$ ; résidu absolu | **ici** |
| 17 | cumulants | signe de $\varphi_g$ ; $\hat Q[\varphi]=\delta\hat Q$ ; centré=cumulant ; test MC ; $\delta_{u'}$ | voir [[GHD 10 Cumulants]] | D |
| 18 | GGE projet | `initial_I` entiers pour $N$ pair ; $1/\Delta$ ; Metropolis ; grand-canon./canon. | voir §5–6 | V |
| 19 | Riemann | $\mu=65$ nK | non reproduit : $84{,}4$ nK | **ici** |

## Voir aussi
[[GHD 04 TBA GGE et susceptibilites]], [[GHD 05 Fluctuations]], [[GHD 06 Hydrodynamique generalisee]], [[GHD 07 Transport et Onsager]], [[GHD 08 Matrices aleatoires et Hermite]], [[GHD 09 Probleme de Riemann bipartite]], [[GHD 10 Cumulants]] ; [[Calcul 01 Flottants et Python scientifique]] (conditionnement, résidu vs erreur directe), [[Calcul 03 Julia C++ et performance]] (Julia, numba), [[00 Index]].

> [!warning]- Erreurs corrigées dans les sources
> Voir la table consolidée du §7. Erreurs **nouvelles** trouvées lors de ce travail : (13) $4c\to2c$ dans le cours s6 ; (11) variance d'espacement GUE $0{,}174\to0{,}180$ ; (15) étiquette `n0=56` ; (16) constantes de la borne libre et de $\min v'$ ; (14) précision sur le mauvais signe de Lieb ; (19) discordance $\mu$ non résolue. Les autres proviennent de l'errata original de l'article (annexe I) et des audits du projet GGE, tous cités et, quand c'était possible, **recalculés** : demi-cercle, Hermite, Gaudin–Fredholm, Wiener–Hopf, TBA/Riemann, 31 tests GGE.
