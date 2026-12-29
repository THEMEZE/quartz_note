---
title: "ECQ 4 — Quantification en jauge de Coulomb, émission spontanée"
tags: [ecq, quantification, emission-spontanee]
---
[[ecq-index|Sommaire]] · Précédent : [[ecq-3-lagrangien]] · Exercices : [[td-9-thomson-quantique]] · Voir [[06-matiere-lumiere]], [[tqc-3-photon]]

## Séparer l'instantané du dynamique

Helmholtz : $\vec V=\vec V_\parallel+\vec V_\perp$, en Fourier $\vec V_\parallel=\hat k(\hat k\cdot\vec V)$, donc $\int V^2=\int V_\parallel^2+\int V_\perp^2$. En jauge $\nabla\cdot\vec A=0$ : $\vec E_\parallel=-\nabla\phi$, $\vec E_\perp=-\partial_t\vec A$, et $\nabla^2\phi=-\rho/\varepsilon_0$.

$$
H=\sum_a\frac{(\vec p_a-q_a\vec A(\vec r_a))^2}{2m_a}+\sum_{a<b}\frac{q_aq_b}{4\pi\varepsilon_0r_{ab}}+\frac{\varepsilon_0}{2}\int d^3r\left[\vec E_\perp^2+c^2\vec B^2\right].
$$

> [!success]- Démonstration : le terme de Coulomb
> $\dfrac{\varepsilon_0}{2}\int E_\parallel^2=-\dfrac{\varepsilon_0}{2}\int\phi\nabla^2\phi=\dfrac12\int\rho\,\phi=\dfrac1{8\pi\varepsilon_0}\iint\frac{\rho\rho'}{|\vec r-\vec r'|}$. Dans $L$ il se combine à $-\int\rho\phi$ pour donner $-V_{\rm Coul}$, donc $+V_{\rm Coul}$ dans $H$. Les termes $a=b$ sont des self-énergies infinies constantes. Moments : $\vec p_a=m\dot{\vec r}_a+q_a\vec A$, $\vec\Pi=-\varepsilon_0\vec E_\perp$.

## Les modes

Boîte $L^3$, $\nu=(\vec k,\lambda)$, $\vec\epsilon_\nu\perp\vec k$ :
$$
\vec A=\sum_\nu\sqrt{\frac{\hbar}{2\varepsilon_0L^3\omega}}\,\vec\epsilon_\nu\left(a_\nu e^{i\vec k\cdot\vec r}+a_\nu^\dagger e^{-i\vec k\cdot\vec r}\right),\qquad H_{\rm em}=\sum_\nu\hbar\omega\left(a^\dagger_\nu a_\nu+\tfrac12\right).
$$

> [!success]- Démonstration
> La contrainte $\nabla\cdot\vec A=0$ laisse deux degrés de liberté par $\vec k$, de commutateur $[A_\lambda(\vec k),\pi^\dagger_{\lambda'}(\vec k')]=i\hbar L^3\delta\delta$ (en cartésien, le projecteur transverse $\delta_{ij}-k_ik_j/k^2$). Parseval transforme $H_{\rm em}$ en une somme $\dfrac1{L^3}\sum\left[|\pi_\lambda|^2/2\varepsilon_0+\varepsilon_0\omega^2|A_\lambda|^2/2\right]$ d'oscillateurs indépendants. On pose $N=\sqrt{\hbar L^3/2\varepsilon_0\omega}$, $A_\lambda=N(a_\nu+a^\dagger_{-\nu})$, $\pi_\lambda=-i\varepsilon_0\omega N(a_\nu-a^\dagger_{-\nu})$ ; alors $[a,a^\dagger]=1$ et les deux contributions se somment en $\tfrac{\hbar\omega}{2}(a^\dagger a+aa^\dagger)$ après $\nu\to-\nu$.

## Couplage à un atome

$H_I=W+W'$ avec, pour une charge $q$ (hamiltonien $(\vec p-q\vec A)^2/2m$), $W=-\dfrac qm\vec A\cdot\vec p$ et $W'=\dfrac{q^2}{2m}\vec A^2$. En jauge de Coulomb $\vec p\cdot\vec A=\vec A\cdot\vec p$. Au premier ordre $W'\ll W$, et $\lambda\gg a_0$ autorise $\vec A(\vec r)\to\vec A(\vec0)$.

## Règle d'or

$$
\Gamma_{i\to f}=\frac{2\pi}{\hbar}|\langle f|W|i\rangle|^2\,\delta(E_f-E_i).
$$

> [!success]- Démonstration
> Au premier ordre, $c_f(t)=-\dfrac i\hbar W_{fi}\displaystyle\int_0^te^{i\omega_{fi}t'}dt'$, donc $|c_f|^2=\dfrac{|W_{fi}|^2}{\hbar^2}\dfrac{\sin^2(\omega_{fi}t/2)}{(\omega_{fi}/2)^2}$. Quand $t\to\infty$ la fraction tend vers $2\pi t\,\delta(\omega_{fi})$, et $\delta(\omega_{fi})=\hbar\,\delta(E_f-E_i)$.

## Émission spontanée

$$
\Gamma_{a\to b}=\frac{q^2\omega_{ab}^3}{3\pi\varepsilon_0\hbar c^3}\,|\vec r_{ba}|^2 .
$$

> [!success]- Démonstration
> $[H_{\rm at},\vec r]=-i\hbar\vec p/m$ donne $|\langle b|\vec p|a\rangle|=m\omega_{ab}|\vec r_{ba}|$, et $|\langle1_\nu|\vec A|0\rangle|=\sqrt{\hbar/2\varepsilon_0L^3\omega}$. D'où
> $$
> \Gamma_\nu=\frac{\pi q^2\omega_{ab}^2}{\varepsilon_0L^3\omega}(\vec\epsilon_\nu\cdot\vec r_{ba})^2\,\delta(\hbar\omega-\hbar\omega_{ab}).
> $$
> On somme avec $\sum_\nu\to\dfrac{L^3}{(2\pi)^3}\int k^2dk\,d\Omega\sum_\lambda$ et $\oint d\Omega\sum_\lambda(\vec V\cdot\vec\epsilon_\lambda)^2=\oint d\Omega\,V^2\sin^2\theta=8\pi V^2/3$.

> [!success]- Exemple : la raie Lyman α, 2p → 1s
> $R_{10}=2a_0^{-3/2}e^{-r/a_0}$, $R_{21}=\dfrac{a_0^{-3/2}}{2\sqrt6}\dfrac r{a_0}e^{-r/2a_0}$ ; l'intégrale angulaire vaut $1/\sqrt3$ et
> $$
> \langle210|z|100\rangle=\frac{2^8}{3^5\sqrt2}\,a_0 .
> $$
> Avec $\hbar\omega=3e^2/8a_0$ (où $e^2=q^2/4\pi\varepsilon_0$) et $\alpha=e^2/\hbar c$ :
> $$
> \hbar\Gamma_{2p\to1s}=\left(\tfrac23\right)^8\alpha^3\,\frac{e^2}{a_0},\qquad\tau\simeq1{,}6\ \text{ns}.
> $$

La transition $2s\to1s$ est interdite à un photon ($\vec r_{ba}=0$) : elle procède à deux photons, $\tau\approx0{,}12$ s, ce que la mécanique classique ne peut pas prévoir.
