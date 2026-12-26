---
title: Calcul 01 Flottants et Python scientifique
tags: [calcul, python, numpy, scipy, pandas, flottants, statistiques]
---

# Flottants et Python scientifique

> [!abstract] En bref
> On ne calcule pas avec des réels mais avec des flottants IEEE 754 (float64: 53 bits de mantisse, $\varepsilon = 2^{-52}$). Trois sources d'erreur (modèle, méthode, arrondi) et une exigence (stabilité). Ensuite la boîte à outils: NumPy (tableaux contigus, vues/copies, broadcasting, vectorisation), SciPy (quadrature, EDO, optimisation, ajustement), pandas (nettoyage et séries temporelles), statistiques (régression, bootstrap, couverture d'un IC, puissance, tests multiples), visualisation. Fil rouge: **vérifier contre une vérité connue** avant de croire un résultat. Presque tous les chiffres ci-dessous ont été recalculés (NumPy 2.5, SciPy 1.18, SymPy 1.14); ceux qui ne l'ont pas été sont signalés.

Suite: [[Calcul 02 Equation de la chaleur et schemas]] (stabilité et ordres sur un cas test), [[Calcul 03 Julia C++ et performance]] (compiler le goulot). Pour les mêmes opérations côté base: [[Dev 03 SQL]]. Pour l'optimisation et la régression sous l'angle apprentissage: [[IA 02 Optimisation et regression]]; pour les bases d'algèbre linéaire: [[Maths 01 Algebre lineaire et Hilbert]].

## 1. Flottants

$x = (-1)^s \times 1.m \times 2^{e-1023}$ : 1 bit de signe, 11 d'exposant, 52 de mantisse explicite (+1 implicite). float32: 1+8+23.

| Fait | Valeur | Vérifié |
|---|---|---|
| espacement de 1 au flottant suivant $\varepsilon$ | $2^{-52}=2.22\cdot10^{-16}$ (float32: $1.19\cdot10^{-7}$) | oui |
| erreur relative max d'un arrondi (unit roundoff) | $u=\varepsilon/2 = 1.11\cdot10^{-16}$ | — |
| espacement en $x$ | $\approx x\,\varepsilon$ ($1$: $2.2\cdot10^{-16}$; $10^{16}$: $2$) | oui |
| entiers exacts | tous jusqu'à $2^{53}\approx 9\cdot10^{15}$; $2^{53}+1 == 2^{53}$, $10^{16}+1 == 10^{16}$ | oui |
| $0.1$ | $0.1000000000000000055511\ldots$; `0.1+0.2 == 0.3` faux | oui |

L'erreur **relative** d'un arrondi est bornée par $u$ (elle oscille entre $\varepsilon/4$ et $\varepsilon/2$ selon la position dans la binade), l'erreur **absolue** croît avec $|x|$.

Règles: comparer avec une tolérance (`math.isclose`, `np.isclose(a,b,rtol,atol)`; `np.isclose` n'est pas symétrique), `NaN != NaN` (tester `np.isnan`), ne jamais sommer des compteurs/identifiants en float64 au-delà de $2^{53}$. Entiers Python: taille illimitée; entiers NumPy: **débordent en silence** (`np.array([200,100],uint8).sum(dtype=np.uint8) = 44`).

### Annulation catastrophique

Soustraire deux nombres proches détruit les chiffres significatifs. $f(x) = (1-\cos x)/x^2 \to 1/2$ ; en $x=10^{-8}$, $\cos x$ s'arrondit à $1$ et la formule naïve donne `0.0` (100 % d'erreur); la forme $2\sin^2(x/2)/x^2$ donne `0.5`. Pour $x^2+10^8x+1=0$: la petite racine naïve vaut $-7.45\cdot10^{-9}$ (fausse), la formule stable ($q=-(b+\sqrt{b^2-4c})/2$, racines $q$ et $c/q$) donne $-10^{-8}$. Réflexe: avant de coder une formule, chercher les soustractions de quantités proches ($\sqrt{x+1}-\sqrt x = 1/(\sqrt{x+1}+\sqrt x)$ ; `expm1`, `log1p`).

### Sommation

Somme de $10^6$ fois $0.1$ (rejoué):

| Méthode | Résultat | Erreur |
|---|---|---|
| boucle naïve | 100000.00000133288 | $1.3\cdot10^{-6}$ |
| `np.sum` (par paires) | 100000.00000000003 | $2.9\cdot10^{-11}$ |
| Kahan | 100000.0 | 0 |
| `math.fsum` | 100000.0 | référence (somme exacte arrondie une fois) |

La somme naïve croît en $\sqrt N$ (typique), `np.sum` en $\log N$. **Série harmonique en float32**: la somme **stagne** au terme $k=2^{21}=2097152$ à $S=15.4037$ (trouvé en rejouant), car $1/k$ passe sous la moitié de l'espacement autour de $S$; en float64, $S(4\cdot10^6)=15.779$.

> [!example]- Addition non associative et calcul parallèle
> `(0.1+0.2)+0.3 = 0.6000000000000001` mais `0.1+(0.2+0.3) = 0.6`. Un calcul parallèle qui change l'ordre des additions d'une exécution à l'autre peut donner des bits différents: pour une reproductibilité exacte, imposer l'ordre de la réduction.

### Conditionnement

Pour $Ax=b$: $\dfrac{\|\delta x\|}{\|x\|} \lesssim \kappa(A)\dfrac{\|\delta b\|}{\|b\|}$. Matrice de Hilbert $H_{ij}=1/(i+j-1)$, résolution de $Hx=H\mathbf 1$ (rejoué):

| $n$ | $\kappa(H)$ | erreur relative |
|---|---|---|
| 4 | $1.55\cdot10^{4}$ | $\sim10^{-14}$ |
| 8 | $1.53\cdot10^{10}$ | $\sim10^{-8}$ |
| 12 | $\sim1.7\cdot10^{16}$ | $10^{-1}$ à $0.3$ (dépend de la LAPACK) |
| 13 | $\gtrsim10^{18}$ (valeur affichée peu fiable) | $>1$ |

La borne $\kappa\,u$ est pessimiste. Au-delà de $\kappa\sim10^{16}$, `np.linalg.cond` n'est plus fiable (non monotone: la valeur affichée pour $n=14$ est plus petite que pour $n=13$). **Ne jamais** écrire `inv(A) @ b`: `solve(A, b)` est plus rapide et plus précis; vérifier le résidu `norm(A@x-b)`.

### Trois erreurs et la stabilité

| Erreur | Origine | Exemple |
|---|---|---|
| modèle | physique omise | conduction pure |
| méthode (troncature) | $\partial_{xx}\to$ différence finie | $O(h^2)$ |
| arrondi | précision finie | $\sim10^{-16}$ par opération |

Un schéma est **stable** si ces erreurs ne s'amplifient pas d'un pas à l'autre; un schéma instable est catastrophique même en arithmétique exacte. Exemple minimal: Euler explicite pour $y'=-100y$: facteur $1-100h$ par pas, stable ssi $|1-100h|\le1 \iff h\le0.02$. À $h=0.1$ (facteur $-9$) $y(1)=3.5\cdot10^{9}$ au lieu de $3.7\cdot10^{-44}$; à $h=0.01$ (facteur 0) on obtient $0$ « par hasard ». Version PDE dans [[Calcul 02 Equation de la chaleur et schemas]].

## 2. Python et méthode de travail

- **Trois étages d'optimisation**: bon algorithme → vectoriser (NumPy/SciPy/pandas) → compiler le goulot (C++, Julia, Numba). On ne monte d'un étage que si la **mesure** le justifie (voir [[Calcul 03 Julia C++ et performance]]).
- Mesures: un `float` Python occupe 24 octets (8 dans un tableau NumPy); une liste de $10^6$ floats ≈ 32 Mo contre 8 Mo.
- Pièges: `b = a` ne copie pas; argument par défaut mutable (`def f(x, l=[])`: la liste est créée **une fois**; corriger par `l=None`); `-7 // 2 = -4` (arrondi vers $-\infty$); `except: pass` interdit.
- `timeit` pour comparer deux écritures (une seule mesure sur machine partagée ne conclut rien: liste intermédiaire et générateur donnaient 6,4/8,4 ms puis 8,8/8,9 ms), `cProfile` (colonne `cumtime`) pour localiser.
- Projet: `data/` (brut, jamais modifié à la main), `src/`, `scripts/`, `tests/`, `outputs/` (ignoré par Git), `requirements.txt`, `run_all.sh`. Environnement: `python3 -m venv venv`, `pip freeze > requirements.txt` (voir [[Dev 01 Bash et Git]]).
- **Tests d'oracle** (`unittest`): solution exacte, invariants (principe du maximum, bords nuls), ordre de convergence, cas d'instabilité garantie, accord entre implémentations.
- **Reproductibilité**: `rng = np.random.default_rng(42)` (passer le générateur en argument), versions figées, tout régénérable d'une commande, validation sur données simulées de vérité connue.

## 3. NumPy

`ndarray` = bloc de mémoire contigu + `dtype` + (`shape`, `strides`). `a = arange(12).reshape(3,4)`: `strides=(32,8)`, `a.T.strides=(8,32)` (même mémoire).

| Expression | Résultat |
|---|---|
| `a[:,1]`, `a[1:3]`, `a.T` | **vue** (partage la mémoire: `np.shares_memory` vrai) |
| `a[[0,2],1]`, `a[a>0]` | **copie** (testé: faux) |
| `reshape`, `ravel` | vue **si possible**, sinon copie |

**Broadcasting**: alignement des formes par la droite; dimensions compatibles si égales ou si l'une vaut 1. Piège: `(n,1) - (n,)` donne `(n,n)`, pas un vecteur: vérifier `.shape`. Distances: `np.sqrt(((P[:,None,:]-P[None,:,:])**2).sum(-1))` (le tableau intermédiaire $(1000,1000,3)$ pèse 24 Mo; `scipy.spatial.distance.cdist` l'évite).

**Vectoriser**: boucle Python $10^6$ itérations ≈ 40–90 ms contre 0,4 ms pour `np.dot(x,x)` (×100). On ne vectorise pas ce qui dépend du résultat précédent (récurrence, Euler): boucle sur le temps, opérations vectorisées sur l'espace. **Mémoire**: ordre C (lignes contiguës); sommer 4000 lignes ≈ 20 ms contre 73 ms pour 4000 colonnes (×3,6); mais `M.sum(axis=0)` et `axis=1` coûtent pareil (NumPy réordonne).

`axis=0` « écrase les lignes » (une valeur par colonne). Algèbre: `solve`, `eigh` (symétrique), `A @ B` (≠ `A*B`).

### Monte-Carlo (mini-projet)

$\hat\pi = 4\hat p$ avec $p=\pi/4$: écart-type $4\sqrt{p(1-p)/N}\approx1.642/\sqrt N$ (calculé: 1.6422). Il faut 100 fois plus de points pour 10 fois moins d'erreur; pente log-log mesurée $-0.507$. Intérêt réel: la vitesse $N^{-1/2}$ **ne dépend pas de la dimension** (intégrales en grande dimension), pas pour $\pi$ en 2D. Marche aléatoire de pas unité en 2D: $\langle r^2\rangle = t$, soit $D = 1/4$ via $\langle r^2\rangle = 4Dt$; mesuré $D=0.2514$, écart-type de $x$ à $t=1000$: $22.34$ contre $\sqrt{500}=22.36$. La densité des marcheurs obéit à $\partial_t\rho = D\Delta\rho$: c'est l'équation de la chaleur ([[Calcul 02 Equation de la chaleur et schemas]], [[Maths 09 Physique statistique et dictionnaire]]).

## 4. SciPy et SymPy

| Besoin | Outil | Résultat rejoué |
|---|---|---|
| intégrale | `quad` (QUADPACK, donne une erreur estimée), `simpson` | $\int e^{-x^2}=\sqrt\pi$ à 12 chiffres |
| tabulé | trapèzes vs Simpson, 11 pts, $\int_0^\pi\sin$ | 1.98352 vs 2.00011 (erreur ÷150) |
| racine | `root_scalar(method="brentq")` | $\cos x=x$: 0.739085133215 |
| minimum | `minimize(method="BFGS")` | Rosenbrock en (1,1) |
| ajustement | `curve_fit` (+ `pcov`), `least_squares` | paramètres à moins de ~2σ |
| EDO | `solve_ivp`: RK45, DOP853 (non raide), LSODA (auto), Radau/BDF (raide) | voir ci-dessous |

Simpson est d'ordre 4: $\int_0^1\sin(x^2)\,dx = 0.310268301723$; erreurs pour 5, 11, 21 points: $3.2\cdot10^{-4}$, $8.07\cdot10^{-6}$, $5.02\cdot10^{-7}$ (pas ÷5, erreur ÷645 ≈ $5^4=625$).

> [!tip] La tolérance n'est pas l'erreur
> Lotka–Volterra sur $[0,30]$, `rtol=1e-8`: l'erreur **globale** est $\sim10^{-6}$ (RK45 $1.3\cdot10^{-6}$, DOP853 $1.1\cdot10^{-6}$, LSODA $7.2\cdot10^{-6}$, Radau $4.3\cdot10^{-8}$), car l'erreur locale par pas s'accumule. Pour une erreur globale visée, prendre la tolérance 2–3 ordres plus serrée et **vérifier en la resserrant**. Radau (implicite) coûte 35× LSODA sur ce problème non raide. Optimisation: bon point de départ, échelles comparables, gradient fourni si possible, **tester `res.success`**.

**Ajustement de paramètres (LV)**: paramétrer en $\log p$ (positivité), résidus sur les logarithmes (bruit multiplicatif), départ volontairement faux; $\mathrm{Cov}\approx\hat\sigma^2(J^\top J)^{-1}$. Résultat: les 4 paramètres retrouvés à 0.6–0.9σ (1.2–1.8 %); corrélations fortes (jusqu'à $-0.98$ entre $a$ et $c$, $d$).

**SymPy** « démontre au lieu de constater »: la solution exacte vérifie l'EDP, développement de Taylor de la différence centrée ($f''+\tfrac{h^2}{12}f^{(4)}+\tfrac{h^4}{360}f^{(6)}+\dots$), facteurs d'amplification de von Neumann ([[Calcul 02 Equation de la chaleur et schemas]]), `lambdify` pour revenir au numérique.

## 5. pandas

Un `DataFrame` = colonnes typées + index; opérations **par colonnes**, pas de boucle sur les lignes. Gestes: `read_csv(na_values=[…], parse_dates=[…])`, `loc` (étiquette) / `iloc` (position), filtres avec parenthèses `(c1)&(c2)`, `groupby().agg(nom=(col,"mean"))`, `resample("1h").mean()`, `rolling("3h")`, `pivot_table`, `merge(how="left")` (équivalents SQL: [[Dev 03 SQL]]).

pandas 3: chaînes en dtype `str`, copy-on-write (une sous-sélection est toujours une copie: plus de `SettingWithCopyWarning`), fréquence `"h"` (et non `"H"`). **NaN**: `pd.Series([1,nan,3]).sum()=4`, `np.sum` donne `nan`: toujours écrire `skipna=`.

### Pipeline de nettoyage (campagne de capteurs simulée, vérité connue)

Défauts injectés: manquants (`n/a`, `-999`), 40 doublons, trou de 6 h sur B, 8 pics de ±15–25 °C, dérive de C de 0.05 °C/jour, décalages. Diagnostic d'abord: 12 964 lignes $=3\times4320+40-36$. Les statistiques brutes mentent (max 37.9 °C, min $-8.3$ °C alors que le cycle va de 14.7 à 24.7 °C).

- **Détection**: un seuil global (5σ robuste) retrouvait 8/8 anomalies mais signalait 710 points (702 faux positifs): le **rappel seul ne suffit pas**. Correction: **filtre de Hampel** (médiane et MAD de la fenêtre locale, $\hat\sigma=1.4826\,\mathrm{MAD}$): fenêtre 15, seuil 6 → 8/8 et 2 faux positifs sur ~13 000 points.
- **Trous**: `interpolate(limit=3)` remplit les **3 premières valeurs de chaque trou**, même de 6 h (invente la moitié du trou). Correct: interpoler partout (`limit_area="inside"`), puis remettre à `NaN` tout point appartenant à un trou plus long que le maximum toléré (longueur par `groupby((m != m.shift()).cumsum())`).
- **Moyenne de colonnes**: `T[["A","B"]].mean(axis=1)` ignore les `NaN`: pendant le trou de B on obtient A seul. Utiliser `skipna=False`.
- Résultat: dérive de C retrouvée $0.0499\pm0.0007$ °C/jour (vérité 0.05), décalage $-0.35$ °C (vérité $-0.2-0.15$), $R^2=0.967$.

### Trace GPS

Distance vraie 13.942 km; brute 19.411 km (+39 %, vitesse max 205 km/h), sans sauts (> 150 km/h) 16.289 km, lissée (médiane + moyenne) 14.154 km (+1.5 %). Le bruit **fabrique de la distance**: 60 points immobiles avec 5 m de bruit donnent 477 m de déplacement fantôme (la longueur d'un chemin bruité est biaisée par $E|\delta|>0$). Vitesse avec le vrai $\Delta t$ de chaque segment. Haversine vectorisée: $2R\arcsin\sqrt{a}$, $R=6371$ km.

## 6. Statistiques appliquées (simulation avec vérité connue)

| Expérience | Résultat | Vérifié |
|---|---|---|
| régression (n=25): `polyfit`, `linregress`, `lstsq+cov` | pente $0.80576\pm0.04474$; $\mathrm{Cov}(\hat\beta)=\hat\sigma^2(X^\top X)^{-1}$ | IC Student (ddl 23): $\pm t_{0.975}\cdot0.04474=\pm0.0926$ ✓ |
| bootstrap (5000) | écart-type 0.0445, IC [0.721, 0.897] | — |
| couverture IC 95 % | Student 95.3 % (3000 sim.); bootstrap percentile 91.8 % (400 sim.) | écart-type de la fréquence: $\sqrt{.95\cdot.05/400}\approx1.1$ pt: 91.8 % est à ~3 σ, **sous-couverture réelle** à $n=25$ |
| 2 groupes, $n=15$, $d=0.8$ | Welch $p=0.62$; puissance 57 % | puissance exacte (t non central): **56.2 %** ✓ |
| puissance, $d=0.5$ | $n=15$: 0.262; 30: 0.478; 50: 0.697; **64: 0.801**; 80: 0.882 | ✓ (t non central) |
| 20 tests sur du bruit | $\ge1$ découverte: $1-0.95^{20}=64.2$ % (mesuré 64.0 %); Holm: 4.3 % | ✓ |

Messages: « non significatif » ≠ « pas d'effet » (taille d'effet avec son IC: $d=0.18$, IC $[-0.55,1.00]$); calculer la **puissance avant** l'expérience; corriger les comparaisons multiples (Bonferroni, Holm, FDR); décider des tests avant de regarder les données.

## 7. Visualisation

Un graphique est un argument. Ordre de précision de lecture (Cleveland–McGill): position sur échelle commune > longueur > angle > surface > couleur. Matplotlib: **interface objet** `fig, ax = plt.subplots(...)`, `constrained_layout=True`, sortie vectorielle (`savefig("f.pdf")`, `pdf.fonttype=42` pour les éditeurs).

| Question | Graphique |
|---|---|
| évolution | courbe + `fill_between`/`errorbar` |
| relation entre 2 grandeurs | nuage + droite ajustée |
| répartition | histogramme + densité |
| comparer des groupes | boîtes **+ points individuels** |
| catégories | barres, **origine à zéro**, avec incertitude |
| grille 2D | `imshow`/`contourf`/`pcolormesh` + barre de couleur |
| beaucoup de corrélations | matrice, échelle divergente centrée sur 0 |

Couleurs: séquentielle `viridis`/`magma`/`cividis` (luminance monotone), divergente `RdBu_r`/`coolwarm` avec `vmin=-v, vmax=+v`, qualitative Okabe–Ito. `jet` est **non monotone en luminance** (montée jusqu'au jaune puis redescente): fausses frontières, illisible en gris/daltonisme. Liste de contrôle: axes + unités, titre = message, axe des barres à 0, incertitudes visibles, pas de 3D décorative, même échelle (`sharey=True`), lisible en noir et blanc. Un style commun dans un seul module (`rcParams`); animation `FuncAnimation` + `PillowWriter` (GIF).

## Voir aussi

- [[Calcul 02 Equation de la chaleur et schemas]], [[Calcul 03 Julia C++ et performance]]
- [[Dev 01 Bash et Git]] (venv, reproductibilité), [[Dev 03 SQL]] (pendant SQL de pandas)
- [[IA 02 Optimisation et regression]], [[Maths 01 Algebre lineaire et Hilbert]]
- [[00 Index]]

> [!warning]- Erreurs corrigées dans les sources
> 1. **Glossaire: « epsilon machine = plus petit $\varepsilon$ tel que $1+\varepsilon\neq1$ »**: faux au facteur 2. $2^{-52}$ est l'**espacement** de 1 au flottant suivant; en arrondi au plus proche, $1+1.1\cdot10^{-16}$ s'arrondit à 1 (égalité, pair) et $1+1.2\cdot10^{-16}\ne1$ (testé): le plus petit $\varepsilon$ effectif est $\approx2^{-53}(1+)$.
> 2. **« $2^{-52}$ est la précision relative maximale d'une opération élémentaire »**: la borne est $u=2^{-53}\approx1.1\cdot10^{-16}$ (arrondi au plus proche). Idem « l'erreur relative est constante » (§2.1): elle est **bornée** par $u$ et varie d'un facteur 2 dans chaque binade (cf. la colonne « erreur relative max » de la source: 1.1 à 2.2·10⁻¹⁶ pour l'**espacement** relatif).
> 3. **Aide-mémoire: « `np.arange(a,b,h)`, `np.linspace(a,b,n)` … bornes incluses »**: seul `linspace` inclut $b$; `arange` exclut $b$ (testé: `arange(0,1,.25)` s'arrête à 0.75) et accumule les erreurs de pas flottants.
> 4. **Aide-mémoire: « `reshape`, `.T`, `ravel` … (vues) »**: `reshape` et `ravel` ne renvoient une vue que si la disposition mémoire le permet; sinon copie silencieuse.
> 5. **Lotka–Volterra: « paramètres partiellement non identifiables… chaque paramètre est moins bien déterminé que ne le suggère l'écart-type seul »**: faux. L'écart-type marginal $\sqrt{\mathrm{Cov}_{ii}}$ **tient déjà compte** des corrélations; une forte corrélation signifie que l'incertitude est grande le long d'une direction (ellipsoïde allongé) et que l'**erreur sur une combinaison** ou la prédiction ne se déduit pas des écarts-types seuls. « Non identifiable » exigerait une matrice $J^\top J$ singulière, ce qui n'est pas le cas ici (écarts relatifs de 1.2–1.8 %).
> 6. **« Un bon ajustement a des paramètres à moins de ∼2σ de la vérité »**: pour un paramètre, 4.6 % des cas dépassent 2σ même si tout est correct; sur 4 paramètres, 17 % des ajustements ont au moins un écart > 2σ. À formuler comme test de plausibilité, pas comme critère de validité.
> 7. **Hilbert $n=12$**: la source donne une erreur de 0.13 (13 %); rejoué avec une autre LAPACK: 0.33, et $\kappa=1.8\cdot10^{16}$ au lieu de $1.64\cdot10^{16}$. Au-delà de $\kappa\sim10^{16}$ les valeurs dépendent de la bibliothèque: ne retenir que l'ordre de grandeur (« chiffres perdus »).
> 8. **IC bootstrap « un peu optimiste (c'est normal) » à 91.8 %** avec 400 simulations: l'incertitude de la mesure (≈ ±1.1 pt) rend l'écart à 95 % réellement significatif; le diagnostic « percentile bootstrap sous-couvre à petit $n$ » est correct, la formulation « normal » masque qu'on peut l'améliorer (bootstrap-t, BCa).
> 9. **Instabilité à $r=0.6$ (détail dans la note suivante)**: pic $10^{40}$ annoncé; rejoué avec la même perturbation: $1.7\cdot10^{39}$ (même ordre; le préfacteur dépend de la projection du bruit sur le mode le plus instable).
> 10. Vérifiés tels quels: tous les chiffres du TD2 (associativité, $\sqrt{x+1}-\sqrt x$ avec 18 % d'erreur de la forme directe, `expm1`), Kahan/`fsum`/`np.sum`, stagnation float32 en $k=2^{21}$, erreurs de Simpson, puissances du test $t$, 64.2 % de fausses découvertes. Non rejoués faute des données/fichiers: toute la partie capteurs/GPS (chiffres repris de la sortie fournie).
