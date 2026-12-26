---
title: "Livre PC2 — Flot de Ricci, fonctionnelles de Perelman, chirurgie"
tags: [livre, poincare, flot-de-ricci, perelman, entropie, chirurgie, deturck, principe-du-maximum]
---

# Livre PC2 — Flot de Ricci et Perelman

> [!abstract] En bref
> Chapitres 25–27. **Ch. 25** : $\partial_tg=-2\mathrm{Ric}$, exemples explicites, dégénérescence du symbole et **truc de DeTurck**, $\partial_tR=\Delta R+2|\mathrm{Ric}|^2$, principe du maximum, $T\le n/(2R_0)$, dim. 2.
> **Ch. 26** : $\mathcal F$, $\lambda$ (monotones, démontrées), $\mathcal W$ (monotonie admise), non-effondrement local (admis).
> **Ch. 27** : éclatement, minoration de $R$, Hamilton–Ivey, solutions anciennes, voisinages canoniques, chirurgie, extinction en temps fini $\Rightarrow$ Poincaré (conditionnel aux résultats admis).
> Prérequis : [[Livre PC1 Varietes de dimension 3 et geometrisation]] (courbure, Bianchi, dim. 3).

## 1. Définition et exemples (ch. 25)

Flot de Ricci : $\partial_tg=-2\mathrm{Ric}(g)$ sur $M$ fermée. $\mathrm{Ric}\approx-\tfrac12\Delta g$ en bonnes coordonnées : équation de la chaleur pour la métrique ([[Livre NS2 Stokes Leray et solutions faibles]] pour la chaleur).

| Donnée | Flot | Temps maximal |
|---|---|---|
| Einstein $\mathrm{Ric}=(n-1)\kappa g_0$ | $g(t)=(1-2(n-1)\kappa t)g_0$ | $T=\frac1{2(n-1)\kappa}$ si $\kappa>0$, $\infty$ si $\kappa\le0$ |
| $S^n$ unité | rayon$^2=1-2(n-1)t$ | $\frac1{2(n-1)}$ (point) ; $S^3$ : $\frac14$ |
| hyperbolique compact | $(1+2(n-1)t)g_0$ se dilate | $\infty$ |
| plat | stationnaire | $\infty$ |
| $S^2\times S^1$ | $(1-2t)g_{S^2}+dz^2$ (**cou**) | $\frac12$ |
| $L(p,q)$ rond | quotient de celui de $S^3$ | $\frac14$ (indépendant de $p,q$) |

**Invariances** : si $g(t)$ est un flot, $\lambda^2g(t/\lambda^2)$ et $\varphi^*g(t)$ aussi.

## 2. Quasi-parabolicité et DeTurck

Partie principale : $\mathrm{Ric}_{ij}=\tfrac12g^{kl}(\partial_k\partial_ig_{jl}+\partial_k\partial_jg_{il}-\partial_k\partial_lg_{ij}-\partial_i\partial_jg_{kl})+\dots$. Linéarisation de $-2\mathrm{Ric}$ :
$$L(h)_{ij}=g^{kl}\partial_k\partial_lh_{ij}-\partial_iV_j-\partial_jV_i+\dots,\quad V_j=g^{kl}\partial_kh_{jl}-\tfrac12\partial_j\operatorname{tr}h.$$

**Prop.** Le symbole n'est pas défini négatif : $h=\xi\otimes X+X\otimes\xi$ est dans le noyau (c'est $\mathcal L_Xg$, invariance par difféos). Calcul : $\hat V_j=|\xi|^2X_j$, donc $\sigma_L(\xi)h=-|\xi|^2h+|\xi|^2h=0$.
**DeTurck** : avec $W^k=g^{ij}(\Gamma^k_{ij}-\tilde\Gamma^k_{ij})$, le flot $\partial_tg=-2\mathrm{Ric}+\mathcal L_Wg$ a pour symbole $-|\xi|^2$ : strictement parabolique. Retour au flot de Ricci par $\hat g=\varphi_t^*g$, $\partial_t\varphi_t=-W\circ\varphi_t$.
**Théorème (Hamilton 1982, DeTurck 1983, admis)** : existence et unicité en temps court. **Critère** (admis) : $T<\infty$ maximal $\Rightarrow\sup|\mathrm{Rm}|=\infty$.

## 3. Évolution de la courbure, maximum

**Variation** : si $\partial_sg=h$ : $\delta\mathrm{Ric}_{ij}=\nabla_k\delta\Gamma^k_{ij}-\nabla_j\delta\Gamma^k_{ik}$, $\ \delta R=-\Delta\operatorname{tr}h+\operatorname{div}\operatorname{div}h-\langle\mathrm{Ric},h\rangle$.
**Théorème.** Sous le flot : $\ \partial_tR=\Delta R+2|\mathrm{Ric}|^2$, $\ \partial_t dV=-R\,dV$.
*Preuve* : $h=-2\mathrm{Ric}$, $\operatorname{tr}h=-2R$, $\operatorname{div}\operatorname{div}h=-\Delta R$ (Bianchi contractée, [[Livre PC1 Varietes de dimension 3 et geometrisation]]).
Vérifié sur le cylindre : $R=\frac2{1-2t}$, $\partial_tR=\frac4{(1-2t)^2}=2|\mathrm{Ric}|^2$.

**Principe du maximum faible.** $\partial_tu\ge\Delta_{g(t)}u+\langle X,\nabla u\rangle+cu$, $u(0)\ge0$ $\Rightarrow u\ge0$.
*Preuve* : $v=e^{-Kt}u$, $K>\sup|c|+1$, $w=v+\varepsilon$ ; au premier instant d'annulation, $\nabla w=0$, $\Delta w\ge0$, $\partial_tw\le0$, mais l'inégalité donne $\partial_tw\ge(K-c)\varepsilon>0$.

**Théorème (Hamilton).** (a) $R_{\min}(t)$ croît. (b) Si $R_0=\min R(\cdot,0)>0$ : $R_{\min}(t)\ge\dfrac{R_0}{1-2R_0t/n}$ et $T\le\dfrac n{2R_0}$.
*Preuve de (b)* : $|\mathrm{Ric}|^2\ge R^2/n$ donne $\partial_tR\ge\Delta R+\frac2nR^2$ ; comparer à $\rho'=\frac2n\rho^2$, $u=R-\rho$ : $\partial_tu\ge\Delta u+\frac2n(R+\rho)u$.
Optimal sur $S^n$ ($R_0=n(n-1)$, $T=\frac1{2(n-1)}$). Donc $R>0$ initial $\Rightarrow$ singularité en temps fini. Pour $S^2\times S^1$ : $R_0=2$, borne $\frac34$, vrai $\frac12$ (inégalité de Cauchy–Schwarz stricte).

> [!example]- Exercices corrigés (exemples)
> - **Volume** : $\frac d{dt}\mathrm{Vol}=-\int R\,dV$ ; sur $S^n$, $\mathrm{Vol}=\varphi^{n/2}V_0$, $\varphi=1-2(n-1)t$ (vérifié, y compris sur $L(p,q)$ : $\mathrm{Vol}=\frac{2\pi^2}p(1-4t)^{3/2}$).
> - **Courbure totale** : $\frac d{dt}\int R\,dV=\int(2|\mathrm{Ric}|^2-R^2)dV$ ; sur $S^n$ les deux côtés valent $-n(n-1)^2(n-2)\varphi^{n/2-2}V_0$.
> - **Produit d'Einstein** $S^2\times S^2$ (rayons 1) : $\mathrm{Ric}=g$, $T=\frac12=\frac n{2R_0}$ ($R_0=4$). Rayons $1$ et $2$ : $T=\frac12$, $R_0=\frac52$, borne $\frac45$.
> - **Dim. 2 et Gauss–Bonnet** : $\mathrm{Aire}(t)=A_0-4\pi\chi t$ ; $S^2$ : $T\le A_0/8\pi$ (égalité pour la sphère unité) ; $T^2$ constante ; $\Sigma_g$ croissante.
> - **Unicité de la chaleur** : $E=\int u^2$, $E'=-2\int|\nabla u|^2\le0$.
> - **Tore conforme** : $\partial_tu=e^{-2u}\Delta_0u$ ; aire conservée, $u_{\min}\nearrow$, $u_{\max}\searrow$, $\frac d{dt}\int u\,dA_0=2\int e^{-2u}|\nabla u|^2\ge0$.

### 3.1 Dimension 2

$\mathrm{Ric}=Kg$, flot conforme $g=e^{2u}g_0$ : $K=e^{-2u}(K_0-\Delta_0u)$, $\ \partial_tu=e^{-2u}(\Delta_0u-K_0)$. Pour $K_0=0$ : $\partial_t(e^{2u})=2\Delta_0u$ (diffusion rapide logarithmique $\partial_tv=\Delta_0\ln v$, $v=e^{2u}$).
**Simulation vérifiée par moi** (grille $64^2$, $u_0=0{,}3\cos x\cos y+0{,}1\sin x$, schéma explicite) : oscillation $0{,}632\to0{,}032$ à $t=2$, aire conservée à $6\cdot10^{-5}$, limite théorique $\frac12\ln\overline{e^{2u_0}}=0{,}02725$, moyenne finale $0{,}02717$. Convergence vers la métrique plate de même aire (Hamilton, admis).

## 4. Fonctionnelles de Perelman (ch. 26)

**$\mathcal F$.** $\mathcal F(g,f)=\int(R+|\nabla f|^2)e^{-f}dV$. Variation ($\partial_sg=h$, $\partial_sf=\varphi$, $v=\operatorname{tr}h$) :
$$\delta\mathcal F=\int\Big(-\langle h,\mathrm{Ric}+\nabla^2f\rangle+\big(\tfrac v2-\varphi\big)(2\Delta f-|\nabla f|^2+R)\Big)e^{-f}dV.$$
**Monotonie.** Si $\partial_tf=-\Delta f+|\nabla f|^2-R$ (équation conjuguée), alors $\int e^{-f}dV$ est constante et $\frac d{dt}\mathcal F=2\int|\mathrm{Ric}+\nabla^2f|^2e^{-f}dV\ge0$.
*Schéma* : le système $\partial_tg=-2(\mathrm{Ric}+\nabla^2f)$, $\partial_tf=-R-\Delta f$ a $h,\varphi$ avec $\frac v2-\varphi=0$ ; on revient au flot de Ricci par le flot des difféos de $\nabla f$ ($\mathcal L_{\nabla f}g=2\nabla^2f$). Avec $u=e^{-f}$ : $\partial_tu=-\Delta u+Ru$, chaleur rétrograde, bien posée à rebours.

**$\lambda$.** $\lambda(g)=\inf\{\mathcal F(g,f):\int e^{-f}dV=1\}$ = plus petite valeur propre de $-4\Delta+R$ ($w=e^{-f/2}$). $R_{\min}\le\lambda\le\overline R$, $\lambda(cg)=\lambda(g)/c$. **$\lambda$ croît le long du flot** : prendre le minimiseur à $t_1$, résoudre la chaleur conjuguée jusqu'à $t_0<t_1$, $\lambda(t_0)\le\mathcal F(t_0)\le\mathcal F(t_1)=\lambda(t_1)$. Sphère : $\lambda=\frac{n(n-1)}{1-2(n-1)t}$ ; cylindre : $\frac2{1-2t}$ ; $T^n$ : $0$. Cas d'égalité $\lambda=\overline R\iff R$ constante. Sur $T^2$ : $\lambda\le0$, $=0$ ssi plate.

**Entropie $\mathcal W$.** Avec $\int(4\pi\tau)^{-n/2}e^{-f}dV=1$ :
$$\mathcal W(g,f,\tau)=\int\big[\tau(|\nabla f|^2+R)+f-n\big](4\pi\tau)^{-n/2}e^{-f}dV,\quad\mu(g,\tau)=\inf_f\mathcal W,\ \nu=\inf_\tau\mu.$$
Invariante par $(g,\tau)\to(cg,c\tau)$ et difféos ; $\mathcal W=0$ sur $\mathbb R^n$ pour la gaussienne. **Monotonie** (admise) : avec $\tau=T-t$, $\partial_tf=-\Delta f+|\nabla f|^2-R+\frac n{2\tau}$,
$$\frac d{dt}\mathcal W=2\tau\int\Big|\mathrm{Ric}+\nabla^2f-\frac g{2\tau}\Big|^2(4\pi\tau)^{-n/2}e^{-f}dV\ge0$$
(égalité : solitons gradients rétrécissants). Valeur sur $S^n$ avec $f$ constante : $\mathcal W=\ln V_0+\frac n2\ln\frac{n-1}{2\pi}-\frac n2$, constante en $t$. Vérifié : $n=2$ : $\ln2-1=-0{,}3069$ ; $3$ : $-0{,}2345$ ; $4,5,6$ : $-0{,}2082,-0{,}1948,-0{,}1866$ ($e^{\mathcal W}=0{,}7358;0{,}7910;0{,}8120;0{,}8230;0{,}8298$).

> [!example]- Gaussiennes d'échelle différente
> $f=\frac{|x|^2}{4\sigma}+\frac n2\ln\frac\sigma\tau$ : $\mathcal W=\frac n2(\frac1r-1+\ln r)\ge0$, $r=\sigma/\tau$, nul ssi $r=1$ (car $\ln r\ge1-1/r$).

**Non-effondrement local** (Perelman 4.1, admis). $T<\infty$ ; $\forall\rho$, $\exists\kappa(n,T,\rho,g(0))$ : si $|\mathrm{Rm}|\le r^{-2}$ sur $B_{g(t)}(x,r)$, $r\le\rho$, alors $\mathrm{Vol}B\ge\kappa r^n$. Idée : sinon une fonction test donne $\mathcal W\to-\infty$, contredisant la minoration de $\mu$ par monotonie. Sert à borner le rayon d'injectivité (Cheeger–Gromov–Taylor) pour extraire des limites. $\kappa$ dépend de $g(0)$ : tore plat $(\mathbb R/\varepsilon\mathbb Z)\times(\mathbb R/\mathbb Z)$, $\kappa\le4\varepsilon$.

> [!question]- Piste de l'auteur : pourquoi $\mathcal W$ et pas seulement $\mathcal F$
> $\mathcal F$ n'est pas invariante d'échelle ; le paramètre $\tau$ la restaure et permet de tester la géométrie à toutes les échelles $r^2=\tau$. Le livre ne démontre que $\mathcal F,\lambda$ ; la preuve de $\mathcal W$ est « un calcul du même type, plus long ».

## 5. Singularités, chirurgie, Poincaré (ch. 27)

**Éclatement** : $g_k(s)=Q_kg(t_k+s/Q_k)$, $Q_k=|\mathrm{Rm}|(x_k,t_k)\to\infty$ : flot de Ricci, $|\mathrm{Rm}|(x_k,0)=1$ ; la limite est un flot **ancien**. Cylindre : $g_k(s)=(1-2s)g_{S^2}+Q_kdz^2\to$ cylindre sur $S^2\times\mathbb R$. Pour $S^3$ : $g_k(s)=(1-4s)g_0$ indépendant de $k$.

**Minoration de $R$** : $R_{\min}(t)\ge\frac{R_0}{1-2R_0t/n}$ sans hypothèse de signe ; en dim. 3 avec $K\ge-1$ initialement, $R_{\min}\ge-\frac6{1+4t}$ (égalité pour $\mathbb H^3$ compact, $g=(1+4t)g_0$).
**Hamilton–Ivey** (admis) : $\nu<0\Rightarrow R\ge|\nu|(\log|\nu|-C)$ ; donc limites d'éclatement à $K\ge0$ (spécifique à la dim. 3).
**Compacité de Hamilton** (admis) : $|\mathrm{Rm}|\le C$ et $\mathrm{inj}\ge\iota$ en $(x_k,0)$ $\Rightarrow$ sous-suite convergente (Cheeger–Gromov).

**Solution ancienne $\kappa$-non effondrée** : flot complet sur $(-\infty,0]$, non plat, $K\ge0$, $|\mathrm{Rm}|$ borné, non-effondré. Exemples démontrés : $S^3$ rétrécissant, $\kappa=\frac{16\pi}{15}\approx3{,}35$ (série alternée : $\frac12(2x-\sin2x)\ge\frac23x^3-\frac2{15}x^5\ge\frac8{15}x^3$ sur $[0,1]$) ; cylindre $S^2\times\mathbb R$, $\kappa=\frac{8\pi}3(1-\cos1)\approx3{,}85$. Valeurs exactes de $\mathrm{Vol}B(r)/r^3$ pour $\rho=1$ (revérifiées) : $4{,}178$ ($r=0{,}2$), $4{,}119$ ($0{,}5$), $3{,}917$ ($1$), à comparer à $\frac{4\pi}3=4{,}189$.
**Classification** (admise) : ensemble compact ; contient quotients de $S^3$ rond, cylindre et quotients, **soliton de Bryant** (capuchon, $\simeq\mathbb R^3$). **Voisinages canoniques** (admis) : $R\ge r_0^{-2}$ $\Rightarrow$ $\varepsilon$-cou $S^2\times I$, $\varepsilon$-capuchon (boule ou $\mathbb{RP}^3\setminus B$), ou composante $\varepsilon$-ronde.

**Chirurgie** : couper une $S^2$ au milieu d'un $\varepsilon$-cou, boucher par deux boules. Flot avec chirurgie global (admis), nombre fini de chirurgies sur tout intervalle borné.

> [!success]- Lemme topologique : chirurgie le long d'une sphère
> $S\subset M$ sphère bilatère. Si $S$ sépare, on obtient $M_1,M_2$ avec $M=M_1\#M_2$. Si $\pi_1(M)=1$, $S$ sépare : sinon il existe un lacet coupant $S$ en un seul point transversalement, non homotope à zéro car le nombre d'intersection mod 2 avec $S$ est un invariant d'homotopie (admis). Et $\pi_1(M)=\pi_1(M_1)*\pi_1(M_2)=1$ force $\pi_1(M_i)=1$. Plus généralement si $\mathrm{Hom}(\pi_1M,\mathbb Z/2)=0$ toute sphère sépare (ex. $L(p,q)$, $p$ impair ; $\Sigma_P$, $\pi_1$ parfait).

**Extinction en temps fini** (Perelman, Colding–Minicozzi, par largeur min-max ; admis) : $M$ fermée orientable simplement connexe $\Rightarrow$ le flot avec chirurgie disparaît en temps fini.

> [!success]- Preuve de Poincaré (conditionnelle aux admis)
> $M$ simplement connexe, lisse (Moise). Flot avec chirurgie, éteint en temps fini. Par le lemme, $M$ est somme connexe de composantes simplement connexes qui s'éteignent. Par les voisinages canoniques, une composante qui s'éteint est $S^3/\Gamma$, $S^2\times S^1$ ou $\mathbb{RP}^3\#\mathbb{RP}^3$ (admis, Morgan–Tian) ; $\pi_1=\Gamma,\ \mathbb Z,\ \mathbb Z/2*\mathbb Z/2$ (infini) : seule $S^3$ est simplement connexe. Donc $M=\#S^3=S^3$ (utiliser $M\#S^3\simeq M$ par récurrence).
> Contraste : $S^2\times S^1$ s'éteint aussi en temps fini mais $\pi_1=\mathbb Z$ ; l'extinction seule est plus faible que Poincaré. Autre voie : géométrisation, [[Livre PC1 Varietes de dimension 3 et geometrisation]].

| Résultat | Statut |
|---|---|
| exemples, DeTurck (symbole), $\partial_tR$, maximum, $\mathcal F$, $\lambda$, $R_{\min}$, lemmes topologiques | démontré |
| existence/unicité courte, blow-up, $\mathcal W$, non-effondrement, Hamilton–Ivey, compacité, classification, voisinages, chirurgie, extinction | admis |

Lien avec l'analyse : [[Livre F1 Espaces metriques normes et Lebesgue]] (Gromov–Hausdorff/compacité en esprit), probabilités et chaleur : [[Livre F6 Probabilites et calcul]]. Le non-effondrement a un cousin dans la régularité de Navier–Stokes : [[Livre NS3 Solutions fortes et explosion]] (blow-up et rescaling).

## Voir aussi

- [[Livre PC1 Varietes de dimension 3 et geometrisation]]
- [[Livre NS3 Solutions fortes et explosion]] (critère d'explosion, changement d'échelle)
- [[Livre NS2 Stokes Leray et solutions faibles]]
- [[Livre F5 Groupes de Lie topologie et varietes]]
- [[Livre 00 Etat de l art et structures communes]], [[00 Index]]

> [!warning]- Erreurs corrigées dans les sources
> - **Ch. 25, dimension 2** : « $\partial_t(e^{2u})=\Delta_0u$ » est faux d'un facteur 2. Correct : $\partial_t(e^{2u})=2\partial_tu\,e^{2u}=2\Delta_0u$ (soit $\partial_tv=\Delta_0\ln v$). La conservation de l'aire reste vraie ($\int\Delta_0u=0$) ; l'exercice « tore conforme » utilise bien le facteur 2.
> - **Ch. 25, invariance d'échelle** : « zoom $\lambda\to0$ » devrait être $\lambda\to\infty$ : zoomer sur une singularité agrandit la métrique ($g_k=Q_kg(t_k+s/Q_k)$, $Q_k\to\infty$, cf. ch. 27).
> - **Ch. 25, exercice de simulation** : pas de temps « $\Delta t=0{,}2h^2e^{2\min(-u)}$ » ; la condition de stabilité de $u_t=e^{-2u}\Delta u$ est $\Delta t\le\frac{h^2}4\,e^{2\min u}$ (coefficient de diffusion maximal $e^{-2\min u}$), pas $e^{2\min(-u)}=e^{-2\max u}$.
> - **Ch. 25** : la formule « $R(\cdot,0)\ge0\Rightarrow\ldots$ » et les valeurs numériques de la simulation sont correctes ($6\cdot10^{-5}$ au lieu de $5\cdot10^{-5}$ pour l'aire dans ma reproduction : même ordre).
> - **Ch. 26–27** : preuves (variation de $\mathcal F$, monotonie, $\lambda$, valeurs de $\mathcal W$, constantes $\frac{16\pi}{15}$, $\frac{8\pi}3(1-\cos1)$, Hamilton–Ivey sur l'hyperbolique, $R\ge-6/(1+4t)$) relues : **aucune autre erreur**. Imprécision : l'énoncé de Hamilton–Ivey est donné sans normalisation du $C$ ($C$ dépend de la métrique initiale et de $t$ ; forme usuelle $R\ge|\nu|(\log|\nu|+\log(1+t)-3)$ sous $K\ge-1$) ; le résultat de classification devrait préciser « à courbure d'opérateur $\ge0$ » (équivalent à $K\ge0$ en dim. 3).
> - Non vérifié : la valeur numérique $-4{,}2434979104$ pour $\delta\mathcal F$ sur $S^2$, les valeurs de $\lambda$ sur le tore conforme, et toutes les mentions de formalisations Lean de 2026 (information rapportée par la source). La formule de $\delta\mathcal F$ a été re-dérivée à la main.
