---
title: "Théorème de Noether : du classique au quantique"
tags: [Science, Noether, symétrie]
---

# 1. Mécanique

> [!success] Théorème
> Si, sous $q\to q+\varepsilon\,\Delta(q,\dot q,t)$, on a $\delta L=\varepsilon\,\dfrac{dK}{dt}$ (identiquement, sans les équations), alors sur les solutions
> $$Q=p\cdot\Delta-K,\qquad p=\frac{\partial L}{\partial\dot q},\qquad\frac{dQ}{dt}=0.$$

> [!info]- Démonstration
> $$\delta L=\varepsilon\Big(\frac{\partial L}{\partial q}\Delta+p\,\dot\Delta\Big)=\varepsilon\Big[\Big(\frac{\partial L}{\partial q}-\dot p\Big)\Delta+\frac d{dt}(p\Delta)\Big].$$
> En égalant à $\varepsilon\dot K$ : $\dfrac{d}{dt}(p\Delta-K)=-\Big(\dfrac{\partial L}{\partial q}-\dot p\Big)\Delta$, nul sur les solutions. $\qquad\blacksquare$

| symétrie | $\Delta$, $K$ | quantité conservée |
|---|---|---|
| temps ($L$ sans $t$) | $\dot q$, $L$ | énergie $p\dot q-L$ |
| translation | $\mathbf n$, $0$ | impulsion $\mathbf p\cdot\mathbf n$ |
| rotation | $\mathbf n\times\mathbf x$, $0$ | moment $\mathbf n\cdot(\mathbf x\times\mathbf p)$ |
| Galilée (particule libre) | $t$, $mx$ | $pt-mx$ |
| Kepler (cachée, $SO(4)$) | dépend de $\dot q$ | Runge–Lenz |

# 2. Champs

> [!success] Premier théorème
> Si $\delta\phi=\varepsilon^a\Delta_a$ et $\delta\mathcal L=\varepsilon^a\partial_\mu K_a^\mu$, alors
> $$\boxed{j_a^\mu=\pi^\mu\Delta_a-K_a^\mu,\qquad\partial_\mu j_a^\mu=-E(\phi)\,\Delta_a\approx0,}$$
> et $Q_a=\int d^3x\,j_a^0$ est conservée si le flux à l’infini est nul.

> [!info]- Démonstration
> $\delta\mathcal L=\varepsilon^a\big[E\,\Delta_a+\partial_\mu(\pi^\mu\Delta_a)\big]=\varepsilon^a\partial_\mu K^\mu_a$. Puis $\dfrac{dQ}{dt}=\int\partial_0j^0=-\oint\mathbf j\cdot d\mathbf S=0$. $\qquad\blacksquare$

> [!example]- Translations : tenseur énergie-impulsion
> $\Delta=\partial_\nu\phi$, $K^\mu=\delta^\mu_\nu\mathcal L$ :
> $$T^\mu{}_\nu=\pi^\mu\partial_\nu\phi-\delta^\mu_\nu\mathcal L,\qquad\partial_\mu T^\mu{}_\nu\approx0,\qquad P_\nu=\int d^3x\,T^0{}_\nu,\ \ H=-P_0.$$

> [!example]- Lorentz : moment angulaire total
> $$M^{\mu\nu\rho}=x^\nu T^{\mu\rho}-x^\rho T^{\mu\nu}+S^{\mu\nu\rho}.$$
> Le terme $S$ est le **spin**. Belinfante ajoute à $T$ une divergence qui le rend symétrique sans changer les charges.

> [!example]- $U(1)$ : la charge
> $\mathcal L=-\partial\phi^*\partial\phi-V(|\phi|^2)$, $\phi\to e^{i\alpha}\phi$ :
> $$j^\mu=i\big(\phi^*\partial^\mu\phi-\phi\,\partial^\mu\phi^*\big).$$

# 3. Second théorème : symétries locales

Si les paramètres sont des **fonctions** $\epsilon(x)$, les équations du mouvement vérifient des identités, valables hors couche.

> [!info]- Preuve
> Soit $\delta\phi=R\,\epsilon+R^\mu\partial_\mu\epsilon$. Pour $\epsilon$ à support compact, $0=\int E\,\delta\phi=\int\epsilon\,\big[ER-\partial_\mu(ER^\mu)\big]$. Donc $ER-\partial_\mu(ER^\mu)\equiv0$. $\qquad\blacksquare$

| symétrie locale | identité |
|---|---|
| jauge | $D_\nu(D_\mu F^{\mu\nu})\equiv0$, d’où $D_\nu J^\nu=0$ |
| difféomorphismes | $\nabla_\mu G^{\mu\nu}\equiv0$ |
| supersymétrie locale | identité de Noether du gravitino |

> [!warning] En gravité, pas de densité d’énergie locale covariante
> Les charges (ADM, Bondi) se lisent au **bord**.

# 4. Hamiltonien

$\dot Q=\{Q,H\}+\partial_tQ=0$, et $Q$ **engendre** la symétrie : $\delta f=\varepsilon\{f,Q\}$. C’est l’application moment.

# 5. Quantique

> [!success] Wigner et Ehrenfest
> Une symétrie préserve $|\langle\phi|\psi\rangle|$ : elle est unitaire ou antiunitaire. Pour un groupe continu connexe, $U(\varepsilon)=e^{-i\varepsilon Q/\hbar}$ avec $Q$ auto-adjoint (Stone), et
> $$U\,H\,U^\dagger=H\iff[Q,H]=0\Rightarrow\frac d{dt}\langle Q\rangle=\frac1{i\hbar}\langle[Q,H]\rangle=0$$
> ($Q$ sans dépendance explicite en $t$).

> [!success] Identité de Ward
> $$\partial_\mu\langle j^\mu(x)\,\mathcal O\rangle=-i\,\Big\langle\frac{\delta\mathcal O}{\delta\alpha(x)}\Big\rangle.$$

> [!info]- Démonstration
> Changer de variable $\phi\to\phi+\alpha(x)\Delta$. Alors $\delta S=\int j^\mu\partial_\mu\alpha=-\int\alpha\,\partial_\mu j^\mu$. L’intégrale ne change pas, donc, **si la mesure est invariante**,
> $$0=\int\mathcal D\phi\,e^{iS}\big(i\,\delta S\,\mathcal O+\delta\mathcal O\big).\qquad\blacksquare$$

> [!warning] Anomalies
> Si le jacobien de la mesure n’est pas $1$ (Fujikawa), la loi classique est violée. Anomalie axiale, fermion sans masse, au signe de convention près :
> $$\partial_\mu j_5^\mu=\frac{e^2}{16\pi^2}\,\epsilon^{\mu\nu\rho\sigma}F_{\mu\nu}F_{\rho\sigma}.$$
> Elle contrôle $\pi^0\to\gamma\gamma$. Une anomalie de **jauge** rend la théorie incohérente.

> [!info]- Brisure spontanée
> Courant conservé mais vide non invariant : théorème de Goldstone (bosons sans masse, pour une symétrie globale continue interne en dimension $\ge3$). Pour une symétrie de jauge : mécanisme de Higgs.

> [!info]- Supersymétrie
> Le courant de Noether est le supercourant $S^\mu_\alpha$, et $Q_\alpha=\int S^0_\alpha$ réalise [[03-supersymetrie]].
