---
title: "Livre NS1 — Lois de conservation, Euler, Navier–Stokes"
tags: [livre, navier-stokes, euler, clay, vorticite, invariances]
---

# Lois de conservation, Euler, Navier–Stokes (ch. 11)

> [!abstract] En bref
> On dérive Navier–Stokes (NS) incompressible depuis la mécanique des milieux continus (hypothèses de modélisation M1–M4 explicites), puis on démontre dans la classe régulière décroissante $\mathcal X$ : formule de Liouville, pression non locale $\nabla p=\mathbb Q(f-u\cdot\nabla u)$, **égalité d'énergie**, **unicité** (Grönwall), équation de la **vorticité**, formule de Cauchy, **invariance d'échelle** et normes critiques.
> On énonce enfin exactement le problème Clay (4 assertions A–D) et la logique qui les relie. Les « annonces 2026 » sont **toutes** signalées *affirmé par la source, non vérifié*.
> Suite : [[Livre NS2 Stokes Leray et solutions faibles]] puis [[Livre NS3 Solutions fortes et explosion]]. Cadre général : [[Livre 00 Etat de l art et structures communes]].

## 1. Équations

$d\in\{2,3\}$, $(\nabla u)_{ij}=\partial_j u_i$, $(u\cdot\nabla)v=u_j\partial_j v$.

$$\partial_t u+(u\cdot\nabla)u=\nu\Delta u-\nabla p+f,\qquad \operatorname{div}u=0 .$$

$\nu=0$ : Euler (Euler 1757 ; viscosité : Navier 1822, Stokes 1845). Hypothèses de modélisation (physiques, **pas** des théorèmes) :

| | Hypothèse |
|---|---|
| M1 | masse transportée : $\int_{V_t}\rho$ constante |
| M2 | Newton : $\frac d{dt}\int_{V_t}\rho u=\int_{\partial V_t}\sigma n+\int_{V_t}\rho f$ |
| M3 | newtonien : $\sigma=-P\,\mathrm{Id}+\mu(\nabla u+\nabla u^{\mathsf T})$ si $\operatorname{div}u=0$ |
| M4 | $\rho$ constante (incompressible) |

Le problème Clay porte sur le système lui-même, pas sur la validité physique.

### Flot, Liouville, Reynolds
Flot $\partial_tX=u(X,t)$, $X(0,a)=a$ (Cauchy–Lipschitz, $u$ lisse à dérivées bornées).

**Liouville.** $J=\det\nabla_aX$ vérifie $\partial_tJ=(\operatorname{div}u)(X,t)\,J$, donc $J=\exp\int_0^t\operatorname{div}u(X)>0$ ; le flot conserve le volume ssi $\operatorname{div}u=0$.

**Reynolds.** $\frac d{dt}\int_{V_t}g=\int_{V_t}(\partial_tg+\operatorname{div}(gu))$.

> [!success]- Preuve de Liouville et Reynolds
> $M=\nabla_aX$ vérifie $\dot M=AM$, $A=\nabla u(X,t)$ ; lignes : $\dot M_i=\sum_jA_{ij}M_j$. Multilinéarité du déterminant en les lignes :
> $$\dot J=\sum_{i,j}A_{ij}\det(M_1,\dots,M_j\text{ en place }i,\dots,M_d)=(\operatorname{Tr}A)\,J,$$
> seul $j=i$ survit (deux lignes égales sinon). Reynolds : $\int_{V_t}g=\int_Vg(X,t)J\,da$, on dérive, $\partial_t(gJ)=(\partial_tg+u\cdot\nabla g+g\operatorname{div}u)(X,t)J$.

> [!info]- Dérivation de NS (M1–M4 ⇒ équations)
> Reynolds avec $g=\rho$ et M1, M4 : $\int_{V_t}\rho\operatorname{div}u=0$ pour tout $V$, donc $\operatorname{div}u=0$ (lemme de localisation : un champ continu d'intégrale nulle sur toute boule est nul). Avec $g=\rho u_i$ : $\partial_t(\rho u_i)+\operatorname{div}(\rho u_iu)=\rho(\partial_tu_i+u\cdot\nabla u_i)$. Stokes (la formule) transforme le terme de bord en $\int_{V_t}\partial_j\sigma_{ij}$, et $\partial_j[\mu(\partial_ju_i+\partial_iu_j)]=\mu\Delta u_i+\mu\partial_i\operatorname{div}u=\mu\Delta u_i$. Poser $\nu=\mu/\rho$, $p=P/\rho$.

## 2. Classe de travail $\mathcal X$ et pression

**Définition.** $(u,p)$ est de classe $\mathcal X$ sur $[0,T]$ si $u\in C^1([0,T];H^s)$, $\nabla p,f\in C([0,T];H^s)$ pour tout $s\ge0$ et l'équation tient partout. (Alors toutes les dérivées spatiales sont continues, bornées, $L^2$ : voir [[Livre F2 Hilbert distributions et Sobolev]].)

**Projecteur de Leray.** Multiplicateurs de Fourier $\mathbb Q:\hat g\mapsto\xi(\xi\cdot\hat g)/|\xi|^2$, $\mathbb P=\mathrm{Id}-\mathbb Q$ : projecteurs orthogonaux de $L^2$ sur gradients / champs à divergence nulle (orthogonalité : $\xi\cdot\hat v=0$, $\hat g\parallel\xi$, Plancherel ; cf. [[Maths 03 Transformee de Fourier L1 L2]]).

> [!tip] Théorème (la pression est déterminée par la vitesse)
> Dans $\mathcal X$ : $\nabla p=\mathbb Q\big(f-(u\cdot\nabla)u\big)$, et $-\Delta p=\partial_i\partial_j(u_iu_j)-\operatorname{div}f$ ; $p$ unique à une fonction de $t$ près.
> *Preuve* : appliquer $\mathbb Q$ à l'équation ; $\partial_tu,\Delta u$ sont à divergence nulle, donc annulés. Prendre la divergence pour la seconde formule.

La pression est **non locale** : $\nabla p(x)$ dépend de $u$ partout. C'est une difficulté essentielle (cf. [[Livre NS2 Stokes Leray et solutions faibles]], noyau d'Oseen).

> [!example]- Sans condition à l'infini : pas d'unicité (solutions parasites)
> Pour $U\in C^\infty([0,\infty);\mathbb R^d)$, $U(0)=0$, le couple $u(x,t)=U(t)$, $p=-U'(t)\cdot x$ résout NS avec $f=0$ et donnée nulle ($\partial_tu=U'=-\nabla p$). Écarté par l'énergie finie sur $\mathbb R^d$, et par la **périodicité de $p$** sur le tore.

## 3. Énergie et unicité

> [!tip] Égalité d'énergie (classe $\mathcal X$, $\nu\ge0$)
> $$\tfrac12\tfrac d{dt}\|u\|^2+\nu\|\nabla u\|^2=\int f\cdot u,\qquad \|u(t)\|\le\|u(0)\|+\int_0^t\|f\|.$$
> Si $f=0$ : $\tfrac12\|u(t)\|^2+\nu\int_0^t\|\nabla u\|^2=\tfrac12\|u_0\|^2$.

L'hypothèse $\operatorname{div}u=0$ intervient deux fois : $(u\cdot\nabla)u\cdot u=\operatorname{div}(\tfrac12|u|^2u)$ (d'intégrale nulle), et $\int u\cdot\nabla p=0$ (orthogonalité).

> [!success]- Preuve
> On multiplie par $u$, on intègre. Convection : $|u|^2u$ et sa divergence sont intégrables, et si $F\in L^1$, $C^1$, $\operatorname{div}F\in L^1$ alors $\int\operatorname{div}F=0$ (coupure $\chi_R=\chi(\cdot/R)$ : $|\int F\cdot\nabla\chi_R|\le CR^{-1}\|F\|_1$). Pression : $\nabla p\in L^2$ est un gradient, $u\in L^2_\sigma$. Viscosité : $\int\Delta u\cdot u=-\|\nabla u\|^2$. Borne : $E_\delta=(\|u\|^2+\delta)^{1/2}$, $E_\delta'\le\|f\|$, puis $\delta\to0$.

> [!tip] Unicité dans $\mathcal X$ (aussi pour Euler)
> Deux solutions de $\mathcal X$ de mêmes $u_0,f$ ont même vitesse.
> *Schéma* : $w=u-v$ satisfait $\partial_tw+(u\cdot\nabla)w+(w\cdot\nabla)v=\nu\Delta w-\nabla(p-q)$. Les termes $(u\cdot\nabla)w\cdot w$ et de pression s'annulent après intégration : $\frac12\frac d{dt}\|w\|^2+\nu\|\nabla w\|^2=-\int(w\cdot\nabla)v\cdot w\le M\|w\|^2$, $M=\sup|\nabla v|$. Grönwall.

Tout repose sur $\sup|\nabla v|$ : l'énergie ne contrôle que $\int\|\nabla u\|^2$, beaucoup plus faible en dimension 3. Voir [[Livre NS3 Solutions fortes et explosion]].

## 4. Vorticité ($d=3$, $\omega=\operatorname{rot}u$)

$$\partial_t\omega+(u\cdot\nabla)\omega=(\omega\cdot\nabla)u+\nu\Delta\omega+\operatorname{rot}f .$$

Preuve : identité de Lamb $(u\cdot\nabla)u=\nabla\frac{|u|^2}2-u\times\omega$, puis $\operatorname{rot}(u\times\omega)=(\omega\cdot\nabla)u-(u\cdot\nabla)\omega$ (car $\operatorname{div}u=\operatorname{div}\omega=0$). Le terme $(\omega\cdot\nabla)u$ est l'**étirement des tourbillons** ; il est nul en dimension 2 (la vorticité scalaire est transportée-diffusée).

| Résultat | Énoncé |
|---|---|
| Cauchy (Euler, $f=0$) | $\omega(X(t,a),t)=\nabla_aX(t,a)\,\omega_0(a)$ ($\dot y=Ay$, $\dot z=Az$, même donnée) |
| Biot–Savart | $\hat u=i\,\xi\times\hat\omega/|\xi|^2$, $\|\nabla u\|=\|\omega\|$ ($H^1$, $\operatorname{div}u=0$) |
| Calderón–Zygmund | $\omega\mapsto\nabla u$ borné sur $L^p$ ($1<p<\infty$), **pas** sur $L^\infty$ (admis) |
| BKM (admis) | si $\int_0^T\|\omega\|_\infty<\infty$, une solution régulière d'Euler se prolonge |

> [!question]- Piste (auteur) : pourquoi l'étirement est « quadratique »
> $\nabla u$ s'obtient de $\omega$ par un multiplicateur d'ordre 0, donc $(\omega\cdot\nabla)u\sim\omega^2$ heuristiquement, d'où $\dot\omega\lesssim\omega^2$ et un temps d'existence fini possible. C'est une heuristique : ni explosion ni régularité n'en découlent. Modèle jouet : voir exercice CLM ci-dessous.

## 5. Symétries et normes critiques

Si $(u,p)$ résout NS avec $f=0$, il en est de même de :

| | Transformée |
|---|---|
| (a) translations | $u(x-x_0,t-t_0)$ |
| (b) rotations $R\in O(d)$ | $R\,u(R^{\mathsf T}x,t)$, pression $p(R^{\mathsf T}x,t)$ |
| (c) Galilée | $u(x-ct,t)+c$, pression $p(x-ct,t)$ |
| (d) échelle | $u_\lambda=\lambda u(\lambda x,\lambda^2t)$, $p_\lambda=\lambda^2p(\lambda x,\lambda^2t)$ |

(Avec force : $f_\lambda=\lambda^3f(\lambda x,\lambda^2t)$.)

> [!tip] Normes critiques
> $\|u_\lambda\|_{L^q(0,T/\lambda^2;L^p)}=\lambda^{\,1-\frac dp-\frac2q}\|u\|_{L^q(0,T;L^p)}$ ; invariante ssi $\frac2q+\frac dp=1$ (Prodi–Serrin critique).

Tableau pour $d=3$ (exposant de $\lambda$ ; négatif = « sur-critique » : la quantité devient petite quand on se concentre) :

| Quantité | Exposant | Type | Fournie par l'énergie ? |
|---|---|---|---|
| $\sup_t\|u\|_2$ | $-1/2$ | sur-critique | oui |
| $\|\nabla u\|_{L^2_tL^2_x}$ | $-1/2$ | sur-critique | oui |
| $\sup_t\|u\|_3$ | $0$ | critique | non |
| $\sup|u|$ | $+1$ | sous-critique | non |

Norme de Sobolev invariante d'échelle : $\|u_\lambda(0)\|_{\dot H^s}\propto\lambda^{s+1-d/2}$, donc $s_c=\frac d2-1$ ($\tfrac12$ en 3D ; en 2D l'énergie $L^2$ est critique). Une singularité concentrée peut avoir une énergie minuscule : heuristique expliquant pourquoi l'énergie ne suffit pas (cf. [[Livre F2 Hilbert distributions et Sobolev]] pour $\dot H^s$).

## 6. L'énoncé Clay (Fefferman), $\nu>0$, $d=3$

Données admissibles sur $\mathbb R^3$ : $u^0$ lisse à divergence nulle avec $|\partial_x^\alpha u^0|\le C_{\alpha K}(1+|x|)^{-K}$ ; $f$ lisse avec $|\partial_x^\alpha\partial_t^mf|\le C_{\alpha mK}(1+|x|+t)^{-K}$. Solution admissible : $(u,p)\in C^\infty(\mathbb R^3\times[0,\infty))$, $u(\cdot,0)=u^0$, $\sup_t\int|u|^2<\infty$. Sur le tore $\mathbb T^3$ : données $1$-périodiques, $f$ avec décroissance en $t$ seulement, $u$ **et $p$** périodiques (erratum).

> [!tip] Les quatre assertions (démontrer **une**)
> - (A) $\mathbb R^3$, $f=0$ : pour tout $u^0$ admissible il existe une solution admissible.
> - (B) idem sur le tore.
> - (C) $\mathbb R^3$ : il existe $u^0$ **et $f$** admissibles sans solution admissible.
> - (D) idem sur le tore.
> Logique : $\neg(A)\Rightarrow(C)$ et $\neg(B)\Rightarrow(D)$ (prendre $f=0$). La réciproque est **fausse** formellement : (C) autorise $f\ne0$ ; réfuter (A) exige une explosion **sans force**.

Pour (C) il ne suffit pas de construire une solution singulière : il faut exclure **toute** solution admissible, d'où un argument d'unicité fort–faible (classe plus large que $\mathcal X$) — voir [[Livre NS3 Solutions fortes et explosion]]. Euler 3D est ouvert mais hors prix ; 2D : (A),(B) connus ([[Livre NS2 Stokes Leray et solutions faibles]]).

## 7. Annonces 2026

> [!warning] Affirmé par la source, non vérifié
> La source (état « au 28 novembre 2026 », mis à jour le 30 novembre) **affirme** les points suivants ; je n'ai rien vérifié (pas de lecture des textes, pas d'accès aux références) :
> - Page Clay : problème toujours classé « Active ».
> - OpenAI, 8 septembre (avec force, visant (C)/(D)) ; l'Institut aurait parlé le 11 septembre d'un problème « apparemment » réglé, évaluation à faire ; réécriture partielle par Z. Lei et X. Ren (profils), seconde partie ensuite.
> - Alpöge et Buckmaster, 20 novembre (sans force) ; certificat numérique non publié, hors formalisation Lean ; T. Tao jugerait la stratégie claire, la rédaction à reprendre (via presse spécialisée).
> - Aucune évaluation par les pairs « à la connaissance » de l'auteur.
> **Conflit d'intérêts déclaré par la source** : le document a été rédigé par Claude (Anthropic), employeur de L. Alpöge. Les chapitres 11–15 n'en dépendent pas ; voir [[Livre NS3 Solutions fortes et explosion]] pour l'examen.

## Exemples résolus

> [!example]- Solutions explicites vérifiées (sympy)
> - **Cisaillement** $u=(0,0,w(x_1,x_2,t))$, $p=0$ : NS ssi $\partial_tw=\nu\Delta w$.
> - **Taylor–Green** 2D : $u=e^{-2\nu t}(\sin x\cos y,-\cos x\sin y)$, $p=\tfrac14e^{-4\nu t}(\cos2x+\cos2y)$.
> - **Lamb–Oseen** : $u_\theta=\frac\Gamma{2\pi r}(1-e^{-r^2/4\nu t})$, $\omega=\Gamma G_{\nu t}$ (noyau de la chaleur 2D), $\partial_rp=u_\theta^2/r$ ; $\omega\to\Gamma\delta_0$ ; énergie **infinie** ($\int\omega=\Gamma\neq0$, alors qu'une vitesse $L^2$ à divergence nulle avec $\omega\in L^1$ force $\int\omega=0$ : $|\hat\omega|\le|\xi||\hat u|$ et $\int r^{-2}\,r\,dr=\infty$).
> - **Beltrami/ABC** : $\operatorname{rot}U=\kappa U$ ⇒ $u=e^{-\nu\kappa^2t}U$, $p=-|u|^2/2$ ; $U=(A\sin z+C\cos y,B\sin x+A\cos z,C\sin y+B\cos x)$, $\kappa=1$. Amplitudes arbitrairement grandes, solution globale : grande donnée $\not\Rightarrow$ explosion.
> - **Burgers** : $\omega=\frac{\Gamma\alpha}{4\pi\nu}e^{-\alpha r^2/4\nu}$, et $\nu\int\omega^2=\frac{\Gamma^2\alpha}{8\pi}$ **indépendant de $\nu$** (dissipation persistante). Énergie infinie, étirement imposé : ne répond pas à Clay.

> [!example]- Kelvin, hélicité, enstrophie 2D
> - **Kelvin** (Euler) : $\Gamma(t)=\oint_{\gamma_t}u\cdot d\ell$ constante, car $\frac d{dt}u(\gamma_t,t)=-\nabla p$ et $\partial_t\partial_s\gamma_t=\partial_s u(\gamma_t)$ donnent $\Gamma'=\int\partial_s(\tfrac12|u|^2-p)=0$.
> - **Hélicité** $\mathcal H=\int u\cdot\omega$ (3D, $f=0$) : $\mathcal H'=-2\nu\int\omega\cdot\operatorname{rot}\omega$ ; conservée pour Euler ; sans signe.
> - **2D** : pour $\beta$ convexe $C^2$, $\beta(0)=\beta'(0)=0$ : $\frac d{dt}\int\beta(\omega)=-\nu\int\beta''(\omega)|\nabla\omega|^2$, donc $\|\omega(t)\|_p\le\|\omega_0\|_p$ pour $2\le p\le\infty$. Échec en 3D : le terme d'étirement $\int|\omega|^{p-2}\omega\cdot(\omega\cdot\nabla)u$ n'a pas de signe.
> - **Cauchy** : $\operatorname{supp}\omega(t)=X(t,\operatorname{supp}\omega_0)$ et $\|\omega(t)\|_p\le E(t)\|\omega_0\|_p$, $E=\exp\int_0^t\|\nabla u\|_\infty$ (Euler, $d=3$).

> [!example]- Modèle de Constantin–Lax–Majda : explosion exacte en dimension 1
> $\partial_t\omega=\omega\,\mathsf H\omega$ ($\mathsf H$ : multiplicateur $-i\,\mathrm{sgn}\,\xi$). Avec $g=\omega+i\mathsf H\omega$ (spectre $\ge0$) : $\mathsf H(\omega\mathsf H\omega)=\tfrac12((\mathsf H\omega)^2-\omega^2)$. Pour $v=\mathsf H\omega$, $z=v+i\omega$ : $\partial_tz=\tfrac12z^2$, $z=\frac{2z_0}{2-tz_0}$ et
> $$\omega(x,t)=\frac{4\omega_0(x)}{(2-tv_0(x))^2+t^2\omega_0(x)^2}.$$
> Si $\omega_0(x_*)=0$, $v_0(x_*)>0$ : explosion avant $T_*=2/v_0(x_*)$. Pour $\omega_0=-\frac x{1+x^2}$ : $v_0=\frac1{1+x^2}$, $T_*\le2$. Ni transport, ni pression, ni viscosité : **aucune conséquence démontrée** pour NS (vérifié symboliquement).

> [!example]- Ansatz de Leray autosimilaire
> $u=\lambda U(\lambda x)$, $\lambda=(2a(T-t))^{-1/2}$ ($\lambda'=a\lambda^3$) : $aU+a(y\cdot\nabla)U+(U\cdot\nabla)U=\nu\Delta U-\nabla P$. Alors $\|u\|_2^2=\lambda^{-1}\|U\|_2^2\to0$, $\|u\|_3=\|U\|_3$, $\|u\|_\infty\to\infty$, $\int_0^T\|\nabla u\|_2^2<\infty$. Identité : $\nu\|\nabla U\|^2=\frac a2\|U\|^2$, compatible avec l'énergie. **Mais** Nečas–Růžička–Šverák (1996, admis) : $U\in L^3\Rightarrow U=0$, donc **aucun** $U\in\mathcal S$ non nul n'existe (voir correction ci-dessous).

> [!question]- Piste : une force quelconque ne suffit pas pour (C)
> $u=\frac t{1-t}U$ ($U\in\mathcal S$, $\operatorname{div}U=0$) résout NS avec $f=\partial_tu+u\cdot\nabla u-\nu\Delta u$, $p=0$ sur $[0,1)$, mais $f$ n'est pas défini en $t=1$ et $\|f(t)\|\ge\|U\|(1-t)^{-2}$ pour **tout** $p$ à gradient $L^2$ (égalité d'énergie : $\int f\cdot U=a'\|U\|^2+\nu a\|\nabla U\|^2$, $a=\frac t{1-t}$). Une preuve de (C) par explosion en $t_*$ doit fournir : donnée admissible, **force lisse à travers $t_*$** (condition (5) sur $[0,\infty)$), solution lisse avant, singulière en $t_*$, et unicité dans la classe (6)–(7). Une force admissible borne l'énergie : $\|u(t)\|\le\int_0^t\|f\|$, la singularité doit donc se concentrer aux petites échelles.

## Voir aussi
- [[Livre NS2 Stokes Leray et solutions faibles]] — semi-groupe de la chaleur, Stokes, Oseen, Leray–Hopf.
- [[Livre NS3 Solutions fortes et explosion]] — Fujita–Kato, Serrin, CKN, explosion et non-unicité.
- [[Livre F2 Hilbert distributions et Sobolev]], [[Maths 03 Transformee de Fourier L1 L2]] (outils Fourier/Sobolev), [[Livre 00 Etat de l art et structures communes]].
- [[Maths 07 Relativite et geometrie]] (formes différentielles : Kelvin comme $(\partial_t+\mathcal L_u)\alpha=d(\tfrac12|u|^2-p)$).

> [!warning]- Erreurs corrigées dans les sources
> Aucune erreur de calcul trouvée dans ch. 11 : les formules centrales ont été revérifiées (sympy : Taylor–Green, Lamb–Oseen, Burgers dont $\nu\int\omega^2$, ABC, solution CLM, $\lambda'=a\lambda^3$, $\int_0^\infty G_s\,ds=\frac1{4\pi r}$). Points à corriger/préciser :
> 1. **Exercice « ansatz de Leray », questions 2–3** : « pour $U\in\mathcal S$ non nul » décrit un objet **qui n'existe pas** (NRS : $U\in L^3\Rightarrow U=0$, et $\mathcal S\subset L^3$). Les calculs sont corrects mais purement conditionnels ; la conclusion « aucune contradiction avec l'énergie » ne dit donc rien d'existant. Reformulé ci-dessus.
> 2. **Numérotation de l'énoncé Clay sur le tore** : la source cite (8)–(11) ; je n'ai pas pu vérifier cette numérotation contre l'énoncé officiel, d'où son omission ici. Seul le contenu (périodicité de $u$ **et** de $p$, erratum) est conservé.
> 3. **Section « annonces »** : l'attribution (OpenAI, Alpöge–Buckmaster, Clay « Active », Tao, Lei–Ren) est rapportée telle quelle, marquée *non vérifié*. Le rédacteur de la source (Claude) déclare lui-même un lien avec l'employeur d'un coauteur ; à garder en tête.
