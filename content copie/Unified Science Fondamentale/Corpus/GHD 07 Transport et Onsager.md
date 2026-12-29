---
title: GHD 07 Transport et Onsager
tags: [GHD, diffusion, Onsager, Lyapunov, Navier-Stokes, GENERIC]
---

# GHD 07 — Transport diffusif, relations d'Onsager, fonctionnelle de Lyapunov

> [!abstract] En bref
> - Au-delà de l'échelle d'Euler ([[GHD 06 Hydrodynamique generalisee]]) : $\partial_tq_i+\partial_xj_i=\frac12\partial_x(\mathfrak D_i{}^k\partial_xq_k)$ (De Nardis–Bernard–Doyon).
> - **(O1)** $AC=B$ symétrique ($A=\partial j/\partial q$) : **théorème** démontré à partir de la TBA ([[GHD 04 TBA GGE et susceptibilites]]). **(O2)** $\mathfrak L=\mathfrak DC$ symétrique $\ge0$ : **admis** (littérature).
> - **Théorème (D)** : sous (O1)+(O2), $\mathcal F=\frac12\int\delta q^\top C^{-1}\delta q$ décroît le long de la GHD diffusive linéarisée ; le spectre de $-ikA-\frac{k^2}2\mathfrak D$ est dans $\{\Re\le0\}$.
> - Ce n'est **pas** Navier–Stokes : un continuum de champs, aucune relaxation des $\nu(\theta)$ vers un Gibbs. L'analogie n'est qu'heuristique ; ce qui est commun, c'est la structure d'Onsager.

Statuts : **D** démontré, **E** littérature, **H** admis, **C** conjecture, **A** analogie. Notations : $C_{ij}=\int\rho_s\nu(1-\nu)h_i^{\rm dr}h_j^{\rm dr}$, $B_{ij}=\int\rho_s\nu(1-\nu)v^{\rm eff}h_i^{\rm dr}h_j^{\rm dr}$.

## 1. La diffusion généralisée

Aux temps longs ($t\sim\ell^2$ en lieu de $\ell$) les charges obéissent à
$$\partial_tq_i+\partial_xj_i=\tfrac12\,\partial_x\big(\mathfrak D_i{}^k\,\partial_xq_k\big),$$
$\mathfrak D$ = matrice de diffusion (indices continus $\theta$ si l'on prend la base $\rho(\theta)$). Seule la diffusion à deux corps, par déplacement de position lors des collisions, contribue (De Nardis–Bernard–Doyon, arXiv:1812.00767, SciPost Phys. 6, 049). **L'expression explicite de $\mathfrak D$ n'est pas reproduite** dans les sources (« pas relue à la source ») : nous n'en avons pas besoin, seules deux propriétés structurelles servent.

> [!note] Hypothèse d'Onsager
> **(O1)** $AC=B$ est symétrique — *théorème* : $\partial q_i/\partial\beta_j=-C_{ij}$, $\partial j_i/\partial\beta_j=-B_{ij}$, $A\,\partial q/\partial\beta=\partial j/\partial\beta$ (Prop. de [[GHD 04 TBA GGE et susceptibilites]]).
> **(O2)** $\mathfrak L:=\mathfrak DC$ est symétrique semi-définie positive (réciprocité d'Onsager, production d'entropie $\ge0$) — *admis*.

## 2. Fonctionnelle de Lyapunov

**Théorème (D).** Sous (O1),(O2), soit $\delta q(x,t)$ une solution lisse décroissante de
$$\partial_t\delta q+A\,\partial_x\delta q=\tfrac12\mathfrak D\,\partial_x^2\delta q$$
autour d'un état homogène, et $\mathcal F[\delta q]=\frac12\int\delta q^\top C^{-1}\delta q\,dx$. Alors
$$\frac{d\mathcal F}{dt}=-\frac12\int\partial_x\delta q^\top\,(C^{-1}\mathfrak D)\,\partial_x\delta q\,dx\le0,\qquad C^{-1}\mathfrak D=C^{-1}\mathfrak LC^{-1}\ \text{sym. }\ge0 .$$
En Fourier ($\delta q=\hat q\,e^{ikx}$), toute valeur propre $\lambda$ de $M(k)=-ikA-\frac{k^2}2\mathfrak D$ vérifie $\Re\lambda\le0$ : dans le produit scalaire $\langle u,v\rangle_{C^{-1}}$, $-ikA$ est anti-hermitien (Euler) et $-\frac{k^2}2\mathfrak D$ hermitien négatif (diffusion).

> [!success]- Preuve (deux lignes)
> $\dot{\mathcal F}=\int\delta q^\top C^{-1}\big(-A\partial_x\delta q+\frac12\mathfrak D\partial_x^2\delta q\big)$.
> (i) $S:=C^{-1}A=C^{-1}(AC)C^{-1}=C^{-1}BC^{-1}$ est symétrique (O1), donc $\int\delta q^\top S\,\partial_x\delta q=\frac12\int\partial_x(\delta q^\top S\delta q)=0$ (terme d'Euler = dérivée totale).
> (ii) $C^{-1}\mathfrak D=C^{-1}\mathfrak LC^{-1}$ ; intégration par parties : $\frac12\int\delta q^\top C^{-1}\mathfrak D\partial_x^2\delta q=-\frac12\int\partial_x\delta q^\top C^{-1}\mathfrak D\partial_x\delta q\le0$.
> Modes : $\frac{d}{dt}\frac12\hat q^\dagger C^{-1}\hat q=\Re(\hat q^\dagger C^{-1}M\hat q)=-\frac{k^2}2\hat q^\dagger C^{-1}\mathfrak D\hat q\le0$ (le terme $-ik\,\hat q^\dagger S\hat q$ est imaginaire pur car $S$ hermitienne). Si $M\hat q=\lambda\hat q$, alors $\Re\lambda\,\hat q^\dagger C^{-1}\hat q\le0$ avec $C^{-1}>0$. $\square$

> [!example]- Test numérique en dimension finie (fait ici)
> $d=5$, $C$ SPD aléatoire, $S$ symétrique, $A=CS$ (donc $AC=CSC$ symétrique), $\mathfrak L=PP^\top$, $\mathfrak D=\mathfrak LC^{-1}$, $k=0{,}8$ : $\max\Re\,\mathrm{spec}\,M(k)=-0{,}0103<0$ ; le taux $\Re(\hat q^\dagger C^{-1}M\hat q)=-0{,}49338525325\ldots$ coïncide avec $-\frac{k^2}2\hat q^\dagger C^{-1}\mathfrak D\hat q$ à $10^{-15}$. Cela vérifie *l'algèbre* du théorème, **pas** (O2) pour la vraie matrice $\mathfrak D$ de LL (aucune validation numérique de (O2) n'existe dans les sources).

> [!warning] Limites
> - En dimension infinie (indices $\theta$), il faut préciser l'espace ($L^2$ à poids $C^{-1}$, domaine des opérateurs) : non fait.
> - Le théorème est *linéarisé* autour d'un état homogène ; la version non linéaire (entropie de Yang–Yang croissante) n'est pas démontrée ici.
> - Lien avec la covariance : $C=\mathcal H^{-1}$ dans la base $\rho$ ([[GHD 05 Fluctuations]]) ; $\mathcal F$ est exactement la forme quadratique de hessienne $\mathcal H$ lorsque $q\to\rho$ : $\mathcal F=\frac12\langle\delta\rho,\mathcal H\delta\rho\rangle$ (au facteur $L$).

## 3. Pourquoi ce n'est pas Navier–Stokes

| | Navier–Stokes (fluide non intégrable) | GHD diffusive (LL) |
|---|---|---|
| champs | 3 : $n,u,e$ | continuum : $\rho(\theta)$ ou $\nu(\theta)$ |
| Euler | Euler compressible, 3 modes, chocs | GHD, $v^{\rm eff}(\theta)$ continu, invariants de Riemann, entropie conservée |
| dissipation | viscosité $\eta\partial_x^2u$, conductivité $\kappa\partial_x^2T$ | $\frac12\partial_x(\mathfrak D\partial_xq)$, $\mathfrak D$ non local en $\theta$ |
| origine | collisions non intégrables, relaxation vers l'équilibre local complet | déplacements de position aux collisions à 2 corps, **sans** relaxation de $\nu$ |
| entropie | croît (Gibbs) | croît par diffusion, mais les $\nu(\theta)$ ne relaxent pas vers un Gibbs |
| Lyapunov | $\int(\delta s)^2$, énergie libre | $\mathcal F=\frac12\int\delta q^\top C^{-1}\delta q$ |

Tronquer à $(n,P,E)$ *après avoir cassé l'intégrabilité* (ce qui force la thermalisation) redonne Navier–Stokes ; pour LL intégrable la troncature est illégitime car chaque $\nu(\theta)$ est conservé à l'échelle d'Euler (voir [[Livre NS1 Lois de conservation Euler Navier-Stokes]], [[Livre NS2 Stokes Leray et solutions faibles]] pour le cadre classique). L'analogie est **heuristique (A)** ; la propriété réellement partagée est (O1)–(O2).

## 4. Pistes (non démontrées)

> [!question]- P7 — structure GENERIC (statut **C**)
> Conjecture : GHD + diffusion se mettent sous la forme $\partial_t\rho=\{\rho,H\}_{\rm BCD}+M\,\delta S/\delta\rho$ avec $H=\int E\rho$, $S=\int\rho_sh(\nu)$ (Casimir du crochet de BCD, donc la condition de dégénérescence $L\nabla S=0$ est satisfaite), $M$ symétrique $\ge0$, $M\,\delta H/\delta\rho=0$ (conservation de l'énergie) et $M\nabla Q=0$ (conservation de toutes les charges). Arguments : (i) $S$ Casimir ; (ii) la partie diffusive $\frac12\partial_x\mathfrak LC^{-1}\partial_xq$ est symétrique positive par (O2) et $\nabla S=-C^{-1}\delta q$. Difficulté : l'identité de Jacobi de BCD est prouvée pour la variable $\rho(x,\theta)$, non pour les charges : il faut écrire $M$ en $\rho$. Vérification possible : décroissance de $S$ à $N$ fini. Références : Grmela–Öttinger 1997, Öttinger 2005 (non revérifiées).

> [!question]- P2 — de la covariance à $\mathfrak D$ (Green–Kubo, Monte-Carlo) (**C**)
> Exprimer $\mathfrak L(\theta,\theta')$ par $T^{\rm dr}$ et $D_0$ comme forme bilinéaire du même type que la covariance de [[GHD 05 Fluctuations]], avec poids $|v^{\rm eff}(\theta)-v^{\rm eff}(\theta')|$. Difficulté : régularité en $\theta=\theta'$. Test : implémenter $\mathfrak D$ (DBD19), vérifier (O2), comparer au Monte-Carlo de [[GHD 11 Validation numerique et errata]].

> [!question]- P5 — brisure faible de l'intégrabilité (**C**)
> Ajouter un terme de collision de Boltzmann faible à la GHD, étudier la relaxation des $\nu(\theta)$ vers un Gibbs et la pré-thermalisation, avec $\mathcal F$ comme fonction de Lyapunov. À traiter après P2.

## Voir aussi
- [[GHD 06 Hydrodynamique generalisee]] : le niveau d'Euler ; [[GHD 04 TBA GGE et susceptibilites]] : $C,B,A$.
- [[GHD 05 Fluctuations]], [[GHD 10 Cumulants]] : $C=\int\rho_s\nu(1-\nu)f^{\rm dr}g^{\rm dr}$, règle de somme $\int S_{fg}dx=C(f,g)$.
- [[GHD 09 Probleme de Riemann bipartite]] : application d'Euler (sans diffusion).
- [[Maths 09 Physique statistique et dictionnaire]] : réciprocité d'Onsager, fluctuation–dissipation.

> [!warning]- Erreurs corrigées dans les sources
> Aucune erreur détectée dans les énoncés ; précisions et corrections de statut :
> 1. **(O2) n'est pas un théorème** : les sources l'écrivent « établie par DBD pour la GHD † » ; elle est ici *admise* et l'expression de $\mathfrak D$ n'a pas été relue à la source. Aucun test numérique de (O2) ni du théorème de Lyapunov pour LL n'existe (le théorème est exact sous (O1)+(O2) ; son test ci-dessus est algébrique).
> 2. **« Entropie croît »** dans la colonne GHD : vrai à l'ordre diffusif seulement ; à l'ordre d'Euler elle est conservée (Casimir). Le tableau des sources est précisé en ce sens.
> 3. **Espaces fonctionnels** : la preuve de Lyapunov suppose implicitement des opérateurs bornés et des fonctions décroissantes ; en dimension infinie c'est à préciser.
> 4. **Références GENERIC** (Grmela–Öttinger, Öttinger) marquées $\dagger$ : non revérifiées.
