---
title: "TD 5 — Lagrangien de Proca et masse du photon"
tags: [td, proca, photon, lagrangien]
---
[[td-index|Sommaire des TD]] · Précédent : [[td-4-electron-lie]] · Suivant : [[td-6-tenseur]] · Voir [[02-lagrangiens-noether]], [[12-yang-mills-higgs]]

$$
\mathcal L=-\frac{1}{4\mu_0}F_{\mu\nu}F^{\mu\nu}+\frac{A_\mu A^\mu}{2\mu_0\Lambda^2}-J^\mu A_\mu,\qquad A^\mu=(\phi/c,\vec A).
$$

## 5.1 Le lagrangien

> [!success]- Solution 1 : équations et jauge
> $\partial\mathcal L/\partial(\partial_\mu A_\nu)=-F^{\mu\nu}/\mu_0$ et $\partial\mathcal L/\partial A_\nu=A^\nu/(\mu_0\Lambda^2)-J^\nu$. Euler-Lagrange :
> $$
> \partial_\mu F^{\mu\nu}+\frac{A^\nu}{\Lambda^2}=\mu_0J^\nu .
> $$
> Appliquons $\partial_\nu$ : $\partial_\nu\partial_\mu F^{\mu\nu}=0$ et $\partial J=0$, donc $\partial_\nu A^\nu=0$. La jauge de Lorenz n'est plus un choix mais une **conséquence** (il n'y a plus d'invariance de jauge). Les équations homogènes, identités de $F=dA$, sont inchangées.

> [!success]- Solution 2 : tenseur impulsion-énergie
> Canonique : $T^{\mu\nu}=-F^{\nu\sigma}\partial^\mu A_\sigma/\mu_0-g^{\mu\nu}\mathcal L$. On ajoute $\partial_\sigma(A^\mu F^{\nu\sigma})/\mu_0$ ; $\Psi^{\mu\nu\sigma}$ est antisymétrique en $\nu\sigma$, la conservation $\partial_\nu T^{\mu\nu}=0$ est préservée. Dans le vide $\partial_\sigma F^{\nu\sigma}=A^\nu/\Lambda^2$, d'où
> $$
> T^{\mu\nu}=\frac1{\mu_0}\left[F^{\nu\sigma}F_\sigma{}^\mu+\frac{g^{\mu\nu}}{4}F^2+\frac{A^\mu A^\nu-\tfrac12g^{\mu\nu}A^2}{\Lambda^2}\right],
> $$
> symétrique. On lit
> $$
> u=\frac1{2\mu_0}\left[\frac{\vec E^2}{c^2}+\vec B^2+\frac{\phi^2/c^2+\vec A^2}{\Lambda^2}\right],\qquad\vec S=\frac{1}{\mu_0}\left[\vec E\wedge\vec B+\frac{\phi\,\vec A}{\Lambda^2}\right].
> $$
> Les potentiels portent de l'énergie : ils sont devenus physiques.
>
> **Trace.** La partie de Maxwell est sans trace, le reste donne $T^\mu{}_\mu=-A_\mu A^\mu/(\mu_0\Lambda^2)$. Une trace non nulle signale la brisure de l'invariance d'échelle par la longueur $\Lambda$, c'est-à-dire une masse.

## 5.2 Conséquences

> [!success]- Solution : Klein-Gordon, Yukawa, dispersion
> $\partial_\mu F^{\mu\nu}=\Box A^\nu-\partial^\nu(\partial\cdot A)=\Box A^\nu$, donc $(\Box+\Lambda^{-2})A^\mu=\mu_0J^\mu$.
>
> **Charge ponctuelle.** $(-\nabla^2+\Lambda^{-2})\phi=q\,\delta^3/\varepsilon_0$, d'où
> $$
> \phi=\frac{q\,e^{-r/\Lambda}}{4\pi\varepsilon_0r}.
> $$
> Portée $\Lambda$ ; Coulomb pour $r\ll\Lambda$.
>
> **Onde plane.** $\omega^2=c^2(k^2+\Lambda^{-2})$. Avec $E=\hbar\omega$, $p=\hbar k$ : $E^2=p^2c^2+m^2c^4$ et $m=\hbar/(\Lambda c)$. La courbe $\omega(k)$ est une branche d'hyperbole, de seuil $c/\Lambda$, asymptote à $\omega=ck$ : l'effet se voit aux **grandes** longueurs d'onde.

> [!success]- Solution : borne par la propagation radio
> $v_g=\dfrac{c}{\sqrt{1+(\lambda/2\pi\Lambda)^2}}\simeq c\left(1-\dfrac{\lambda^2}{8\pi^2\Lambda^2}\right)$. La condition
> $$
> \frac{450^2-300^2}{8\pi^2\Lambda^2}<10^{-3}
> $$
> donne $\Lambda>1{,}19$ km, soit $m=\hbar c/(\Lambda c^2)<1{,}7\times10^{-10}$ eV/c². A posteriori $(\lambda/2\pi\Lambda)^2\le4\times10^{-3}$ : le développement est excellent.

## 5.3 Cavendish

> [!success]- Solution 1 : potentiel de la sphère
> Hors de la couche, $(r\phi)''=r\phi/\Lambda^2$ ; régularité et décroissance imposent $r\phi=B\sinh(r/\Lambda)$ dedans, $Ae^{-r/\Lambda}$ dehors. Raccord : $\phi$ continu et saut $\phi'(R^+)-\phi'(R^-)=-Q/(4\pi\varepsilon_0R^2)$. On trouve
> $$
> B=\frac{Q\Lambda\,e^{-R/\Lambda}}{4\pi\varepsilon_0R},\qquad A=\frac{Q\Lambda\sinh(R/\Lambda)}{4\pi\varepsilon_0R}.
> $$

> [!success]- Solution 2, 3 : écrantage et borne
> À l'intérieur $\phi\propto\sinh(r/\Lambda)/r\simeq\dfrac1\Lambda\left(1+\dfrac{r^2}{6\Lambda^2}\right)$ : le champ n'est **pas** nul, $E_r\simeq-Vr/3\Lambda^2$. La cage de Faraday n'est parfaite que si $m=0$.
> $$
> \begin{gathered}\frac{\Delta V}{V}\simeq\frac{R^2-r_0^2}{6\Lambda^2}<4\times10^{-16}\\[4pt]\Rightarrow\ \Lambda>2{,}3\times10^7\ \text m,\\[4pt]m<8{,}7\times10^{-15}\ \text{eV/c}^2 .\end{gathered}
> $$

## 5.4 Champ magnétique terrestre (Schrödinger)

> [!success]- Solution 1 : moment de la distribution
> $\vec J=-\vec M\wedge\nabla\varphi$, et $\vec r\wedge(\vec M\wedge\nabla\varphi)=\vec M(\vec r\cdot\nabla\varphi)-\nabla\varphi\,(\vec r\cdot\vec M)$. Par parties : $\int\vec r\cdot\nabla\varphi=-3$ et $\int(\partial_i\varphi)\,x_jM_j=-M_i$. L'intégrale de $\vec r\wedge\vec J$ vaut $-(-3\vec M+\vec M)=2\vec M$, donc $\tfrac12\int\vec r\wedge\vec J=\vec M$.

> [!success]- Solution 2, 3 : potentiel et champ
> En statique $(-\nabla^2+\Lambda^{-2})\vec A=\mu_0\vec J=-\mu_0\vec M\wedge\nabla\delta^3$, donc $\vec A=-\mu_0\vec M\wedge\nabla G$, $G=e^{-r/\Lambda}/4\pi r$. Pour $r>0$, avec $\nabla^2G=G/\Lambda^2$ :
> $$
> \vec B=\nabla\wedge\vec A=\mu_0\left[(\vec M\cdot\nabla)\nabla G-\vec M\,G/\Lambda^2\right].
> $$
> On pose $a=r/\Lambda$, $n_i=x_i/r$. Alors $\partial_i\partial_jG=\dfrac{e^{-a}}{4\pi r^3}\left[(3+3a+a^2)n_in_j-(1+a)\delta_{ij}\right]$. En isolant la partie sans trace $3n_in_j-\delta_{ij}$ :
> $$
> \begin{gathered}\frac{B_i}{\mu_0}=\frac{b_2M_j}{4\pi r^3}(3n_in_j-\delta_{ij})+\frac{b_1M_i}{4\pi r^3},\\[4pt]b_2=e^{-a}\left(1+a+\frac{a^2}{3}\right),\\[4pt]b_1=-\frac23a^2e^{-a}.\end{gathered}
> $$
> > Note : pour que $b_1$ soit sans dimension, le second terme doit être en $1/4\pi r^3$. Et $b_2=1+O(a^2)$.

> [!success]- Solution 4 : la borne
> $$
> \left|\frac{b_1}{b_2}\right|=\frac{2a^2/3}{1+a+a^2/3}<4\times10^{-3}\ \Rightarrow\ a<0{,}081 .
> $$
> Avec $R=6400$ km : $\Lambda>7{,}9\times10^7$ m, $m<2{,}5\times10^{-15}$ eV/c². Plus grand appareil, meilleure borne que Cavendish (les limites actuelles, par le vent solaire et les champs galactiques, sont vers $10^{-18}$ eV/c²).

> [!success]- Solution 5 : la fonction de Green
> En Fourier, $\tilde G=1/(k^2+\Lambda^{-2})$ :
> $$
> G=\int\frac{d^3k}{(2\pi)^3}\frac{e^{i\vec k\cdot\vec r}}{k^2+m^2}=\frac{1}{4\pi^2ir}\int_{-\infty}^{\infty}\frac{k\,e^{ikr}}{k^2+m^2}dk,\qquad m=1/\Lambda .
> $$
> On ferme par le haut ; le pôle $k=im$ a pour résidu $e^{-mr}/2$, d'où $G=e^{-mr}/4\pi r$.

