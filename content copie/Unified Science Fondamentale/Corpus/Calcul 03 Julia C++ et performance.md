---
title: Calcul 03 Julia C++ et performance
tags: [calcul, julia, cpp, performance, amdahl, ctypes, makefile, reproductibilite]
---

# Julia, C++ et performance

> [!abstract] En bref
> Quand le code vectorisé ne suffit pas: Julia (JIT, dispatch multiple, **type-stabilité**), C++ (compilation, RAII, comportement indéfini, cache, sanitizers), appel de C++ depuis Python par `ctypes`, loi d'Amdahl, `make` pour un pipeline reproductible. Doctrine: **juste → assez rapide ? → profiler → algorithme → vectoriser/bibliothèque → compiler → paralléliser en dernier**. Chiffres de performance: mesurés par la source sur une machine virtuelle 1 cœur très bruitée (±10–20 %): seuls les **ordres de grandeur et rapports** comptent. Le code Julia **n'a jamais été exécuté** (ni par la source, ni ici: Julia absent); le C++ et `ctypes` ont été recompilés et rejoués ici (g++, `-Wall -Wextra -Wpedantic`).

Contexte: [[Calcul 01 Flottants et Python scientifique]] (flottants, NumPy, profilage), [[Calcul 02 Equation de la chaleur et schemas]] (le noyau que l'on porte). Outils: [[Dev 01 Bash et Git]] (cron, hooks, CI).

## 1. Julia

Julia compile à la volée (JIT, LLVM) une version **spécialisée par les types** de chaque fonction au premier appel: pas de réécriture dans un second langage, mais une latence au premier appel (ne jamais chronométrer le 1er appel; répéter, `@btime f($x)` avec BenchmarkTools).

| Idée | Python | Julia |
|---|---|---|
| 1er / dernier élément | `a[0]`, `a[-1]` | `a[1]`, `a[end]` (indices **à partir de 1**) |
| tranche | `a[1:3]` (exclut 3) | `a[2:3]` (**inclut** la borne haute) |
| appliquer à chaque élément | `np.sin(v)` | `sin.(v)` (broadcast par le point) |
| produit matriciel / élément | `A @ B` / `A * B` | `A * B` / `A .* B` |
| résoudre $Ax=b$ | `np.linalg.solve(A,b)` | `A \ b` |
| division entière, puissance | `7 // 2`, `x ** 2` | `7 ÷ 2` ou `div(7,2)`, `x ^ 2` |
| concaténer des chaînes | `"a" + "b"` | `"a" * "b"` |
| chronométrer | `timeit` | `@time`, `@elapsed` |

Grille à 101 points: $x=0.25$ est l'élément n° **26**, $x=0.5$ le n° **51**. Matrices **stockées par colonnes** (comme Fortran/MATLAB; l'inverse de NumPy/C++): dans une double boucle, l'indice **interne** doit être le premier (`for j … for i … A[i,j]`).

**Dispatch multiple**: une fonction est un nom portant plusieurs méthodes choisies selon les types de **tous** les arguments (`carre(x::Number)`, `carre(s::AbstractString) = s*s`); on étend un opérateur par `Base.:+(a::Point, b::Point)`. `struct` = type immuable.

**Règles de performance**: (1) fonctions **type-stables** (le type du résultat se déduit de ceux des arguments; une variable ne change pas de type: `s = 0.0`, pas `s = 0` suivi de `s += 0.5`; `@code_warntype` repère les `Union`); (2) le code qui compte est dans des fonctions, les globales non constantes sont lentes (`const`); (3) pré-allouer hors des boucles; `@inbounds` seulement une fois le code validé. Paquets: `] activate .`, `] add …`, `] instantiate` (`Project.toml` + `Manifest.toml` ≈ `requirements.txt` figé).

> [!example]- Schémas de la chaleur en Julia (non exécutés; valeurs attendues)
> ```julia
> function explicite!(u::Vector{Float64}, unew::Vector{Float64}, r::Float64, nsteps::Integer)
>     n = length(u)
>     for _ in 1:nsteps
>         @inbounds for i in 2:n-1
>             unew[i] = u[i] + r*(u[i+1] - 2.0*u[i] + u[i-1])
>         end
>         u, unew = unew, u            # échange de RÉFÉRENCES
>     end
>     return u                          # à utiliser: ce n'est pas forcément l'argument d'entrée
> end
> function implicite(u0, r, nsteps)     # Tridiagonal + lu: factorisation UNE fois, O(N)
>     m = length(u0)-2
>     F = lu(Tridiagonal(fill(-r,m-1), fill(1.0+2r,m), fill(-r,m-1)))
>     u = copy(u0)
>     for _ in 1:nsteps; u[2:end-1] = F \ u[2:end-1]; end
>     return u
> end
> ```
> Valeurs que tout programme correct doit reproduire (calculées ici en Python **et** C++): `ue[26]=0.263514285979`, `ue[51]=0.372665477110` (explicite $r=0.4$, 2500 pas); `ui[26]=0.264843813840`, `ui[51]=0.374545713443` (implicite $r=10$, 100 pas); erreurs max $4.236\cdot10^{-5}$ et $1.838\cdot10^{-3}$. En cas d'écart à la 12e décimale: chercher un décalage d'indice (0 contre 1). Le test d'instabilité `r=0.6` doit dépasser $10^3$.

**Parallélisme**: `julia -t 4`, `Threads.@threads`, **un générateur par fil** (`Xoshiro(graine + t)`), chaque fil écrit dans sa case (`comptes[t]`) pour éviter la course critique. Les décimales de $\pi$ diffèrent d'un langage à l'autre (Xoshiro, mt19937_64, PCG64): seul l'ordre de grandeur de l'erreur ($1.64/\sqrt N\approx3.7\cdot10^{-4}$ pour $N=2\cdot10^7$) est comparable. Appel de C: `ccall((:f, "./lib.so"), Cint, (Ptr{Cdouble}, Cint, Cdouble, Clong), u, length(u), 0.4, 2500)`.

## 2. C++

Chaîne: préprocesseur (`#include`) → compilateur (optimise) → éditeur de liens. `g++ -std=c++20 -O2 -Wall -Wextra -Wpedantic f.cpp -o f`.

| Notion | À retenir |
|---|---|
| passage | `const std::vector<double>&` (aucune copie); par valeur = copie complète |
| `std::vector` | mémoire contiguë, libérée seule; `v[i]` ne vérifie pas les bornes, `v.at(i)` oui |
| **RAII** | ressource acquise au constructeur, libérée au destructeur: pas de `delete` manuel |
| `size_t` | **non signé**: `for (size_t i=n-1; i>=0; --i)` ne s'arrête jamais |
| templates / lambdas | code générique inliné (`rk4_pas<N>(F&& f, …)`), sans appel indirect |
| **UB** (comportement indéfini) | lecture hors tableau, débordement d'entier **signé**, déréférencement nul: « tout peut arriver, y compris que ça marche » |

Flottants: mêmes résultats que Python (même matériel, même IEEE 754): $0.1+0.2$, somme naïve `100000.00000133288`, série harmonique float `15.403683`. `long double` (80 bits) ramène l'erreur de $1.3\cdot10^{-6}$ à $8.7\cdot10^{-10}$ (÷1500), pas à 0.

**RK4 générique** (Lotka–Volterra, $t=10$, référence DOP853 $x=8.006579917321$, $y=11.416191414574$): erreur $1.35\cdot10^{-4}$ ($h=0.1$) puis rapports d'erreurs $15.9$, $15.9$, $16.0$, $16.0$ en divisant $h$ par 2 (retrouvé ici avec un RK4 Python: 15.89, 15.94, 15.97, 15.99) = ordre 4 ($2^4=16$). Accord à $2\cdot10^{-9}$ entre RK4 à pas fixe et Dormand–Prince adaptatif = validation croisée par des algorithmes différents.

### Produit de matrices: cache, optimisation, bibliothèque

Trois boucles ($N=400$, 1 cœur, $2N^3=1.28\cdot10^8$ flop):

| | `-O0` | `-O2` | `-O3 -march=native` |
|---|---|---|---|
| i-j-k | 835 ms | 83.5 ms | 90.4 ms |
| i-k-j | 766 ms | 36.8 ms | 20.8 ms |
| blocs (64) | 882 ms | 44.7 ms | 14.0 ms |

Enseignements: (1) `-O0`→`-O2` = facteur 10–20: **ne jamais mesurer sans optimisation**; (2) à `-O0` l'ordre des boucles ne compte pas (le code est trop lent pour que la mémoire soit le goulot); (3) i-j-k lit `B(k,j)` avec un saut de $N\cdot8=3200$ octets: défauts de cache; i-k-j lit en séquence; (4) le compilateur ne répare pas tout (i-j-k n'accélère pas en `-O3`; `-ffast-math` aide mais i-k-j reste 3× plus rapide); (5) les blocs ne gagnent pas toujours (perdent à `-O2`, gagnent à `-O3 -march=native`): **mesurer**; (6) à `-O3 -march=native` les écarts entre produits valent $1.8\cdot10^{-14}$ au lieu de 0: le compilateur fusionne multiplication-addition (**FMA**) et arrondit différemment: même code, mêmes données, **bits différents**.

> [!tip] La leçon du chapitre
> `NumPy`/BLAS fait ce produit en 2.5–3.1 ms (≈ 42–51 GFLOP/s) contre 14 ms (9 GFLOP/s) pour le meilleur C++ écrit à la main et 37–84 ms pour du C++ ordinaire: la bibliothèque est **5 à 35 fois plus rapide** (blocage multi-niveaux, SIMD, déroulage). Pour l'algèbre linéaire on appelle BLAS/LAPACK (NumPy, Eigen, Armadillo); on écrit du C++ pour les noyaux qu'aucune bibliothèque ne fournit.

### Noyau de la chaleur en C++

Explicite avec **deux tampons échangés** (`u.swap(nouveau)`, $O(1)$, aucune allocation dans la boucle); implicite par **algorithme de Thomas** avec coefficients `cp`, `inv` calculés avant la boucle en temps (ils ne dépendent que de $r$). Résultats identiques à Python: écart $1.2\cdot10^{-16}$ (explicite), $4\cdot10^{-14}$ (implicite: LU vs Thomas). Débit: 501 points × 6250 pas = $3.1\cdot10^6$ mises à jour en 3.1 ms ≈ $10^9$ mises à jour/s.

### Parallélisme et erreurs mémoire

- `std::mt19937_64` n'est pas sûr en accès concurrent: **un générateur par fil**, graines distinctes, une case de résultat par fil, puis somme (ou `reduction(+:…)` d'OpenMP). Le résultat dépend du nombre de fils (flux différents) mais pas de l'ordonnancement.
- Un programme parallèle au résultat correct n'est pas forcément correct: deux fils faisant `++compteur` sans protection donnent 2 000 000 à chaque exécution sur 1 cœur; **ThreadSanitizer** (`-fsanitize=thread`) signale immédiatement la course; `std::atomic<int>` corrige. Aucune accélération n'est mesurable sur la machine à un cœur (415 ms pour séquentiel, `std::thread`, OpenMP): la source ne prétend rien.
- `for (i = 0; i <= v.size(); ++i)` lit `v[10]` hors tableau et affiche quand même `somme = 10`; **AddressSanitizer** (`-fsanitize=address,undefined`) donne `heap-buffer-overflow … 0 bytes after 80-byte region`, avec ligne source. Les sanitizers ralentissent de 2 à 20×: développement uniquement.

### Makefile

```make
CXXFLAGS := -std=c++20 -Wall -Wextra -Wpedantic -O2
%: %.cpp                         # règle générique: $@ = cible, $< = 1re dépendance
	$(CXX) $(CXXFLAGS) $< -o $@
libchaleur.so: chaleur_lib.cpp chaleur.hpp
	$(CXX) $(CXXFLAGS) -shared -fPIC $< -o $@
.PHONY: all test clean
```

`make` compare les dates et ne refait que le périmé. Recette précédée d'une **tabulation**. Cibles utiles: `test`, `asan`, `tsan`, `bench_opt`, `clean`.

## 3. Python ↔ C++ par `ctypes`

Recette en quatre étapes (testée ici):

1. **Interface C**: `extern "C" { int chaleur_explicite_c(double* u, int n, double r, long nsteps); }` (le *name mangling* C++ rend les noms illisibles; types C seulement; code de retour 0/−1 au lieu d'exceptions).
2. `g++ -O2 -std=c++20 -shared -fPIC chaleur_lib.cpp -o libchaleur.so`.
3. **Déclarer les types**: `f.argtypes = [np.ctypeslib.ndpointer(np.float64, ndim=1, flags="C_CONTIGUOUS"), c_int, c_double, c_long]`, `f.restype = c_int`.
4. Appeler en tableau `copy()` (la fonction C modifie **en place**), tester le code de retour, lever une exception Python.

Rejoué ici: écart Python/C++ **0.0** à 2500 pas; `n=2` → `-1`; un tableau `float32` ou non contigu (`u[::2]`) est refusé **avant** l'appel (`ArgumentError`).

> [!warning] `argtypes` mal déclaré: l'erreur silencieuse
> Déclarer `c_float` au lieu de `c_double` pour `r`: **aucune exception**, `rc=0`, mais un `r` altéré et un résultat faux (écart $7.8\cdot10^{-8}$ avec Python, soit un « presque juste » indétectable). C'est pire qu'une exception. De même `restype` par défaut = `c_int`: un pointeur ou un entier 64 bits renvoyé est tronqué. Cinq pièges: type `long` (64 bits sous Linux, 32 sous Windows), contiguïté/`dtype`, **propriété de la mémoire** (Python alloue, C++ écrit en place: le plus sûr), exceptions qui ne doivent jamais traverser, durée de vie d'un pointeur conservé.

**Mesures** (chaleur 1D explicite, Python pur / NumPy / C++ via `ctypes`, copies comprises):

| Configuration | Python pur | NumPy | C++ | C++/NumPy |
|---|---|---|---|---|
| 201 pts, 1000 pas | 48.7 ms | 4.0 ms | 0.20 ms | 19.6× |
| 501 pts, 6250 pas | 865.8 ms | 28.1 ms | 3.55 ms | 7.9× (Python pur: ×244) |
| 20 001 pts, 1000 pas | – | 49.2 ms | 18.0 ms | 2.7× |
| 200 001 pts, 100 pas | – | 157.6 ms | 22.1 ms | 7.1× |

Motif stable, valeurs non: une seconde exécution a donné 20.8×, 6.7×, 1.7×, 7.1×. Hypothèses de la source (non profilées): coût fixe de $\sim1\,\mu$s par opération NumPy à petite taille; plusieurs passes mémoire et temporaires à grande taille. **Coût d'un appel**: 20 000 appels sur 11 points = 142 ms ≈ 7 µs/appel (4.4 µs à la 2e exécution): faire entrer la **boucle** dans le C++ (un appel, 2500 pas), pas des milliers de micro-appels.

## 4. Loi d'Amdahl

Si une fraction $p$ du temps est accélérée d'un facteur $n$ (cœurs ou réécriture), l'accélération globale est
$$S(n)=\frac1{(1-p)+p/n},\qquad S(\infty)=\frac1{1-p}.$$

| $p$ | $S(4)$ | $S(16)$ | $S(\infty)$ |
|---|---|---|---|
| 0.5 | 1.60 | 1.88 | 2 |
| 0.9 | 3.08 | 6.40 | 10 |
| 0.99 | 3.88 | 13.91 | 100 |

(Recalculé.) Si 10 % du temps est incompressible, aucun nombre de cœurs ne dépasse ×10. Conséquence: **profiler avant d'optimiser**; si 90 % du temps d'un pipeline est la lecture d'un fichier, réécrire le calcul en C++ ne fait gagner au mieux que 10 % du temps total; réécrire une étape à 5 % ne rapporte presque rien.

> [!info]- Limites du modèle
> Amdahl suppose une charge **fixe** (forte mise à l'échelle) et néglige les coûts de communication/synchronisation et la saturation de la bande passante mémoire (les mesures $20\cdot10^6$ mises à jour montrent un écart NumPy/C++ qui se « rouvre » à grande taille). Quand la taille du problème croît avec le nombre de cœurs, la loi de Gustafson, $S(n)=n-(1-p)(n-1)$, est plus pertinente. Pour une réécriture (et non un parallélisme), $n$ est le facteur d'accélération du noyau réécrit.

**Méthode de décision**: 1 le résultat est-il juste (oracles)? 2 est-ce assez rapide pour l'usage? sinon **stop**; 3 profiler; 4 meilleur algorithme/structures; 5 vectoriser, appeler BLAS/SciPy; 6 compiler le noyau (C++, Julia, Numba); 7 paralléliser **en dernier**. Un rapport 8× entre NumPy et C++ coûte beaucoup d'effort pour un gain parfois inutile: « mesure, puis choisis ».

## 5. Pipeline reproductible et automatisé

Graphe de dépendances: `gen_capteurs.py → capteurs.csv → 06_analyse_capteurs.py → (csv horaire, figure, .txt) → 13_rapport_auto.py + rapport.tex → rapport.pdf`. `make` lit ce graphe et refait uniquement le périmé.

- **Fichier témoin**: une règle `a b c: deps` est lue par GNU Make comme **trois** règles (le script tournerait trois fois); on choisit un fichier de fin d'étape (`06_analyse_capteurs.txt`). Les cibles groupées `&:` exigent GNU Make ≥ 4.3 (macOS: 3.81).
- Démonstration (4 scénarios): construction complète (3 étapes); `Nothing to be done`; `touch gen_capteurs.py` → tout l'aval refait; `touch rapport.tex` → seule la dernière étape.
- `make` ne voit que les **fichiers** (dates): une variable d'environnement, un paramètre en ligne de commande ou la version d'une bibliothèque lui échappent → figer `requirements.txt`, mettre les paramètres dans des fichiers versionnés. Il ne compare que les **dates**, pas le contenu: `touch` suffit à déclencher une reconstruction.
- **Un rapport dont les chiffres viennent du calcul**: le script écrit `valeurs.tex` (`\newcommand{\derive}{0.050}`…), le rapport l'`\input`; ainsi aucun chiffre n'est recopié à la main.
- **Preuve de reproductibilité**: graines fixes (`default_rng(graine)`) + versions figées: deux générations de `capteurs.csv` ont la même empreinte sha256 (octet pour octet).
- Quatre piliers: entrées (données ou graine), code versionné, environnement, une commande qui relie le tout.
- Automatiser: `cron` (`30 2 * * * cd $HOME/projet && make rapport >> $HOME/pipeline.log 2>&1`; environnement minimal), hook Git `pre-commit` (`python3 -m unittest …`), GitHub Actions (checkout, setup-python, `pip install -r requirements.txt`, `make test`; `xelatex` doit être installé pour le PDF).

## Voir aussi

- [[Calcul 01 Flottants et Python scientifique]], [[Calcul 02 Equation de la chaleur et schemas]]
- [[Dev 01 Bash et Git]] (cron, hooks, `.gitignore`), [[Dev 02 Web HTML CSS JS Django]] (même doctrine « mesurer d'abord »)
- [[GHD 11 Validation numerique et errata]] (validation croisée d'implémentations)
- [[00 Index]]

> [!warning]- Erreurs corrigées dans les sources
> 1. **« Sans `argtypes`, ctypes devine (tout est « entier » par défaut) et se trompe sans prévenir »**: inexact. Testé: passer un `float` ou un tableau NumPy sans `argtypes` lève `ArgumentError` (« Don't know how to convert parameter »); ce qui est silencieux, c'est (a) la **troncature à 32 bits** d'entiers Python, (b) `restype` par défaut `c_int` qui tronque pointeurs et entiers 64 bits, (c) des `argtypes` **faux mais convertibles** (`c_float` pour un `double`): aucun message, `rc=0`, résultat faux (écart $7.8\cdot10^{-8}$ mesuré).
> 2. **« L'interface ne lève jamais d'exception »** (`chaleur_lib.cpp`): faux tant que `std::vector<double> v(u, u+n)` peut lancer `std::bad_alloc` (puis `std::terminate` à la frontière C). Envelopper le corps dans `try { … } catch (...) { return -2; }`; la déclaration « les exceptions ne traversent jamais » n'est vraie qu'ainsi.
> 3. **Kahan et optimisations**: la source ne le dit pas, mais avec `-ffast-math` le compilateur ré-associe et **supprime la compensation**. Testé, $10^7$ termes `float` de 0.1: `-O2` → Kahan `1000000.0` (naïf `1087937.0`); `-O2 -ffast-math` → Kahan = naïf = `975599.1`. Ne pas compiler en `-ffast-math` du code qui dépend de l'ordre des additions.
> 4. **« Compile toujours avec les avertissements et traite-les comme des erreurs »** mais le Makefile fourni n'a pas `-Werror` et `bench_opt` omet `-Wall`: soit ajouter `-Werror` (au moins en CI), soit retirer la consigne. Et la source n'a pas de suivi des en-têtes pour la règle générique `%: %.cpp` (ajouter `-MMD -MP` et `-include $(wildcard *.d)`). `CXX ?= g++` est sans effet (`CXX` est déjà défini par `make`; une variable d'environnement l'emporte de toute façon).
> 5. **Lecture des arguments** (`03_chaleur.cpp`): `std::atof`/`std::atol` renvoient `0` sur une entrée invalide sans signal: `r=0` (abc) passerait en silence. Préférer `std::strtod`/`strtol` avec vérification de `endptr`.
> 6. **`somme_instable` (Julia)**: présenté comme « empêche le compilateur de produire du code rapide ». Avec les versions récentes de Julia (union splitting), une variable `Union{Int,Float64}` simple coûte nettement moins cher qu'un type abstrait; l'instabilité reste une mauvaise pratique et dégrade fortement dès que le type n'est plus inférable. La source ne donne aucun chiffre Julia (honnête): **non vérifié**.
> 7. **`explicite!` « modifie ses arguments »**: seul l'un des deux tampons contient le résultat, selon la parité de `nsteps`; il faut **utiliser la valeur renvoyée**. Le code appelant de la source le fait; la docstring peut induire en erreur.
> 8. **Amdahl « au mieux que 10 % »**: s'entend en temps économisé; l'accélération maximale est $1/0.9=1.11$. Valable pour une charge fixe (voir encadré Gustafson).
> 9. **Julia non exécuté**: aucune erreur de syntaxe ou de logique détectée **à la lecture** (conventions `Tridiagonal(dl,d,du)`, `readdlm(...; skipstart=1)`, `global` dans la boucle, `Threads.@threads`, indices 26/51), mais cela ne remplace pas l'exécution; comparer à `attendu.txt` / aux valeurs ci-dessus. Le `par_fil = n ÷ nt` ignore le reste de la division (biais négligeable).
> 10. **Rejoués sans écart**: algorithme de Thomas C++ (0.264843813840 / 0.374545713443), accord `ctypes`/Python à 0.0, rapports RK4 (15.9→16.0), tableau d'Amdahl. **Non rejoués** (chiffres de la source): toutes les durées (matrices, ctypes, threads), sorties ThreadSanitizer/AddressSanitizer, pipeline `make` complet et rapport LaTeX.
