---
title: "Livre RH1 — Séries de Dirichlet, produit eulérien, équation fonctionnelle"
tags: [livre, riemann, dirichlet, zeta, equation-fonctionnelle, theta, bernoulli, caracteres, hadamard]
---

# Livre RH1 — Séries de Dirichlet, produit eulérien, équation fonctionnelle

> [!abstract] En bref
> Chapitres 17–18 du livre. On construit $\zeta$ et les fonctions $L$ **sans rien supposer sur RH** : factorisation unique $\Rightarrow$ produit eulérien $\Rightarrow$ $\sum 1/p=\infty$, Tchebychev, Mertens, $L(1,\chi)\neq0$ et théorème de Dirichlet (ch. 17) ; puis Poisson/thêta $\Rightarrow$ prolongement à $\mathbb C$, $\xi(s)=\xi(1-s)$, valeurs $\zeta(-m)$ et $\zeta(2k)$, équation fonctionnelle de $L(s,\chi)$, produit de Hadamard de $\xi$, $\sum_\rho\Re\frac1\rho=1+\frac\gamma2-\frac12\log4\pi$ et $|\gamma|>6{,}5$ (ch. 18).
> Suite : [[Livre RH2 Premiers formule explicite et zeros]] (PNT, formule explicite), [[Livre RH3 Matrices aleatoires et corps finis]] (comptage, Hardy, RMT, $\mathbb F_q$). Outils : [[Livre F4 Analyse complexe et fonctions entieres]] ($\Gamma$, Hadamard, holomorphie sous l'intégrale), [[Maths 04 Distributions peigne et Poisson]] (Poisson), vue d'ensemble : [[Livre 00 Etat de l art et structures communes]].

Notations : $p$ premier, $s=\sigma+it$, $e(x)=e^{2i\pi x}$, $\{x\}=x-\lfloor x\rfloor$, $\theta(t)=\sum_{n\in\mathbb Z}e^{-\pi n^2t}$ (thêta de Jacobi, à ne pas confondre avec $\theta(x)=\sum_{p\le x}\log p$), $\Lambda(n)$ von Mangoldt vs $\Lambda(s)$ fonction complétée.

---

## 1. Fonctions arithmétiques et séries de Dirichlet (ch. 17)

| Objet | Définition / énoncé | Idée de preuve |
|---|---|---|
| Convolution | $(f*g)(n)=\sum_{dm=n}f(d)g(m)$, neutre $e=\mathbf 1_{n=1}$ ; multiplicative $\Rightarrow$ stable par $*$ | bijection $(a,b)\mapsto ab$ des diviseurs de $m$ × diviseurs de $n$ si $\gcd(m,n)=1$ |
| Möbius | $\mu*\mathbf 1=e$, $F=f*\mathbf 1\iff f=F*\mu$ | associativité |
| von Mangoldt | $\Lambda(p^k)=\log p$ ; $\Lambda*\mathbf 1=\log$ ; $\psi(x)=\sum_{n\le x}\Lambda(n)$, $\theta(x)=\sum_{p\le x}\log p$ | $\sum_{d\mid n}\Lambda(d)=\sum_p\alpha_p\log p$ |
| Abel | $\sum_{n\le x}a_nf(n)=A(x)f(x)-\int_1^xA(t)f'(t)dt$ | $f(n)=f(x)-\int_n^xf'$, Fubini |
| Abscisses | $\sigma_c\le\sigma_a\le\sigma_c+1$ ; $D$ holomorphe sur $\sigma>\sigma_c$ | convergence uniforme en secteur (Abel sur les restes) |
| Intégrale | $A(x)=O(x^\beta)$, $\beta\ge0$ $\Rightarrow$ $D(s)=s\int_1^\infty A(t)t^{-s-1}dt$ pour $\sigma>\beta$ | Abel avec $f=t^{-s}$ |
| Unicité | $D(\sigma)=0$ pour $\sigma\gg1$ $\Rightarrow a\equiv0$ | $m^\sigma D(\sigma)\to a_m$ |
| **Landau** | $a_n\ge0$, $\sigma_c$ fini : $D$ n'a pas de prolongement holomorphe près de $\sigma_c$ | Taylor en $\sigma_1>\sigma_c$, termes $\ge0$, Tonelli |

> [!success]- Preuve de Landau (à connaître)
> Si $D$ se prolonge au disque $\Delta(\sigma_c,r)$, soit $\delta=r/4$, $\sigma_1=\sigma_c+\delta$. Pour $\eta>0$ petit, le disque $D(\sigma_1,\delta+\eta)$ est dans $\{\sigma>\sigma_c\}\cup\Delta$ : si $|z-\sigma_1|<\delta+\eta$ et $\Re z\le\sigma_c$,
> $$|z-\sigma_c|^2=|z-\sigma_1|^2-\delta^2+2\delta(\Re z-\sigma_c)\le2\delta\eta+\eta^2<r^2.$$
> La série de Taylor en $\sigma_1$ converge donc en $x=\sigma_c-\eta/2$ et, avec $D^{(k)}(\sigma_1)=\sum a_n(-\log n)^kn^{-\sigma_1}$,
> $$D(x)=\sum_k\sum_na_nn^{-\sigma_1}\frac{((\sigma_1-x)\log n)^k}{k!}.$$
> Tous les termes sont $\ge0$ : on échange, on obtient $\sum a_nn^{-x}<\infty$ avec $x<\sigma_c$ : contradiction. (La positivité est essentielle : $\eta(s)=\sum(-1)^{n+1}n^{-s}$ a $\sigma_c=0$ mais est entière.)

### Produit eulérien

> [!abstract] Théorème
> $f$ multiplicative, $\sum|f(n)|n^{-\sigma}<\infty$ : pour $\Re s\ge\sigma$, $\sum f(n)n^{-s}=\prod_p\sum_{k\ge0}f(p^k)p^{-ks}$.
> Pour $\sigma>1$ : $\zeta(s)=\prod_p(1-p^{-s})^{-1}=\exp g(s)\neq0$, $g=\sum_{p,k}\frac{p^{-ks}}k$, et $-\frac{\zeta'}{\zeta}(s)=\sum\Lambda(n)n^{-s}$.

> [!success]- Preuve et conséquence $\sum_p1/p=\infty$
> Produit fini sur $p\le N$ = $\sum_{n\in S_N}f(n)n^{-s}$ (factorisation unique) ; $S_N\supset\{1..N\}$ donc écart $\le\sum_{n>N}|f(n)|n^{-\sigma}$. Pour $\zeta$ : $e^{\sum_{p\le N}\sum_k p^{-ks}/k}$ est le produit partiel, d'où $e^g=\zeta$.
> Pour $\sigma>1$, $g(\sigma)=\sum_pp^{-\sigma}+H$, $0\le H\le\sum_p\frac1{p(p-1)}\le1$ ; $\zeta(\sigma)\ge\int_1^\infty t^{-\sigma}dt=\frac1{\sigma-1}\to\infty$ donc $\sum_pp^{-\sigma}\to\infty$ quand $\sigma\to1^+$, d'où $\sum1/p=\infty$ (Euler).

Exemples d'identités (toutes pour $\sigma>1$) :

| Série | Valeur |
|---|---|
| $\sum d(n)n^{-s}$ | $\zeta(s)^2$ |
| $\sum|\mu(n)|n^{-s}$ | $\zeta(s)/\zeta(2s)$ |
| $\sum\lambda(n)n^{-s}$ ($\lambda=(-1)^{\Omega}$) | $\zeta(2s)/\zeta(s)$ |
| $\sum\varphi(n)n^{-s}$ | $\zeta(s-1)/\zeta(s)$ ($\sigma>2$) |
| $\sum2^{\omega(n)}n^{-s}$ | $\zeta(s)^2/\zeta(2s)$ |
| $\sum d(n^2)n^{-s}$ | $\zeta(s)^3/\zeta(2s)$ |

---

## 2. Premier franchissement de $\sigma=1$ ; Tchebychev, Mertens

> [!abstract] Théorème (prolongement à $\sigma>0$)
> $\zeta(s)=\frac s{s-1}-s\int_1^\infty\{t\}t^{-s-1}dt$ sur $\sigma>0$ : méromorphe, seul pôle $s=1$ simple de résidu $1$ ; $\zeta(s)-\frac1{s-1}\to\gamma$ ; $\zeta<0$ sur $]0,1[$. Plus généralement, pour $\sigma>0$, $s\ne1$ : $\sum_{n\le x}n^{-s}=\frac{x^{1-s}}{1-s}+\zeta(s)+O_s(x^{-\sigma})$, d'où $\zeta(\tfrac12)=\lim(\sum_{n\le N}n^{-1/2}-2\sqrt N)$.

> [!success]- Preuve
> Prop. « intégrale » avec $A=\lfloor t\rfloor=t-\{t\}$. Limite en $1$ : $1-\int_1^\infty\{t\}t^{-2}dt=\lim_N(\sum_{n\le N}\frac1n-\log N)=\gamma$. Signe : $\frac s{s-1}<0$ et $-s\int\{t\}t^{-s-1}<0$ pour $s\in]0,1[$.

| Résultat | Énoncé | Preuve (2-4 lignes) |
|---|---|---|
| **Tchebychev** | $(x-2)\log2-\log(x+1)\le\psi(x)\le4x\log2$, $x\ge2$ | $\log\binom{2n}n=\sum_{p^k\le2n}(\lfloor\frac{2n}{p^k}\rfloor-2\lfloor\frac n{p^k}\rfloor)\log p$, parenthèse $\in\{0,1\}$ ; $\binom{2n}n\ge4^n/(2n+1)$ ; si $n<p^k\le2n$ elle vaut 1 d'où $\psi(2n)-\psi(n)\le2n\log2$, on somme sur $n=2^j$ |
| Erdős | $\theta(n)\le n\log4$ | $\prod_{m+1<p\le2m+1}p\mid\binom{2m+1}m\le4^m$, récurrence |
| Liens | $\psi-\theta=O(\sqrt x)$ ; $\pi(x)=\frac{\theta(x)}{\log x}+\int_2^x\frac{\theta(t)dt}{t\log^2t}$ ; $\pi\sim\frac x{\log x}\iff\psi\sim x$ | Abel avec $f=1/\log$ |
| **Mertens** | (i) $\sum_{n\le x}\frac{\Lambda(n)}n=\log x+O(1)$ ; (ii) $\sum_{p\le x}\frac{\log p}p=\log x+O(1)$ ; (iii) $\sum_{p\le x}\frac1p=\log\log x+M+O(\frac1{\log x})$ | (i) $\sum\log n=x\log x-x+O(\log x)=\sum_{d\le x}\Lambda(d)\lfloor x/d\rfloor$ ; (iii) Abel |
| Mertens 3 | $\prod_{p\le x}(1-\frac1p)\sim\frac{e^{-\gamma}}{\log x}$, et $M=\gamma-\sum_p(-\log(1-\frac1p)-\frac1p)\approx0{,}26150$ | comparer $\sum p^{-1-\delta}$ en $\delta\to0$ via $\zeta$ et via $\delta\int S(t)t^{-1-\delta}dt$ ; $\Gamma'(1)=-\gamma$ |
| Si $\psi(x)/x\to\ell$ | alors $\ell=1$ | (i) et Abel |

> [!example]- Quelques corollaires utiles (exercices du chapitre)
> - $p_n\asymp n\log n$ (Tchebychev) ; $\sum_{n\le x}\omega(n)=x\log\log x+Mx+O(x/\log x)$ ; **Turán** : $\sum_{n\le x}(\omega(n)-\log\log x)^2=O(x\log\log x)$, donc presque tout $n$ a $\log\log x+O((\log\log x)^{1/2+\varepsilon})$ facteurs premiers.
> - $\sum_{n\le x}d(n)=x\log x+(2\gamma-1)x+O(\sqrt x)$ (hyperbole de Dirichlet) ; $\Pr[\gcd(a,b)=1]\to6/\pi^2$ avec reste $O(\log N/N)$ ; $\sum_{n\le x}\varphi(n)=\frac3{\pi^2}x^2+O(x\log x)$.
> - $\frac1{2T}\int_{-T}^T|\zeta(\sigma+it)|^2dt\to\zeta(2\sigma)$ ($\sigma>1$, Parseval presque périodique).
> - Pólya–Vinogradov : $|\sum_{M<n\le M+N}\chi(n)|\le\sqrt p\log p$ ($\chi$ non trivial mod $p$).

---

## 3. Caractères, $L(1,\chi)\ne0$, théorème de Dirichlet

$G$ abélien fini : $|\widehat G|=|G|$ (prolonger caractère de $H$ à $\langle H,g\rangle$ : $m$ prolongements), orthogonalité $\sum_g\chi(g)=|G|\mathbf 1_{\chi=1}$, $\sum_\chi\chi(g)=|G|\mathbf 1_{g=1}$. Caractère de Dirichlet mod $q$ : $\chi(n)=\chi(n\bmod q)$ si $(n,q)=1$, $0$ sinon (complètement multiplicatif). Pour $\sigma>1$ : $L(s,\chi)=\prod_p(1-\chi(p)p^{-s})^{-1}=\exp g_\chi(s)$. $L(s,\chi_0)=\zeta(s)\prod_{p\mid q}(1-p^{-s})$ a un pôle en $1$ ; $\chi\ne\chi_0$ : sommes partielles bornées donc $L$ holomorphe sur $\sigma>0$.

> [!abstract] Théorème (non-annulation en 1, puis Dirichlet)
> (a) $\chi\ne\chi_0\Rightarrow L(1,\chi)\ne0$. (b) $\gcd(a,q)=1\Rightarrow\sum_{p\equiv a[q]}1/p=\infty$.

> [!success]- Preuve de (a)
> **Inégalité** : $\sum_\chi g_\chi(\sigma)=\varphi(q)\sum_{p^k\equiv1[q]}\frac{p^{-k\sigma}}k\ge0$, donc $\prod_\chi L(\sigma,\chi)\ge1$ pour $\sigma>1$.
> **$\chi\ne\bar\chi$** : $L(1,\chi)=0\Rightarrow L(1,\bar\chi)=0$ ; le produit a un pôle simple ($\chi_0$) et $\ge2$ zéros, il tend vers $0$ : contradiction.
> **$\chi$ réel** : $a=\mathbf 1*\chi\ge0$, $a(m^2)\ge1$ ; $F=\zeta L(\cdot,\chi)=\sum a(n)n^{-s}$. Si $L(1,\chi)=0$, $F$ est holomorphe sur $\sigma>0$, donc (Landau, $a\ge0$) la série converge pour tout $\sigma>0$ ; mais en $\sigma=\frac12$ : $\sum a(n)n^{-1/2}\ge\sum_m\frac1m=\infty$.

> [!success]- Preuve de (b)
> Orthogonalité appliquée à $p^ka^{-1}$ : $\frac1{\varphi(q)}\sum_\chi\overline{\chi(a)}g_\chi(\sigma)=\sum_{p\equiv a}p^{-\sigma}+O(1)$. $g_{\chi_0}\to+\infty$ ; pour $\chi\ne\chi_0$, $L(\cdot,\chi)$ est continue sans zéro sur $[1,2]$, admet un logarithme continu $h$, et $g_\chi-h\in2i\pi\mathbb Z$ est constante : $g_\chi$ reste bornée. Le membre de gauche diverge.

> [!tip]- À la main : $p\equiv1,3\pmod 4$
> $4p_1\cdots p_k-1$ a un facteur $\equiv3$ ; $(2p_1\cdots p_k)^2+1$ a ses facteurs premiers $\equiv1\pmod 4$ (l'ordre de $M$ vaut $4$ dans $(\mathbb Z/p)^*$). Et $L(1,\chi_4)=\frac\pi4$ (Leibniz).

> [!question]- Piste (auteur) : la positivité comme moteur
> Tout le chapitre repose sur des inégalités du type $\sum\Lambda(n)n^{-\sigma}\,P(\cos(t\log n))\ge0$. L'inégalité $3+4\cos\theta+\cos2\theta=2(1+\cos\theta)^2\ge0$ donne $\zeta(1+it)\neq0$ (voir [[Livre RH2 Premiers formule explicite et zeros]]), exactement comme $\prod_\chi L\ge1$ donne $L(1,\chi)\ne0$. L'analogue ultime est la positivité de Weil/Li (RH2) et celle de la forme $\deg(m-n\pi)$ pour Hasse ([[Livre RH3 Matrices aleatoires et corps finis]]).

---

## 4. Poisson décalée et équation fonctionnelle de $\zeta$ (ch. 18)

> [!abstract] Thêta décalée
> Pour $t>0$, $a\in\mathbb R$ :
> $$\sum_{n}e^{-\pi t(n+a)^2}=t^{-1/2}\sum_ke^{-\pi k^2/t}e(ka),\qquad\sum_n(n+a)e^{-\pi t(n+a)^2}=-i\,t^{-3/2}\sum_kk\,e^{-\pi k^2/t}e(ka).$$
> (Poisson sur la gaussienne translatée, voir [[Maths 04 Distributions peigne et Poisson]] ; la seconde est la dérivée en $a$. Image : noyau de la chaleur sur le cercle = somme sur les modes ou sur les images.) Cas $a=0$ : $\theta(t)=t^{-1/2}\theta(1/t)$.

> [!abstract] Théorème (Riemann)
> $\Lambda(s)=\pi^{-s/2}\Gamma(\frac s2)\zeta(s)$, $\xi(s)=\frac{s(s-1)}2\Lambda(s)$. Pour $s\ne0,1$ :
> $$\Lambda(s)=\frac1{s(s-1)}+\int_1^\infty\big(t^{s/2}+t^{(1-s)/2}\big)\omega(t)\frac{dt}t=\Lambda(1-s),\qquad\omega=\tfrac{\theta-1}2.$$
> Donc $\zeta$ est méromorphe sur $\mathbb C$ (seul pôle $s=1$), $\xi$ est **entière**, $\xi(s)=\xi(1-s)$, $\xi(0)=\xi(1)=\frac12$.

> [!success]- Preuve
> $\Lambda(s)=\int_0^\infty t^{s/2}\omega(t)\frac{dt}t$ ($\sigma>1$). Couper en $t=1$ ; sur $]0,1[$, $\omega(t)=t^{-1/2}\omega(1/t)+\frac{t^{-1/2}-1}2$ et $t\to1/t$ ; le terme $\frac{t^{-1/2}-1}2$ donne $\frac1{s-1}-\frac1s=\frac1{s(s-1)}$. L'intégrale sur $[1,\infty[$ est entière (décroissance $e^{-\pi t}$). $1/\Gamma(s/2)$ entière s'annule en $0$ : le pôle de $\Lambda$ en $0$ disparaît dans $\zeta$. Corollaire : $\eta(s)=(1-2^{1-s})\zeta(s)$ est entière.

| Formule | Énoncé | Preuve |
|---|---|---|
| Duplication | $\Gamma(x)\Gamma(x+\frac12)=2^{1-2x}\sqrt\pi\,\Gamma(2x)$ | $B(x,y)=\frac{\Gamma(x)\Gamma(y)}{\Gamma(x+y)}$ ; $B(x,x)=2^{1-2x}B(\frac12,x)$ via $u=(1-2t)^2$ |
| Forme dissymétrique | $\zeta(s)=2^s\pi^{s-1}\sin(\frac{\pi s}2)\Gamma(1-s)\zeta(1-s)$ | $\Lambda(s)=\Lambda(1-s)$ + duplication en $\frac{1-s}2$ + compléments |
| Bernoulli | $\frac x{e^x-1}=\sum B_n\frac{x^n}{n!}$ ; $\zeta(-m)=(-1)^m\frac{B_{m+1}}{m+1}$ ($m\ge0$) | $\Gamma(s)\zeta(s)=\int_0^\infty\frac{x^{s-1}}{e^x-1}dx$ ; développer en $0$ ; $1/\Gamma(s)\sim(-1)^mm!(s+m)$ en $-m$ |
| Euler | $\zeta(2k)=(-1)^{k+1}\frac{B_{2k}(2\pi)^{2k}}{2(2k)!}$ | forme dissymétrique en $s=1-2k$ |
| Zéros triviaux | dans $\sigma<0$ : exactement $-2k$, simples | $\Lambda(s)=\Lambda(1-s)$ holomorphe $\ne0$ pour $\sigma<0$ |
| Dérivées | $\zeta'(0)=-\frac12\log2\pi$ ; $\zeta'(-2k)=(-1)^k\frac{(2k)!}{2^{2k+1}\pi^{2k}}\zeta(2k+1)$ | dissymétrique, développement à l'ordre 1 |

Valeurs : $\zeta(0)=-\frac12$, $\zeta(-1)=-\frac1{12}$, $\zeta(-3)=\frac1{120}$, $\zeta(-5)=-\frac1{252}$, $\zeta(-7)=\frac1{240}$ ($B_8=-\frac1{30}$), $\zeta(4)=\frac{\pi^4}{90}$ ; $\zeta(2k+1)$ ne relève pas de ce mécanisme (sinus nul).

> [!example]- Régularisation « $1+2+3+\dots=-\frac1{12}$ »
> Euler–Maclaurin : $\sum_{n\ge1}nf(n\varepsilon)=\varepsilon^{-2}\int_0^\infty xf-\frac{f(0)}{12}+O(\varepsilon)$ pour $f\in\mathcal S$. La partie finie $-\frac1{12}=\zeta(-1)$ est universelle (ne dépend que de $f(0)=1$) ; le terme en $\varepsilon^{-2}$ est ce que l'on soustrait en effet Casimir. De même $\prod n=\sqrt{2\pi}$ signifie $e^{-\zeta'(0)}$. Voir [[QFT 05 Electromagnetisme et photons]] pour l'usage physique.

> [!example]- Une somme thermique (Matsubara)
> $\sum_{n\in\mathbb Z}\frac1{n^2+a^2}=\frac\pi a\coth\pi a$ : écrire $\frac1{n^2+a^2}=\pi\int_0^\infty e^{-\pi t(n^2+a^2)}dt$, utiliser $\theta(t)=t^{-1/2}\theta(1/t)$ et $\int_0^\infty e^{-\pi(au-k/u)^2}du=\frac1{2a}$ ; la somme géométrique $\sum_ke^{-2\pi a|k|}=\coth\pi a$ conclut. Même méthode : $Z(s)=\sum_{(m,n)\ne0}(m^2+n^2)^{-s}=4\zeta(s)L(s,\chi_4)$ a $\pi^{-s}\Gamma(s)Z(s)=\frac1{s(s-1)}+\int_1^\infty(t^s+t^{1-s})(\theta^2-1)\frac{dt}t$, résidu $\pi$ en $1$, $Z(0)=-1$.

---

## 5. Fonctions $L$ de Dirichlet

Caractère $\chi$ mod $q$ **primitif** : pour tout diviseur strict $q'$ de $q$ il existe $c\equiv1\,[q']$, $(c,q)=1$, $\chi(c)\neq1$. Parité $\chi(-1)=(-1)^\delta$ ; somme de Gauss $\tau(\chi)=\sum_{a\bmod q}\chi(a)e(a/q)$.

> [!abstract] Résultats
> 1. $\sum_a\chi(a)e(an/q)=\tau(\chi)\bar\chi(n)$ pour tout $n$ et $|\tau(\chi)|=\sqrt q$.
> 2. $\theta_\chi(t)=\sum_n\chi(n)n^\delta e^{-\pi n^2t/q}$ vérifie $\theta_\chi(t)=\epsilon(\chi)t^{-1/2-\delta}\theta_{\bar\chi}(1/t)$, $\epsilon(\chi)=\frac{\tau(\chi)}{i^\delta\sqrt q}$, $|\epsilon|=1$.
> 3. $\Lambda(s,\chi)=(q/\pi)^{(s+\delta)/2}\Gamma(\frac{s+\delta}2)L(s,\chi)$ est **entière** et $\Lambda(s,\chi)=\epsilon(\chi)\Lambda(1-s,\bar\chi)$ ($q>1$, $\chi$ primitif).
> 4. Zéros triviaux de $L(s,\chi)$ : $s=-\delta-2k$. Pour $\chi$ réel primitif, $\epsilon=1$ (Gauss, admis) ; vérifié sur $q=3,4,5$.

> [!success]- Preuve de 1–3
> (1) $\gcd(n,q)=1$ : $b=an$. Sinon $n/q=n'/q'$, $q'<q$, prendre $c$ de la définition : $a\to ac$ donne $S(n)=\chi(c)S(n)$ donc $0$. Parseval : $\sum_n|S(n)|^2=q\varphi(q)=|\tau|^2\varphi(q)$.
> (2) $n=a+mq$, appliquer la thêta décalée avec $qt$ et $a/q$, sommer en $a$ par (1) ; le préfacteur est $(-i)^\delta q^\delta(qt)^{-1/2-\delta}\tau=\epsilon\,t^{-1/2-\delta}$.
> (3) $\Lambda(s,\chi)=\frac12\int_0^\infty\theta_\chi t^{(s+\delta)/2}\frac{dt}t$ ($\theta_\chi$ n'a pas de terme $n=0$, donc **pas de pôle**) ; couper en $1$ et inverser :
> $$\Lambda(s,\chi)=\frac12\int_1^\infty\Big(\theta_\chi t^{\frac{s+\delta}2}+\epsilon(\chi)\theta_{\bar\chi}t^{\frac{1-s+\delta}2}\Big)\frac{dt}t.$$
> Comme $\tau(\bar\chi)=\chi(-1)\overline{\tau(\chi)}$, $\epsilon(\chi)\epsilon(\bar\chi)=1$, d'où l'équation fonctionnelle.

Valeurs : $L(0,\chi)=-\frac1q\sum_{a=1}^qa\chi(a)$ ($\chi\ne\chi_0$), via Hurwitz $\zeta(-m,a)=-\frac{B_{m+1}(a)}{m+1}$ ; pour $\chi$ réel impair, $L(1,\chi)=-\frac{\pi}{q^{3/2}}\sum a\chi(a)$ : $q=3$ : $\frac\pi{3\sqrt3}$ ; $q=4$ : $\frac\pi4$ ; $q=7$ : $\frac\pi{\sqrt7}$ ; $L(0,\chi_4)=\frac12$.

---

## 6. Produit de Hadamard de $\xi$ et premiers renseignements

> [!abstract] Théorème
> $\xi(s)=\frac12e^{Bs}\prod_\rho(1-\frac s\rho)e^{s/\rho}$ et
> $$-\frac{\zeta'}{\zeta}(s)=\frac1{s-1}-B-\frac12\log\pi+\frac12\frac{\Gamma'}{\Gamma}\Big(\frac s2+1\Big)-\sum_\rho\Big(\frac1{s-\rho}+\frac1\rho\Big).$$
> De plus $B=\frac12\log4\pi-1-\frac\gamma2\approx-0{,}0230957$ et $\sum_\rho\Re\frac1\rho=-B$, soit $\sum_\rho\frac1{\rho(1-\rho)}=2+\gamma-\log4\pi\approx0{,}04619$.

> [!success]- Preuve
> Hadamard ordre $1$ (voir [[Livre F4 Analyse complexe et fonctions entieres]]), $e^A=\xi(0)=\frac12$, dérivée logarithmique, comparée à $\xi=(s-1)\pi^{-s/2}\Gamma(\frac s2+1)\zeta$. Calcul de $B$ : $\frac{\xi'}\xi(1)=-\frac{\xi'}\xi(0)=-B$ par symétrie ; or $\frac{\zeta'}{\zeta}+\frac1{s-1}\to\gamma$ en 1, $\psi(\frac12)=-\gamma-2\log2$ (duplication), $\psi(\frac32)=\psi(\frac12)+2$, donc $\frac{\xi'}\xi(1)=\gamma-\frac12\log\pi+1-\frac\gamma2-\log2=\frac\gamma2+1-\frac12\log4\pi$. Enfin $-B=B+2\sum\Re\frac1\rho$ en prenant $\Re\frac{\xi'}{\xi}(1)$ et en permutant $\rho\leftrightarrow1-\rho$.

> [!tip]- Aucun zéro de hauteur $\le6{,}5$ (sans calcul de zéros)
> $\sum\Re\frac1\rho=-B<0{,}0231$, termes $\ge0$. Si $\beta=\frac12$ : $\rho,\bar\rho$ apportent $\frac1{1/4+\gamma^2}$ donc $\gamma^2>43{,}0$. Si $\beta\ne\frac12$ : quatre zéros $\rho,\bar\rho,1-\rho,1-\bar\rho$ apportent $\ge\frac2{1+\gamma^2}$, donc $\gamma^2>85$. Dans les deux cas $|\gamma|>6{,}5$ (le premier zéro est $14{,}1347$).

> [!example]- Une reformulation exacte de RH (exercice)
> $\sum_\rho\frac1{|\rho|^2}\ge-2B=2+\gamma-\log4\pi$, égalité **ssi** tous les $\Re\rho=\frac12$. Preuve : $D=\sum\frac{1-2\beta}{|\rho|^2}=\frac12\sum\frac{(1-2\beta)^2}{|\rho|^2|1-\rho|^2}\ge0$ (demi-somme par $\rho\mapsto1-\bar\rho$, $|1-\rho|^2-|\rho|^2=1-2\beta$). Aucun calcul fini ne peut établir l'égalité.

### Sur la droite critique : fonction $Z$ de Hardy

$\xi(\frac12+it)$ est réelle et paire. $Z(t)=\Lambda(\frac12+it)/|\pi^{-1/4-it/2}\Gamma(\frac14+\frac{it}2)|$ est réelle, $|Z|=|\zeta(\frac12+it)|$ ; un changement de signe de $Z$ donne un zéro sur la droite. Numériquement (mpmath, vérifié) : $Z(0)=\zeta(\frac12)=-1{,}4604$, $Z(10)=-1{,}549$, $Z(18)=2{,}337$, $Z(23)=-1{,}455$ ; zéros $14{,}1347,\ 21{,}0220,\ 25{,}0109,\ 30{,}4249,\ 32{,}9351$. Comptage rigoureux et suite : [[Livre RH3 Matrices aleatoires et corps finis]].

> [!question]- Piste : la symétrie ne suffit pas
> Modèle : $F_a=P_a\,\zeta$ avec $P_a(s)=1+a2^{-s}+2\cdot4^{-s}$. Alors $2^sP_a(s)=2^s+2^{1-s}+a$ est symétrique, donc $F_a$ a une équation fonctionnelle de même type, et les zéros de $P_a$ sont tous sur $\sigma=\frac12$ ssi $a^2\le8$ (racines de $x^2+ax+2$, $x=2^s$). Pour $a=-3$, $P=(1-2^{-s})(1-2^{1-s})$ s'annule sur $\sigma=0$ et $\sigma=1$. La condition $|a|\le2\sqrt2$ est la borne de Hasse pour $q=2$ : voir [[Livre RH3 Matrices aleatoires et corps finis]]. Autre mise en garde : Davenport–Heilbronn (admis) : équation fonctionnelle sans produit eulérien, zéros hors droite.

> [!question]- Piste : la représentation de Fourier de $\xi$ et Bruijn–Newman
> Avec $g(u)=e^{u/2}\omega(e^{2u})$ : $\xi(\frac12+it)=\frac12-2(t^2+\frac14)\int_0^\infty g\cos tu\,du=\int_0^\infty\Phi(u)\cos(tu)du$, $\Phi(u)=4\sum_{n\ge1}(2\pi^2n^4e^{9u/2}-3\pi n^2e^{5u/2})e^{-\pi n^2e^{2u}}>0$ (utilise $g'(0)=-\frac14$, qui vient de $\sum n^2e^{-\pi n^2}=\frac1{4\pi}\sum e^{-\pi n^2}$). Donc $|\xi(\frac12+it)|\le\xi(\frac12)$. Mais la positivité de $\Phi$ ne suffit pas : $\Phi_1=e^{-u^2/2}+e^{-u^2/8}>0$ a une transformée $\propto e^{-t^2/2}+2e^{-2t^2}>0$ dont tous les zéros sont complexes (et infinis). Le flot $\Phi\mapsto e^{\lambda u^2}\Phi$ définit la constante de de Bruijn–Newman $\Lambda_{dBN}$ : RH $\iff\Lambda_{dBN}\le0$ ; Rodgers–Tao ont prouvé $\Lambda_{dBN}\ge0$ (admis ici).

---

## 7. Vérifications numériques (scripts dans `/home/claude/vchk/rh/`)

| Quantité | Résultat | Accord |
|---|---|---|
| $B=\frac12\log4\pi-1-\frac\gamma2$ | $-0{,}023095709$ | ✓ source |
| $2+\gamma-\log4\pi$ | $0{,}0461914$ ; $\sum_{300\text{ paires}}\frac1{1/4+\gamma^2}=0{,}0430$ (queue en $\sim\frac{\log T}{T}$) | ✓ |
| $\zeta(-3,-5,-7),\zeta(4)$ | $\frac1{120},-\frac1{252},\frac1{240},\frac{\pi^4}{90}$ | ✓ |
| $\zeta'(0)$, $\zeta'(-2)$ | $-0{,}9189385=-\frac12\log2\pi$ ; $-0{,}0304485=-\frac{\zeta(3)}{4\pi^2}$ | ✓ |
| $L(1,\chi_{-3})$, $L(1,(\cdot/7))$, $L(0,\chi_4)$ | $\frac\pi{3\sqrt3}=0{,}60460$ ; $\frac\pi{\sqrt7}=1{,}18741$ ; $\frac12$ | ✓ |
| Constante de Mertens $M$ | $\gamma-H=0{,}261497$ (valeur connue $0{,}2614972$) | ✓ |
| $Z(0),Z(10),Z(18),Z(23)$ | $-1{,}4604,\ -1{,}5492,\ 2{,}3368,\ -1{,}4546$ | ✓ (figure et intervalles du ch. 21) |

## Voir aussi

- [[Livre RH2 Premiers formule explicite et zeros]] — suite directe : PNT, région sans zéro, formule explicite, équivalences de RH.
- [[Livre RH3 Matrices aleatoires et corps finis]] — comptage $N(T)$, Hardy, Montgomery–RMT, Hasse–Weil, annonces 2026.
- [[Livre F4 Analyse complexe et fonctions entieres]], [[Livre F1 Espaces metriques normes et Lebesgue]] (Tonelli/Fubini), [[Livre F6 Probabilites et calcul]] (Turán, Erdős–Kac).
- [[Maths 04 Distributions peigne et Poisson]], [[Maths 03 Transformee de Fourier L1 L2]] — Poisson, gaussiennes, $\theta$.
- [[Livre 00 Etat de l art et structures communes]] — où se situe RH parmi les autres problèmes.

> [!warning]- Erreurs corrigées dans les sources
> Aucune erreur mathématique majeure dans les chapitres 17–18 (toutes les formules centrales ont été revérifiées à la main et, quand numérique, avec mpmath/sympy). Corrections et précisions :
> 1. **Lemme d'Abel mal appliqué** (ch. 17, Tchebychev, Mertens (iii), $\pi$ vs $\theta$) : le lemme est énoncé pour $f\in C^1([1,x])$, mais il est utilisé avec $f=1/\log$, singulière en $t=1$. Version correcte : appliquer Abel sur $[a,x]$ avec $a\in]1,2[$ (par ex. $a=\frac32$), $A(t)=0$ pour $t<2$ ; le résultat est inchangé.
> 2. **Borne $|\gamma|>6{,}5$ (ch. 18)** : correcte, mais la preuve conclut avec une borne unique $\gamma^2>42{,}9$ alors que le cas $\beta\ne\frac12$ donne $\gamma^2>85$ ; la contrainte active est le cas $\beta=\frac12$ ($|\gamma|>6{,}56$). Précisé ci-dessus.
> 3. **Notation** : $\theta$ désigne trois objets (Tchebychev $\theta(x)$, Jacobi $\theta(t)$, Riemann–Siegel $\theta(t)$ au ch. 21) et $\Lambda$ deux ; j'ai explicité dans les notations.
> 4. **Hurwitz, deux écritures** : le ch. 18 écrit $\zeta(-m,a)=(-1)^mB_{m+1}(1-a)/(m+1)$ puis $-B_{m+1}(a)/(m+1)$ ; les deux sont équivalentes grâce à $B_n(1-y)=(-1)^nB_n(y)$ (vérifié), j'ai gardé la seconde.
> 5. Le ch. 17 renvoie au prolongement de $\eta$ comme « admis » ; il est démontré au ch. 18 (corollaire $\eta=(1-2^{1-s})\zeta$ entière), ce qui est cohérent.
> 6. Mention « annonces de 2026 » dans l'introduction du ch. 17 : **non vérifié** (voir [[Livre RH3 Matrices aleatoires et corps finis]] pour le détail) ; aucune démonstration de ces chapitres n'en dépend.
