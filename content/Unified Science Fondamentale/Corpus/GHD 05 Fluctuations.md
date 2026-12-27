---
title: GHD 05 Fluctuations
tags: [GHD, fluctuations, hessienne, covariance, habillage, grandes-deviations]
---

# GHD 05 — Fluctuations de la distribution des rapidités

> [!abstract] En bref
> - Dans un GGE, la probabilité d'une distribution macroscopique $\rho$ est $\propto e^{L(S_{YY}-W)}$ ; les fluctuations gaussiennes sont gouvernées par l'**inverse de la hessienne** $\mathcal H$.
> - **Résultat** : $\mathcal H=(1-T\nu)D_0^{-1}(1-\nu T)$, $\ L\langle\delta\rho\,\delta\rho\rangle=(1-\nu T)^{-1}D_0(1-T\nu)^{-1}=D_0+\mathcal B$, avec $D_0=\rho_s\nu(1-\nu)$ (covariance « libre ») et $\mathcal B$ la correction habillée.
> - Pour les charges : $\langle\delta\hat Q[f]\delta\hat Q[g]\rangle=L\int\rho_s\nu(1-\nu)f^{\rm dr}g^{\rm dr}$.
> - Deux dérivations indépendantes (hessienne ; binomiale locale sur $\nu$) coïncident ; formule vérifiée numériquement (écart $\sim10^{-10}$ ici).

Notations de [[GHD 04 TBA GGE et susceptibilites]] : $T=\frac1\pi\frac c{c^2+\theta^2}$, $f^{\rm dr}=(1-T\nu)^{-1}f$, $\rho=\nu\rho_s$.

## 1. Cadre gaussien (C)

Pour $L\to\infty$, autour du point selle $\rho_w$ :
$$\langle\delta\rho(\theta)\delta\rho(\theta')\rangle=\frac1L\,\mathcal H^{-1}(\theta,\theta'),\qquad\mathcal H=-\frac{\delta^2(S_{YY}-W)}{\delta\rho\,\delta\rho}\Big|_{\rho_w}.$$
C'est une approximation de grandes déviations (hypothèse standard, non démontrée ici).

## 2. Hessienne et covariance

**Théorème (D).** Soit $\nu\in(0,1)\cap L^1$ point critique du TBA, $D_0=\rho_s\nu(1-\nu)$. Alors
$$\mathcal H=(1-T\nu)\,D_0^{-1}\,(1-\nu T),\qquad L\langle\delta\rho\,\delta\rho\rangle=\mathcal H^{-1}=(1-\nu T)^{-1}D_0\,(1-T\nu)^{-1}.$$
Avec $T^{\rm dr}=(1-T\nu)^{-1}T=T(1-\nu T)^{-1}$ (noyau symétrique) :
$$\mathcal H^{-1}=\mathcal C_0+\mathcal B,\quad\mathcal C_0=D_0,\quad\mathcal B=\nu T^{\rm dr}D_0+D_0T^{\rm dr}\nu+\nu T^{\rm dr}D_0T^{\rm dr}\nu,$$
soit en noyaux
$$L\langle\delta\rho(\theta)\delta\rho(\theta')\rangle=D_0\delta(\theta-\theta')+\nu(\theta)T^{\rm dr}(\theta,\theta')D_0(\theta')+D_0(\theta)T^{\rm dr}(\theta,\theta')\nu(\theta')+\nu(\theta)\nu(\theta')\!\!\int\!T^{\rm dr}(\theta,\alpha)D_0(\alpha)T^{\rm dr}(\alpha,\theta')d\alpha.$$
Pour $f,g\in L^\infty$ :
$$\langle\delta\hat Q[f]\,\delta\hat Q[g]\rangle=L\int\rho_s\,\nu(1-\nu)\,f^{\rm dr}g^{\rm dr}\,d\theta.$$

**Corollaire (D).** $\mathcal H$ est symétrique **définie positive** : $\langle\delta\rho,\mathcal H\delta\rho\rangle=\int D_0^{-1}[(1-\nu T)\delta\rho]^2>0$ ($1-\nu T$ injectif sur $L^1$). Donc $S_{YY}-W$ est strictement concave au point selle (ce qui sert à l'unicité du TBA).

> [!success]- Preuve
> Soit $g[\rho]=\frac{\delta(S_{YY}-W)}{\delta\rho}=\ln\frac{1-\nu}\nu-w-T\star\ln(1-\nu)$. Avec $u=\frac{\delta\nu}{\nu(1-\nu)}$ : $\delta\ln\frac{1-\nu}\nu=-u$, $\delta\ln(1-\nu)=-\nu u$, donc
> $$\delta g=-u+T(\nu u)=-(1-T\nu)u.$$
> De $\rho=\nu\rho_s$, $\delta\rho_s=T\delta\rho$ : $(1-\nu T)\delta\rho=\rho_s\delta\nu$, donc $u=D_0^{-1}(1-\nu T)\delta\rho$ et $\delta g=-(1-T\nu)D_0^{-1}(1-\nu T)\delta\rho$ : $\mathcal H$ comme annoncé. Inversion licite : $1-T\nu$ inversible sur $L^\infty$, $1-\nu T$ sur $L^1$ ([[GHD 02 Ansatz de Bethe et limite thermodynamique]]). $(1-\nu T)^{-1}=1+\nu T^{\rm dr}$ et $(1-T\nu)^{-1}=1+T^{\rm dr}\nu$ donnent le développement. Charges : $\int f\mathcal H^{-1}g=\langle(1-T\nu)^{-1}f,D_0(1-T\nu)^{-1}g\rangle=\int D_0f^{\rm dr}g^{\rm dr}$ (transposée de $(1-\nu T)^{-1}$ = $(1-T\nu)^{-1}$ par symétrie de $T$). Définie positivité : $\langle\delta\rho,\mathcal H\delta\rho\rangle=\langle(1-\nu T)\delta\rho,D_0^{-1}(1-\nu T)\delta\rho\rangle$.

## 3. Seconde dérivation (variations de $\nu$)

À $\rho_s$ lié à $\rho$, les occupations de cellules distinctes sont indépendantes (loi binomiale locale) :
$$\langle\delta\nu(\theta)\delta\nu(\theta')\rangle=\frac{\nu(1-\nu)}{L\rho_s}\delta(\theta-\theta'),\qquad\delta\rho=(1-\nu T)^{-1}\rho_s\delta\nu,$$
d'où $L\langle\delta\rho\delta\rho\rangle=(1-\nu T)^{-1}\rho_s^2\frac{\nu(1-\nu)}{\rho_s}(1-T\nu)^{-1}$, identique à $\mathcal H^{-1}$ : **les deux dérivations coïncident**.
*Justification* : dans $[\theta,\theta+d\theta]$, $L\rho_sd\theta$ états ont chacun probabilité $\nu$ d'être occupés ; le nombre d'occupés est binomial de variance $L\rho_sd\theta\,\nu(1-\nu)$. Indépendance entre cellules : vraie à l'ordre dominant ; justifiée a posteriori par l'accord avec la hessienne.

> [!example]- Contrôles de cohérence
> - **Fermions libres** ($c\to\infty$, $T\to0$) : $\mathcal H^{-1}=D_0=\frac{\nu(1-\nu)}{2\pi}$, covariance de Bernoulli indépendante par mode, $\langle\delta Q\delta Q\rangle=L\int\frac{\nu(1-\nu)}{2\pi}fg$ ✔.
> - **Nombre de particules** : $f=g=1$ : $\mathrm{Var}(N)/L=\int\rho_s\nu(1-\nu)(1^{\rm dr})^2=\partial n/\partial(\beta\mu)$ (susceptibilité thermodynamique, [[GHD 04 TBA GGE et susceptibilites]]).
> - **Comparaison avec Bogoliubov** : à $\gamma\ll1$ la fluctuation de densité à $k\to0$ est $\frac{\langle|\delta n_k|^2\rangle}{nL}=\frac{k^2}{2\varepsilon_k}\to\frac{|k|}{2c_s}$ ; le résultat ci-dessus concerne les fluctuations **statistiques** d'un GGE, pas les fluctuations quantiques de l'état pur ([[GHD 01 Quantification et champ moyen]]).

> [!info]- Fonction génératrice (annexe D)
> $Z[w]=\operatorname{Tr}e^{-\hat Q[w]}$, $\ln Z=L\max_\rho(S_{YY}-W)=-L\mathcal F[w]$ ; $\partial_s\ln Z=-L\int f\rho$ et $\partial_s\partial_t\ln Z=-L\partial_s\int g\rho=L\int\rho_s\nu(1-\nu)f^{\rm dr}g^{\rm dr}$ d'après la dérivée de $q$ par rapport à $\beta$ : on retrouve $\langle\delta Q\delta Q\rangle$ **sans** passer par $\mathcal H$ (deuxième preuve pour les charges).
> *Ordre un* : $\ln Z=-L\mathcal F-\frac12\ln\det(\mathcal H\cdot\text{mesure})+\dots$ ; $\det\mathcal H$ contient $\det(1-T\nu)^2$, le même « déterminant d'habillage » que dans $\det G$ ([[GHD 04 TBA GGE et susceptibilites]]) ; la régularisation (cellules de largeur $1/L$) et la dépendance en $L$ de ce terme ne sont pas étudiées.

## 4. Vérification numérique

**(N, source)** Grille Gauss–Legendre $M=140$, $\Lambda=7$, $w=\theta^2/2-\frac12$, $c=1$ : hessienne par différences finies du gradient analytique vs $\mathcal H$ : $1{,}2\cdot10^{-9}$ ; gradient $10^{-15}$ ; symétrie $2\cdot10^{-10}$.
**Recalculé ici** ($M=100$, $\Lambda=7$, même $w$) : gradient nul à $3\cdot10^{-15}$ ; $\max|-J-\mathcal H|/\max|\mathcal H|=9\cdot10^{-11}$ (pas relatif $10^{-5}\rho_j$) ; $\|\mathcal H^{-1}-(1-\nu T)^{-1}D_0(1-T\nu)^{-1}\|/\|\cdot\|=1{,}3\cdot10^{-15}$ ✔. Voir aussi [[GHD 11 Validation numerique et errata]].

## 5. Lien avec les cumulants, la GHD et les matrices aléatoires
- Cette covariance est le **cumulant d'ordre 2** ; les ordres supérieurs (grandes déviations complètes) sont dans [[GHD 10 Cumulants]].
- Elle fixe les susceptibilités $C_{ij}$ et, avec $v^{\rm eff}$, $B_{ij}$ ; d'où la structure d'Onsager de [[GHD 07 Transport et Onsager]] et la fonctionnelle de Lyapunov $\frac12\int\delta q^\top C^{-1}\delta q$.
- Les corrélations statiques d'un fluide de Fermi/log-gaz (cumulants, Hermite) sont comparées dans [[GHD 08 Matrices aleatoires et Hermite]] , et [[Livre RH3 Matrices aleatoires et corps finis]] pour le cadre log-gaz.

## Voir aussi
- [[GHD 04 TBA GGE et susceptibilites]] : TBA, réponse, Gaudin/Fredholm.
- [[GHD 02 Ansatz de Bethe et limite thermodynamique]] : lemme d'habillage (HS, symétrie).
- [[GHD 06 Hydrodynamique generalisee]] : fluctuations Euler/GHD (modes normaux).
- [[Maths 09 Physique statistique et dictionnaire]], [[Maths 02 Operateurs et theorie spectrale]].

> [!warning]- Erreurs corrigées dans les sources
> Corrections de la thèse relevées par l'article (§5.3), toutes vérifiées par recalcul ici :
> 1. **Covariance de $\nu$** (errata n°6, thèse 041) : la ligne $\langle\delta\nu\delta\nu\rangle=-s''\rho_s\delta$ est mal écrite ; correct : $-[Ls''\rho_s]^{-1}\delta=\frac{\nu(1-\nu)}{L\rho_s}\delta$.
> 2. **Facteur $2\pi$** (errata n°6) : « $2\pi\delta\rho_s=\int C\rho_s\delta\nu$ » doit être $\delta\rho_s=\int C\rho_s\delta\nu$ avec $C=T^{\rm dr}$ (car $\delta\rho_s=T\delta\rho$ et $T=\Delta/2\pi$ contient déjà le $\frac1{2\pi}$) ; écrire $\nu(\lambda)$ (variable rapidité) et non $\nu(\theta)$.
> 3. **Covariance libre** (errata n°7, main.tex) : écrite $\mathcal D=\rho_s(1-\nu)\delta$ (facteur $\nu$ manquant) avec $\mathcal D,\mathcal D^{-1}$ échangés par rapport au fichier 040. Correct : $\mathcal C_0=\rho_s\nu(1-\nu)\delta$ ; $\mathcal H=(1-T\nu)\mathcal C_0^{-1}(1-\nu T)$ (hessienne) et $\mathcal H^{-1}$ (covariance). Nous notons $\mathcal C_0$ pour éviter l'usage de $\mathcal D$ pour deux objets inverses.
> 4. **Statuts** : l'identification terme à terme de $\mathcal B$ avec celui de la thèse n'a pas été auditée ; la formule pour les charges est classique (De Nardis *et al.*, arXiv:1704.06649), la covariance résolue en rapidité est présentée par l'article comme sa dérivation propre (D), vérifiée ci-dessus.
> 5. **Hypothèse gaussienne** : (C), non démontrée ; l'effet des fluctuations non gaussiennes (cumulants d'ordre $\ge3$) relève de [[GHD 10 Cumulants]].
