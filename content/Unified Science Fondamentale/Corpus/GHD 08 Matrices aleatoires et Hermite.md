---
title: GHD 08 Matrices aleatoires et Hermite
tags: [GHD, matrices-aleatoires, Hermite, demi-cercle, gaz-de-Coulomb, Wiener-Hopf, Fourier]
---

# GHD 08 — Couplage faible, demi-cercle, zéros d'Hermite et matrices aléatoires

> [!abstract] En bref
> - L'opérateur d'habillage est, par Fourier, un multiplicateur $e^{-c|\xi|}$ tronqué ; à $c\to0$, $1-T\simeq c|D|$ et l'équation de Lieb devient l'équation de Hilbert : **demi-cercle** $\rho=\frac1{2\pi c}\sqrt{K^2-\theta^2}$, $K=2\sqrt{cn}$.
> - L'action de Yang à $c\to0$ est l'énergie d'un **gaz de Coulomb** ($\beta=\infty$) : pour $cL\ll1$ les racines de Bethe sont les **zéros d'Hermite** avec correction $-\frac{cL}{24}$ ; $\det G=L^NN!(1+O(cL))$.
> - Racines de Bethe $\ne$ GUE : même mesure d'équilibre (demi-cercle), statistiques opposées (réseau gelé vs Wigner–Dyson $\beta=2$).
> - Rien ici ne fait de $\theta$ une valeur propre de matrice aléatoire : l'analogie est celle d'un *minimiseur* de log-gaz.

Statuts : **D** démontré, **N** vérifié (recalculé ici), **E** classique, **C** conjecture, **A** analogie. Notations : [[GHD 02 Ansatz de Bethe et limite thermodynamique]] ; $T(x)=\frac c{\pi(c^2+x^2)}$, $G$ = matrice de Gaudin.

## 1. Fourier et spectre de l'habillage

$\hat T(\xi)=e^{-c|\xi|}$ (convention $\hat h=\int he^{-ix\xi}$, cf. [[Maths 03 Transformee de Fourier L1 L2]]). Sur $L^2(\mathbb R)$, $T$ est autoadjoint de spectre continu $[0,1]$ (borne $1$ non atteinte). Sur $[-K,K]$, $T_K=\mathbf 1T\mathbf 1$ est de Hilbert–Schmidt (opérateur de Wiener–Hopf tronqué), de valeurs propres $1>\lambda_1>\lambda_2>\dots\downarrow0$ ([[Maths 02 Operateurs et theorie spectrale]]).

**Observation (N).** $1-\lambda_1\simeq a\,c/K$ avec $a\to1{,}1578$ = première valeur propre de $(-\Delta)^{1/2}$ sur $(-1,1)$ (Kwaśnicki 2012 †), attendu car $1-\hat T\simeq c|\xi|$ : $T_K\simeq1-c|D|_{[-K,K]}$. Recalcul ($c=1$) : $a_K=K(1-\lambda_1)=1{,}0653;\ 1{,}1296;\ 1{,}1426;\ 1{,}1496$ pour $K/c=16,64,128,256$ (sources : 1,065 ; 1,130 ; 1,143 ; 1,150 ✔). Donc à couplage faible $1-T\nu$ est de plus en plus mal conditionné : amplification $f^{\rm dr}\sim K/c$, d'où le facteur $1/c$ dans $\rho$.

**Déterminant (Kac–Akhiezer, N).** $\ln\det(1-T_K)\simeq\frac K\pi\int\ln(1-e^{-c|\xi|})d\xi=-\frac{\pi K}{3c}$ (car $\int_0^\infty\ln(1-e^{-u})du=-\frac{\pi^2}6$). Recalcul $c=1$ :

| $K$ | 2 | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|
| $\ln\det$ | $-1{,}7273$ | $-3{,}6849$ | $-7{,}7231$ | $-15{,}941$ | $-32{,}531$ | $-65{,}872$ |
| $-\pi K/3$ | $-2{,}094$ | $-4{,}189$ | $-8{,}378$ | $-16{,}755$ | $-33{,}510$ | $-67{,}021$ |
| écart | 0,367 | 0,504 | 0,654 | 0,814 | 0,980 | 1,149 |

L'écart croît de $\approx0{,}16$–$0{,}17$ par doublement de $K$ : $\simeq\frac14\ln(K/c)$ (le symbole $1-e^{-c|\xi|}$ s'annule en $\xi=0$ : type Fisher–Hartwig). **Conjecture (C)** : $\ln\det(1-T_K)=-\frac{\pi K}{3c}+\frac14\ln\frac Kc+C_0+o(1)$. Avec $K=2\sqrt{cn}$, la correction $O(1)$ à la norme de Gaudin se comporte en $-\frac{2\pi}3\gamma^{-1/2}$.

> [!example]- Lien Gaudin–Fredholm (N, fait ici)
> Fondamental, $c=n=1$ ($K_F=1{,}43188$) : $\ln\det G-\sum_j\ln(2\pi L\rho_s(\theta_j))=-1{,}18078;\,-1{,}18658;\,-1{,}18921;\,-1{,}19047;\,-1{,}19109$ pour $N=10,20,40,80,160$, vers $\ln\det(1-T_K)=-1{,}19169$ (erreur $\sim1/N$). C'est l'identité $\ln\det G=\sum\ln(2\pi L\rho_s)+\ln\det(1-T\nu)+o(1)$ de [[GHD 04 TBA GGE et susceptibilites]]. Résidus Bethe $<2\cdot10^{-13}$.

## 2. L'équation de Hilbert et le demi-cercle

**Lemme (Poisson, D).** Pour $g\in H^2$ : $\|Tg-g+c|D|g\|_{L^2}\le\frac{c^2}2\|g''\|_{L^2}$, avec $|D|g=(Hg)'$, $Hg(\theta)=\frac1\pi\mathrm{PV}\!\int\frac{g(\alpha)}{\theta-\alpha}d\alpha$.
*Preuve* : $|e^{-c|\xi|}-1+c|\xi||\le\frac{c^2\xi^2}2$ et $\widehat{Hg}=-i\,\mathrm{sgn}(\xi)\hat g$, donc $\widehat{(Hg)'}=|\xi|\hat g$.

Dans l'équation de Lieb $(1-T)\rho=\frac1{2\pi}$ sur $[-K,K]$, $\rho\mathbf 1_{[-K,K]}$ n'est pas $H^2$ (racines aux bords) : le lemme s'applique au cœur $|\theta|<K-O(c)$ ; une couche limite de largeur $O(c)$ subsiste. À l'ordre dominant, $c(H\rho)'=\frac1{2\pi}$ :
$$\mathrm{PV}\!\int_{-K}^K\frac{\rho(\alpha)}{\theta-\alpha}d\alpha=\frac\theta{2c},\qquad\int\rho=n.$$

**Théorème (demi-cercle de Lieb, D).** La seule solution bornée aux deux extrémités est
$$\boxed{\rho(\theta)=\frac1{2\pi c}\sqrt{K^2-\theta^2},\qquad K=2\sqrt{cn}.}$$

> [!success]- Preuve
> $G(z)=\int\frac{\rho(\alpha)}{z-\alpha}d\alpha$, holomorphe hors de $[-K,K]$, $G\sim n/z$, $G(\theta\pm i0)=\frac\theta{2c}\mp i\pi\rho$. Donc $h=G-\frac z{2c}$ vérifie $h(\theta+i0)=-h(\theta-i0)$ : $h^2$ est entière ; avec $h\sim-\frac z{2c}$ à l'infini et la borne aux extrémités, $h^2=\frac{z^2-K^2}{4c^2}$. Ainsi $G=\frac{z-\sqrt{z^2-K^2}}{2c}$, $\rho=\frac1{2\pi c}\sqrt{K^2-\theta^2}$, et $G\sim\frac{K^2}{4cz}$ donne $n=\frac{K^2}{4c}$. $\square$

**Comparaison à Lieb exact (N, recalculé, $n=1$).**

| $\gamma$ | $K/(2\sqrt{cn})$ | $\rho(0)/\rho_{\rm semi}(0)$ (avec $K_{\rm semi}=2\sqrt{cn}$) |
|---|---|---|
| $10^{-3}$ | 0,982 | 1,005 |
| $10^{-2}$ | 0,953 | 1,016 |
| $10^{-1}$ | 0,880 | 1,053 |

(accord complet avec les sources ; écarts en $\sqrt\gamma$). Avec le **mauvais signe** $\rho+T\rho=\frac1{2\pi}$ on n'obtient jamais de demi-cercle : $\rho\approx\frac1{4\pi}$ au centre pour $K$ grand (limite $\rho\to\frac1{2\pi}\cdot\frac12$ car $\int T=1$) ; la valeur « $0{,}0809$ » des sources dépend de $K$ (recalcul $c=10^{-2}$ : $0{,}0775$ à $K=5$, $0{,}047$ à $K=20$) — elle n'a de sens qu'à $n$ fixé.

## 3. Action de Yang $\to$ gaz de Coulomb

**Proposition (D).** Pour l'état fondamental $I_j=j-\frac{N+1}2$, $\theta_1<\dots<\theta_N$ et $|\theta_j-\theta_l|\gg c$,
$$Y(\theta)=\sum_j\frac L2\theta_j^2-2c\sum_{j<l}\ln|\theta_j-\theta_l|+\text{const}+O\Big(c^3\sum_{j<l}\theta_{jl}^{-2}\Big).$$
*Preuve* : $\Theta(x)=2x\arctan\frac xc-c\ln(1+\frac{x^2}{c^2})=\pi|x|-2c\ln|x|+2c\ln c-2c+O(c^3/x^2)$ ; par ordre des $\theta_j$, $\sum_{j<l}\pi(\theta_l-\theta_j)=2\pi\sum_jI_j\theta_j$ annule *exactement* le terme linéaire $-2\pi\sum I_j\theta_j$ de $Y$.

C'est l'énergie de Stieltjes : $N$ charges de même signe dans un puits harmonique avec interaction logarithmique. En posant $\theta=\sqrt{c/L}\,\lambda$ on trouve (vérifié numériquement sur configurations aléatoires)
$$\boxed{Y=2c\,\mathcal E_N(\lambda)+\text{const},\qquad\mathcal E_N(\lambda)=\sum_i\frac{\lambda_i^2}4-\sum_{i<j}\ln|\lambda_i-\lambda_j|}$$
(et non $4c\,\mathcal E_N$ comme écrit dans le cours : voir errata). Le minimiseur est le point $\beta=\infty$ de la famille $e^{-\beta\mathcal E_N}$.

## 4. Gaz de Coulomb et $\beta$-ensembles

Valeurs propres du $\beta$-ensemble gaussien ($\beta=1,2,4$ : GOE, GUE, GSE ; GUE $\propto e^{-\mathrm{tr}H^2/2}$) : densité $\propto\prod_{i<j}|\lambda_i-\lambda_j|^\beta e^{-\frac\beta4\sum\lambda_i^2}=e^{-\beta\mathcal E_N}$ (Mehta, Dyson †). Avec $\lambda=\sqrt Nx$, la mesure empirique converge pour tout $\beta>0$ (grandes déviations, Ben Arous–Guionnet, Johansson †) vers le minimiseur de $\mathcal I(\mu)=\int\frac{x^2}4d\mu-\frac12\iint\ln|x-y|d\mu\,d\mu$, caractérisé par $\mathrm{PV}\!\int\frac{d\mu(y)}{x-y}=\frac x2$ : **Wigner** $\frac1{2\pi}\sqrt{4-x^2}$ (même preuve que ci-dessus avec $c\to1$, $K\to2$). Les mesures de Lieb et de Wigner sont le *même minimiseur* ; voir [[Livre RH3 Matrices aleatoires et corps finis]] pour le cadre log-gaz et RMT en théorie des nombres.

**Zéros d'Hermite ($\beta=\infty$).** Soit $h_1<\dots<h_N$ les zéros de $H_N$ (poids $e^{-x^2}$).
1. (Stieltjes, E) $h_j=\sum_{l\ne j}\frac1{h_j-h_l}$ : de $y''=2xy'-2Ny$ en un zéro, $y''/y'=2\sum_{l\ne j}\frac1{h_j-h_l}$ ; unique minimiseur de $E=\sum\frac{x_j^2}2-\sum_{j<l}\ln|x_j-x_l|$ (hessienne $\mathrm{Id}+A\ge\mathrm{Id}$, $A_{jj}=\sum_l h_{jl}^{-2}$, $A_{jk}=-h_{jk}^{-2}$, $v^\top Av=\sum_{j<l}h_{jl}^{-2}(v_j-v_l)^2\ge0$). Minimiseur de $\mathcal E_N$ : $\lambda_j=\sqrt2h_j$.
2. Les $h_j$ sont les valeurs propres de la matrice de Jacobi $J_N$ (diagonale nulle, sur/sous-diagonale $\sqrt{j/2}$) : troncature de $(a+a^\dagger)/\sqrt2$ ; c'est l'algorithme de Golub–Welsch et le pont avec les fonctions d'Hermite, vecteurs propres de la transformée de Fourier ([[Maths 05 Fourier et mecanique quantique]], [[QFT 02 Oscillateur et phonons]]).
3. (Dumitriu–Edelman †) La tridiagonale de diagonale $\mathcal N(0,2/\beta)$ et de hors-diagonale $\chi_{\beta k}/\sqrt{2\beta}$ a pour spectre le $\beta$-Hermite ; quand $\beta\to\infty$, $\chi_{\beta k}/\sqrt{2\beta}\to\sqrt{k/2}$ et on retrouve $J_N$ (les deux sources indexent $k$ à l'envers, $N-j$ ou $k$ : équivalent).

## 5. Régime d'Hermite des racines de Bethe ($cL\ll1$)

Avec $\theta_j=s\,x_j$, $s=\sqrt{2c/L}$, $\eta=\sqrt{cL/2}$ et $\pi\,\mathrm{sgn}\,x-2\arctan\frac xc=2\arctan\frac cx$, les équations de Bethe du fondamental deviennent **exactement**
$$x_j=\frac1\eta\sum_{l\ne j}\arctan\frac\eta{x_j-x_l}.$$

**Théorème (D, N).** Pour $N$ fixé :
- (a) à $\eta=0$ : $x_j=h_j$ ;
- (b) $\zeta_m(j)=\sum_{l\ne j}(h_j-h_l)^{-m}$ : $\zeta_1=h_j$, $\ \zeta_2=\frac{2N-2-h_j^2}3$, $\ \zeta_3=\frac{h_j}2$ ;
- (c) $x(\eta)$ analytique en $\eta^2$ et $\ \theta_j=\sqrt{\tfrac{2c}L}\,h_j\big(1-\frac{cL}{24}+O((cL)^2)\big)$ **uniformément en $j$** (dilatation commune) ;
- (d) $G/L=\mathrm{Id}+A+O(cL)$, $A\mathbf 1=0$, $Ah=h$, $\mathrm{spec}(A)=\{0,1,\dots,N-1\}$ (Ahmed–Bruschi–Calogero–Olshanetsky–Perelomov 1979 †), donc $\det G=L^NN!(1+O(cL))$.

> [!success]- Preuve de (b)
> $y=H_N=(x-h_j)f$, $f=\prod_{l\ne j}(x-h_l)$, $r=f'/f$ ($r=\zeta_1$, $r'=-\zeta_2$, $r''=2\zeta_3$ en $h_j$). En $h_j$ : $y'=f$, $y''=2f'$, $y'''=3f''$, $y''''=4f'''$, avec $f''/f=\zeta_1^2-\zeta_2$ et $f'''/f=\zeta_1^3-3\zeta_1\zeta_2+2\zeta_3$. L'équation $y''=2xy'-2Ny$ dérivée deux fois : $y'''=2xy''+(2-2N)y'$, $y''''=2xy'''+(4-2N)y''$. D'où $y''/y'=2h$, $y'''/y'=4h^2+2-2N$, $y''''/y'=8h^3+12h-8Nh$, puis $\zeta_1=h$, $3(\zeta_1^2-\zeta_2)=4h^2+2-2N\Rightarrow\zeta_2=\frac{2N-2-h^2}3$, et $4(\zeta_1^3-3\zeta_1\zeta_2+2\zeta_3)=8h^3+12h-8Nh\Rightarrow2\zeta_3=h$. (Identités vérifiées à $10^{-13}$ pour $N=4,8,12$.)

> [!success]- Preuve de (c) et (d)
> $\frac1\eta\arctan\frac\eta x=\frac1x-\frac{\eta^2}{3x^3}+\dots$ est analytique en $\eta^2$ pour $|\eta|<\min|x_{jl}|$ ; le système s'écrit $F(x,\eta^2)=x-\sum\frac1{x_{jl}}+\frac{\eta^2}3\sum\frac1{x_{jl}^3}+O(\eta^4)=0$. Le jacobien en $\eta=0$ est $\mathrm{Hess}\,E=\mathrm{Id}+A$, inversible : fonctions implicites analytiques. Ordre 1 : $x=h+\eta^2\delta$, $(\mathrm{Id}+A)\delta=-\frac13\zeta_3=-\frac h6$. Comme $(Ah)_j=\sum_l h_{jl}^{-2}h_{jl}=\zeta_1=h_j$ et $A\mathbf 1=0$ : $(\mathrm{Id}+A)h=2h$, donc $\delta=-\frac h{12}$, soit $x=h(1-\frac{\eta^2}{12})=h(1-\frac{cL}{24})$.
> (d) $\Delta(\theta)=\frac{2c}{c^2+s^2x^2}=\frac L{x^2}(1+O(cL))$ car $c^2/s^2=cL/2$ ; $G=L(\mathrm{Id}+A)(1+O(cL))$ entrée par entrée ; $\det(\mathrm{Id}+A)=\prod_{m=0}^{N-1}(1+m)=N!$. *Exemple $N=2$* : $x^2=\frac12-\frac{\eta^2}{12}+\dots$.

**Vérification (N, recalculée).** Erreur $\max_j|\theta_j-\theta_j^{\rm H}|/\max_j\theta_j^{\rm H}$ :

| $cL$ | $10^{-3}$ | $10^{-2}$ | $10^{-1}$ | $1$ |
|---|---|---|---|---|
| $cL/24$ | $4{,}167\cdot10^{-5}$ | $4{,}167\cdot10^{-4}$ | $4{,}17\cdot10^{-3}$ | $4{,}17\,\%$ |
| $N=4$ | $4{,}166\cdot10^{-5}$ | $4{,}162\cdot10^{-4}$ | $4{,}12\cdot10^{-3}$ | $3{,}8\,\%$ |
| $N=8$ | $4{,}166\cdot10^{-5}$ | $4{,}158\cdot10^{-4}$ | $4{,}08\cdot10^{-3}$ | $3{,}5\,\%$ |
| $N=16$ | $4{,}165\cdot10^{-5}$ | $4{,}151\cdot10^{-4}$ | $4{,}02\cdot10^{-3}$ | $3{,}2\,\%$ |

Quasi indépendant de $N$ à $cL$ fixé (variation de 3,2 à 3,8 % à $cL=1$, sources : 3,0–3,8 %). Spectre de $A$ ($N=4,8,12$) : $\{0,1,\dots,N-1\}$ à $10^{-8}$. **Paramètre de validité : $cL=\gamma N$** (et non $\gamma N^2$, première conjecture des sources, réfutée). À $\gamma$ fixé et $N\to\infty$, $cL\to\infty$ : on *sort* du régime d'Hermite (régime de taille finie). Le régime intermédiaire $1\lesssim cL\ll N$ (crossover Hermite $\to$ Lieb) est ouvert (P1, **C**) ; piste : résoudre l'équation exacte en $\eta$ pour $\eta\in(0,10^2)$, $N\le200$ ; liens : Marino–Reis arXiv:1905.09575, Ristivojevic arXiv:1905.13705 †.

## 6. Racines de Bethe $\ne$ GUE

| | racines de Bethe, $c\to0$ | GUE ($\beta=2$) |
|---|---|---|
| nature | déterministe (zéros d'Hermite), $\beta=\infty$ | points aléatoires |
| densité moyenne | demi-cercle de Lieb | demi-cercle de Wigner |
| variance du nombre de points d'un intervalle | $0$ (gelé) | $\simeq\frac1{\pi^2}\ln N$ (E, non revérifié) |
| espacements | réseau rigide | Wigner–Dyson $\beta=2$ (variance $\approx0{,}180$) |
| origine | minimiseur de l'action de Yang | loi de Gibbs $e^{-\beta\mathcal E_N}$ |

Les niveaux d'énergie de $\hat H$ à impulsion fixée suivent plutôt Poisson (Sekkouri–Izrailev–Borgonovi †, arXiv:2105.02967 ; Berry–Tabor) : signature de l'intégrabilité. **Marchenko–Pastur** (spectre de $\frac1nXX^*$, $a,b=(1\mp\sqrt\lambda)^2$) et **Girko** (disque unité) n'ont aucun mécanisme dans LL : $T\nu$ est autoadjoint de spectre dans $[0,1)$.

## Voir aussi
- [[GHD 02 Ansatz de Bethe et limite thermodynamique]] (équation de Lieb, Gaudin), [[GHD 04 TBA GGE et susceptibilites]] (déterminant de Fredholm).
- [[GHD 06 Hydrodynamique generalisee]] : usage du demi-cercle ($v^{\rm eff}=\theta/2$, GP).
- [[GHD 11 Validation numerique et errata]] : protocole (V4–V6, V9–V10).
- [[Maths 06 Fourier ponts vers Bethe]], [[Maths 03 Transformee de Fourier L1 L2]], [[Livre RH3 Matrices aleatoires et corps finis]].

> [!warning]- Erreurs corrigées dans les sources
> 1. **Cours s6, Prop. « Action de Yang → log-gaz »** : « $Y=c[\sum\frac{\lambda_j^2}2-2\sum\ln|\lambda_{jl}|]$, soit $4c\,\mathcal E_N(\lambda)$ ». **Faux** : $c[\frac{\lambda^2}2-2\ln]=2c[\frac{\lambda^2}4-\ln]=2c\,\mathcal E_N$. Vérifié numériquement (différences d'action entre deux configurations : $0{,}534276$ pour $Y$, $2c\Delta\mathcal E_N=0{,}534276$, $4c\Delta\mathcal E_N=1{,}0686$). Le minimiseur est inchangé.
> 2. **Thèse (011.tex, l. 3755)** : équation de Lieb écrite avec $+$ ($\rho+K\star\rho=\frac1{2\pi}$) ; le signe est $-$. Avec $+$, pas de demi-cercle.
> 3. **Thèse (011.tex, l. 3747, 3772)** : $\rho=\frac1{\pi Q^2}\sqrt{Q^2-k^2}$ s'intègre à $\frac12$ (pas $n$) et $\alpha=m/\hbar^2n$ ; correct : $\mathrm{PV}\!\int\frac\rho{k-k'}=\frac k{2c}$, $\rho=\frac1{2\pi c}\sqrt{K^2-k^2}$, $K=2\sqrt{cn}$.
> 4. **Thèse (variationnel RMT)** : poids GOE $e^{-N\mathrm{Tr}H^2/2\sigma^2}$ et Hilbert $\lambda/\sigma^2$, somme $\sum_{i\le j}$ ; correct : $e^{-N\mathrm{Tr}H^2/4\sigma^2}$, Hilbert $\lambda/2\sigma^2$, $\sum_{i<j}$ avec $\beta=1$.
> 5. **« Racines de Bethe $\simeq$ GUE $\beta=2$ »** et « demi-cercle = universalité de Wigner » : non fondés ; racines $=$ zéros d'Hermite ($\beta=\infty$) pour $cL\ll1$, demi-cercle $=$ mesure d'équilibre de l'action de Yang.
> 6. **Condition de validité** « $\gamma N^2\ll1$ » (première version) $\to$ $cL=\gamma N\ll1$.
> 7. **Notebook RMT** : `np.sqrt(M*M.conj().T)` (racine élément par élément) au lieu de `sqrtm`/valeurs singulières ; `M3` sans `eigvalsh` ; cellule 54 sans racine ; tri en $O(n^2)$. **Variance d'espacement GUE** : les sources donnent $\simeq0{,}174$ ; recalcul (3000 matrices $60\times60$, bulk, espacements normalisés) : $0{,}180$ (valeur exacte connue $\approx0{,}180$ ; surmise de Wigner $\frac{3\pi}8-1=0{,}178$) ; Poisson $=1$.
> 8. **Notebook sphère** : $\theta\sim U(0,\pi)$ non uniforme ($\mathrm{Var}\cos\theta=\frac12$ au lieu de $\frac13$) ; correct : $\cos\theta\sim U(-1,1)$ ou vecteurs gaussiens normalisés.
> 9. **Sommes** $\sum_{i=0}^N$ (011\_PH) : doivent commencer à $1$.
> 10. Notation : $K$ désigne le noyau *et* la demi-largeur dans les sources ; ici noyau $=T$.
