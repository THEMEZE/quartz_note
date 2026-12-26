---
title: "Livre NS2 — Chaleur, Stokes, projecteur de Leray ; solutions faibles de Leray–Hopf ; dimension 2"
tags: [livre, navier-stokes, stokes, oseen, leray-hopf, galerkin, solutions-faibles]
---

# Stokes, Leray et solutions faibles (ch. 12–13)

> [!abstract] En bref
> **Ch. 12** : on traite parfaitement la partie linéaire (semi-groupe de la chaleur $e^{t\Delta}$, projecteur de Leray $\mathbb P$, noyau d'Oseen) et on écrit NS comme une équation intégrale (« mild ») $u=S(t)u_0-\int_0^tS(t-s)\mathbb P\operatorname{div}(u\otimes u)\,ds$. L'estimation clé : $\|e^{\nu t\Delta}\mathbb P\operatorname{div}F\|_q\le C(\nu t)^{-\frac12-\frac d2(\frac1p-\frac1q)}\|F\|_p$.
> **Ch. 13** : existence globale de solutions de **Leray–Hopf** par Galerkin + compacité, unicité en dimension 2, unicité conditionnelle « fort–faible » en dimension 3 ($u\in L^4(V)$). L'écart 2D/3D vient de $\partial_tu\in L^{4/d}(V')$.
> Amont : [[Livre NS1 Lois de conservation Euler Navier-Stokes]]. Aval : [[Livre NS3 Solutions fortes et explosion]].

## A. Chaleur et Stokes (ch. 12)

### Semi-groupe de la chaleur
$e^{t\Delta}$ : multiplicateur $e^{-t|\xi|^2}$, $=G_t*\cdot$ avec $G_t=(4\pi t)^{-d/2}e^{-|x|^2/4t}$ (voir [[Maths 03 Transformee de Fourier L1 L2]]). Contraction de $L^p$ ($1\le p\le\infty$) et de $H^s$, fortement continue sur $H^s$ (mais **pas** sur $L^\infty$, sauf pour les fonctions uniformément continues).

| Résultat | Énoncé |
|---|---|
| Régularisation | $\|e^{t\Delta}f\|_{\dot H^{s+\sigma}}\le(\frac\sigma{2et})^{\sigma/2}\|f\|_{\dot H^s}$ ($\max_r r^{\sigma/2}e^{-tr}$ en $r=\sigma/2t$) |
| Énergie | $\|e^{t\Delta}f\|^2+2\int_0^t\|\nabla e^{s\Delta}f\|^2ds=\|f\|^2$ |
| $L^p$–$L^q$ | $\|\partial^\alpha e^{t\Delta}f\|_q\le Ct^{-\frac{|\alpha|}2-\frac d2(\frac1p-\frac1q)}\|f\|_p$, $1\le p\le q\le\infty$ |
| Duhamel | $\partial_tu=\nu\Delta u+F$ : $u=S(t)u_0+\int_0^tS(t-s)F(s)ds$, $S=e^{\nu t\Delta}$ |
| Énergie (a) | $F=\operatorname{div}\mathsf G$ : $\|u(t)\|^2+\nu\int_0^t\|\nabla u\|^2\le\|u_0\|^2+\frac1\nu\int_0^t\|\mathsf G\|^2$ |
| Régularité maximale $L^2$ (b) | $\nu\|\nabla u(t)\|^2+\nu^2\int_0^t\|\Delta u\|^2\le\nu\|\nabla u_0\|^2+\int_0^t\|F\|^2$ |

Le $L^p$–$L^q$ découle de **Young** ($\|K*f\|_q\le\|K\|_r\|f\|_p$, $1+\frac1q=\frac1r+\frac1p$ ; voir [[Livre F1 Espaces metriques normes et Lebesgue]]) et de l'homogénéité $\|\partial^\alpha G_t\|_r=t^{-\frac{|\alpha|}2-\frac d2(1-\frac1r)}\|\partial^\alpha G_1\|_r$. Les exposants sont **imposés** par l'invariance d'échelle (exercice : $f_\lambda=f(\lambda\cdot)$ force $\gamma=\frac12+\frac d2(\frac1p-\frac1q)$).

### Projecteur de Leray
Symboles $\mathbb P=\mathrm{Id}-\frac{\xi\xi^{\mathsf T}}{|\xi|^2}$, $\mathbb Q=\frac{\xi\xi^{\mathsf T}}{|\xi|^2}$ : $L^2=L^2_\sigma\oplus^\perp\mathcal G$ (champs à divergence nulle / gradients), commutent avec dérivations et $e^{t\Delta}$, norme $\le1$ sur tout $H^s$.

> [!tip] Faits à retenir
> - $\mathcal D_\sigma$ (tests à divergence nulle) est dense dans $L^2_\sigma$ et dans $H^1_\sigma$. *Idée* : si $g\perp\mathcal D_\sigma$, tester contre $\varphi=(\partial_b\chi,-\partial_a\chi)$ donne $\partial_ag_b=\partial_bg_a$, donc $g\in\mathcal G\cap L^2_\sigma=\{0\}$.
> - $\mathbb P$ **n'est pas borné sur $L^1$** (ni $L^\infty$) : pour $f\in\mathcal D$ avec $\int f=e_1$, $\widehat{\mathbb Qf}(r\theta)\to\theta\theta_1$ dépend de $\theta$, donc non continue en $0$, donc $\mathbb Qf\notin L^1$. Borné sur $L^p$, $1<p<\infty$ (Mikhlin, admis).
> - **Stokes** $\partial_tu-\nu\Delta u+\nabla p=f$ : $u=S(t)u_0+\int_0^tS(t-s)\mathbb Pf\,ds$, $\nabla p=\mathbb Qf$ (classe $\mathcal X$, unique).
> - **Formulation mild** de NS (classe $\mathcal X$, $f=0$) :
> $$u(t)=S(t)u_0-\int_0^tS(t-s)\,\mathbb P\operatorname{div}(u\otimes u)(s)\,ds,\quad(\operatorname{div}(u\otimes u))_i=\partial_j(u_iu_j).$$

### Noyau d'Oseen
$e^{t\Delta}\mathbb P=O(\cdot,t)*$, avec
$$O_{ij}(x,t)=\delta_{ij}G_t(x)+\int_t^\infty\partial_i\partial_jG_s(x)\,ds,\qquad |\partial^\alpha O(x,t)|\le\frac{C_\alpha}{(|x|+\sqrt t)^{d+|\alpha|}}.$$

> [!success]- Preuve (schéma)
> $\frac{e^{-t|\xi|^2}}{|\xi|^2}=\int_t^\infty e^{-s|\xi|^2}ds$ ; le symbole de $\partial_i\partial_j$ est $-\xi_i\xi_j$, d'où la formule (Fubini : $\int_t^\infty\!\!\int|\xi|^2e^{-s|\xi|^2}d\xi ds=\int e^{-t|\xi|^2}d\xi<\infty$). Homogénéité : $O(x,t)=t^{-d/2}O(x/\sqrt t,1)$. Pour la borne à $t=1$ : $\partial^{\alpha}\partial_i\partial_jG_s\le Cs^{-m/2}e^{-|y|^2/8s}$, $m=d+|\alpha|+2\ge4$, et $\int_0^\infty s^{-m/2}e^{-|y|^2/8s}ds=C'|y|^{-d-|\alpha|}$ (changement $s=|y|^2\tau$) ; la borne près de $0$ vient de $\int_1^\infty s^{-m/2}ds<\infty$.

> [!tip] Estimation fondamentale
> $1\le p\le q\le\infty$ : $\|e^{\nu t\Delta}\mathbb P\operatorname{div}F\|_q\le C(\nu t)^{-\frac12-\frac d2(\frac1p-\frac1q)}\|F\|_p$.
> Valable même pour $p=q=\infty$ bien que $\mathbb P$ soit non borné sur $L^\infty$ : chaleur + dérivée guérissent la singularité basse fréquence. Le facteur $t^{-1/2}$ est **intégrable en $0$** : c'est ce qui permet un point fixe. Dans l'espace critique ($p=d=3$) l'intégrale en temps devient invariante d'échelle : plus de gain à raccourcir le temps, d'où la petitesse requise ([[Livre NS3 Solutions fortes et explosion]], Kato).

> [!example]- Queue lente du noyau d'Oseen ($d=3$)
> $\int_0^\infty G_s(x)ds=\frac1{4\pi|x|}$ (vérifié sympy), donc $O_{ij}=\frac{3x_ix_j-r^2\delta_{ij}}{4\pi r^5}+R_{ij}$, $|R_{ij}|\le\delta_{ij}G_t+Cr^{-3}e^{-r^2/16t}$. Même une force très localisée donne une vitesse en $r^{-3}$ : l'incompressibilité transmet l'information à grande distance (non-localité de $p$, cf. [[Livre NS1 Lois de conservation Euler Navier-Stokes]]).

> [!example]- Exercices type (résolus en source)
> - **Constantes gaussiennes** : $\|G_t\|_r=(4\pi t)^{-\frac d2(1-\frac1r)}r^{-\frac d{2r}}$ ; $\|e^{t\Delta}\|_{L^2\to L^\infty}=(8\pi t)^{-d/4}$.
> - **Couche de Stokes** : $w=Ue^{-y/\delta}\cos(\omega t-y/\delta)$, $\delta=\sqrt{2\nu/\omega}$ (car $\nu(1+i)^2/\delta^2=i\omega$) ; unique bornée périodique.
> - **Projection sur le tore** : $f=(\sin x\cos y,0)$ : $\mathbb Qf=\frac12(\sin x\cos y,\cos x\sin y)$, $\mathbb Pf=\frac12(\sin x\cos y,-\cos x\sin y)$.
> - **Stokes stationnaire (tore)** : $u_k=\mathbb P_kf_k/(\nu|k|^2)$, $p_k=-ik\cdot f_k/|k|^2$ ; $\|u\|_{H^{s+2}}\le\frac2\nu\|f\|_{H^s}$ (régularité elliptique).
> - **Analyticité** : $\|e^{\rho|\xi|}\hat g\|\le e^{\rho^2/4t}\|\hat f\|$ ($\rho r-tr^2\le\rho^2/4t$), donc $e^{t\Delta}f$ est entière ; le problème rétrograde est mal posé.
> - **Nash** : $\|f\|^{2+4/d}\le C_d\|\nabla f\|^2\|f\|_1^{4/d}$ ($C_d=2^{1+2/d}(\mathsf b_d/(2\pi)^d)^{2/d}$, coupure fréquentielle optimisée), d'où $\|u(t)\|^2\le C(\nu t)^{-d/2}\|u_0\|_1^2$ sans noyau.
> - **Régularité maximale par Plancherel espace-temps** : $\int_0^\infty\|\partial_tu\|^2$ et $\int\|\nu\Delta u\|^2\le\int\|F\|^2$ (car $|a|,b\le|a+b|$ si $\operatorname{Re}a\ge0\le b$).

> [!question]- Piste (auteur) : petites données dans $L^3$ (Kato), esquisse
> Espace $X$ : $\|u\|_X=\sup_t t^{1/4}\|u(t)\|_6$, invariant d'échelle. $\|e^{\nu t\Delta}u_0\|_X\le C\nu^{-1/4}\|u_0\|_3$ ; $\|B(u,v)\|_X\le K\nu^{-3/4}\|u\|_X\|v\|_X$ (l'intégrale $\int_0^t(t-s)^{-3/4}s^{-1/2}ds=t^{-1/4}B(\frac14,\frac12)$ compense exactement). Point fixe quadratique si $4\eta\|y\|<1$ : $\|u_0\|_3\le c\nu$ (nombre de Reynolds critique sans dimension). Version complète : [[Livre NS3 Solutions fortes et explosion]].

## B. Solutions faibles de Leray–Hopf (ch. 13)

**Cadre.** $\Omega\subset\mathbb R^d$ borné ($d=2,3$), $u=0$ au bord. $H,V$ : adhérences de $\mathcal D_\sigma(\Omega)$ dans $L^2$, $H^1_0$. Base hilbertienne $(w_k)$ de $H$ de vecteurs propres de Stokes, $(\nabla w_k,\nabla v)=\lambda_k(w_k,v)$, $\lambda_k\to\infty$ (cf. [[Livre F3 Operateurs et theorie spectrale]] : opérateur à résolvante compacte). Forme trilinéaire $b(u,v,w)=\int((u\cdot\nabla)v)\cdot w$.

| Lemme | Énoncé |
|---|---|
| Normes | $\|\nabla v\|^2=\sum\lambda_kc_k^2$ ; $\|v\|^2\le\sum_{k\le N}c_k^2+\|\nabla v\|^2/\lambda_{N+1}$ ; $\|\ell\|_{V'}^2=\sum\ell_k^2/\lambda_k$ |
| Ladyzhenskaya | $\|v\|_4^2\le C\|v\|^{2-d/2}\|\nabla v\|^{d/2}$ ($H^1_0$) |
| Antisymétrie | $b(u,v,w)=-b(u,w,v)$ pour $u\in V$ ; $b(u,v,v)=0$ |

**Définition (Leray–Hopf).** $u\in L^\infty(0,T;H)\cap L^2(0,T;V)$, solution faible (équation testée contre $v\in V$ et $\theta\in C^1$, $\theta(T)=0$) et **inégalité d'énergie**
$$\tfrac12\|u(t)\|^2+\nu\int_0^t\|\nabla u\|^2\le\tfrac12\|u_0\|^2+\int_0^t(f,u)\quad\forall t.$$
La pression disparaît (de Rham, admis, pour la retrouver).

> [!tip] Dérivée en temps
> $\ell=f-\nu(\nabla u,\nabla\cdot)-b(u,u,\cdot)\in L^{4/d}(0,T;V')$ : **$L^2$ en $d=2$, $L^{4/3}$ en $d=3$** (car $|b(u,u,v)|\le C\|u\|^{2-d/2}\|\nabla u\|^{d/2}\|\nabla v\|$). Donc $u$ est faiblement continue dans $H$, $u(0)=u_0$.

> [!tip] Théorème de Leray–Hopf
> Pour tout $u_0\in H$ il existe une solution de Leray–Hopf sur $[0,T]$, avec $\|u(t)-u_0\|\to0$ quand $t\to0$.

> [!success]- Preuve (6 étapes)
> 1. **Galerkin** : $u_n=\sum_{k\le n}g_{nk}w_k$, $g'_{nk}+\nu\lambda_kg_{nk}+b(u_n,u_n,w_k)=(f,w_k)$. Existence globale : tronquer $Q(c)\to Q(\Pi c)$ ($\Pi$ projection 1-lipschitzienne sur la boule de rayon $M+1$, $M=\|u_0\|+\int\|f\|$), $c\cdot Q(\Pi c)=0$ donne $|c|\le M$, donc la troncature n'agit jamais.
> 2. **Bornes uniformes** : égalité d'énergie de $u_n$ ; $\|u_n\|\le M$, $\nu\int\|\nabla u_n\|^2\le E$.
> 3. **Équicontinuité** : $|g'_{nk}|$ borné dans $L^{4/d}$, donc $|g_{nk}(t)-g_{nk}(s)|\le C_k|t-s|^{1-d/4}$ ; Ascoli + diagonale.
> 4. **Compacité forte** : $\int\|u_n-u\|^2\le\sum_{k\le N}\int|g_{nk}-g_k|^2+\frac{4E}{\nu\lambda_{N+1}}$, donc $u_n\to u$ dans $L^2(L^2)$ ; avec Ladyzhenskaya, aussi dans $L^2(L^4)$.
> 5. **Limite** : $b(u_n,w_k,u_n)\to b(u,w_k,u)$ via $L^2L^4$.
> 6. **Énergie** : semi-continuité inférieure faible à gauche, convergence à droite ; $\limsup\|u(t)\|\le\|u_0\|$ + continuité faible ⇒ continuité forte en $0$.
> L'**inégalité** (et non l'égalité) vient de la limite faible : en 3D on ne sait pas exclure qu'une partie de la dissipation se perde aux petites échelles.

> [!info]- Lemme de produit (Lions–Magenes) et Grönwall
> Si $u\in L^p(V)$, $m=\partial_tz\in L^{p'}(V')$, $z\in L^q(V)$, $\ell=\partial_tu\in L^{q'}(V')$ : $(u,z)(t)=(u,z)(0)+\int_0^t(\langle\ell,z\rangle+\langle m,u\rangle)$. Preuve : coefficients par coefficients, $\sum_k|\ell_kd_k|\le\|\ell\|_{V'}\|\nabla z\|$, convergence dominée. En particulier $u\in L^2(V)$, $\ell\in L^2(V')$ ⇒ égalité d'énergie et $u\in C([0,T];H)$.

> [!tip] Dimension 2
> Toute solution faible est continue dans $H$, vérifie l'**égalité** d'énergie, et deux solutions satisfont $\|u-z\|^2(t)\le\|u_0-z_0\|^2\exp(\frac C\nu\int_0^t\|\nabla u\|^2)$. Clé : $b(u,u,w)-b(z,z,w)=b(w,u,w)$ et $|b(w,u,w)|\le C_0\|w\|\|\nabla w\|\|\nabla u\|$.

> [!tip] Dimension 3 : unicité fort–faible
> Si $u\in L^4(0,T;V)$ est solution faible, toute solution de Leray–Hopf $z$ de mêmes données coïncide avec $u$.
> *Schéma* : $\ell_u\in L^2(V')$ (car $\|\nabla u\|^{3/2}\in L^{8/3}$) ⇒ égalité d'énergie pour $u$ ; lemme de produit pour $(u,z)$ ; avec $w=z-u$ : $\|w\|^2+2\nu\int\|\nabla w\|^2\le-2\int b(w,u,w)$ (les données, forces se compensent, les dissipations font un carré), puis $|b(w,u,w)|\le C\|w\|^{1/2}\|\nabla w\|^{3/2}\|\nabla u\|\le\nu\|\nabla w\|^2+\frac{C'}{\nu^3}\|\nabla u\|^4\|w\|^2$ et Grönwall.
> Prodi–Serrin : $L^r(L^s)$, $\frac2r+\frac3s=1$, $s>3$ remplace $L^4(V)$ (même schéma, Young d'exposants $\frac2{1\pm3/s}$). L'énergie ne fournit que $\frac2r+\frac3s=\frac32$ (interpolation $L^\infty L^2\cap L^2L^6$) : la sur-criticité de [[Livre NS1 Lois de conservation Euler Navier-Stokes]].

> [!example]- Compléments résolus
> - **Boule absorbante** : $\|u(t)\|^2\le e^{-\nu\lambda_1t}\|u_0\|^2+(\frac F{\nu\lambda_1})^2(1-e^{-\nu\lambda_1t})$ ; si $f=0$ : $\|u(t)\|\le e^{-\nu\lambda_1t}\|u_0\|$ (sur les approximations de Galerkin).
> - **Rôle exact de $\operatorname{div}u=0$** : $b(u,v,w)+b(u,w,v)=-\int(\operatorname{div}u)v\cdot w$ ; pour $u=\nabla|v|^2$, $b(u,v,v)=\frac12\int|\nabla|v|^2|^2>0$ : sans divergence nulle, la convection crée de l'énergie.
> - **Critère $L^4_tL^4_x$** (3D) ⇒ égalité d'énergie ($\frac24+\frac34=\frac54>1$ : plus faible que Prodi–Serrin, ne donne ni unicité ni régularité).
> - **Aubin–Lions** : sans contrôle de $\partial_t$, $u_n=\sin(nt)w_1$ borné dans $L^2(V)$ sans sous-suite convergente.
> - **Solutions périodiques** ($f$ $T$-périodique) : Brouwer sur l'application de Poincaré de Galerkin.
> - **Petite force** ($C_b\|f\|_{V'}<\nu^2$) : toutes les solutions ($d=2$) convergent exponentiellement vers la stationnaire $u_*$ ; $\kappa=\nu-C_b\|f\|_{V'}/\nu$.
> - **2D sur le tore, enstrophie** : $b(u,u,\Delta u)=-\int\omega\,u\cdot\nabla\omega=0$, d'où $\|\nabla u_n\|^2+\nu\int\|\Delta u_n\|^2\le\|\nabla u_0\|^2+\frac1\nu\int\|f\|^2$ ; en 3D ce terme est l'étirement et conduit à $y'\le Cy^3$.
> - **Gradients 2D** : $\int_0^T\|\nabla(u_n-u)\|^2\to0$ (convergence des normes + faible).

## Statut de la non-unicité

| Énoncé | Statut |
|---|---|
| Solutions faibles d'énergie finie **sans** inégalité de Leray (tore), Buckmaster–Vicol | publié (Annals 2019) |
| Leray–Hopf avec force bien choisie sur $\mathbb R^3$, Albritton–Brué–Colombo | publié (Annals 2022) |
| Leray–Hopf **sans force**, assistée par ordinateur (réf. HWY) | *affirmé par la source, non vérifié* : prépublication 2026 |
| Autres constructions sans force (réfs. « Cascade », « AxiNU ») | *affirmé par la source, non vérifié* : prépublications 2026 |

La non-unicité à partir de données peu régulières ne résout pas le problème Clay (données **lisses**, solutions **lisses**). Par l'unicité fort–faible, deux solutions de Leray–Hopf distinctes ne peuvent avoir ni l'une ni l'autre $\nabla u\in L^4L^2$. Existence globale ≠ régularité (assertions (A),(B) de [[Livre NS1 Lois de conservation Euler Navier-Stokes]]) : la suite est [[Livre NS3 Solutions fortes et explosion]].

## Voir aussi
- [[Livre NS1 Lois de conservation Euler Navier-Stokes]], [[Livre NS3 Solutions fortes et explosion]].
- [[Livre F1 Espaces metriques normes et Lebesgue]] (Young, Hölder), [[Livre F2 Hilbert distributions et Sobolev]] (Sobolev, dualité $V'$), [[Livre F3 Operateurs et theorie spectrale]] (base propre de Stokes).
- [[Maths 03 Transformee de Fourier L1 L2]], [[Maths 04 Distributions peigne et Poisson]] (multiplicateurs, distributions).
- [[Livre 00 Etat de l art et structures communes]].

> [!warning]- Erreurs corrigées dans les sources
> Formules centrales revérifiées (sympy/calcul exact : $\int_0^\infty G_s ds=\frac1{4\pi r}$, constante de Nash, exposants Kato $\frac34$/$B(\frac14,\frac12)$, $P(r)$ des exemples). **Aucune erreur de fond** dans ch. 12–13 ; imprécisions de rédaction (trois) :
> 1. **Noyau d'Oseen, borne à $|y|\ge1$** : la source invoque $\int_1^\infty s^{-m/2}ds<\infty$ « d'une part » puis la substitution $s=|y|^2\tau$ « d'autre part ». Le premier argument ne donne **qu'une constante**, pas la décroissance : c'est le second (intégrale sur $s\in[1,\infty)\subset(0,\infty)$) qui donne $C|y|^{-d-|\alpha|}$ pour $|y|\ge1$ ; le premier ne sert que pour $|y|\le1$. Corrigé ci-dessus.
> 2. **Estimation fondamentale pour $p=q=\infty$** : valable seulement en **définissant** l'opérateur par le noyau $\nabla O$ (et non via $\mathbb P$ sur $L^\infty$), ce que la source ne précise que dans une remarque.
> 3. **Table de non-unicité** : les trois dernières références (2026) sont **non vérifiées** ; seules BV et ABC sont publiées.
