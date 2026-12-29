---
title: "ECQ 2 — Rayonnement classique"
tags: [ecq, rayonnement, larmor]
---
[[ecq-index|Sommaire]] · Précédent : [[ecq-1-relativite]] · Suivant : [[ecq-3-lagrangien]] · Exercices : [[td-2-desintegration-beta]], [[td-4-electron-lie]]

En jauge de Lorenz, $\Box A^\mu=\mu_0J^\mu$.

## Fonction de Green retardée

$$
\Box G=\delta^4(X),\qquad G_{\rm ret}=\frac{\delta(ct-r)}{4\pi r}=\frac{\Theta(t)}{2\pi}\,\delta(X^2).
$$

> [!success]- Démonstration
> Fourier en temps (avec $k_0=\omega/c$) : $(-\nabla^2-k_0^2)g=\delta^3$. Pour $\mathrm{Im}\,k_0>0$,
> $$
> g=\int\frac{d^3k}{(2\pi)^3}\frac{e^{i\vec k\cdot\vec r}}{k^2-k_0^2}=\frac{1}{4\pi^2ir}\int_{-\infty}^\infty\frac{k\,e^{ikr}dk}{k^2-k_0^2}=\frac{e^{ik_0r}}{4\pi r}
> $$
> (résidu en $k=k_0$, contour fermé par le haut). La prescription $k_0+i0$ sélectionne l'onde sortante, et $\int\frac{dk_0}{2\pi}e^{-ik_0(ct-r)}=\delta(ct-r)$. Enfin $\delta(X^2)=\delta(c^2t^2-r^2)=\dfrac{\delta(ct-r)+\delta(ct+r)}{2r}$, et $\Theta(t)$ ne garde que le premier.

D'où les **potentiels retardés** $A^\mu(t,\vec r)=\dfrac{\mu_0}{4\pi}\displaystyle\int d^3r'\,\frac{J^\mu(t-|\vec r-\vec r'|/c,\vec r')}{|\vec r-\vec r'|}$.

## Charge ponctuelle : Liénard-Wiechert

Trajectoire $z(\tau)$, $u=\dot z$, $a=\dot u$, $R^\mu=X^\mu-z^\mu(\tau_r)$ avec $R^2=0$, $R^0>0$.
$$
\begin{gathered}A^\mu=\frac{\mu_0qc}{4\pi}\,\frac{u^\mu}{R\cdot u},\\[4pt]F^{\mu\nu}=\frac{\mu_0qc}{4\pi(R\cdot u)^2}\left[R^\mu a^\nu-R^\nu a^\mu+\frac{c^2-R\cdot a}{R\cdot u}(R^\mu u^\nu-R^\nu u^\mu)\right].\end{gathered}
$$

> [!success]- Démonstration des potentiels
> $A^\mu=\mu_0qc\int d\tau\,u^\mu\,G_{\rm ret}(X-z)=\dfrac{\mu_0qc}{2\pi}\int d\tau\,u^\mu\,\delta(R^2)\Theta(R^0)$. Or $dR^2/d\tau=-2R\cdot u$ et $\delta(f(\tau))=\delta(\tau-\tau_r)/|f'(\tau_r)|$.

> [!success]- Démonstration des champs
> Différentier $R^2=0$ : $R_\mu(dX^\mu-u^\mu d\tau)=0$, donc $\partial_\mu\tau_r=R_\mu/(R\cdot u)$. Ainsi $\partial_\mu u^\nu=a^\nu R_\mu/(R\cdot u)$ et
> $$
> \partial_\mu(R\cdot u)=u_\mu+(R\cdot a-c^2)\frac{R_\mu}{R\cdot u}.
> $$
> On dérive $u^\nu/(R\cdot u)$ puis on antisymétrise : le terme $u_\mu u^\nu$, symétrique, disparaît.

> [!success]- Champs dans le référentiel comobile (au temps retardé)
> $u=(c,\vec0)$, $a=(0,\vec a)$, $R=R(1,\hat n)$, $R\cdot u=Rc$, $R\cdot a=-R\,\hat n\cdot\vec a$. Avec $E_i=cF^{i0}$ :
> $$
> \vec E=\frac{q}{4\pi\varepsilon_0}\left[\frac{\hat n}{R^2}+\frac{\hat n\wedge(\hat n\wedge\vec a)}{c^2R}\right],\qquad\vec B=\frac{\hat n\wedge\vec E}{c}.
> $$
> Un terme coulombien en $1/R^2$, un terme de rayonnement en $1/R$ proportionnel à l'accélération.

## Formule de Larmor

$$
P=\frac{q^2a^2}{6\pi\varepsilon_0c^3}=-\frac{q^2}{6\pi\varepsilon_0m^2c^3}\,\frac{dp^\mu}{d\tau}\frac{dp_\mu}{d\tau}.
$$

> [!success]- Démonstration
> Sur la grande sphère centrée en $z(t_r)$ : $\vec S\cdot\hat n=|\vec E_{\rm ray}|^2/\mu_0c$, avec $|\vec E_{\rm ray}|=\mu_0qa\sin\theta/4\pi R$. Comme $\oint\sin^2\theta\,d\Omega=8\pi/3$, on a $P=\mu_0q^2a^2/6\pi c$. $P=dE/dt$ est le rapport des composantes temporelles de deux quadrivecteurs colinéaires dans le repère comobile (impulsion rayonnée nulle par symétrie) : c'est un scalaire, d'où la forme covariante.

## Sources quelconques : analyse de Fourier

Zone de rayonnement $r\gg a,\lambda$ avec $ka^2\ll r$ :
$$
\vec A_\omega=\frac{\mu_0}{4\pi}\frac{e^{ikr}}{r}\int d^3r'\,e^{-ik\hat r\cdot\vec r'}\vec J_\omega(\vec r'),\quad\vec B_\omega=ik\,\hat r\wedge\vec A_\omega,\quad\vec E_\omega=c\,\vec B_\omega\wedge\hat r .
$$

> [!success]- Approximation dipolaire
> Si $a\ll\lambda$ l'exponentielle vaut $1$. Par conservation, $\int J_i\,d^3r=\int\vec J\cdot\nabla x_i=-\int x_i\,\nabla\cdot\vec J=\dot d_i$. Donc $\vec A_\omega=-i\omega\mu_0\,\vec d_\omega e^{ikr}/4\pi r$ et, en temps, $P=|\ddot{\vec d}|^2/6\pi\varepsilon_0c^3$.

