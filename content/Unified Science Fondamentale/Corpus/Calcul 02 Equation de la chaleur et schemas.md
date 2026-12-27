---
title: Calcul 02 Equation de la chaleur et schemas
tags: [calcul, edp, chaleur, differences-finies, stabilite, von-neumann, crank-nicolson]
---

# Équation de la chaleur 1D: schémas, stabilité, ordres

> [!abstract] En bref
> Problème modèle $\partial_t u=\alpha\,\partial_{xx}u$ sur $[0,1]$, $u(0,t)=u(1,t)=0$, $u(x,0)=\sin\pi x$, solution exacte $u=\sin(\pi x)e^{-\pi^2\alpha t}$. Trois schémas aux différences finies (explicite, implicite, Crank–Nicolson), un paramètre $r=\alpha\Delta t/\Delta x^2$. Résultats démontrés **et recalculés**: facteurs d'amplification de von Neumann, $r\le\tfrac12$ pour l'explicite, seuil exact $r\le0.5028$ à 20 points intérieurs, ordres mesurés 2 / 1 / 2, cas spécial $r=1/6$ (ordre 4), limite de Crank–Nicolson (oscillations aux grands $r$). Le code de référence est repris en Julia et C++ dans [[Calcul 03 Julia C++ et performance]].

Prérequis: [[Calcul 01 Flottants et Python scientifique]] (stabilité, arrondis). Analyse de Fourier discrète: [[Maths 03 Transformee de Fourier L1 L2]]. Marche aléatoire ↔ diffusion: [[Maths 09 Physique statistique et dictionnaire]]. Spectre du laplacien discret: [[Maths 02 Operateurs et theorie spectrale]].

## 1. Discrétisation

Grille $x_i=i\Delta x$ ($i=0..N$), $t_n=n\Delta t$, $u_i^n\approx u(x_i,t_n)$, $\delta^2u_i=u_{i+1}-2u_i+u_{i-1}$.

| Schéma | Équation | Coût/pas |
|---|---|---|
| **Explicite** (FTCS) | $u_i^{n+1}=u_i^n+r\,\delta^2u_i^n$ | $O(N)$, direct |
| **Implicite** (Euler rétrograde) | $(1+2r)u_i^{n+1}-r(u_{i+1}^{n+1}+u_{i-1}^{n+1})=u_i^n$ | $O(N)$ (tridiagonal) |
| **Crank–Nicolson** | $(1+r)u_i^{n+1}-\tfrac r2(u_{i+1}^{n+1}+u_{i-1}^{n+1})=(1-r)u_i^n+\tfrac r2(u_{i+1}^n+u_{i-1}^n)$ | $O(N)$ (tridiagonal) |

Crank–Nicolson = moyenne explicite/implicite ($\theta=1/2$). Les systèmes tridiagonaux se résolvent en $O(N)$ (`solve_banded`, algorithme de Thomas); la matrice ne dépend que de $r$: **factoriser une fois**, résoudre à chaque pas.

> [!example]- Implémentation de référence (Python, vérifiée)
> ```python
> def explicite(u0, r, n):
>     u = u0.copy()
>     for _ in range(n):   # RHS entièrement évalué avant l'affectation: pas d'effet de bord
>         u[1:-1] = u[1:-1] + r*(u[2:] - 2*u[1:-1] + u[:-2])
>     return u
> def band(m, a, b):       # format « bande » de scipy: sur-diag, diag, sous-diag
>     ab = np.zeros((3, m)); ab[0,1:] = a; ab[1,:] = b; ab[2,:-1] = a; return ab
> def implicite(u0, r, n):
>     u = u0.copy(); ab = band(len(u)-2, -r, 1+2*r)
>     for _ in range(n): u[1:-1] = solve_banded((1,1), ab, u[1:-1])
>     return u
> def crank_nicolson(u0, r, n):
>     u = u0.copy(); ab = band(len(u)-2, -r/2, 1+r)
>     for _ in range(n):
>         rhs = u[1:-1] + 0.5*r*(u[2:] - 2*u[1:-1] + u[:-2])
>         u[1:-1] = solve_banded((1,1), ab, rhs)
>     return u
> ```
> Valeurs de contrôle (101 points, $t=0.1$) **retrouvées** : explicite $r=0.4$, 2500 pas: $u(\tfrac14)=0.263514285979$, $u(\tfrac12)=0.372665477110$, erreur max $4.236\cdot10^{-5}$ ; implicite $r=10$, 100 pas: $0.264843813840$, $0.374545713443$, erreur $1.838\cdot10^{-3}$ ; exacte: $0.263544240255$, $0.372707838853$. Crank–Nicolson $r=10$, 100 pas: erreur $2.7\cdot10^{-5}$ (plus précis que l'explicite avec 25 fois moins de pas).

## 2. Consistance (erreur de troncature)

Taylor: $\dfrac{u(x+h)-2u(x)+u(x-h)}{h^2}=u''+\dfrac{h^2}{12}u^{(4)}+\dfrac{h^4}{360}u^{(6)}+\dots$ (vérifié avec SymPy). Pour l'explicite, avec $u_t=\alpha u_{xx}\Rightarrow u_{tt}=\alpha^2u_{xxxx}$ :

$$\tau=\frac{\Delta t}{2}u_{tt}-\frac{\alpha h^2}{12}u_{xxxx}+\dots=\frac{\alpha h^2}{12}(6r-1)\,u_{xxxx}+O(\Delta t^2,h^4).$$

| Schéma | Ordre en temps | Ordre en espace |
|---|---|---|
| explicite | 1 | 2 |
| implicite | 1 | 2 |
| Crank–Nicolson | 2 | 2 |

Conséquence: l'explicite à $r$ constant a $\Delta t\propto\Delta x^2$ donc erreur $O(\Delta x^2)$; à $r=\tfrac16$ le terme principal s'annule (ordre 4).

## 3. Stabilité de von Neumann

On injecte une onde $u_j^n=g^ne^{i\theta j}$ ($\theta=k\Delta x\in[0,\pi]$); le schéma est stable si $|g(\theta)|\le1$ pour tout $\theta$. Avec $e^{i\theta}-2+e^{-i\theta}=-4\sin^2\tfrac\theta2$, on obtient :

| Schéma | $g(\theta)$ | Condition |
|---|---|---|
| explicite | $1-4r\sin^2\tfrac\theta2$ | $|g|\le1\iff r\le\tfrac12$ |
| implicite | $\dfrac1{1+4r\sin^2\frac\theta2}\in\,]0,1]$ | aucune (inconditionnellement stable) |
| Crank–Nicolson | $\dfrac{1-2r\sin^2\frac\theta2}{1+2r\sin^2\frac\theta2}$, $|g|<1$ | aucune |

> [!success]- Démonstration
> *Explicite*: $g=1+r(e^{i\theta}-2+e^{-i\theta})=1-4rs^2$, $s=\sin\tfrac\theta2\in[0,1]$. $g\le1$ toujours; $g\ge-1\iff4rs^2\le2$, pire cas $\theta=\pi$ ($s=1$): $r\le\tfrac12$.
> *Implicite*: $g(1+2r-2r\cos\theta)=1\Rightarrow g=1/(1+4rs^2)$.
> *CN*: $g\,[(1+r)-r\cos\theta]=(1-r)+r\cos\theta$, soit avec $1-\cos\theta=2s^2$: $g=\dfrac{1-2rs^2}{1+2rs^2}$, de module $<1$ pour $r>0$, $s\neq0$.
> *Pourquoi $\theta=\pi$ est le pire cas*: c'est la fréquence « un point sur deux » (alternance $\pm$), la plus amplifiée; le bruit d'arrondi en contient toujours.

**Lien avec le principe du maximum.** L'explicite s'écrit $u_i^{n+1}=r\,u_{i-1}+(1-2r)u_i+r\,u_{i+1}$: les trois coefficients sont $\ge0$ ssi $r\le\tfrac12$; alors $\min u^n\le u^{n+1}\le\max u^n$ (la chaleur ne crée pas de chaleur) et $\|u^{n+1}\|_\infty\le\|u^n\|_\infty$: c'est la même condition. Pour $r>\tfrac12$ un coefficient est négatif et le mode le plus oscillant croît. L'implicite est à matrice « M » : le principe du maximum vaut pour tout $r$.

> [!info]- Von Neumann sur un domaine à bords de Dirichlet: seuil exact
> Les ondes $e^{i\theta j}$ supposent un domaine périodique. Avec $u=0$ aux bords, les vecteurs propres de $L=\mathrm{tridiag}(1,-2,1)$ ($n$ inconnues intérieures) sont $\sin(k\pi j/(n+1))$, de valeurs propres $\lambda_k=-4\sin^2\frac{k\pi}{2(n+1)}$; l'explicite est $I+rL$ et est stable ssi $\rho(I+rL)\le1\iff r\le\dfrac{2}{4\sin^2\frac{n\pi}{2(n+1)}}=\dfrac1{2\cos^2\frac\pi{2(n+1)}}$. Pour $n=20$: **$r\le0.50281$** (retrouvé); $\rho=0.9888$ à $r=0.5$, $1.3866$ à $r=0.6$ (amplification $1.57\cdot10^{14}$ en 100 pas), $0.9911$ à $r=0.4$ ($0.408$ après 100 pas). Le seuil tend vers $\tfrac12$ par valeurs **supérieures**: $r\le\tfrac12$ est la condition sûre pour **toute** grille.

### Instabilité en direct

Perturbation $10^{-3}$ sur $u_0[50]$, 300 pas, 101 points (rejoué): $r=0.4$: $\max|u|=0.888$; $r=0.5$: $0.862$; $r=0.6$: $1.7\cdot10^{39}$ (explosion). Le taux est $\approx|1-4r\cos^2\frac\pi{2(N)}|\approx1.4$ par pas: $1.4^{300}\approx10^{44}$ fois la composante de bruit sur le mode instable (le préfacteur, donc le pic exact, dépend de cette projection). Une simulation instable **ne plante pas**: elle renvoie des nombres absurdes; pour $r$ à peine $>\tfrac12$ l'explosion peut n'apparaître qu'après des milliers de pas. Garde-fous: vérifier $r$ avant de lancer, tester le principe du maximum.

### Dimension 2

Explicite: $g=1-4r(\sin^2\frac{\theta_x}2+\sin^2\frac{\theta_y}2)$, pire cas $1-8r$ ⇒ $r\le\tfrac14$ (en dimension $d$: $r\le\frac1{2d}$). Implicite 2D: matrice creuse $(n^2\times n^2)$ construite par produits de Kronecker (`sp.kron`), factorisée une fois (`splu`): pour $79^2=6241$ inconnues, $5\cdot6241-4\cdot79=30\,889$ coefficients non nuls sur $3.9\cdot10^{7}$ (recompté). À $r=5$ l'implicite 2D reste stable (l'explicite exploserait).

## 4. Ordre de convergence (mesuré)

Un schéma est d'ordre $p$ si $\mathrm{err}\sim Ch^p$; $p$ = pente log-log, ou $\log_2(e_h/e_{h/2})$. Erreur max à $t=0.1$, grilles à 11, 21, 41, 81, 161 points (**recalculé**):

| Schéma | 11 | 21 | 41 | 81 | 161 | ordre mesuré |
|---|---|---|---|---|---|---|
| Explicite, $r=0.4$ ($\Delta t\propto\Delta x^2$) | $4.3\cdot10^{-3}$ | $1.1\cdot10^{-3}$ | $2.7\cdot10^{-4}$ | $6.6\cdot10^{-5}$ | $1.7\cdot10^{-5}$ | 2.00 |
| Implicite, $\Delta t=\Delta x/2$ | $7.8\cdot10^{-2}$ | $4.2\cdot10^{-2}$ | $2.2\cdot10^{-2}$ | $1.1\cdot10^{-2}$ | $5.6\cdot10^{-3}$ | 0.90 → 0.98 (≈ 1) |
| Crank–Nicolson, $\Delta t=\Delta x/2$ | $4.5\cdot10^{-3}$ | $1.1\cdot10^{-3}$ | $2.8\cdot10^{-4}$ | $6.9\cdot10^{-5}$ | $1.7\cdot10^{-5}$ | 2.00 |

L'implicite est **stable mais limité à l'ordre 1** quand $\Delta t\propto\Delta x$; Crank–Nicolson atteint la précision de l'explicite avec $\Delta t\propto\Delta x$ au lieu de $\Delta x^2$: à 161 points, 6400 pas (explicite, $r=0.4$) contre 32 pas (CN, $\Delta t=\Delta x/2$), soit 200 fois moins. Avec $\Delta t=\Delta x/4$ l'implicite donne $4.4\cdot10^{-2}\dots2.8\cdot10^{-3}$ (pente 1, constante ÷2): l'ordre est une pente, pas une valeur d'erreur.

> [!tip] Stable ≠ précis
> À $r=10$ (100 pas) l'implicite est lisse mais 43 fois moins précis que l'explicite à $r=0.4$ ($1.8\cdot10^{-3}$ contre $4.2\cdot10^{-5}$). La stabilité est nécessaire, jamais suffisante; un ordre mesuré conforme à la théorie est le meilleur test de justesse d'un code.

> [!success]- Cas spécial $r=1/6$ (vérifié)
> Pour $r=\tfrac16$ le terme principal $\frac{\alpha h^2}{12}(6r-1)u_{xxxx}$ s'annule: erreurs $6.7\cdot10^{-6}$, $4.2\cdot10^{-7}$, $2.6\cdot10^{-8}$ pour 11, 21, 41 points, ordres mesurés **4.01** et **4.00**. Le coût ($\Delta t=\Delta x^2/6$) est cependant élevé.

## 5. Limite de Crank–Nicolson: pas $L$-stable

$|g|<1$ mais $g\to-1$ quand $r\to\infty$ pour les hautes fréquences ($r=10$, $\theta=\pi$: $g=-19/21=-0.905$): ces modes sont amortis très lentement **en alternant de signe**. Avec une donnée non lisse (créneau), un seul pas à $r=50$ laisse des ondulations (5 changements de pente contre 1 pour l'implicite; rejoué). Remèdes: quelques pas d'Euler implicite au départ (Rannacher), ou limiter $r$. Le principe du maximum discret pour CN n'est garanti que pour $r\le1$ (coefficient $1-r\ge0$ au second membre).

## 6. Fichiers de référence et comparaison inter-langages

Python écrit des CSV à 17 chiffres (`%.17g`); C++ (algorithme de Thomas) et Julia sont comparés: écart $1.2\cdot10^{-16}$ (explicite) et $4\cdot10^{-14}$ (implicite: deux algorithmes stables arrondissent différemment). L'algorithme de Thomas du source a été **recompilé et rejoué** par nos soins (`g++ -Wall -Wextra`, aucun avertissement): $0.264843813840\ /\ 0.374545713443$, identique à Python. Voir [[Calcul 03 Julia C++ et performance]].

## Voir aussi

- [[Calcul 01 Flottants et Python scientifique]], [[Calcul 03 Julia C++ et performance]]
- [[Maths 03 Transformee de Fourier L1 L2]] (modes de Fourier), [[Maths 02 Operateurs et theorie spectrale]] (spectre de $L$)
- [[Livre NS1 Lois de conservation Euler Navier-Stokes]] (schémas, CFL pour les lois de conservation)
- [[GHD 11 Validation numerique et errata]] (même démarche de validation numérique)
- [[00 Index]]

> [!warning]- Erreurs corrigées dans les sources
> 1. **« Crank–Nicolson: $|g|<1$ pour tout $r$ » présenté comme un avantage sans réserve** (tableau de stabilité et aide-mémoire « Crank–Nicolson si on veut de grands pas de temps »): vrai pour la stabilité, mais CN n'est pas $L$-stable et n'a pas de principe du maximum pour $r>1$; sur données non lisses les hautes fréquences oscillent (voir §5). Ajouté.
> 2. **Ordre de l'implicite « 0.95 » présenté comme une propriété du schéma**: c'est la pente ajustée sur les 5 grilles (0.90, 0.94, 0.97, 0.98 pas à pas); l'ordre théorique est 1. La table de la source n'est reproductible qu'avec $\Delta t=\Delta x/2$ (constante non précisée dans le texte); avec $\Delta t=\Delta x$ les erreurs sont $\sim1.7$ fois plus grandes à pente égale.
> 3. **Explosion annoncée « $1.04\cdot10^{40}$ » et « $1.4^{300}\approx10^{44}$ fois le bruit initial »**: rejoué, $1.7\cdot10^{39}$ avec la perturbation indiquée; l'écart (×6, et $10^{44}$ vs $10^{40}$) vient de ce que le bruit ponctuel ne projette qu'une fraction de son amplitude sur le mode le plus instable. Le **taux** (1.4 par pas) est juste; le pic dépend du bruit et de la grille (non reproductible à 1 chiffre).
> 4. **Explication de l'ordre 2 de l'explicite « parce que $r$ est constant »**: incomplète. À $r$ constant l'erreur en temps $O(\Delta t)=O(\Delta x^2)$ se mêle à celle en espace; le terme dominant est $\frac{\alpha h^2}{12}(6r-1)u_{xxxx}$, qui **s'annule en $r=1/6$** (ordre 4, vérifié). Ajouté.
> 5. **Von Neumann appliqué tel quel au domaine borné**: la preuve par ondes planes vaut pour un domaine périodique ou infini; avec bords de Dirichlet il faut le spectre du laplacien discret. La source le fait correctement (seuil 0.5028 à 20 points, retrouvé), mais le texte principal ne signale pas que $r\le\tfrac12$ est **suffisant** et asymptotiquement **exact** ($r\le1/(2\cos^2\frac\pi{2(n+1)})\to\tfrac12^+$), jamais un seuil strict à taille finie.
> 6. **Erreur de l'implicite « 40 fois celle de l'explicite »**: recalculé $1.838\cdot10^{-3}/4.236\cdot10^{-5}=43$. Même ordre, valeur exacte: 43.
> 7. Vérifiés sans correction: facteurs $g$ des trois schémas, $-19/21$, rayons spectraux, 30 889 coefficients non nuls de la matrice 2D, valeurs de contrôle $u(\tfrac14),u(\tfrac12)$ de l'explicite et de l'implicite (à 12 décimales), tableau d'ordres de l'explicite et de CN. **Non vérifiés** (chiffres repris de la source): diffusion 2D (chaleur 400 → 375.8 en 600 pas), « max 0.49 après 10 pas » de l'implicite 2D à $r=5$.
