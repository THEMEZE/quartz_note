---
title: "TD 1 — Relativité, charge en mouvement, monopôle"
tags: [td, relativite, maxwell, monopole]
---
[[td-index|Sommaire des TD]] · Suivant : [[td-2-desintegration-beta]] · Cours : [[ecq-1-relativite]]

Métrique $(+,-,-,-)$, $\varepsilon^{0123}=+1$, unités SI. $\vec\beta=\vec v/c$.

## 1.1 Cinématique

$\mathcal R'$ a la vitesse $\vec V$ dans $\mathcal R$ ; une particule a la vitesse $\vec U'$ dans $\mathcal R'$, $\vec U$ dans $\mathcal R$.

### A · Composition des vitesses

> [!success]- Solution
> En séparant les composantes parallèle et orthogonale à $\vec V$, la transformation de Lorentz inverse donne $dx_\parallel=\gamma_V(dx'_\parallel+V\,dt')$, $d\vec x_\perp=d\vec x'_\perp$, $dt=\gamma_V(dt'+V\,dx'_\parallel/c^2)$. Le quotient :
> $$
> \vec U=\frac{\vec U'_\parallel+\vec V+\vec U'_\perp/\gamma_V}{1+\vec U'\cdot\vec V/c^2}.
> $$
> Au premier ordre en $\beta_V$, $\gamma_V=1+O(\beta_V^2)$, d'où $\vec\beta_U=(\vec\beta_{U'}+\vec\beta_V)(1-\vec\beta_{U'}\cdot\vec\beta_V)$, soit
> $$
> \vec\beta_U=\vec\beta_{U'}+\vec\beta_V-(\vec\beta_{U'}\cdot\vec\beta_V)\,\vec\beta_{U'}+O(\beta_V^2).
> $$

### B, C · Coordonnées sphériques d'axe $Ox\parallel\vec V$, aberration

> [!success]- Solution
> L'azimut est inchangé, $\varphi=\varphi'$, et les composantes le long et en travers de $Ox$ donnent
> $$
> \begin{gathered}\beta_U\cos\theta=\frac{\beta'\cos\theta'+\beta_V}{1+\beta'\beta_V\cos\theta'},\\[4pt]\beta_U\sin\theta=\frac{\beta'\sin\theta'}{\gamma_V(1+\beta'\beta_V\cos\theta')},\\[4pt]\tan\theta=\frac{\beta'\sin\theta'}{\gamma_V(\beta'\cos\theta'+\beta_V)}.\end{gathered}
> $$
> Pour la lumière, $\beta'=1$ : la somme des carrés vaut $1$ (donc $U=c$) et
> $$
> \cos\theta=\frac{\cos\theta'+\beta_V}{1+\beta_V\cos\theta'}\simeq\cos\theta'+\beta_V\sin^2\theta'.
> $$
> Comme $\cos(\theta'-\Delta\theta)\simeq\cos\theta'+\Delta\theta\sin\theta'$, on obtient l'aberration $\Delta\theta=\theta'-\theta=\beta_V\sin\theta'$.

### D · La quadrivitesse

> [!success]- Solution
> Posons $D=1+\beta'\beta_V\cos\theta'$. D'après B,
> $$
> \begin{aligned}D^2(1-\beta_U^2)&=D^2-(\beta'\cos\theta'+\beta_V)^2-\beta'^2\sin^2\theta'\,(1-\beta_V^2)\\&=(1-\beta'^2)(1-\beta_V^2).\end{aligned}
> $$
> Donc $\gamma_U=\gamma_V\gamma_{U'}(1+\vec\beta_V\cdot\vec\beta_{U'})$. Avec la relation de B il vient
> $$
> \gamma_U=\gamma_V(\gamma_{U'}+\beta_V\,\gamma_{U'}\beta'_x),\quad\gamma_U\beta_x=\gamma_V(\gamma_{U'}\beta'_x+\beta_V\gamma_{U'}),\quad\gamma_U\vec\beta_\perp=\gamma_{U'}\vec\beta'_\perp .
> $$
> C'est exactement un boost : $(\gamma_Uc,\gamma_U\vec U)$ est un quadrivecteur.

### E · Cas colinéaire

> [!success]- Solution
> Avec la rapidité $\tanh\eta=\beta$, $L_x(\eta)$ agit sur $(ct,x)$ comme une rotation hyperbolique et $L_x(\eta_1)L_x(\eta_2)=L_x(\eta_1+\eta_2)$. L'égalité $L_x(U)=L_x(U')L_x(V)$ donne $\eta_U=\eta_{U'}+\eta_V$, soit
> $$
> \beta_U=\tanh(\eta_{U'}+\eta_V)=\frac{\beta_{U'}+\beta_V}{1+\beta_{U'}\beta_V}.
> $$
> Les rapidités s'ajoutent, pas les vitesses. Si les vitesses ne sont pas colinéaires, le produit de deux boosts n'est plus un boost : il contient une rotation (Wigner), origine de la précession de Thomas.

### F · Quadriaccélération

> [!success]- Solution
> $d\tau=dt/\gamma$ donne $u^\alpha=dx^\alpha/d\tau=(\gamma c,\gamma\vec U)$ : quotient d'un quadrivecteur par un scalaire. Dans le repère propre $\mathcal R_0$, $u=(c,\vec0)$ ; partout $u^2=c^2$.
>
> Avec $\dot\gamma=\gamma^3\,\vec\beta\cdot\dot{\vec\beta}$,
> $$
> A^0=c\,\gamma^4(\vec\beta\cdot\dot{\vec\beta}),\qquad\vec A=c\,\gamma^2\dot{\vec\beta}+c\,\gamma^4(\vec\beta\cdot\dot{\vec\beta})\,\vec\beta .
> $$
> $u\cdot A=\tfrac12\,d(u^2)/d\tau=0$. Ensuite, en développant $(A^0)^2-\vec A^2$ et en utilisant $\gamma^2(1-\beta^2)=1$ :
> $$
> A^2=-c^2\gamma^4\left[\dot{\vec\beta}^{\,2}+\gamma^2(\vec\beta\cdot\dot{\vec\beta})^2\right].
> $$
> Or $\vec\beta\cdot\dot{\vec\beta}=\beta\dot\beta$ ($\dot\beta$ : dérivée de la norme), ce qui donne la première forme. Comme $(\vec\beta\wedge\dot{\vec\beta})^2=\beta^2\dot{\vec\beta}^{\,2}-(\vec\beta\cdot\dot{\vec\beta})^2$,
> $$
> A^2=-c^2\gamma^6\left[\dot{\vec\beta}^{\,2}-(\vec\beta\wedge\dot{\vec\beta})^2\right]\le0 .
> $$

## 1.2 Charge en mouvement rectiligne uniforme

Charge $q$, vitesse $v\,\vec e_x$, à l'origine à $t=0$. On note $\xi=x-vt$ et $\rho^2=y^2+z^2$.

### 1 · Potentiels et champs

> [!success]- Solution
> Dans $\mathcal R'$ : $\varphi'=q/(4\pi\varepsilon_0r')$, $\vec A'=0$, $\vec E'=q\,\vec r'/(4\pi\varepsilon_0r'^3)$, $\vec B'=0$. Le boost inverse sur $(\varphi/c,\vec A)$ donne $\varphi=\gamma\varphi'$, $\vec A=\vec\beta\,\varphi/c$, avec $r'^2=\gamma^2\xi^2+\rho^2$ :
> $$
> \varphi(\vec r,t)=\frac{q}{4\pi\varepsilon_0}\,\frac{\gamma}{\sqrt{\gamma^2\xi^2+\rho^2}} .
> $$

### 2 · Forme « position instantanée »

> [!success]- Solution
> Soit $R$ la distance de la position **actuelle** $P(t)$ à $M$ et $\psi$ l'angle avec $Ox$ : $\xi=R\cos\psi$, $\rho=R\sin\psi$. Alors $\gamma^{-1}\sqrt{\gamma^2\xi^2+\rho^2}=R\sqrt{1-\beta^2\sin^2\psi}$, d'où
> $$
> \varphi=\frac{q}{4\pi\varepsilon_0R\sqrt{1-\beta^2\sin^2\psi}}.
> $$

### 3 · Forme retardée (Liénard-Wiechert)

> [!success]- Solution
> Le signal part de $P(t_r)$ : $R_r=c(t-t_r)$, donc $P(t_r)P(t)=v(t-t_r)=\beta R_r$. Dans le triangle $P(t_r)P(t)M$, l'angle en $M$ est $\alpha$ et l'angle en $P(t)$ vaut $\pi-\psi$. La loi des sinus donne $\sin\alpha/(\beta R_r)=\sin\psi/R_r$, soit $\sin\alpha=\beta\sin\psi$.
>
> On projette $\vec R=\vec R_r-R_r\vec\beta$ sur $\hat R_r$ : $R\cos\alpha=R_r(1-\hat R_r\cdot\vec\beta)$. Or $R\cos\alpha=R\sqrt{1-\beta^2\sin^2\psi}$, donc
> $$
> \varphi=\frac{q}{4\pi\varepsilon_0}\,\frac{1}{R_r\,(1-\hat R_r\cdot\vec\beta)} .
> $$

### 4 · Champs

> [!success]- Solution
> $\vec E=-\nabla\varphi-\partial_t\vec A$ avec $\partial_t=-v\,\partial_x$ : $E_x=-(1-\beta^2)\,\partial_x\varphi$. D'où
> $$
> \vec E=\frac{q}{4\pi\varepsilon_0}\,\frac{\gamma\,(\xi,y,z)}{(\gamma^2\xi^2+\rho^2)^{3/2}}=\frac{q\,(1-\beta^2)}{4\pi\varepsilon_0}\,\frac{\vec R}{R^3(1-\beta^2\sin^2\psi)^{3/2}} .
> $$
> À $\rho$ fixé :
> - $E_x$ est impair en $\xi$, extrémal en $\xi=\pm\rho/(\sqrt2\gamma)$, de valeur $\pm\dfrac{q}{4\pi\varepsilon_0}\dfrac{2}{3\sqrt3\,\rho^2}$, **indépendante de** $\beta$ ;
> - $E_{y,z}$ est pair, maximal en $\xi=0$, de hauteur $\propto\gamma$ et de largeur $\sim\rho/\gamma$.
>
> $\beta\to0$ : champ de Coulomb entraîné. $\beta\to1$ : impulsion brève et intense, quasi transverse (le champ longitudinal à distance donnée est divisé par $\gamma^2$, le transverse multiplié par $\gamma$). Les lignes de champ sont des **droites issues de la position actuelle**, resserrées autour du plan $\psi=\pi/2$ (voir le [[laboratoires|laboratoire]]).
>
> **Champ magnétique.** $\vec B=\nabla\wedge(\vec\beta\varphi/c)=-\vec\beta\wedge\nabla\varphi/c$ et $\vec\beta\wedge\vec E=-\vec\beta\wedge\nabla\varphi$, donc $\vec B=\vec\beta\wedge\vec E/c$. Enfin $\hat R_r=\vec R/R_r+\vec\beta$ avec $\vec R\parallel\vec E$, d'où $\vec B=\hat R_r\wedge\vec E/c$.

## 1.3 Le symbole de Levi-Civita

### 1 · Invariance

> [!success]- Solution
> Par définition du déterminant, $\Lambda^\mu{}_\alpha\Lambda^\nu{}_\beta\Lambda^\rho{}_\gamma\Lambda^\sigma{}_\delta\,\varepsilon^{\alpha\beta\gamma\delta}=(\det\Lambda)\,\varepsilon^{\mu\nu\rho\sigma}$. Pour $(0123)$ on obtient $\det\Lambda$ ; avec un indice répété, $(0012)$, on obtient $0$ (deux lignes égales). Pour une transformation propre, $\det\Lambda=1$ : $\varepsilon$ est un tenseur invariant.

### 2 · Tenseur dual

> [!success]- Solution
> $F^{i0}=E_i/c$, $F^{12}=-B_z$ (cycl.). Avec ${}^\star F^{\alpha\beta}=\tfrac12\varepsilon^{\alpha\beta\gamma\delta}F_{\gamma\delta}$ : ${}^\star F^{01}=F_{23}=-B_x$ et ${}^\star F^{23}=F_{01}=E_x/c$. Au total
> $$
> {}^\star F^{0i}=-B_i,\qquad{}^\star F^{12}=\frac{E_z}{c},\quad{}^\star F^{23}=\frac{E_x}{c},\quad{}^\star F^{31}=\frac{E_y}{c}.
> $$
> Passer de $F$ à ${}^\star F$, c'est remplacer $\vec E\to c\vec B$ et $\vec B\to-\vec E/c$.

### 3, 4 · Équations homogènes

> [!success]- Solution
> Par antisymétrie de $\varepsilon$,
> $$
> \partial_\alpha{}^\star F^{\alpha\beta}=\tfrac12\varepsilon^{\alpha\beta\gamma\delta}\partial_\alpha F_{\gamma\delta}=\tfrac16\varepsilon^{\alpha\beta\gamma\delta}(\partial_\alpha F_{\gamma\delta}+\partial_\gamma F_{\delta\alpha}+\partial_\delta F_{\alpha\gamma}),
> $$
> donc les identités $\partial_\alpha F_{\gamma\delta}+\text{cycl.}=0$ équivalent à $\partial_\alpha{}^\star F^{\alpha\beta}=0$. Avec $F_{\gamma\delta}=\partial_\gamma A_\delta-\partial_\delta A_\gamma$ : ${}^\star F^{\alpha\beta}=\varepsilon^{\alpha\beta\gamma\delta}\partial_\gamma A_\delta$, et $\varepsilon^{\alpha\beta\gamma\delta}\partial_\alpha\partial_\gamma A_\delta=0$ (symétrique contracté avec antisymétrique).

### 5 · Invariants

> [!success]- Solution
> $F_{\mu\nu}F^{\mu\nu}=2F_{0i}F^{0i}+F_{ij}F^{ij}=2\,(\vec B^2-\vec E^2/c^2)$. De même, avec ${}^\star F_{0i}=B_i$ et ${}^\star F_{ij}={}^\star F^{ij}$ :
> $$
> {}^\star F_{\mu\nu}F^{\mu\nu}=-\frac{4}{c}\,\vec E\cdot\vec B .
> $$

## 1.4 Monopôle magnétique

### 1.4.1 · Dualité et charges magnétiques

> [!success]- Solution 1–2 : dualité dans le vide
> $\partial_\mu F^{\mu\nu}=0$ et $\partial_\mu{}^\star F^{\mu\nu}=0$. Sous $F\to{}^\star F$ (donc $\vec E\to c\vec B$, $\vec B\to-\vec E/c$), on a ${}^\star F\to{}^{\star\star}F=-F$ : les deux équations s'échangent au signe près.

> [!success]- Solution 3 : avec sources
> $J^\mu=(c\rho,\vec j)$. Posons $\partial F=\mu_0J$, $\partial{}^\star F=\mu_0K$, $K^\mu=(c\sigma,\vec K)$. Après $F'={}^\star F$ : $\partial F'=\mu_0K$ et $\partial{}^\star F'=-\partial F=-\mu_0J$. L'invariance impose $J\to K$, $K\to-J$.
>
> La composante $\nu=0$ de $\partial{}^\star F=\mu_0K$ donne $\nabla\cdot\vec B=\mu_0c\sigma$ ; la composante $\nu=i$ donne $-\partial_t\vec B/c-\nabla\wedge\vec E/c=\mu_0\vec K$. D'où
> $$
> \begin{gathered}\nabla\cdot\vec E=\frac{\rho}{\varepsilon_0},\\[4pt]\nabla\wedge\vec B-\frac1{c^2}\partial_t\vec E=\mu_0\vec j,\\[4pt]\nabla\cdot\vec B=\frac{\sigma}{\varepsilon_0c},\\[4pt]\nabla\wedge\vec E+\partial_t\vec B=-\mu_0c\,\vec K.\end{gathered}
> $$

> [!success]- Solution 4–5 : flux et champ d'un monopôle
> Ostrogradski : $\oint_S\vec B\cdot d\vec S=\int_\Omega\sigma\,d^3r/(\varepsilon_0c)=G/(\varepsilon_0c)$. $G$ est la charge magnétique totale ; avec cette normalisation ${}^\star F$ a la dimension de $F$, donc $K$ celle de $J$, et $G$ s'exprime en **coulombs**.
>
> Pour $\sigma=g\,\delta^3(\vec r)$ la symétrie impose $\vec B=C\,\vec e_r/r^2$ et $\nabla\cdot(\vec e_r/r^2)=4\pi\delta^3$ donne
> $$
> \vec B_m=\frac{g}{4\pi\varepsilon_0c}\,\frac{\vec e_r}{r^2}.
> $$

### 1.4.2 · Le solénoïde infini

$\vec B=\vec B_m+\vec B_S$ avec $\vec B_S=\alpha\,\delta(x)\delta(y)\Theta(z)\,\vec e_z$.

> [!success]- Solution : la constante α
> En magnétostatique usuelle $\nabla\cdot\vec B=0$. Or $\nabla\cdot\vec B_S=\alpha\,\delta^3(\vec r)$ et $\nabla\cdot\vec B_m=g\,\delta^3/(\varepsilon_0c)$, donc $\alpha=-g/(\varepsilon_0c)$. Le solénoïde amène vers l'origine le flux qui s'en échappe radialement.

> [!success]- Solution 1 : potentiel vecteur et corde de Dirac
> On pose $C=g/(4\pi\varepsilon_0c)$ et $\vec A=-C\,\dfrac{1+\cos\theta}{r\sin\theta}\,\vec e_\varphi$.
>
> (a) $(1+\cos\theta)/\sin\theta=\cot(\theta/2)$ diverge en $\theta=0$ : $\vec A$ est singulier sur le demi-axe $z\ge0$.
>
> (b) Avec $f\sin\theta=-C(1+\cos\theta)/r$, on a $\partial_\theta(f\sin\theta)/(r\sin\theta)=C/r^2$ ; $rf$ ne dépend pas de $r$, donc pas de composante $\vec e_\theta$. Ainsi $\nabla\wedge\vec A=\vec B_m$.
>
> (c) Cercle $(r,\theta)$ orienté autour de $+z$ : $\oint\vec A\cdot d\vec\ell=2\pi r\sin\theta\,f=-2\pi C(1+\cos\theta)$. Sur la calotte $\theta'<\theta$ : $\Phi_m=2\pi C(1-\cos\theta)$ et $\Phi_S=\alpha=-4\pi C$. La somme vaut bien $-2\pi C(1+\cos\theta)$ : Stokes est vérifié **à condition de compter la corde**.

> [!success]- Solution 2 : changement de jauge et quantification de Dirac
> $\vec A^*=C\,\dfrac{1-\cos\theta}{r\sin\theta}\vec e_\varphi$, singulier seulement sur $z\le0$. Le même calcul donne $\nabla\wedge\vec A^*=\vec B_m$, et
> $$
> \vec A^*-\vec A=\frac{2C}{r\sin\theta}\,\vec e_\varphi=\nabla G,\qquad G=2C\varphi=\frac{g\,\varphi}{2\pi\varepsilon_0c}.
> $$
> $G$ est multiforme : c'est tout le sel du problème.
>
> **Covariance de Schrödinger.** $\left(\tfrac\hbar i\nabla-q\vec A-q\nabla G\right)\left(e^{iqG/\hbar}\Psi\right)=e^{iqG/\hbar}\left(\tfrac\hbar i\nabla-q\vec A\right)\Psi$, et $i\hbar\,\partial_t(e^{iqG/\hbar}\Psi)=e^{iqG/\hbar}(i\hbar\partial_t-q\,\partial_tG)\Psi$, ce qui compense $\phi^*=\phi-\partial_tG$. Donc $\Psi^*=e^{iqG/\hbar}\Psi$.
>
> **Quantification.** $\Psi$ et $\Psi^*$ étant toutes deux monovaluées, $e^{iqg\varphi/(2\pi\varepsilon_0c\hbar)}$ doit être $2\pi$-périodique :
> $$
> \frac{qg}{\varepsilon_0c}=nh,\qquad n\in\mathbb Z .
> $$
> L'existence d'un seul monopôle quantifierait la charge électrique. Mathématiquement : $A$ est une connexion sur un fibré $U(1)$ au-dessus de $S^2$ et $n$ est sa première classe de Chern.

