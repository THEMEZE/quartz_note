---
title: "Livre RH2 — Théorème des nombres premiers, formule explicite, équivalences de RH"
tags: [livre, riemann, pnt, newman, region-sans-zero, formule-explicite, mertens, li, robin]
---

# Livre RH2 — Théorème des nombres premiers, formule explicite, équivalences de RH

> [!abstract] En bref
> Chapitres 19–20. (1) **PNT** $\psi(x)\sim x$ par le théorème taubérien de Newman, qui n'utilise que $\zeta(1+it)\ne0$. (2) **Région sans zéro** $\beta\le1-\frac c{\log|\gamma|}$ (positivité $3+4\cos+\cos2\cdot$ + $\xi'/\xi$) puis $\psi(x)=x+O(xe^{-a\sqrt{\log x}})$ par Perron lissé. (3) **Formule explicite** de Riemann–von Mangoldt $\psi_0(x)=x-\sum_\rho\frac{x^\rho}\rho-\log2\pi-\frac12\log(1-x^{-2})$, d'où « position des zéros $\Leftrightarrow$ qualité de l'erreur » et les équivalences de RH : $\psi,\theta,\pi$, Mertens (Littlewood), critère de Li ; Robin/Lagarias admis.
> Prérequis : [[Livre RH1 Dirichlet et equation fonctionnelle]] (Euler, Hadamard de $\xi$, Mertens). Suite : [[Livre RH3 Matrices aleatoires et corps finis]]. Outils : [[Livre F4 Analyse complexe et fonctions entieres]] (résidus, Borel–Carathéodory, trois cercles). Contexte : [[Livre 00 Etat de l art et structures communes]].

RH : tous les zéros non triviaux ont $\Re\rho=\frac12$ — c'est une **conjecture**. $\Theta=\sup\beta\in[\frac12,1]$. Une « équivalence » ci-dessous est un théorème « RH $\iff$ P » : elle ne dit rien sur la vérité de RH.

---

## 1. Première preuve du PNT : Newman

> [!abstract] Théorème taubérien (Newman)
> $f$ mesurable bornée ($|f|\le M$) sur $[0,\infty[$ ; si $g(z)=\int_0^\infty f(t)e^{-zt}dt$ ($\Re z>0$) se prolonge holomorphiquement à un voisinage de $\Re z\ge0$, alors $\int_0^Tf\to g(0)$.

> [!success]- Preuve
> $g_T(z)=\int_0^Tfe^{-zt}$ entière. Contour $C$ : bord de $\{|z|\le R,\Re z\ge-\delta\}$. Résidu en $0$ :
> $$g(0)-g_T(0)=\frac1{2i\pi}\oint_C(g-g_T)e^{zT}\Big(1+\frac{z^2}{R^2}\Big)\frac{dz}z.$$
> Sur $|z|=R$ : $|(1+z^2/R^2)/z|=2|x|/R^2$ ($x=\Re z$). Sur $C_+$ : $|g-g_T|\le Me^{-xT}/x$, intégrande $\le2M/R^2$. Sur $C_-$, la partie $g_T$ (entière) se déplace sur le demi-cercle gauche, même majoration. La partie $g$ sur $C_-$ tend vers $0$ (dominée, $e^{zT}\to0$). Donc $\limsup|g(0)-g_T(0)|\le\frac{2M}R$, $R\to\infty$.

> [!abstract] PNT (Hadamard, de la Vallée Poussin 1896)
> $\psi(x)\sim x$, donc $\pi(x)\sim x/\log x$.

> [!success]- Preuve
> $f(t)=\psi(e^t)e^{-t}-1$ est bornée (Tchebychev). Avec $-\frac{\zeta'}{\zeta}(s)=s\int_1^\infty\psi x^{-s-1}dx$, $s=z+1$ : $g(z)=\frac1{z+1}(-\frac{\zeta'}\zeta(z+1))-\frac1z$. Comme $\zeta\ne0$ sur $\sigma\ge1$ (positivité) et $-\frac{\zeta'}\zeta=\frac1{s-1}+h(s)$, $g(z)=\frac{h(z+1)-1}{z+1}$ se prolonge. Newman : $\int_1^\infty\frac{\psi(x)-x}{x^2}dx$ converge. Si $\psi(x)\ge\lambda x$ ($\lambda>1$) pour des $x$ arbitrairement grands, par croissance $\int_x^{\lambda x}\frac{\psi-t}{t^2}\ge\int_1^\lambda\frac{\lambda-u}{u^2}du>0$ constante : contredit Cauchy. Idem pour $\lambda<1$ sur $[\lambda x,x]$.

Variantes tirées de la même preuve :

| Énoncé | Idée |
|---|---|
| $\sum_{n\le x}\frac{\Lambda(n)}n=\log x-\gamma+o(1)$ | $\int_1^\infty\frac{\psi-t}{t^2}=h(1)-1=-\gamma-1$ |
| $M(x)=\sum_{n\le x}\mu(n)=o(x)$, $\sum\frac{\mu(n)}n=0$ | Newman pour $D=1/\zeta$ ; plus généralement $|a_n|\le1$, $D$ prolongeable près de $\sigma\ge1$ $\Rightarrow\sum a_n/n=D(1)$ |
| $\sum_{n\le x}\lambda(n)=o(x)$ | $\sum\lambda(n)n^{-s}=\zeta(2s)/\zeta(s)$ ; $L(x)=\sum_{d\le\sqrt x}M(x/d^2)$ |
| $p_n\sim n\log n$ ; $d_n=\mathrm{ppcm}(1..n)$ : $d_n^{1/n}\to e$ ; $\pi(2x)-\pi(x)\sim\frac x{\log x}$ ; $p_{n+1}/p_n\to1$ | $\log d_n=\psi(n)$ |
| PNT en progression : $\psi(x;q,a)\sim\frac x{\varphi(q)}$ | $\prod|L(\sigma)^3L(\sigma+it,\chi)^4L(\sigma+2it,\chi^2)|\ge1$ ; Newman |
| Premiers commençant par $m$ | un premier dans $]x,(1+\varepsilon)x]$ |

---

## 2. Région sans zéro et PNT avec reste

> [!abstract] Théorème (région de de la Vallée Poussin)
> Il existe $c>0$ tel que tout zéro non trivial vérifie $\beta\le1-\frac c{\log|\gamma|}$.

> [!success]- Preuve
> Lemme (digamma) : $|\frac{\Gamma'}\Gamma(z)|\le C\log(|z|+2)$ pour $\Re z\ge1$ (produit de Weierstrass, $|n+z|\ge n+1$). Lemme : pour $1<\sigma\le2$, $t\ge2$,
> $$-\Re\frac{\zeta'}\zeta(\sigma+it)\le A\log t-\sum_\rho\Re\frac1{s-\rho},\ \text{termes}\ge0$$
> (partie réelle de la formule de Hadamard de [[Livre RH1 Dirichlet et equation fonctionnelle]], on jette $-\sum\Re\frac1\rho\le0$). Avec $\rho=\beta+i\gamma$, $\gamma>6{,}5$, $L=\log\gamma$ :
> $$3\Big(-\frac{\zeta'}\zeta(\sigma)\Big)+4\Re\Big(-\frac{\zeta'}\zeta(\sigma+i\gamma)\Big)+\Re\Big(-\frac{\zeta'}\zeta(\sigma+2i\gamma)\Big)\ge0$$
> (car $3+4\cos\theta+\cos2\theta=2(1+\cos\theta)^2\ge0$). On majore le premier par $\frac1{\sigma-1}+A_0$, le deuxième en ne gardant que le zéro $\rho$ ($\frac1{\sigma-\beta}$), le troisième en jetant tous les zéros : $\frac4{\sigma-\beta}\le\frac3{\sigma-1}+KL$. Avec $\sigma=1+\frac1{2KL}$ : $\sigma-\beta\ge\frac4{7KL}$, donc $1-\beta\ge\frac1{14KL}$. Le coefficient décisif est $4>3$ : le zéro pèse plus que le pôle.

**Contrôle de $\zeta'/\zeta$.** $\sum_\rho\frac1{1+(T-\gamma)^2}\le C\log T$ (en $s=2+iT$), donc $O(\log T)$ zéros par fenêtre unité. Puis, dans la région $\sigma\ge1-\frac{c_1}{\log(|t|+2)}$ : $|\frac{\zeta'}\zeta(s)+\frac1{s-1}|\le C\log^2(|t|+2)$ (différence avec $s_1=2+it$, zéros proches : $\sigma-\beta\ge\frac c{2\log(t+1)}$).

> [!abstract] Théorème (de la Vallée Poussin)
> $\psi(x)=x+O(xe^{-a\sqrt{\log x}})$ et $\pi(x)=\mathrm{li}(x)+O(xe^{-a'\sqrt{\log x}})$, $\mathrm{li}(x)=\int_2^x\frac{dt}{\log t}$.

> [!success]- Preuve (Perron lissé)
> $\psi_1(x)=\int_0^x\psi=\frac1{2i\pi}\int_{(c)}(-\frac{\zeta'}\zeta)\frac{x^{s+1}}{s(s+1)}ds$ (noyau $\frac1{2i\pi}\int_{(c)}\frac{y^s}{s(s+1)}ds=(1-\frac1y)_+$). Déplacer jusqu'à $\sigma_0=1-\frac{c_1}{\log(T+2)}$, $|t|\le T$ : résidu $x^2/2$ en $s=1$ ; tête/queues $O(x^2\log^2T/T)$, côté gauche $O(x^{\sigma_0+1}\log T)$. Avec $T=e^{\sqrt{\log x}}$ : $\psi_1(x)=\frac{x^2}2+O(x^2e^{-b\sqrt{\log x}})$. Délissage par monotonie : $\frac{\psi_1(x)-\psi_1(x-h)}h\le\psi(x)\le\frac{\psi_1(x+h)-\psi_1(x)}h$, $h=x\sqrt{E(x)}$ donne $a=b/2$. Pour $\pi$ : $\pi=\mathrm{li}+\frac2{\log2}$-terme $+\frac R{\log x}+\int\frac R{t\log^2t}$.

| Zéros exclus pour | Erreur sur $\psi-x$ | Statut |
|---|---|---|
| $\sigma\ge1$ | $o(x)$ | démontré |
| $\sigma>1-c/\log|t|$ | $xe^{-a\sqrt{\log x}}$ | démontré |
| région de Vinogradov–Korobov (1958) : $1-c\,(\log t)^{-2/3}(\log\log t)^{-1/3}$ | $xe^{-a(\log x)^{3/5-\varepsilon}}$ | admis |
| $\sigma>\frac12$ (RH) | $\sqrt x\log^2x$ | conditionnel |

Règle générale : une région $\sigma\ge1-c\log^{-\lambda}t$ donne l'erreur $\exp(-a(\log x)^{1/(1+\lambda)})$ ($\lambda=1\to\sqrt{\log x}$, $\lambda=\frac23\to\frac35$).

> [!example]- Table numérique (vérifiée)
> | $x$ | $\pi(x)$ | $x/\log x$ | $\mathrm{li}(x)$ ($\int_2$) | $\mathrm{li}-\pi$ |
> |---|---|---|---|---|
> | $10^3$ | 168 | 145 | 177 | 8,56 |
> | $10^4$ | 1229 | 1086 | 1245 | 16,09 |
> | $10^5$ | 9592 | 8686 | 9629 | 36,76 |
> | $10^6$ | 78498 | 72382 | 78627 | 128,5 |
> | $10^7$ | 664579 | 620421 | 664917 | 338,4 |
> | $10^8$ | 5761455 | 5428681 | 5762208 | 753,3 |
>
> $\mathrm{li}(x)=\frac x{\log x}+\frac x{\log^2x}+\frac{2x}{\log^3x}+O(\frac x{\log^4x})$ : $\frac x{\log x-b}$ approche $\pi$ à $O(x/\log^3x)$ ssi $b=1$ (pas la constante $1{,}08366$ de Legendre). Littlewood : $\mathrm{li}-\pi$ change de signe une infinité de fois (admis).

> [!question]- Piste : zéros et qualité de l'erreur sont la même information
> Si $\psi(x)=x+O(x^\alpha)$, $\alpha<1$, alors $-\frac{\zeta'}\zeta(s)-\frac s{s-1}=s\int(\psi-x)x^{-s-1}dx$ est holomorphe sur $\sigma>\alpha$ : $\zeta$ n'a aucun zéro dans $\sigma>\alpha$, donc $\alpha\ge\frac12$. Plus fort (Landau sur $h=x^\alpha-\psi+x\ge0$) : pour $\alpha<\Theta$, $\psi(x)-x$ dépasse $\pm x^\alpha$ une infinité de fois ; donc $\psi-x$ change de signe infiniment souvent, inconditionnellement. Sous RH, $\limsup\frac{\psi-x}{\sqrt x}\ge\frac m{|\rho|}$ pour tout zéro $\rho$ (multiplicité $m$) ; avec $\rho_1$, $\approx\frac1{14{,}13}$.

---

## 3. La formule explicite (ch. 20)

**Perron tronqué.** $I=\frac1{2i\pi}\int_{c-iT}^{c+iT}\frac{y^s}sds$ : $|I-\delta(y)|\le y^c\min(1,\frac1{\pi T|\log y|})$ ($y\ne1$), $|I-\frac12|\le\frac c{\pi T}$. D'où, pour $x\ge3$, $c=1+\frac1{\log x}$, $2\le T\le2x$ :
$$\psi(x)=\frac1{2i\pi}\int_{c-iT}^{c+iT}\Big(-\frac{\zeta'}\zeta\Big)\frac{x^s}sds+O\Big(\frac{x\log^2x}T\Big).$$

**Bons contours.** Tout $[T,T+1]$ contient $T'$ avec $|\gamma-T'|\ge\frac1{C_0\log T}$ ; alors $|\frac{\zeta'}\zeta(\sigma\pm iT')|=O(\log^2T')$ pour $-1\le\sigma\le2$. À gauche, pour $\sigma\le-1$ ($|t|\ge2$ ou $\sigma$ impair) : $\frac{\zeta'}\zeta(s)=\log\pi-\frac12\frac{\Gamma'}\Gamma(1-\frac s2)+\frac\pi2\cot\frac{\pi s}2-\frac12\frac{\Gamma'}\Gamma(\frac{1-s}2)-\frac{\zeta'}\zeta(1-s)=O(\log|s|)$.

> [!abstract] Théorème (Riemann–von Mangoldt)
> (i) $x\ge3$, $2\le T\le x$ : $\psi(x)=x-\sum_{|\gamma|\le T}\frac{x^\rho}\rho+O(\frac{x\log^2x}T)$.
> (ii) Pour $x>1$ ($\psi_0=\psi-\frac12\Lambda(x)$) :
> $$\psi_0(x)=x-\lim_{T\to\infty}\sum_{|\gamma|\le T}\frac{x^\rho}\rho-\log2\pi-\frac12\log\Big(1-\frac1{x^2}\Big).$$

> [!success]- Provenance des termes (résidus de $-\frac{\zeta'}\zeta(s)\frac{x^s}s$)
> | Pôle | Résidu |
> |---|---|
> | $s=1$ | $x$ |
> | $s=\rho$ | $-\frac{x^\rho}\rho$ (avec multiplicité) |
> | $s=0$ | $-\frac{\zeta'}\zeta(0)=-\log2\pi$ (car $\frac{\zeta'}{\zeta}(0)=\log2\pi$, de $\zeta(0)=-\frac12$, $\zeta'(0)=-\frac12\log2\pi$) |
> | $s=-2k$ | $\frac{x^{-2k}}{2k}$, somme $-\frac12\log(1-x^{-2})$ |
>
> Rectangle de côté gauche $\Re s=-U$ ($U$ impair $\to\infty$) ; horizontaux $O(\frac{x^c\log^2T'}{T'\log x})$ ; passage de $T'$ à $T$ : $O(\log T)$ zéros de module $\le\frac xT$. La somme ne converge pas absolument ($\sum\frac1{|\rho|}=\infty$ : sinon $\psi_0$ serait continue en $2$ alors qu'elle saute de $\log2$).

> [!example]- Version lissée (absolument convergente) et formule test (Weil)
> $$\psi_1(x)=\frac{x^2}2-\sum_\rho\frac{x^{\rho+1}}{\rho(\rho+1)}-x\log2\pi+\frac{\zeta'}\zeta(-1)-\sum_{k\ge1}\frac{x^{1-2k}}{2k(2k-1)}.$$
> Vérifié : en $x=10{,}5$, $\psi_1=37{,}6802$. Pour $h\in C_c^\infty(]1,\infty[)$, $H(s)=\int h(x)x^{s-1}dx$ :
> $$\sum_n\Lambda(n)h(n)=H(1)-\sum_\rho H(\rho)-\sum_{k\ge1}H(-2k)\quad(\text{car }\textstyle\int h''(x)(x-n)_+dx=h(n)).$$
> C'est le point de départ des formulations de positivité de Weil ([[Livre RH3 Matrices aleatoires et corps finis]], analogue $\mathbb F_q$).

**Formule de Landau** (inconditionnelle) : $\sum_{0<\gamma\le T}x^\rho=-\frac T{2\pi}\Lambda(x)+O_x(\log^2T)$ : les zéros « détectent » les puissances de premiers.

> [!example]- Application : écarts entre premiers sous RH (Cramér)
> Avec $W=\psi_1(x+h)-2\psi_1(x)+\psi_1(x-h)=\sum\Lambda(n)(h-|n-x|)_+$ et la formule lissée : $W=h^2+O(h\sqrt x\log x)$ sous RH (chaque zéro $\le\min(\sqrt2h^2x^{-1/2},\frac{Cx^{3/2}}{\gamma^2})$, seuil $T=x/h$). Pour $h=C\sqrt x\log x$ avec $C$ grand, l'intervalle $]x-h,x+h[$ contient un premier : $p_{n+1}-p_n=O(\sqrt{p_n}\log p_n)$. (Moyenne : $\int_X^{2X}(\psi-x)^2dx=O(X^2)$ sous RH.) Legendre (un premier entre deux carrés) reste ouvert.

---

## 4. RH et nombres premiers

Lemme : $\sum_{|\gamma|\le T}\frac1{|\rho|}=O(\log^2T)$. Donc $\psi(x)=x+O(x^\Theta\log^2x)$ (prendre $T=x$) et $\Theta=\inf\{\alpha:\psi-x=O(x^\alpha)\}$.

> [!abstract] Équivalences arithmétiques
> Équivalents : (i) RH ; (ii) $\psi(x)=x+O(\sqrt x\log^2x)$ ; (iii) $\forall\varepsilon$, $\psi=x+O(x^{1/2+\varepsilon})$ ; (iv) $\theta(x)=x+O(\sqrt x\log^2x)$ ; (v) $\pi(x)=\mathrm{li}(x)+O(\sqrt x\log x)$.
> (iii)$\Rightarrow$(i) : $\Theta\le\frac12$ puis symétrie $\rho\to1-\rho$. (iv)$\Leftrightarrow$(v) par Abel : $\theta=\pi\log x-\int\frac\pi t$ et $\mathrm{li}\log x-\int_2^x\frac{\mathrm{li}}t=x-2$.

Sous RH : $\pi(x)-\mathrm{li}(x)=\frac{\psi(x)-x-\sqrt x}{\log x}+O(\frac{\sqrt x}{\log^2x})$ (le $-\sqrt x/\log x$ vient des carrés de premiers : biais de Tchebychev) ; $\pi(x+x^{1/2+\varepsilon})-\pi(x)\sim\frac{x^{1/2+\varepsilon}}{\log x}$ ; $\zeta(\frac12+it)=O(t^\varepsilon)$ (Lindelöf : borne $t^\varepsilon$ à droite via $\log\zeta$, à gauche via l'équation fonctionnelle, au milieu principe du maximum sur $\zeta(s)e^{(s-s_0)^2}$) ; $\psi_1(x)=\frac{x^2}2+O(x^{3/2})$ est même **équivalent** à RH (lissage : $\sum|\rho|^{-2}$ converge).

### Mertens et Liouville

> [!abstract] Théorème (Littlewood, 1912)
> RH $\iff$ $\forall\varepsilon$, $M(x)=\sum_{n\le x}\mu(n)=O(x^{1/2+\varepsilon})$ $\iff$ $L(x)=\sum_{n\le x}\lambda(n)=O(x^{1/2+\varepsilon})$.

> [!success]- Preuve
> ($\Leftarrow$) $\sum\mu n^{-s}$ holomorphe sur $\sigma>\frac12$ et $\zeta F=1$ : pas de zéro. Pour $\lambda$ : $\zeta\cdot\sum\lambda n^{-s}=\zeta(2s)$, un zéro $\rho$ avec $\beta>\frac12$ donnerait $\zeta(2\rho)=0$, $\Re2\rho>1$.
> ($\Rightarrow$) Perron tronqué avec $T=x$, puis déplacement vers $\sigma_0=\frac12+2\delta$ ; il faut majorer $1/\zeta$ : **trois cercles de Hadamard** ($M_2\le M_1^{1-\alpha}M_3^\alpha$, $\alpha=\frac{\log(r_2/r_1)}{\log(r_3/r_1)}$) appliqués à $L=\log\zeta$ autour de $a=\log t+it$, rayons $r_1=\sigma_1-1-\delta$ (dans $\sigma\ge1+\delta$, $|L|\le\log\zeta(1+\delta)$), $r_3=\sigma_1-\frac12-\delta$ (où Borel–Carathéodory donne $|L|\le C\log t$). On obtient $|L(\sigma+it)|\le C\log^{1-\delta}t$ donc $|1/\zeta|\le e^{C\log^{1-\delta}t}=O(t^\varepsilon)$ (Littlewood). Côtés horizontaux $O(x^\varepsilon)$, vertical $O(x^{\sigma_0+\varepsilon})$.

Sans hypothèse : $\limsup|M(x)|/\sqrt x>0$ (un zéro $\rho$ simple donne $\ge\frac1{|\rho\zeta'(\rho)|}$). La conjecture de Mertens $|M(x)|<\sqrt x$ est **fausse** (Odlyzko–te Riele 1985, admis ; pas de contre-exemple explicite connu à l'époque) : cela ne contredit pas RH (marge $x^\varepsilon$).

### Critère de Li

$\lambda_n=\sum_\rho\Re\big(1-(1-\frac1\rho)^n\big)$. Fonction génératrice : $\varphi(z)=\frac1{(1-z)^2}\frac{\xi'}\xi(\frac1{1-z})=\sum_{n\ge1}\lambda_nz^{n-1}$ (écrire $\frac1{(1-z)^2}\frac1{s-\rho}=\frac1{1-z}-\frac1{w-z}$, $w=1-\frac1\rho$).

> [!abstract] Théorème (Li, 1997)
> RH $\iff\lambda_n\ge0$ pour tout $n\ge1$.

> [!success]- Preuve
> ($\Rightarrow$) $\Re\rho=\frac12\Rightarrow|1-\frac1\rho|=1\Rightarrow\Re(1-w^n)\ge0$. ($\Leftarrow$) $\lambda_n\ge0$ + Pringsheim (coefficients positifs : singularité au point $R$ du rayon) : $\varphi$ est holomorphe près de $[0,1[$ (car $\xi(s)\ne0$ pour $s\ge1$), donc le rayon est $\ge1$ ; pas de pôle dans le disque, or $|z|<1\iff\Re s>\frac12$.

Valeurs (calculées, Taylor de $\varphi$ avec mpmath) : $\lambda_1=0{,}0230957$, $\lambda_2=0{,}0923457$, $\lambda_3=0{,}207639$, $\lambda_4=0{,}36879$, $\lambda_5=0{,}575543$. Sous RH, $0\le\lambda_n\le n^2\lambda_1$ (car $1-\cos n\vartheta=2\sin^2\frac{n\vartheta}2$) ; compatible : $\lambda_2=0{,}092346\le4\lambda_1=0{,}092383$. La positivité d'un nombre fini de $\lambda_n$ ne prouve rien.

Autres critères (admis) : Robin (1984) RH $\iff\sigma(n)<e^\gamma n\log\log n$ pour $n>5040$ ; Lagarias (2002) RH $\iff\sigma(n)\le H_n+e^{H_n}\log H_n$ pour $n\ge1$.

| Énoncé | Lien avec RH | Statut |
|---|---|---|
| $\psi=x+O(\sqrt x\log^2x)$, $\pi=\mathrm{li}+O(\sqrt x\log x)$ | équivalent | démontré |
| $M(x)=O(x^{1/2+\varepsilon})$ ; $L(x)=O(x^{1/2+\varepsilon})$ | équivalent | démontré |
| $\lambda_n\ge0$ | équivalent | démontré |
| Robin, Lagarias | équivalent | admis |
| $|M(x)|<\sqrt x$ | impliquerait RH | **faux** (admis) |

> [!question]- Piste : pourquoi positivité ?
> Li et Weil mettent RH sous forme « une quantité $\ge0$ ». La preuve de Hasse–Weil ([[Livre RH3 Matrices aleatoires et corps finis]]) est exactement une positivité de ce type ($\deg(m-n\pi)\ge0$). Une reformulation ne rend pas un problème plus facile, mais change les outils : pour $\zeta$ on ne connaît ni Frobenius ni forme positive.

---

## 5. Vérifications numériques (scripts `/home/claude/vchk/rh/chk*.py`)

| Quantité | Calcul | Source |
|---|---|---|
| table $\pi,\ x/\log x,\ \mathrm{li}$ | recalculée (sympy, mpmath) | ✓ |
| $\lambda_{1..5}$ | Taylor de $\varphi$ à 40 chiffres | ✓ |
| $\psi_1(10{,}5)$ | $37{,}68018$ | ✓ ($37{,}680$) |
| $\sum\frac1{|\rho|^2}$ sous RH | $2+\gamma-\log4\pi=0{,}046191$ | ✓ |
| $\zeta'/\zeta(0)=\log2\pi$ | $\zeta'(0)=-0{,}918939$, $\zeta(0)=-\frac12$ | ✓ |

## Voir aussi

- [[Livre RH1 Dirichlet et equation fonctionnelle]] — $\zeta$, Hadamard, $\sum\Re\frac1\rho$.
- [[Livre RH3 Matrices aleatoires et corps finis]] — comptage $N(T)$, Hardy, RMT, Hasse–Weil, annonces 2026.
- [[Livre F4 Analyse complexe et fonctions entieres]], [[Livre F6 Probabilites et calcul]] (moyennes, Cramér), [[Livre 00 Etat de l art et structures communes]].
- [[Maths 09 Physique statistique et dictionnaire]] — $\zeta$ comme fonction de partition de bosons d'énergies $\log p$.

> [!warning]- Erreurs corrigées dans les sources
> Aucune erreur majeure dans les chapitres 19–20 : tous les énoncés centraux ont été relus ligne à ligne et les valeurs numériques recalculées. Corrections / précisions :
> 1. **Abel sur $[1,x]$ avec $f=1/\log$** (preuve de $\pi$ via $\theta$, corollaire $\mathrm{li}$, Mertens) : voir [[Livre RH1 Dirichlet et equation fonctionnelle]] ; il faut appliquer le lemme sur $[\frac32,x]$.
> 2. **Constante de Legendre** : l'exercice titré « constante de Legendre » conclut $b=1$ (meilleur approximant asymptotique de $\pi$ par $x/(\log x-b)$) ; la constante historique $1{,}08366$ n'est **pas** optimale asymptotiquement. Titre trompeur, résultat correct.
> 3. **Perron tronqué, cas $x$ entier** : la proposition (a) exige $x\in\mathbb N+\frac12$ ; pour (b) ($\psi$) l'erreur $O(\log x)$ des deux entiers voisins est absorbée par $\frac{x\log^2x}T$ car $T\le2x$. Précision ajoutée.
> 4. **Théorème $\Theta$** : $\Theta=\inf\{\alpha\}$ — si $\Theta=1$ la borne $x^\Theta\log^2x$ est vide ; en fait $\Theta<1$ par la région sans zéro, donc l'énoncé est non trivial. Précisé.
> 5. **Annonces 2026** (renvois dans les introductions des ch. 19–20, « région plus large annoncée en 2026 ») : **non vérifié** ; aucune démonstration ne s'y appuie. Voir [[Livre RH3 Matrices aleatoires et corps finis]].
> 6. Vérifié sans correction : l'arithmétique de la région sans zéro ($\sigma-\beta\ge\frac4{7KL}$, $1-\beta\ge\frac1{14KL}$), les trois cercles et le calcul de $\lambda_n$.
