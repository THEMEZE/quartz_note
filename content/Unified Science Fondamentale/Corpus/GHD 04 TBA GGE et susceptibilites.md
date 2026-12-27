---
title: GHD 04 TBA GGE et susceptibilites
tags: [GHD, TBA, GGE, Yang-Yang, susceptibilites, Gaudin, Fredholm]
---

# GHD 04 — Charges, GGE, entropie de Yang–Yang, TBA, susceptibilités

> [!abstract] En bref
> - Sur un état de Bethe, $\hat Q[f]=\sum_jf(\theta_j)$. Un **GGE** est $e^{-\hat Q[w]}/Z$ ; $Z\simeq\int\mathcal D\rho\,e^{L(S_{YY}-W)}$ avec l'entropie de **Yang–Yang**, **concave**.
> - Point selle $\Rightarrow$ **TBA** : $\varepsilon=w-T\star\ln(1+e^{-\varepsilon})$, $\nu=(1+e^\varepsilon)^{-1}$ ; unique ; $T\to0$ : équation de Lieb ([[GHD 02 Ansatz de Bethe et limite thermodynamique]]).
> - Réponse : $\delta\varepsilon=(\delta w)^{\rm dr}$, $\delta\nu=-\nu(1-\nu)(\delta w)^{\rm dr}$ $\Rightarrow$ susceptibilités $C_{ij}=\int\rho_s\nu(1-\nu)h_i^{\rm dr}h_j^{\rm dr}$, $B_{ij}$ avec $v^{\rm eff}$ ; $AC=B$ symétrique (Onsager O1).
> - **Gaudin vs hessienne** : objets différents ; seuls les déterminants se rejoignent via $\det(1-T\nu)$ (N).

Notation : $T=\frac1\pi\frac c{c^2+\theta^2}$, $f^{\rm dr}=(1-T\nu)^{-1}f$, $\rho=\nu\rho_s$, $2\pi\rho_s=1^{\rm dr}$ ; $v^{\rm eff}=\theta^{\rm dr}/1^{\rm dr}$.

## 1. Charges et GGE

Sur $|\theta\rangle$ : $\hat Q[f]|\theta\rangle=\big(\sum_jf(\theta_j)\big)|\theta\rangle$ ; $f=1,\theta,\theta^2/2$ : nombre, impulsion, énergie ; $f=\theta^k$ : charges d'ordre supérieur ; charges quasi-locales = $f$ plus générales (complétude : littérature, hors cadre).
$$\hat\varrho_w=\frac{e^{-\hat Q[w]}}{Z[w]},\quad w=\sum_k\beta_kh_k,\quad w\ \text{continue},\ w(\theta)\ge b\theta^2-a\ (b>0)$$
(thermique : $w=\beta(\theta^2/2-\mu)$). Cumulants : $\langle\hat Q[f]\rangle=-\partial_s\ln Z[w+sf]$, $\langle\delta\hat Q[f]\delta\hat Q[g]\rangle=\partial_s\partial_t\ln Z[w+sf+tg]$.

## 2. Entropie de Yang–Yang et concavité

Pour $\rho\ge0$, $\rho_s=\frac1{2\pi}+T\rho$, $\rho\le\rho_s$ :
$$S_{YY}[\rho]=\int\big[\rho_s\ln\rho_s-\rho\ln\rho-(\rho_s-\rho)\ln(\rho_s-\rho)\big]=\int\rho_s\,h(\nu),\ \ h(\nu)=-\nu\ln\nu-(1-\nu)\ln(1-\nu).$$
$L\,S_{YY}$ = log du nombre de façons de choisir $L\rho\,d\theta$ nombres quantiques occupés parmi $L\rho_s\,d\theta$ (Stirling). $W[\rho]=\int w\rho$.

**Prop. (D).** $\rho\mapsto S_{YY}[\rho]-W[\rho]$ est concave sur $\{0\le\rho\le\rho_s[\rho]\}$.
*Preuve.* $s(a,b)=a\,h(b/a)=a\ln a-b\ln b-(a-b)\ln(a-b)$ est la perspective de $h$ concave, donc conjointement concave ; $(\rho_s,\rho)$ est **affine** en $\rho$ ; $W$ linéaire.

## 3. Équation TBA

**Théorème (E+D).** Un point critique $\rho_w$ de $S_{YY}-W$ avec $\nu\in(0,1)$ vérifie, pour $\varepsilon=\ln\frac{1-\nu}\nu$,
$$\boxed{\ \varepsilon(\theta)=w(\theta)-\int T(\theta-\alpha)\ln\big(1+e^{-\varepsilon(\alpha)}\big)d\alpha,\qquad\nu=\frac1{1+e^{\varepsilon}}\ }$$
et réciproquement (si $\nu\in L^1$). Ce point critique est un **maximum global**, **unique**.
*Existence* d'une solution $\nu\in L^1$ : admise (Yang–Yang 1969, **E**) ; l'itération $\varepsilon\mapsto w-T\ln(1+e^{-\varepsilon})$ depuis $\varepsilon_0=w$ est monotone décroissante (l'application est croissante).

> [!success]- Preuve (variation)
> $\delta\rho_s=T\delta\rho$ ; $\partial_as=\ln\frac a{a-b}=-\ln(1-\nu)$, $\partial_bs=\ln\frac{a-b}b=\ln\frac{1-\nu}\nu$. Donc par parité de $T$
> $$\delta S_{YY}=\int\Big[\ln\tfrac{1-\nu}\nu-T\star\ln(1-\nu)\Big]\delta\rho.$$
> $\delta(S_{YY}-W)=0\ \forall\delta\rho\iff\varepsilon=w+T\star\ln(1-\nu)$, et $\ln(1-\nu)=-\ln(1+e^{-\varepsilon})$. Maximum global par concavité ; unicité : deux maxima rendraient la hessienne dégénérée le long du segment, contredisant sa définie-négativité ([[GHD 05 Fluctuations]]).

**Cas thermique.** $w=\beta(\theta^2/2-\mu)$ : équation de Yang–Yang ; $n=\int\rho$, $e=\int\frac{\theta^2}2\rho$.

**Limite $\beta\to\infty$.** $\varepsilon=\beta\epsilon_0$, $\ln(1+e^{-\beta\epsilon_0})/\beta\to-\epsilon_0^-$ ($\epsilon_0^-=\min(\epsilon_0,0)$) donc
$$\epsilon_0(\theta)=\frac{\theta^2}2-\mu+\int T(\theta-\alpha)\epsilon_0^-(\alpha)d\alpha,\qquad\nu\to\mathbf 1_{\{\epsilon_0<0\}}=\mathbf 1_{[-K,K]},\ \epsilon_0(\pm K)=0,$$
et $\rho$ redonne l'équation de Lieb.

> [!warning]- Correction : signe de $T\star\epsilon_0^-$ à $T=0$
> La source (cours s5 et article §4.3) écrit $\epsilon_0=\theta^2/2-\mu-T\star\epsilon_0^-$. Le signe correct est **$+$** : $-T\star\ln(1+e^{-\varepsilon})\to-T\star(-\epsilon_0^-\beta)$. Vérifié numériquement (N, $c=1$) : TBA thermique à $\beta=40$, $\mu=1$ : $n=1{,}3354$, zéro de $\varepsilon$ en $K=1{,}7194$, $n_{\rm Lieb}(K)=1{,}3357$ ; l'équation du niveau de Fermi avec $+$ donne $\mu(K)=1{,}0001$ (✔), avec $-$ donne $\mu=1{,}763$ (✘). C'est aussi l'équation standard de l'énergie habillée de Lieb–Liniger $\epsilon-T\epsilon=\theta^2/2-\mu$ sur $[-K,K]$.

> [!info]- Quench et GGE
> Après une trempe, l'état stationnaire local est le GGE de multiplicateurs $w$ fixés par $\langle\hat Q[h_k]\rangle_0$ (Rigol *et al.*), ou, plus précisément, par l'« action de trempe » de Caux–Essler (qui ajoute à $\frac12S_{YY}$ le log des recouvrements). Le deuxième formalisme n'est pas développé ; son point selle est de même forme avec $w\to$ fonctionnelle de $\rho$, la hessienne étant modifiée par un terme local (piste P6 de l'article).

## 4. Réponse du point selle et susceptibilités

**Lemme (D).** $\delta\varepsilon=(\delta w)^{\rm dr}$, $\delta\nu=-\nu(1-\nu)(\delta w)^{\rm dr}$.
*Preuve* : $\delta\varepsilon=\delta w+T\big(\frac{e^{-\varepsilon}}{1+e^{-\varepsilon}}\delta\varepsilon\big)=\delta w+T(\nu\delta\varepsilon)$, i.e. $(1-T\nu)\delta\varepsilon=\delta w$ ; puis $\delta\nu=-\nu(1-\nu)\delta\varepsilon$.

**Prop. (D ; énoncé dans la littérature).** Pour $w=\sum\beta_kh_k$, $q_i=\int h_i\rho$, $j_i=\int v^{\rm eff}h_i\rho$ :
$$\frac{\partial q_i}{\partial\beta_j}=-C_{ij},\ \ C_{ij}=\int\rho_s\nu(1-\nu)\,h_i^{\rm dr}h_j^{\rm dr},\qquad\frac{\partial j_i}{\partial\beta_j}=-B_{ij},\ \ B_{ij}=\int\rho_s\nu(1-\nu)\,v^{\rm eff}h_i^{\rm dr}h_j^{\rm dr}.$$
$C=C^\top\ge0$, $B=B^\top$ ; le jacobien du flux $A=\partial j/\partial q$ vérifie $AC=B$ **symétrique** (propriété (O1) d'Onsager, cf. [[GHD 07 Transport et Onsager]]) ; $C_{ij}=\lim L\,\mathrm{Cov}(Q_i,Q_j)/L^2$ ([[GHD 05 Fluctuations]]).

> [!success]- Preuve
> Par symétrie du lemme d'habillage : $q_i=\frac1{2\pi}\int\nu h_i^{\rm dr}$, $j_i=\frac1{2\pi}\int\nu h_i^{\rm dr}\theta$ (car $\rho_sv^{\rm eff}=\theta^{\rm dr}/2\pi$). À $h_i$ fixé $\delta(f^{\rm dr})=(1-T\nu)^{-1}T(\delta\nu f^{\rm dr})$. Pour $f\in\{1,\theta\}$ :
> $$\delta\Big[\tfrac1{2\pi}\int\nu h_if^{\rm dr}\Big]=\tfrac1{2\pi}\int\delta\nu\,f^{\rm dr}\big[h_i+T(\nu h_i^{\rm dr})\big]=\tfrac1{2\pi}\int\delta\nu\,h_i^{\rm dr}f^{\rm dr},$$
> car $h_i+T\nu h_i^{\rm dr}=h_i^{\rm dr}$ et $T$ symétrique. Avec $\delta\nu=-\nu(1-\nu)\sum_j\delta\beta_jh_j^{\rm dr}$ et $f=1$ ($1^{\rm dr}/2\pi=\rho_s$) ou $f=\theta$ ($\theta^{\rm dr}/2\pi=v^{\rm eff}\rho_s$) on obtient $C,B$. Enfin $\partial j/\partial\beta=A\,\partial q/\partial\beta$ donne $AC=B$.

**Vérifications (N).** Source : dérivées finies vs $B_{ij}$ à $8\cdot10^{-8}$, asymétrie $3\cdot10^{-8}$, $\partial n/\partial(\beta\mu)=\int\rho_s\nu(1-\nu)(1^{\rm dr})^2$ à $10^{-10}$. **Recalculé ici** ($c=1$, $w=\theta^2/2-\frac12$, grille $M=100$) : $\int\rho_s\nu(1-\nu)(1^{\rm dr})^2=0{,}76292206$ contre dérivée finie de $n(\mu)$ : $0{,}76292206$ (9 chiffres) ✔.

## 5. Matrice de Gaudin contre hessienne de $S_{YY}-W$

| | $G=\operatorname{Hess}_\theta Y$ | $\mathcal H=-\delta^2(S_{YY}-W)/\delta\rho^2$ |
|---|---|---|
| Nature | matrice $N\times N$, un micro-état | opérateur sur les macro-états |
| Rôle | jacobien rapidités $\leftrightarrow$ nombres quantiques ; norme de Bethe | fluctuations, covariance |

La relation naïve « $G=\mathcal H$ » est **fausse**. Ce qui est vrai concerne les déterminants. $G=LD_s(1-M)$, $D_s=\operatorname{diag}(2\pi\rho_s(\theta_j))$, $M_{jk}=\frac{T(\theta_{jk})}{L\rho_s(\theta_j)}\to T\nu$ (somme de Riemann, à conjugaison près). On attend
$$\ln\det G=\sum_{j=1}^N\ln\big(2\pi L\rho_s(\theta_j)\big)+\ln\det(1-T\nu)+o(1),\qquad(\text{C}),$$
$\det(1-T\nu)=\det(1-K_\nu)\in(0,1)$ (Fredholm, $K_\nu$ à trace).

**Vérification (N, recalculée).** Fondamental, $c=n=1$ ($K=1{,}4319$) : $\ln\det G-\sum\ln(2\pi L\rho_s)=-1{,}1808;-1{,}1866;-1{,}1892;-1{,}1905;-1{,}1911$ pour $N=10,20,40,80,160$, vers $\ln\det(1-T_K)=-1{,}19169$ (écart en $1/N$) ✔ (valeurs de la source retrouvées).

> [!question]- Piste : dictionnaire exact $\det G\leftrightarrow\det\mathcal H$ (C)
> Au niveau déterminantal : $\det\mathcal H=\det(1-T\nu)^2/\prod D_0$ et $\det G\sim\prod_j(2\pi L\rho_s)\det(1-T\nu)$, donc $\det G^2/\det\mathcal H\sim\prod_j[(2\pi L)^2\rho_s^2D_0]$ est un produit **local** : les deux objets partagent le facteur global $\det(1-T\nu)$ (« coût d'habillage »). Existe-t-il une identité exacte à $N$ fini (complément de Schur) ? $\ln\det(1-T\nu)$ est-il une correction $O(1)$ à l'énergie libre du GGE ? (piste P3 de l'article ; la prise en compte de $\frac12\ln\det\mathcal H$ dans $\ln Z$ à l'ordre un va dans ce sens).

## 6. Norme de Gaudin–Korepin

**(E)** $\|\Psi_\theta\|^2=\prod_{j\ne k}(\cdots)\det G$ (voir [[GHD 03 Integrabilite Lax et QISM]], préfacteur non relu : non vérifié). Interprétation : jacobien nombres quantiques $\leftrightarrow$ rapidités.

## Voir aussi
- [[GHD 02 Ansatz de Bethe et limite thermodynamique]] : habillage, Lieb, Gaudin/Yang.
- [[GHD 05 Fluctuations]] : hessienne $\mathcal H$ et covariance résolue en rapidité.
- [[GHD 06 Hydrodynamique generalisee]] : $v^{\rm eff}$ et LDA ; [[GHD 07 Transport et Onsager]] : suite de (O1)–(O2).
- [[GHD 10 Cumulants]], [[GHD 11 Validation numerique et errata]], [[Maths 09 Physique statistique et dictionnaire]], [[Livre F6 Probabilites et calcul]] (grandes déviations).

> [!warning]- Erreurs corrigées dans les sources
> 1. **Signe à $T=0$** : $\epsilon_0=\theta^2/2-\mu+T\star\epsilon_0^-$ (la source écrit $-$) ; vérifié numériquement ci-dessus.
> 2. **Unicité du TBA** : la source invoque la définie-négativité de la hessienne ([[GHD 05 Fluctuations]]), établie indépendamment de l'unicité (pas de circularité) ; mais elle n'est valable que pour $\nu\in L^1$, $0<\nu<1$ (hypothèses précisées ici).
> 3. **Gaudin vs hessienne** : $\ln\det G=\dots+\ln\det(1-T\nu)$ n'est qu'une asymptotique (C, N), non un théorème ; « $G=\mathcal H$ » est faux (types différents).
> 4. Convention $\mathcal D$ de la thèse (errata n°7) : $\mathcal C_0=\rho_s\nu(1-\nu)\delta$ ; cf. [[GHD 05 Fluctuations]].
