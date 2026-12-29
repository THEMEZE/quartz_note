---
title: "Livre F4 — Analyse complexe et fonctions entières"
tags: [livre, fondations, analyse-complexe, cauchy, residus, hadamard, gamma, riemann]
---

# Livre F4 — Analyse complexe et fonctions entières

> [!abstract] En bref
> Chapitre 6 du livre. Fil rouge : la **rigidité** des fonctions holomorphes. On prouve Goursat → Cauchy → Liouville, zéros isolés, maximum, Weierstrass, **holomorphie sous l'intégrale** (qui règle le prolongement de $\zeta$, voir [[Livre RH1 Dirichlet et equation fonctionnelle]]), Cauchy global (Dixon), Laurent, résidus, Rouché/Hurwitz, produits infinis, **Jensen $\Rightarrow$ Hadamard**, et $\Gamma$ (produit de Weierstrass, compléments).
> Sortie principale : $\xi$ est entière d'ordre $1$ avec une infinité de zéros, $\sum 1/|\rho|=\infty$ ; c'est la base de [[Livre RH2 Premiers formule explicite et zeros]]. Prérequis : mesure/Fubini ([[Livre F1 Espaces metriques normes et Lebesgue]]) ; analogue réel : [[Maths 03 Transformee de Fourier L1 L2]].

Notations : $U\subset\mathbb C$ ouvert, $D(a,r)$ disque ouvert, $C_r(a)$ cercle direct, $\mathrm{Ind}_\Gamma(a)=\frac1{2i\pi}\int_\Gamma\frac{dw}{w-a}$.

---

## 1. Holomorphie et formule de Cauchy

$f$ holomorphe en $z$ $\iff$ différentiable au sens réel et $\partial_yf=i\,\partial_xf$ (Cauchy–Riemann : une $\mathbb R$-linéaire $h_1+ih_2\mapsto\alpha h_1+\beta h_2$ est $\mathbb C$-linéaire ssi $\beta=i\alpha$). Séries entières : holomorphes dans leur disque, dérivables terme à terme.

| Résultat | Énoncé (hypothèses) | Idée de preuve |
|---|---|---|
| **Goursat** | $T$ triangle plein $\subset U$, $f$ continue sur $U$, holomorphe sauf en un point $q$ : $\int_{\partial T}f=0$ | quadrisection : $\lvert\int_{\partial T_n}f\rvert\ge4^{-n}\lvert I\rvert$, reste $o(\lvert z-z_0\rvert)$ de périmètre $2^{-n}\ell_0$ |
| Primitive | $U$ étoilé : $f$ a une primitive, $\int_\gamma f=0$ si $\gamma$ fermé | $F(z)=\int_{[c,z]}f$ + Goursat |
| **Cauchy (disque)** | $\overline{D(a,r)}\subset U$ : $f(z)=\frac1{2i\pi}\int_{C_r(a)}\frac{f(w)}{w-z}dw$ ; $f$ analytique, $\lvert f^{(n)}(a)\rvert\le\frac{n!}{r^n}\max_{C_r}\lvert f\rvert$ | appliquer Goursat à $\frac{f(w)-f(z)}{w-z}$ ; lemme « type Cauchy » : $\Phi(z)=\int_\gamma\frac{\varphi(w)}{w-z}dw$ est analytique |
| **Liouville** | entière bornée $\Rightarrow$ constante ; polynôme non constant a une racine | $\lvert f'(a)\rvert\le\sup\lvert f\rvert/r\to0$ ; $1/P$ |
| **Zéros isolés** | $U$ connexe, zéros avec point d'accumulation dans $U$ $\Rightarrow f\equiv0$ | $A=\{f^{(n)}=0\ \forall n\}$ ouvert et fermé |
| **Maximum** | $U$ connexe, $\lvert f\rvert$ a un max local $\Rightarrow f$ constante ; $U$ borné, $f\in C(\overline U)$ : $\max_{\overline U}\lvert f\rvert=\max_{\partial U}\lvert f\rvert$ | moyenne : $f(a)=\frac1{2\pi}\int f(a+re^{i\theta})d\theta$ |
| **Weierstrass** | $f_n\to f$ unif. sur compacts $\Rightarrow f$ holomorphe, $f_n^{(k)}\to f^{(k)}$ | passer à la limite dans Cauchy |

> [!success]- Preuve de Cauchy sur un disque
> $g(w)=\frac{f(w)-f(z)}{w-z}$ ($g(z)=f'(z)$) est continue, holomorphe hors de $z$ : $\int_{C_r}g=0$ (Goursat). Donc
> $$\int_{C_r(a)}\frac{f(w)}{w-z}dw=f(z)\int_{C_r(a)}\frac{dw}{w-z}.$$
> La fonction $z\mapsto\int_{C_r}\frac{dw}{w-z}$ a pour dérivée $\int\frac{dw}{(w-z)^2}=0$ (primitive $-1/(w-z)$) : constante sur le disque, égale à $2i\pi$ en $a$. Le lemme donne le développement : sur $D(a,r')$, $\frac1{w-z}=\sum\frac{(z-a)^n}{(w-a)^{n+1}}$ converge uniformément en $w\in C_r$.

> [!success]- Preuve du principe du maximum
> En un max local $a$, quitte à multiplier par une phase, $f(a)=\lvert f(a)\rvert$. Alors $\int_0^{2\pi}(\lvert f(a)\rvert-\operatorname{Re}f(a+re^{i\theta}))d\theta=0$ avec intégrande continu $\ge0$ : $\operatorname{Re}f=\lvert f(a)\rvert\ge\lvert f\rvert\ge\operatorname{Re}f$ sur les petits cercles, donc $f$ est constante près de $a$, puis partout (zéros isolés appliqués à $f-f(a)$). Second énoncé : le max sur le compact $\overline U$ est atteint ; s'il l'est dans $U$, $f$ est constante sur la composante de $a$, dont l'adhérence rencontre $\partial U$.

### Holomorphie sous l'intégrale

> [!abstract] Théorème (clé pour $\zeta$, $\Gamma$, $L$)
> $(X,\mu)$ $\sigma$-fini, $f:U\times X\to\mathbb C$ mesurable en $x$, holomorphe en $z$, avec $\lvert f(z,x)\rvert\le g_K(x)$ intégrable sur $K\times X$ pour tout compact $K\subset U$. Alors $F(z)=\int f(z,x)d\mu$ est holomorphe et $F^{(n)}=\int\partial_z^nf\,d\mu$.
> **Aucune domination de la dérivée** n'est requise (contraste avec le cas réel, voir [[Livre F1 Espaces metriques normes et Lebesgue]]).

Preuve : $F$ continue (convergence dominée) ; on intègre la formule de Cauchy sur $C_{2r}(a)$, Fubini est licite car l'intégrande est dominé par $g_K(x)/r$ ($K=\overline{D(a,2r)}$) ; $F(z)=\frac1{2i\pi}\int_{C_{2r}}\frac{F(w)}{w-z}dw$ et le lemme « type Cauchy » conclut. Application directe : $\Gamma(s)=\int_0^\infty t^{s-1}e^{-t}dt$ sur $\operatorname{Re}s\in[a,b]$, dominé par $(t^{a-1}+t^{b-1})e^{-t}$.

---

## 2. Indice, Laurent, résidus

- **Indice** : $\mathrm{Ind}_\Gamma$ est entier, constant sur les composantes de $\mathbb C\setminus\Gamma^*$, nul sur la composante non bornée (pour un lacet $\gamma$ sur $[0,1]$ : $E(t)=\exp\int_0^t\frac{\gamma'}{\gamma-a}$ vérifie $(E/(\gamma-a))'=0$, donc $E(1)=1$).
- **Cauchy global (Dixon)** : $f$ holomorphe sur $U$, $\Gamma$ cycle de $U$ avec $\mathrm{Ind}_\Gamma=0$ hors de $U$ : $\int_\Gamma f=0$ et $\mathrm{Ind}_\Gamma(z)f(z)=\frac1{2i\pi}\int_\Gamma\frac{f(w)}{w-z}dw$.
- **Laurent** : sur $r<\lvert z-a\rvert<R$, $f=\sum_{n\in\mathbb Z}c_n(z-a)^n$, $c_n=\frac1{2i\pi}\int_{C_s(a)}\frac{f(w)}{(w-a)^{n+1}}dw$.

| Singularité isolée en $a$ | Critère | Fait |
|---|---|---|
| effaçable | $c_n=0$, $n<0$ | équivaut à $f$ bornée près de $a$ (Riemann) |
| pôle d'ordre $m$ | $c_{-m}\ne0$, $c_n=0$ pour $n<-m$ | $\lvert f\rvert\to\infty$ |
| essentielle | sinon | **Casorati–Weierstrass** : $f(\text{voisinage épointé})$ dense dans $\mathbb C$ |

> [!abstract] Théorème des résidus
> $f$ holomorphe sur $U\setminus\{a_1,\dots,a_k\}$, $\Gamma$ cycle de $U\setminus\{a_j\}$, $\mathrm{Ind}_\Gamma=0$ hors de $U$ :
> $$\int_\Gamma f=2i\pi\sum_j\mathrm{Ind}_\Gamma(a_j)\,\mathrm{Res}(f,a_j).$$
> Preuve : $f-\sum_jP_j$ (parties principales) n'a que des singularités effaçables, d'intégrale nulle (Dixon) ; seul $n=-1$ n'a pas de primitive.

> [!abstract] Principe de l'argument et Rouché
> (a) $f$ méromorphe, sans zéro ni pôle sur $\partial D$ : $\frac1{2i\pi}\int_{\partial D}\frac{f'}f=N-P$ (avec multiplicités ; $f=(z-a)^mu$ donne $f'/f=\frac m{z-a}+\frac{u'}u$).
> (b) $f,g$ holomorphes, $\lvert g\rvert<\lvert f\rvert$ sur $\partial D$ : $f$ et $f+g$ ont autant de zéros dans $D$ ($N(t)$ pour $f+tg$ est entier et continu).
> **Hurwitz** : $f_n\to f\not\equiv0$ uniformément sur les compacts ($U$ connexe), zéro d'ordre $m$ en $a$ $\Rightarrow$ exactement $m$ zéros de $f_n$ dans $D(a,r)$ pour $n$ grand. Logarithme : $f$ sans zéro sur $U$ étoilé $\Rightarrow f=e^g$.

---

## 3. Produits infinis et facteurs de Weierstrass

**Produit normalement convergent.** Si $\sum\sup_K\lvert f_n\rvert<\infty$ pour tout compact $K$, alors $\prod(1+f_n)$ converge uniformément sur les compacts vers une fonction holomorphe, dont les zéros sont ceux des facteurs, et $\frac{P'}P=\sum\frac{f_n'}{1+f_n}$ (utilise $\lvert\operatorname{Log}(1+u)\rvert\le2\lvert u\rvert$ pour $\lvert u\rvert\le\frac12$).

**Facteurs** : $E_0(z)=1-z$, $E_p(z)=(1-z)\exp\big(z+\tfrac{z^2}2+\dots+\tfrac{z^p}p\big)$.

> [!success]- Lemme : $\lvert1-E_p(z)\rvert\le\lvert z\rvert^{p+1}$ pour $\lvert z\rvert\le1$
> $-E_p'(z)=z^p\exp\big(\sum_1^pz^k/k\big)$ (calcul direct : $(1-z)\sum_{k\le p} z^{k-1}=1-z^p$). Ses coefficients sont $\ge0$, donc $1-E_p(z)=\sum_{k\ge p+1}b_kz^k$ avec $b_k\ge0$ et $\sum b_k=1-E_p(1)=1$. D'où la borne.

**Zéros prescrits** : $\lvert a_n\rvert\to\infty$, $a_n\ne0$ : $\prod E_n(z/a_n)$ est entière de zéros exactement les $a_n$ ; si $\sum\lvert a_n\rvert^{-(p+1)}<\infty$, on peut remplacer $E_n$ par $E_p$ (pour $\lvert z\rvert\le R\le\lvert a_n\rvert/2$ : $\lvert E_n(z/a_n)-1\rvert\le2^{-(n+1)}$).

---

## 4. Jensen et Hadamard

> [!abstract] Poisson–Jensen
> $f$ holomorphe près de $\overline{D(0,R)}$, sans zéro sur le cercle, zéros $a_1,\dots,a_N$ dans le disque, $f(0)\ne0$ :
> $$\log\lvert f(0)\rvert+\sum_{j=1}^N\log\frac R{\lvert a_j\rvert}=\frac1{2\pi}\int_0^{2\pi}\log\lvert f(Re^{i\theta})\rvert\,d\theta.$$
> Et, pour $p\ge0$, $\lvert z\rvert<R$, $w=Re^{i\theta}$ :
> $$\Big(\frac{f'}f\Big)^{(p)}(z)=-p!\sum_j\frac1{(a_j-z)^{p+1}}+p!\sum_j\Big(\frac{\bar a_j}{R^2-\bar a_jz}\Big)^{p+1}+\frac{(p+1)!}{2\pi}\int_0^{2\pi}\frac{2w}{(w-z)^{p+2}}\log\lvert f(w)\rvert\,d\theta.$$

Preuve : $F=f\prod_j\frac{R^2-\bar a_jz}{R(z-a_j)}$ est sans zéro sur un disque $\supset\overline{D(0,R)}$ et $\lvert F\rvert=\lvert f\rvert$ sur le cercle ($\lvert R^2-\bar aw\rvert=R\lvert w-a\rvert$ pour $\lvert w\rvert=R$) ; $F=e^G$, et la **formule de Schwarz** $G(z)=i\operatorname{Im}G(0)+\frac1{2\pi}\int\frac{w+z}{w-z}\operatorname{Re}G\,d\theta$ donne tout (la moyenne en $0$ est Jensen ; dériver Schwarz donne $G'$ et $\frac{f'}f=G'+\sum(\frac1{z-a_j}+\frac{\bar a_j}{R^2-\bar a_jz})$).

**Ordre** : $\lvert f(z)\rvert\le Ce^{\lvert z\rvert^\alpha}$, ordre $\rho=\inf\alpha$. **Densité des zéros** : $n(r)\le C_\alpha r^\alpha$ ($\alpha>\rho$) et $\sum\lvert a_n\rvert^{-\beta}<\infty$ pour $\beta>\rho$ (Jensen sur $R\in]2r,3r[$ : chaque zéro $\lvert a\rvert\le r$ apporte $\ge\log2$).

> [!abstract] Factorisation de Hadamard
> $f\not\equiv0$ entière d'ordre fini $\rho$, $p=\lfloor\rho\rfloor$, $m$ l'ordre en $0$, $(a_n)$ les autres zéros. Il existe un polynôme $Q$, $\deg Q\le p$, tel que
> $$f(z)=z^me^{Q(z)}\prod_nE_p\Big(\frac z{a_n}\Big).$$

> [!success]- Schéma de preuve de Hadamard
> $P=\prod E_p(z/a_n)$ converge (densité des zéros, $p+1>\rho$) ; $f_1/P=e^Q$ avec $f_1=f/z^m$. Il reste $Q^{(p+1)}=0$. Appliquer Poisson–Jensen à $f_1$ avec $R\to\infty$ (évitant les $\lvert a_n\rvert$), $\rho<\alpha<p+1$ :
> - 2e somme : $\lvert\frac{\bar a_j}{R^2-\bar a_jz}\rvert\le\frac1{R-\lvert z\rvert}$, donc majorée par $n(R)(R-\lvert z\rvert)^{-(p+1)}=O(R^{\alpha-p-1})\to0$ ;
> - intégrale : $\int\frac{w\,d\theta}{(w-z)^{p+2}}=\frac1i\int_{C_R}\frac{dw}{(w-z)^{p+2}}=0$, on remplace $\log\lvert f_1\rvert$ par $\log\lvert f_1\rvert-\log M_R\le0$ ; par Jensen la moyenne de $\log M_R-\log\lvert f_1\rvert$ est $\le\log M_R-\log\lvert f_1(0)\rvert=O(R^\alpha)$ : intégrale $=O(R^{1+\alpha}(R-\lvert z\rvert)^{-(p+2)})\to0$.
>
> D'où $(f_1'/f_1)^{(p)}=-p!\sum(a_n-z)^{-(p+1)}$. Or $\frac{P'}P=\sum\big(\frac1{z-a_n}+\sum_{k=1}^p\frac{z^{k-1}}{a_n^k}\big)$ a la même dérivée $p$-ième (les polynômes de degré $\le p-1$ meurent), donc $Q^{(p+1)}=(f_1'/f_1-P'/P)^{(p)}=0$.

**Produit du sinus.** $\frac{\sin\pi z}{\pi z}$ entière, d'ordre $1$ (si $\rho<1$, $\sum n^{-\beta}$ convergerait pour un $\beta<1$), zéros simples en $\mathbb Z^*$ ; en groupant $\pm n$ : $e^{a+bz}\prod(1-z^2/n^2)$, parité $\Rightarrow b=0$, $f(0)=1\Rightarrow e^a=1$.
$$\sin\pi z=\pi z\prod_{n\ge1}\Big(1-\frac{z^2}{n^2}\Big)\quad(\text{vérifié numériquement}).$$

---

## 5. La fonction $\Gamma$

> [!abstract] Théorème
> $\Gamma(s)=\int_0^\infty t^{s-1}e^{-t}dt$ ($\operatorname{Re}s>0$) se prolonge méromorphiquement à $\mathbb C$, $\Gamma(s+1)=s\Gamma(s)$, pôles simples en $-n$ de résidu $\frac{(-1)^n}{n!}$, **jamais nulle**, $1/\Gamma$ entière,
> $$\frac1{\Gamma(s)}=s\,e^{\gamma s}\prod_{k\ge1}\Big(1+\frac sk\Big)e^{-s/k}.$$
> Compléments : $\Gamma(s)\Gamma(1-s)=\frac\pi{\sin\pi s}$, $\Gamma(\tfrac12)=\sqrt\pi$ ; duplication $\Gamma(s)\Gamma(s+\tfrac12)=2^{1-2s}\sqrt\pi\,\Gamma(2s)$.

Preuve du produit (formule de Gauss) : $I_n=\int_0^n(1-\frac tn)^nt^{s-1}dt\to\Gamma(s)$ (dominée, $(1-t/n)^n\le e^{-t}$), et $I_n=\frac{n!\,n^s}{s(s+1)\cdots(s+n)}$ (changement $t=nu$, $n$ IPP, i.e. $n^sB(s,n+1)$), donc $\frac1{I_n}=s\,e^{s(H_n-\ln n)}\prod_{k\le n}(1+\frac sk)e^{-s/k}$ ; $H_n-\ln n\to\gamma$ ; prolongement analytique. Compléments : $\frac1{\Gamma(s)\Gamma(-s)}=-s^2\prod(1-\frac{s^2}{k^2})$, $\Gamma(1-s)=-s\Gamma(-s)$, puis produit du sinus.

> [!info]- Lien avec $\zeta$
> $\Lambda(s)=\pi^{-s/2}\Gamma(s/2)\zeta(s)$ vérifie $\Lambda(s)=\Lambda(1-s)$. Les pôles de $\Gamma(s/2)$ en $s=-2,-4,\dots$ sont compensés par les zéros « triviaux » de $\zeta$ (car $\Lambda(-2k)=\Lambda(1+2k)$ est fini et non nul). Tous les autres zéros sont dans la bande critique $0<\operatorname{Re}s<1$. Détails : [[Livre RH1 Dirichlet et equation fonctionnelle]], [[Livre RH2 Premiers formule explicite et zeros]].

---

## 6. Exercices corrigés (choix)

> [!example]- 1. Calcul par résidus : $\int_{\mathbb R}\frac{dx}{1+x^4}=\frac\pi{\sqrt2}$ et lorentzienne
> Demi-disque supérieur de rayon $R>1$ ; arc en $O(R^{-3})$. Pôles simples intérieurs $z_1=e^{i\pi/4}$, $z_2=e^{3i\pi/4}$, résidus $\frac1{4z_j^3}=-\frac{z_j}4$ (car $z_j^4=-1$). Comme $z_1+z_2=i\sqrt2$ :
> $$2i\pi\Big(-\frac{i\sqrt2}4\Big)=\frac{\pi}{\sqrt2}.$$
> Lorentzienne : $\int\frac{\cos\xi x}{1+x^2}dx=\pi e^{-\lvert\xi\rvert}$ (résidu $\frac{e^{-\xi}}{2i}$ en $i$, arc $O(1/R)$). Le prolongement $e^{-\lvert\xi\rvert}$ est la transformée de Fourier de la lorentzienne : voir [[Maths 03 Transformee de Fourier L1 L2]]. Vérifié numériquement.

> [!example]- 2. Contour rectangulaire : $\int_{\mathbb R}\frac{e^{ax}}{1+e^x}dx=\frac\pi{\sin\pi a}$ ($0<a<1$), retrouve les compléments
> Rectangle de sommets $\pm R$, $\pm R+2i\pi$. Côtés verticaux : $O(e^{(a-1)R})$ et $O(e^{-aR})$. Côté haut $=-e^{2i\pi a}\times$ côté bas. Seul pôle : $i\pi$, résidu $\frac{e^{i\pi a}}{e^{i\pi}}=-e^{i\pi a}$. Donc $(1-e^{2i\pi a})I=-2i\pi e^{i\pi a}$, et $1-e^{2i\pi a}=-2ie^{i\pi a}\sin\pi a$ donne $I=\frac\pi{\sin\pi a}$. Avec $t=\frac1{1+e^x}$ : $I=\int_0^1t^{-a}(1-t)^{a-1}dt=B(1-a,a)=\Gamma(a)\Gamma(1-a)$ (puisque $\Gamma(a)\Gamma(b)=\Gamma(a+b)B(a,b)$, par Fubini sur $u=x+y$). Vérifié numériquement ($a=0{,}3;0{,}7$).

> [!example]- 3. Borel–Carathéodory : la partie réelle contrôle le module
> $f(0)=0$, $\operatorname{Re}f\le A$ sur $\overline{D(0,R)}$ ($A>0$). Alors $\lvert f\rvert\le\frac{2Ar}{R-r}$ sur $\lvert z\rvert\le r<R$.
> $\operatorname{Re}(2A-f)\ge A>0$ et $\lvert2A-f\rvert^2-\lvert f\rvert^2=4A(A-\operatorname{Re}f)\ge0$ : $g=\frac f{2A-f}$ est holomorphe, $\lvert g\rvert\le1$, $g(0)=0$ ; maximum sur $g/z$ : $\lvert g\rvert\le r/R$ ; et $f=\frac{2Ag}{1+g}$. Conséquence : entière avec $\operatorname{Re}f\le C(1+\lvert z\rvert^k)$ $\Rightarrow$ polynôme de degré $\le k$ (appliquer à $f-f(0)$, $r=R/2$, puis Cauchy). Test numérique : 2000 polynômes aléatoires, aucune violation.

> [!example]- 4. $\xi$ : ordre $1$ et infinité de zéros de $\zeta$
> $\xi(s)=\frac12+\frac{s(s-1)}2\int_1^\infty(t^{s/2}+t^{(1-s)/2})\omega(t)\frac{dt}t$, $\omega(t)=\sum_{n\ge1}e^{-\pi n^2t}$.
> 1. $\omega\le Ce^{-\pi t}$ : domination, holomorphie sous l'intégrale $\Rightarrow\xi$ entière ; $\xi(s)=\xi(1-s)$ ; $\xi=\frac{s(s-1)}2\pi^{-s/2}\Gamma(\frac s2)\zeta(s)$ pour $\operatorname{Re}s>1$ (en vérifiant : $\Lambda(s)=\frac1{s(s-1)}+\int_1^\infty\cdots$).
> 2. $\lvert s\rvert=r$ : $\int_1^\infty t^Me^{-\pi t}dt\le n!\le n^n$ ($n=\lceil M\rceil$), donc $\log\lvert\xi\rvert=O(r\log r)$, ordre $\le1$. Minoration : $\xi(\sigma)\ge$ (facteur) $\Gamma(\sigma/2)\gtrsim e^{\frac\sigma2\log\sigma-C\sigma}$, donc ordre exactement $1$, et pas de borne $e^{C\lvert s\rvert}$.
> 3. Zéros de $\xi$ = zéros non triviaux de $\zeta$ ; ils sont dans $0<\operatorname{Re}s<1$.
> 4. Fini $\Rightarrow\xi=e^{a+bs}\cdot$poly, $\lvert\xi\rvert\le e^{C\lvert s\rvert}$ : contradiction. Si $\sum\lvert\rho\rvert^{-1}<\infty$ : $\xi=e^{a+b's}\prod(1-s/\rho)$ et $\lvert\prod\rvert\le\exp(\lvert s\rvert\sum\lvert\rho\rvert^{-1})$ : même contradiction. Donc $\sum_\rho\lvert\rho\rvert^{-1}=\infty$ (alors que $\sum\lvert\rho\rvert^{-1-\varepsilon}<\infty$).

> [!example]- 5. $e^z=z$ a une infinité de solutions ; croissance polynomiale
> $f=e^z-z$ est d'ordre $\le1$. Si zéros en nombre fini : $f=Pe^{bz}$ (Hadamard, $p=1$). Sur $x\to-\infty$, $\lvert f(x)\rvert\sim\lvert x\rvert$ impose $\operatorname{Re}b=0$, $\deg P=1$ ; mais alors $\lvert f(x)\rvert=O(x)$ en $+\infty$, contredit $e^x$. Cauchy : $\lvert f\rvert\le C(1+\lvert z\rvert^k)\Rightarrow f^{(n)}(0)=0$ pour $n>k$.

> [!question]- Piste (Hurwitz et l'hypothèse de Riemann)
> Soit $\Xi(t)=\xi(\frac12+it)$ ; RH $\iff$ zéros de $\Xi$ réels. S'il existe des entières $F_n\to\Xi$ à zéros tous réels, RH est vraie (Hurwitz : un zéro non réel de $\Xi$ en créerait un pour $F_n$). Réciproque : produits partiels de Hadamard. Mais les polynômes de Taylor convergent aussi vers $\Xi$ : l'information « zéros réels des approximants » est le contenu manquant. L'équivalence **déplace** la difficulté sans la réduire. Un progrès demanderait des $F_n$ construits sans connaître les zéros, avec une raison structurelle (opérateur auto-adjoint, cf. [[Livre F3 Operateurs et theorie spectrale]], [[Livre RH3 Matrices aleatoires et corps finis]]).

> [!example]- 6. Autres exercices utiles (énoncé + résultat)
> - **Perron lissée** : $\frac1{2i\pi}\int_{c-i\infty}^{c+i\infty}\frac{y^s}{s^2}ds=\max(\ln y,0)$ (arc à gauche si $y\ge1$ : résidu $\ln y$ en $0$ ; à droite si $y<1$ : aucun pôle) ; d'où $\sum_{n\le x}a_n\ln\frac xn=\frac1{2i\pi}\int D(s)\frac{x^s}{s^2}ds$. C'est le point de départ de [[Livre RH2 Premiers formule explicite et zeros]].
> - **Lemme de Schwarz / automorphismes du disque** : $\lvert f(z)\rvert\le\lvert z\rvert$ si $f(0)=0$ ; $\mathrm{Aut}(\mathbb D)=\{z\mapsto\lambda\frac{a-z}{1-\bar az}\}$ (identité $1-\lvert\varphi_a\rvert^2=\frac{(1-\lvert a\rvert^2)(1-\lvert z\rvert^2)}{\lvert1-\bar az\rvert^2}$).
> - **$\zeta(2),\zeta(4)$** : $\pi\cot\pi z=\frac1z+\sum\frac{2z}{z^2-n^2}$ (dérivée logarithmique du sinus) donne $\pi z\cot\pi z=1-2\sum\zeta(2k)z^{2k}$, $x\cot x=1-\frac{x^2}3-\frac{x^4}{45}-\dots$, d'où $\zeta(2)=\frac{\pi^2}6$, $\zeta(4)=\frac{\pi^4}{90}$.
> - **Bergman** : $\mathcal B$ = holomorphes $L^2$ sur $\mathbb D$ est de Hilbert ($\lvert f(a)\rvert\le\frac{\lVert f\rVert_2}{\sqrt\pi\,r}$), base $\sqrt{\frac{n+1}\pi}z^n$, noyau reproduisant $K(z,w)=\frac1{\pi(1-z\bar w)^2}$ (vérifié numériquement). Cf. [[Livre F2 Hilbert distributions et Sobolev]].
> - **Rigidité du module** : $\lvert f\rvert$ constant $\Rightarrow f$ constante (Cauchy–Riemann sur $f$ et $\bar f=c^2/f$, sans maximum).

> [!example]- Test de validation (réponses courtes)
> $\bar z$ n'est holomorphe nulle part ($\partial_y\bar z=-i\ne i=i\partial_x\bar z$). $e^{1/z}$ : singularité essentielle, résidu $1$. $\sin(\pi/z)$ s'annule en $1/n$ : pas de contradiction car $0\notin\mathbb C^*$. $g(z)=\sum\frac{(-z)^n}{(2n)!}$ vérifie $g(w^2)=\cos w$ : ordre $\frac12$ ; si zéros en nombre fini, Hadamard ($p=0$) donnerait un polynôme.

---

## Voir aussi

- Suite : [[Livre RH1 Dirichlet et equation fonctionnelle]] (équation fonctionnelle, $\Lambda$, $\xi$), [[Livre RH2 Premiers formule explicite et zeros]] (Perron, formule explicite), [[Livre RH3 Matrices aleatoires et corps finis]].
- Fondations amont/parallèles : [[Livre F1 Espaces metriques normes et Lebesgue]], [[Livre F2 Hilbert distributions et Sobolev]], [[Livre F3 Operateurs et theorie spectrale]] ; ensuite [[Livre F5 Groupes de Lie topologie et varietes]] (formes/Stokes : Cauchy comme cas de Stokes) et [[Livre F6 Probabilites et calcul]] (gaussienne, $\Gamma$).
- Panorama : [[Livre 00 Etat de l art et structures communes]]. Côté physique : [[Maths 03 Transformee de Fourier L1 L2]], [[Maths 04 Distributions peigne et Poisson]] (Poisson/$\theta$ pour $\omega$).

> [!warning]- Erreurs corrigées dans les sources
> Relecture complète des énoncés et preuves du chapitre 6 (cours, 3 exercices complémentaires, ~20 exercices, test de validation) et **vérification numérique** (script `/home/claude/vchk/f4f5f6/chk.py`) de : produit du sinus, produit de $\Gamma$, compléments, duplication, Jensen (polynôme à 3 zéros dans le disque), $\int\frac{dx}{1+x^4}$, $\int\frac{e^{ax}}{1+e^x}$, lorentzienne, noyau de Bergman, $\zeta(2),\zeta(4)$, borne de Borel–Carathéodory. **Aucune erreur mathématique détectée.** Précisions (non des erreurs) :
> - Exercice $\xi$, q.3 : les zéros sont dans la bande **ouverte** $0<\operatorname{Re}s<1$ (puisque $\xi(0)=\xi(1)=\frac12$) ; la source écrit la bande fermée, ce qui est vrai mais plus faible. Ne pas confondre avec la non-annulation de $\zeta$ sur $\operatorname{Re}s=1$ (hors de portée de ce chapitre).
> - Exercice Borel–Carathéodory, q.2 : le « $A_R$ » doit être pris $>0$ et inclure $\lvert f(0)\rvert$ : $A_R=C(1+R^k)+\lvert f(0)\rvert$.
> - Théorème de Hadamard : la phrase « $Q$ de degré $\le p$ » exige $p=\lfloor\rho\rfloor$ ; pour $\rho$ entier on a $p=\rho$ et la preuve (avec $\rho<\alpha<p+1$) reste valable.
> - Renvois à des chapitres ultérieurs (19, 20, 30…) non vérifiés ici.
