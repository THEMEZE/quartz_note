---
title: "Maths 03 : Transformée de Fourier sur L¹ et L²"
tags: [maths, fourier, schwartz, plancherel, séries-de-fourier, zak, dft, conventions]
---

# Transformée de Fourier sur $L^1$ et $L^2$

> [!abstract] En bref
> Convention à trois paramètres $(\alpha,\beta,\gamma)$, $\gamma=2\pi\alpha\beta$, qui couvre toutes les conventions usuelles. On prouve : Riemann–Lebesgue sur $L^1$, **dualité dérivation $\leftrightarrow$ multiplication**, stabilité de $\mathcal S$, inversion, Parseval/Plancherel (unitaire ssi $|\alpha|^2=\gamma/2\pi$), puis séries de Fourier, périodisation, transformée de Zak et DFT.
> Fil rouge : $\mathcal F$ diagonalise les opérateurs qui commutent avec les translations ; $\mathcal F^2=\tfrac\alpha\beta\,\Pi$.
> Le tableau « incohérences entre sources » (§1) dit comment passer de cette note à [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]] (convention $\mathcal F_{\alpha,\sigma}$, avec $\sigma=\gamma$).
> Distributions, peigne, Poisson : [[Maths 04 Distributions peigne et Poisson]]. Usage en mécanique quantique : [[Maths 05 Fourier et mecanique quantique]].

## 1. Conventions

**Définition.** $\gamma>0$, $\alpha\in\mathbb C^*$, $\beta=\gamma/(2\pi\alpha)$. Pour $f\in L^1(\mathbb R)$ :
$$\mathcal Ff(k)=\tilde f(k)=\alpha\int_{\mathbb R}f(x)\,e^{-i\gamma kx}\,dx,\qquad \mathcal F^{-1}g(x)=\beta\int_{\mathbb R}g(k)\,e^{+i\gamma kx}\,dk .$$
Signe fixé à « $-$ » (physique). La convention opposée est $\mathcal F_{\rm opp}=\mathcal F\Pi=\Pi\mathcal F$ où $(\Pi f)(x)=f(-x)$ : tout énoncé se transcrit en composant avec $\Pi$.

| Convention | $\alpha$ | $\gamma$ | $\beta$ | unitaire ? |
|---|---|---|---|---|
| physique, $\hbar$ explicite | $(2\pi\hbar)^{-1/2}$ | $1/\hbar$ | $(2\pi\hbar)^{-1/2}$ | oui |
| physique, $\hbar=1$ | $(2\pi)^{-1/2}$ | $1$ | $(2\pi)^{-1/2}$ | oui |
| analyse, fréquence $\nu$ (Stein–Weiss) | $1$ | $2\pi$ | $1$ | oui |
| analyse « sans $2\pi$ à l'exponentielle » | $1$ | $1$ | $1/2\pi$ | non ($\mathcal F/\sqrt{2\pi}$ l'est) |

Unitaire $\iff|\alpha|^2=\gamma/2\pi\iff\beta=\bar\alpha$ (étant donné $\gamma=2\pi\alpha\beta$ réel $>0$).

> [!warning] Incohérences de convention entre les sources
> | # | Sources | Constat | Dictionnaire |
> |---|---|---|---|
> | 1 | article, cours (parties 04/05) vs [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]] | même formule, **noms différents** : échelle $\gamma$ (article, cours) $=\sigma$ (Melde) ; variable duale $k$ (article, cours) $=x$ puis $\xi$ (Melde) | $\mathcal F_{\alpha,\gamma}=\mathcal F_{\alpha,\sigma}$ si $\sigma=\gamma$ |
> | 2 | article/cours vs Melde | **collision de symbole** : dans Melde $\gamma\ge0$ est l'**amortissement** ($q''+2\gamma q'+\omega_n^2q$), pas l'échelle de Fourier | ne jamais lire « $\gamma$ de Melde » comme « $\gamma$ de cette note » |
> | 3 | Melde vs article/cours | **signe en temps** : Melde transforme aussi en $t$ avec $e^{-i\sigma\xi t}$ et cherche $e^{+i\Omega t}$ ; $\underline H_n(\omega)=1/(\omega_n^2-\omega^2+2i\gamma\omega)$. Le cours/article utilise la physique $e^{i(kx-\omega t)}$, $e^{-iEt/\hbar}$ : réponse $\chi(\omega)=1/(\omega_n^2-\omega^2-2i\gamma\omega)$ | $\underline H_n=\overline{\chi}$ pour $\omega$ réel ; $\mathcal F_t^{\rm Melde}=\mathcal F_t^{\rm phys}\,\Pi$ |
> | 4 | cours, §EDP | « avec $\gamma=1$ : $\ddot{\tilde y}+\omega^2\tilde y=0$, $\omega=c|k|$ » puis $e^{\mp ickt}$ : valable seulement pour $\gamma=1$ ; en général $\omega=c\gamma|k|$ | lire $e^{\mp ic\gamma kt}$ |
> | 5 | article §8 | $\alpha$ change d'une sous-section à l'autre : $(2\pi)^{-1/2}$ (état à deux corps, autodualité), $1$ (symbole de Lieb, IST). Pas de contradiction : le symbole d'un multiplicateur $\mathcal F\,T\,\mathcal F^{-1}$ ne dépend pas de $\alpha$ | voir [[Maths 06 Fourier ponts vers Bethe]] |
> | 6 | article §7 vs §8 | masse : oscillateur $H=\tfrac12(P^2+X^2)$ ($m=1$) mais Lieb–Liniger $H=-\sum\partial^2$ ($2m=1$) | voir [[Maths 06 Fourier ponts vers Bethe]] |
> | 7 | article vs cours | produit scalaire antilinéaire à gauche partout ($\langle f,g\rangle=\int\bar fg$) ; Melde : « linéaire à droite » = même chose | aucune |
>
> Pas d'incohérence sur : le signe $-$ de l'exponentielle directe, $\beta=\gamma/2\pi\alpha$, $\mathcal F^2=\frac\alpha\beta\Pi$, formules de translation/dilatation/convolution (identiques article, cours, Melde).

> [!info]- Variables sans dimension : on peut toujours se ramener à $\gamma=1$
> Soit $\eta>0$, $x=\eta x_*$, $k=k_*/(\gamma\eta)$. Alors $\gamma kx=k_*x_*$ et la transformée s'écrit avec $\gamma_*=1$, $\alpha_*=\eta\alpha$, $\beta_*=\beta/(\gamma\eta)$, $2\pi\alpha_*\beta_*=1$. Donc seul compte le triplet avec $\gamma=2\pi\alpha\beta$.

## 2. Opérations élémentaires et $\mathcal F^2$

Pour $f\in L^1$, $a\in\mathbb R$, $\lambda\ne0$, $\tau_af=f(\cdot-a)$, $m_{k_0}f=e^{i\gamma k_0x}f$, $\delta_\lambda f=f(\cdot/\lambda)$ :

| Opération | Image par $\mathcal F$ |
|---|---|
| translation $\tau_af$ | $e^{-i\gamma ka}\tilde f(k)$ |
| modulation $m_{k_0}f$ | $\tilde f(k-k_0)$ |
| dilatation $\delta_\lambda f$ | $|\lambda|\,\tilde f(\lambda k)$ |
| parité $\Pi f$ | $\tilde f(-k)$ |
| conjugaison $\bar f$ | $\dfrac\alpha{\bar\alpha}\,\overline{\tilde f(-k)}$ |

Preuve : changements de variable (jacobien $|\lambda|$ pour la dilatation). Puis, sur $\mathcal S$ (théorème d'inversion ci-dessous) :
$$\mathcal F^{-1}=\tfrac\beta\alpha\,\Pi\mathcal F,\qquad \mathcal F^2=\tfrac\alpha\beta\,\Pi,\qquad \mathcal F^4=(\alpha/\beta)^2\,\mathrm{Id}.$$
Si $\alpha=\beta>0$ : $\mathcal F^2=\Pi$, $\mathcal F^4=\mathrm{Id}$ (spectre $\subset\{1,-i,-1,i\}$, voir [[Maths 05 Fourier et mecanique quantique]]).

## 3. Sur $L^1$

> [!success] Théorème (Riemann–Lebesgue)
> $f\in L^1\Rightarrow\tilde f$ continue, $\|\tilde f\|_\infty\le|\alpha|\|f\|_1$, $\tilde f(k)\to0$ ($|k|\to\infty$). Donc $\mathcal F:L^1\to C_0(\mathbb R)$ linéaire continu.

*Schéma* : majoration triviale ; continuité par convergence dominée ; pour $\mathbf 1_{[a,b]}$, $|\tilde f|\le2|\alpha|/\gamma|k|$ ; densité des fonctions en escalier dans $L^1$ et fermeture de $C_0$.

> [!tip]- Ajout (hors sources, résultat classique) : $\mathcal F(L^1)\subsetneq C_0$
> $\mathcal F:L^1\to C_0$ est injectif, d'image dense (elle contient $\mathcal S$) mais **non surjectif** (théorème de l'application ouverte : sinon $\|\tilde f\|_\infty\ge c\|f\|_1$, faux pour une approximation de l'unité). Non démontré dans les sources.

> [!success] Théorème (dualité dérivation–multiplication), $q\in\mathbb N$
> (i) Si $f\in C^{q-1}$, $f^{(q-1)}$ absolument continue, $f,f',\dots,f^{(q)}\in L^1$ : $\mathcal F[f^{(q)}](k)=(i\gamma k)^q\tilde f(k)$.
> (ii) Si $x^jf\in L^1$ pour $0\le j\le q$ : $\tilde f\in C^q$ et $\partial_k^q\tilde f=\mathcal F[(-i\gamma x)^qf]$.

Régularité de $f$ $\leftrightarrow$ décroissance de $\tilde f$, et décroissance de $f$ $\leftrightarrow$ régularité de $\tilde f$.

**Forme opératorielle.** Soit $D=-\tfrac i\gamma\partial$ (impulsion, $D=P$ si $\gamma=1/\hbar$) et $X$ la multiplication par $x$ :
$$\mathcal F\,D\,\mathcal F^{-1}=k\cdot,\qquad \mathcal F\,X\,\mathcal F^{-1}=\tfrac i\gamma\partial_k=-D_k,\qquad [X,D]=\tfrac i\gamma .$$
Les exponentielles $e^{i\gamma kx}$ sont les fonctions propres généralisées de $\partial_x$ : $\mathcal F$ diagonalise **simultanément** tous les opérateurs de dérivation (ils commutent, cf. [[Maths 02 Operateurs et theorie spectrale]]). C'est la version rigoureuse du passage aux complexes de [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]] (section 6.3).

> [!info]- Preuve de la dualité
> (i) $q=1$ puis récurrence. $f(x)=f(0)+\int_0^xf'$ a des limites en $\pm\infty$ ; $f\in L^1$ les force à $0$. Intégration par parties sur $[-R,R]$ :
> $$\int_{-R}^Rf'e^{-i\gamma kx}dx=\big[fe^{-i\gamma kx}\big]_{-R}^R+i\gamma k\int_{-R}^Rfe^{-i\gamma kx}dx,$$
> le crochet tend vers $0$.
> (ii) $|\partial_k(fe^{-i\gamma kx})|=\gamma|xf|\in L^1$ : dérivation sous le signe somme, puis itération.

> [!success] Convolution
> $f,g\in L^1$ : $\alpha\,\mathcal F[f*g]=\mathcal Ff\cdot\mathcal Fg$. $f,g\in\mathcal S$ (ou $L^2$ avec $\tilde f,\tilde g\in L^1$) : $\mathcal F[fg]=\beta\,\tilde f*\tilde g$. Symétriquement $\beta\mathcal F^{-1}[f*g]=\mathcal F^{-1}f\cdot\mathcal F^{-1}g$ et $\mathcal F^{-1}[fg]=\alpha\,\mathcal F^{-1}f*\mathcal F^{-1}g$.

Conséquence (filtrage) : $\mathcal F^{-1}[H\cdot\mathcal Ff]=\alpha\,(\mathcal F^{-1}H)*f$ ; c'est le facteur $\alpha$ de la fonction de Green $G=\alpha\mathcal F^{-1}[\tilde H_n]$ de [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]]. Donc $\alpha^{-1}\mathcal F$ envoie $*$ sur $\cdot$ (« morphisme d'algèbres » seulement à constante près).

> [!info]- Preuve (Fubini)
> $\iint|f(y)g(x-y)|=\|f\|_1\|g\|_1$ licite : $\mathcal F[f*g](k)=\alpha\int f(y)e^{-i\gamma ky}dy\int g(u)e^{-i\gamma ku}du=\tilde f\tilde g/\alpha$. Produit : écrire $f=\mathcal F^{-1}\tilde f$ (inversion) puis Fubini : $\mathcal F[fg](k)=\alpha\beta\int\tilde f(q)\!\int g(x)e^{-i\gamma(k-q)x}dxdq=\beta(\tilde f*\tilde g)(k)$.

## 4. Espace de Schwartz, inversion

$\mathcal S(\mathbb R)=\{f\in C^\infty:\ p_{a,b}(f)=\sup_x|x^a\partial^bf|<\infty\ \forall a,b\}$ (Fréchet). $C_c^\infty\subset\mathcal S\subset L^p$ ($1\le p\le\infty$), dense dans $L^2$.

> [!warning] $L^1$ et $L^2$ ne sont pas emboîtés sur $\mathbb R$
> $|x|^{-1/2}\mathbf 1_{(0,1)}\in L^1\setminus L^2$ et $(1+|x|)^{-1}\in L^2\setminus L^1$. $\mathcal F$ se construit sur $L^2$ par densité de $\mathcal S$, pas par une inclusion.

| Énoncé | Schéma de preuve |
|---|---|
| $\mathcal F:\mathcal S\to\mathcal S$ linéaire continu | $k^b\partial_k^a\tilde f=(i\gamma)^{-b}(-i\gamma)^a\mathcal F[\partial^b(x^af)]$ ; $\|\cdot\|_1\le C\sum p_{a',b'}$ ($\int(1+x^2)^{-1}<\infty$) |
| Gaussienne : $\mathcal F[e^{-x^2/2}]=\alpha\sqrt{2\pi}\,e^{-\gamma^2k^2/2}$ | $g'=-\gamma^2kg$, $g(0)=\sqrt{2\pi}$ |
| **Inversion** $\mathcal F^{-1}\mathcal F=\mathrm{Id}=\mathcal F\mathcal F^{-1}$ sur $\mathcal S$ | régularisation gaussienne $\varepsilon\to0$ (ci-dessous) |
| **Parseval** $\langle\tilde f,\tilde g\rangle=\frac{\bar\alpha}\beta\langle f,g\rangle=\frac{2\pi|\alpha|^2}\gamma\langle f,g\rangle$ | Fubini + inversion |
| **Plancherel** : prolongement unique borné, bijectif, $\|\mathcal Ff\|_2^2=\frac{2\pi|\alpha|^2}\gamma\|f\|_2^2$ | densité de $\mathcal S$, image fermée dense |

> [!success] Plancherel
> $\mathcal F|_{\mathcal S}$ se prolonge de façon unique en opérateur borné bijectif de $L^2$, qui coïncide avec l'intégrale sur $L^1\cap L^2$, et $\mathcal Ff=\lim_{R\to\infty}\alpha\int_{-R}^Rfe^{-i\gamma kx}dx$ dans $L^2$. Il est **unitaire ssi** $|\alpha|=|\beta|$ ; alors $\mathcal F^*=\mathcal F^{-1}$.

> [!info]- Preuve de l'inversion
> Soit $I_\varepsilon(x)=\beta\int\tilde f(k)e^{i\gamma kx-\varepsilon^2\gamma^2k^2/2}dk$. Comme $\tilde f\in L^1$, $I_\varepsilon\to\mathcal F^{-1}\tilde f$ (convergence dominée). Fubini et le lemme gaussien (échelle $\varepsilon$) :
> $$I_\varepsilon(x)=\alpha\beta\!\int\! f(y)\Big[\int e^{-i\gamma k(y-x)-\varepsilon^2\gamma^2k^2/2}dk\Big]dy=\frac{2\pi\alpha\beta}{\gamma}\int f(x+\varepsilon u)\frac{e^{-u^2/2}}{\sqrt{2\pi}}du\to f(x),$$
> car $2\pi\alpha\beta/\gamma=1$ et $f$ est bornée continue. (Constante du crochet vérifiée : $\int e^{-\varepsilon^2\gamma^2k^2/2-i\gamma ks}dk=\frac{\sqrt{2\pi}}{\varepsilon\gamma}e^{-s^2/2\varepsilon^2}$.) L'autre égalité : même preuve avec les rôles échangés. Bicontinuité : $\mathcal F^{-1}=\frac\beta\alpha\Pi\mathcal F$.

> [!info]- Preuve de Parseval et Plancherel
> $\overline{\tilde f(k)}=\bar\alpha\int\bar f(x)e^{+i\gamma kx}dx$. Fubini ($f,\tilde g\in L^1$) :
> $$\langle\tilde f,\tilde g\rangle=\bar\alpha\int\bar f(x)\Big[\int\tilde g(k)e^{i\gamma kx}dk\Big]dx=\frac{\bar\alpha}\beta\int\bar f\,\mathcal F^{-1}\tilde g=\frac{\bar\alpha}\beta\langle f,g\rangle,\qquad \frac{\bar\alpha}\beta=\frac{2\pi|\alpha|^2}\gamma>0 .$$
> Donc $\mathcal F|_{\mathcal S}$ est un multiple d'isométrie : extension unique par complétude. Image fermée contenant $\mathcal S$ (dense) : surjectif. Pour $f\in L^1\cap L^2$, $f_n\in\mathcal S$, $f_n\to f$ dans $L^1$ et $L^2$ : $\tilde f_n\to\tilde f$ uniformément et dans $L^2$ ; mêmes limites. Enfin $f\mathbf 1_{[-R,R]}\to f$ dans $L^2$.

> [!tip]- Test numérique de la constante de Plancherel
> Pour $\alpha=0{,}7$, $\gamma=1{,}3$, $f=e^{-x^2/2}(1+x)$ : $\|\tilde f\|^2/\|f\|^2=2{,}368278$ numériquement, et $2\pi\alpha^2/\gamma=2{,}368278$. Dilatation $|a|\tilde f(ak)$ ($a=2$) et inversion avec $\beta=\gamma/2\pi\alpha$ : erreurs $\le4\cdot10^{-11}$ (scripts des sources, relancés).

> [!success] Heisenberg–Pauli–Weyl
> $f\in\mathcal S$, $\|f\|_2=1$, $\alpha=\beta=\sqrt{\gamma/2\pi}$ : $\|xf\|_2\,\|k\tilde f\|_2\ge\frac1{2\gamma}$, égalité ssi $f=c\,e^{-\lambda x^2}$, $\lambda>0$.

*Preuve* : $\|k\tilde f\|=\gamma^{-1}\|f'\|$ (Plancherel + dualité) ; $1=-\int x(|f|^2)'=-2\operatorname{Re}\int x\bar ff'\le2\|xf\|\|f'\|$ ; égalité ssi $f'=-2\lambda xf$. Avec $\gamma=1/\hbar$ : $\Delta x\Delta p\ge\hbar/2$ (inégalité générale de Robertson dans [[Maths 05 Fourier et mecanique quantique]]).

## 5. Séries de Fourier sur $\mathbb T_a=\mathbb R/a\mathbb Z$

$e_n(x)=a^{-1/2}e^{2\pi inx/a}$, $c_n(f)=\frac1a\int_0^afe^{-2\pi inx/a}dx$. Rappel de Hilbert : [[Maths 01 Algebre lineaire et Hilbert]].

> [!success] Riesz–Fischer
> $(e_n)_{n\in\mathbb Z}$ est une base hilbertienne de $L^2(\mathbb T_a)$ ; $f\mapsto(\sqrt a\,c_n)$ est unitaire $L^2(\mathbb T_a)\to\ell^2(\mathbb Z)$ ; $\int_0^a|f|^2=a\sum|c_n|^2$.
> Variantes sur $(0,L)$ : $\sqrt{2/L}\sin(N\pi x/L)$ (prolongement impair), ou $\sqrt{1/L},\sqrt{2/L}\cos(N\pi x/L)$ (pair).

Totalité : noyau de Fejér $K_N(y)=\frac1{N+1}\big(\frac{\sin((N+1)y/2)}{\sin(y/2)}\big)^2\ge0$, d'intégrale moyenne $1$, $\sigma_Nf\to f$ uniformément pour $f$ continue : polynômes trigonométriques denses dans $C(\mathbb T)$, donc dans $L^2$.

| Convergence | Résultat |
|---|---|
| $L^2$ | sans hypothèse, Parseval |
| uniforme | Fejér (Cesàro) pour $f$ continue ; la série elle-même peut diverger en un point pour $f$ continue (du Bois-Reymond) |
| ponctuelle (Dini) | $\int_0^\delta\big|\frac{f(x+t)+f(x-t)}2-s\big|\frac{dt}t<\infty\Rightarrow S_Nf(x)\to s$ (vrai si $f$ dérivable, lipschitzienne, à variation bornée avec $s$ = moyenne des limites latérales) |
| Gibbs | dépassement $\approx9\%$ du saut, persistant |

> [!info]- Preuve de Dini
> $S_Nf(x)-s=\frac1{2\pi}\int_0^\pi[f(x+t)+f(x-t)-2s]\frac{\sin((N+\frac12)t)}{\sin(t/2)}dt$. La fonction $h(t)=[\dots]/\sin(t/2)$ est dans $L^1(0,\pi)$ ($\sin(t/2)\ge t/\pi$) ; Riemann–Lebesgue (périodique) conclut.

> [!example]- Calcul : $\sum_{n=0}^ND_n$ et noyau de Fejér
> $D_n(x)=\sum_{|k|\le n}e^{ikx}=\frac{\sin((n+\frac12)x)}{\sin(x/2)}$. Comme $\sum_{n=0}^N\sin((n+\frac12)x)=\frac{1-\cos((N+1)x)}{2\sin(x/2)}$, on a $\sum_{n\le N}D_n=\frac{\sin^2((N+1)x/2)}{\sin^2(x/2)}$ : positivité. Pour $\delta\le|x|\le\pi$, $K_N\le\frac1{(N+1)\sin^2(\delta/2)}\to0$.

### Périodisation = échantillonnage

> [!success] Coefficients d'une périodisée
> $g\in L^1(\mathbb R)$, $\mathsf P_ag(x)=\sum_ng(x+na)$ converge dans $L^1(\mathbb T_a)$ avec $\|\mathsf P_ag\|\le\|g\|_1$, et
> $$c_m(\mathsf P_ag)=\frac1{a\alpha}\,\tilde g(k_m),\qquad k_m=\frac{2\pi m}{\gamma a}.$$

Autrement dit le carré $L^1(\mathbb R)\xrightarrow{\mathsf P_a}L^1(\mathbb T_a)$, $\mathcal F$ vers $C_0$, $\frac1{a\alpha}\mathrm{ev}_{k_\bullet}$ vers $c_0(\mathbb Z)$, commute. C'est le noyau de la formule sommatoire de Poisson ([[Maths 04 Distributions peigne et Poisson]]).

> [!warning] Correction : le « carré d'isomorphismes unitaires » de l'annexe est mal posé
> L'annexe relie $\ell^2(\mathbb Z)$, $L^2([0,a])$, $L^2(\mathbb R)$ par séries de Fourier, « peigne de Dirac » et « périodisation » comme un carré commutatif d'unitaires. Les flèches verticales ne sont pas définies entre ces espaces de Hilbert : un peigne $\sum u_n\delta_{k_n}$ n'est pas dans $L^2(\mathbb R)$ et une fonction périodique non nulle non plus. Version correcte : le carré $L^1/C_0$ ci-dessus ; l'unitaire qui relie réellement $L^2(\mathbb R)$ aux séries de Fourier est la **transformée de Zak**.
> De plus l'annexe écrit « $\mathcal F[g](x)=\alpha\int_0^af\,e^{-i\gamma kx}dx$ » : il faut intégrer $g$ sur $\mathbb R$ (ou $\mathsf P_ag$ sur $[0,a]$).

### Transformée de Zak

$(\mathcal Z_af)(x,\theta)=\frac1{\sqrt{2\pi}}\sum_{n\in\mathbb Z}f(x+na)e^{-in\theta}$, $x\in[0,a)$, $\theta\in[0,2\pi)$.

> [!success] Zak
> $\mathcal Z_a$ est unitaire $L^2(\mathbb R)\to L^2([0,a)\times[0,2\pi))$, de réciproque $f(x+na)=\frac1{\sqrt{2\pi}}\int_0^{2\pi}(\mathcal Z_af)(x,\theta)e^{in\theta}d\theta$.

*Preuve* : $L^2(\mathbb R)=\bigoplus_nL^2([na,(n+1)a))\cong L^2([0,a);\ell^2(\mathbb Z))$ ; Riesz–Fischer en $\theta$ ; $\iint|\mathcal Zf|^2=\int_0^a\sum_n|f(x+na)|^2dx=\|f\|_2^2$.

$\theta=\gamma ka$ est le quasi-moment de Bloch ; $\mathcal Z_a$ diagonalise les translations de $a$ (théorie de Bloch–Floquet, établi). En $\theta=0$ : $\mathcal Z_af(x,0)=\mathsf P_af/\sqrt{2\pi}$, dont les coefficients sont $\tilde f(k_m)/(a\alpha)$.

> [!warning] Correction : signe de l'action des translations
> La source écrit que les translations de $a$ « agissent par $e^{i\theta}$ ». Avec $\tau_af=f(\cdot-a)$ (convention de l'article) : $(\mathcal Z_a\tau_af)(x,\theta)=\frac1{\sqrt{2\pi}}\sum_mf(x+(m-1)a)e^{-im\theta}=e^{-i\theta}(\mathcal Z_af)(x,\theta)$. C'est $f(\cdot+a)$ qui agit par $e^{+i\theta}$. Vérifié numériquement (rapport $=e^{-i\theta}$ à $10^{-15}$, $\theta=0{,}7$).

## 6. Transformée de Fourier discrète

$(F_N)_{jl}=N^{-1/2}e^{-2\pi ijl/N}$, $0\le j,l<N$ : unitaire, $F_N^2=\Pi_N:j\mapsto-j\bmod N$, $F_N^4=\mathrm{Id}$.

> [!success] Spectre de $F_N$ (McClellan–Parks 1972, via somme de Gauss)
> Valeurs propres dans $\{1,-i,-1,i\}$, de multiplicités $\lfloor N/4\rfloor+1$, $\lfloor(N+1)/4\rfloor$, $\lfloor(N+2)/4\rfloor$, $\lfloor(N-1)/4\rfloor$.

**Vérifié** numériquement pour **tous** $N=1,\dots,60$ (les sources ne testaient que $N=8,\dots,11$). La matrice cyclique $T_N$ ($T_{jj}=2\cos(2\pi j/N)$, $T_{j,j\pm1}=1$ cyclique) commute avec $F_N$ (Grünbaum 1982) : commutateur $\le3\cdot10^{-14}$ pour $N=5,8,11,12,17$. $T_N$ est l'analogue discret de l'oscillateur $\frac12(X^2+P^2)$ dont les fonctions propres sont les fonctions d'Hermite ([[Maths 05 Fourier et mecanique quantique]]) ; la dégénérescence éventuelle de $T_N$ n'est pas étudiée ici (non vérifié).

## 7. Tableau récapitulatif

| Espace | $\mathcal F$ | Image | Inverse |
|---|---|---|---|
| $L^1$ | intégrale | $C_0$ (dense, $\ne C_0$) | si $\tilde f\in L^1$ : $\mathcal F^{-1}\tilde f=f$ p.p. |
| $\mathcal S$ | continu | $\mathcal S$ | $\mathcal F^{-1}=\frac\beta\alpha\Pi\mathcal F$ |
| $L^2$ | Plancherel | $L^2$ | unitaire ssi $|\alpha|^2=\gamma/2\pi$ |
| $\mathcal S'$ | par dualité | $\mathcal S'$ | [[Maths 04 Distributions peigne et Poisson]] |
| $\ell^2(\mathbb Z)\leftrightarrow L^2(\mathbb T_a)$ | séries | unitaire | Riesz–Fischer |
| $L^2(\mathbb R)\leftrightarrow L^2([0,a)\times[0,2\pi))$ | Zak | unitaire | formule inverse en $\theta$ |
| $\mathbb C^N$ | $F_N$ | unitaire | $F_N^*$ |

> [!question]- Piste de l'auteur : « la transformation de Fourier comme unique unitaire qui échange dérivation et multiplication »
> Précisée dans [[Maths 05 Fourier et mecanique quantique]] : un unitaire $W$ avec $WXW^{-1}=-P$, $WPW^{-1}=X$ vaut $e^{i\varphi}\mathcal F$ (commutant irréductible de la représentation de Weyl). Sans unitarité ou avec normalisations $(\alpha,\beta)$ quelconques : « à normalisation près ».

## Voir aussi
- [[Maths 04 Distributions peigne et Poisson]] : $\mathcal F$ sur $\mathcal S'$, Dirac, peigne, Poisson.
- [[Maths 05 Fourier et mecanique quantique]] : $X,P$, Weyl, Hermite, spectre de $\mathcal F$.
- [[Maths 06 Fourier ponts vers Bethe]] : d'Alembert, EDP, noyau de Lieb.
- [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]] : mêmes formules en convention $\mathcal F_{\alpha,\sigma}$, résolution de l'oscillateur forcé.
- [[Maths 01 Algebre lineaire et Hilbert]], [[Maths 02 Operateurs et theorie spectrale]] : Hilbert, opérateurs.
- [[Calcul 02 Equation de la chaleur et schemas]] : noyau de la chaleur et schémas.

> [!warning]- Erreurs corrigées dans les sources
> Erreurs de l'annexe (déjà corrigées dans l'article ; recoupées et vérifiées ici) :
> 1. Dilatation : $\mathcal F[f(\cdot/a)]=|a|\tilde f(ak)$, et non $\frac1{|a|}\tilde f(k/a)$ (test numérique $4\cdot10^{-11}$).
> 2. Plancherel : $\langle\tilde f,\tilde g\rangle=\frac{\bar\alpha}\beta\langle f,g\rangle$ avec $\frac{\bar\alpha}\beta=\frac{2\pi|\alpha|^2}\gamma>0$ automatiquement ; la « condition sur les arguments » de l'annexe n'est que la réalité de $\gamma$ ; unitarité $|\alpha|=|\beta|$ (soit $\beta=\bar\alpha$), pas une condition d'arguments. $\overline{\mathcal F}=\mathcal F^{-1}$ doit se lire $\mathcal F^*=\mathcal F^{-1}$.
> 3. « Morphisme d'algèbres » $\mathcal S\to\mathcal S$ avec $*$ : vrai seulement à la constante $\alpha$ (ou $\beta$) près.
> 4. Coquille $\mathcal F^{-1}D_x\mathcal F^{-1}=K$ $\to$ $\mathcal FD\mathcal F^{-1}=K$ ; signes $\mp$ incohérents dans l'annexe.
> 5. Séries de Fourier sur $[0,a]$ : base $e^{2\pi inx/a}$, non $e^{inx}$.
> 6. Diagramme d'unitaires $\ell^2/L^2[0,a]/L^2(\mathbb R)$ mal posé ; remplacé par le carré $L^1/C_0$ et Zak. Formule « $\mathcal F[g](x)=\alpha\int_0^af\dots$ » : intégrer sur $\mathbb R$.
> 7. Lacunes : preuves de Riemann–Lebesgue, inversion, Plancherel, densité de $\mathcal S$ absentes dans l'annexe.
>
> Ajouts de cette note : (a) signe de l'action des translations dans Zak ($e^{-i\theta}$ pour $f(\cdot-a)$) ; (b) multiplicités de $F_N$ vérifiées pour tout $N\le60$ ; (c) $\mathcal F(L^1)\ne C_0$ (hors sources) ; (d) tableau des incohérences de convention (collision $\gamma$ amortissement/échelle, signe en temps, noms $\gamma/\sigma$).
> Les 4 tests numériques sur $\mathcal S$ (valeurs propres d'Hermite, Plancherel, dilatation, inversion) sont reproduits.
