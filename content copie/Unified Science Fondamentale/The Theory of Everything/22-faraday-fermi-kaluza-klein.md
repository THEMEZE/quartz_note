---
title: "Faraday, Lorentz, Christoffel, Fermi, Kaluza–Klein, BCH"
tags: [Science, électromagnétisme, gravitation]
---

Signature $(-,+,+,+)$, $c=1$.

# 1. Tenseur de Faraday

$A_\mu=(-\Phi,\mathbf A)$, $F=dA$, soit $F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu$ ($A\wedge A=0$ car $U(1)$ est abélien).
$$F_{i0}=E_i,\quad F_{ij}=\epsilon_{ijk}B_k,\qquad\mathbf E=-\nabla\Phi-\partial_t\mathbf A,\quad\mathbf B=\nabla\times\mathbf A.$$
$dF=0$ donne $\nabla\cdot\mathbf B=0$ et $\nabla\times\mathbf E=-\partial_t\mathbf B$.

> [!info]- Les équations avec source
> $S=\int(-\tfrac14F^2+A_\mu J^\mu)$ donne $\partial_\mu F^{\mu\nu}=-J^\nu$, $J=(\rho,\mathbf j)$ : Gauss et Ampère–Maxwell.

# 2. Force de Lorentz

> [!success] De $S=-m\int d\tau+q\int A$ : $\;m\dfrac{du_\mu}{d\tau}=qF_{\mu\nu}u^\nu$

> [!info]- Preuve
> $\delta\int A_\nu dx^\nu=\int F_{\mu\nu}\,\delta x^\mu dx^\nu$ (après intégration par parties) et $\delta\big(-m\int d\tau\big)=-m\int du_\mu\,\delta x^\mu$. La somme s’annule pour tout $\delta x$. En composantes spatiales : $\dfrac{d\mathbf p}{dt}=q(\mathbf E+\mathbf v\times\mathbf B)$. $\qquad\blacksquare$

# 3. Christoffel

> [!success] $T=0$ et $\nabla g=0$ déterminent une unique connexion

> [!info]- Preuve
> Écrire $\partial_\mu g_{\nu\sigma}=\Gamma^\lambda_{\mu\nu}g_{\lambda\sigma}+\Gamma^\lambda_{\mu\sigma}g_{\nu\lambda}$, permuter circulairement $(\mu,\nu,\sigma)$, additionner deux égalités et soustraire la troisième. La symétrie de $\Gamma$ donne la formule de [[15-relativite-generale]] §1. $\qquad\blacksquare$

# 4. Coordonnées de Fermi et transport de Fermi–Walker

> [!success] Le long d’une géodésique, il existe des coordonnées où $g=\eta$ et $\Gamma=0$ sur toute la ligne

> [!info]- Preuve
> Transporter parallèlement un repère $(e_0=u,e_i)$, puis repérer un point voisin par $\exp_{\gamma(\tau)}(x^ie_i)$. Sur la ligne, $\nabla_0e_\mu=0$ donne $\Gamma^\rho_{0\mu}=0$. Les droites $x^i=sn^i$ sont des géodésiques, donc $\Gamma^\rho_{ij}n^in^j=0$ pour tout $n$, d’où $\Gamma^\rho_{ij}=0$. $\qquad\blacksquare$

$$g_{00}=-1-R_{0i0j}x^ix^j,\quad g_{0i}=-\tfrac23R_{0jik}x^jx^k,\quad g_{ij}=\delta_{ij}-\tfrac13R_{ikjl}x^kx^l,$$
aux termes d’ordre $|x|^3$ près. La courbure ne s’annule pas : on retrouve les marées.

Pour un observateur accéléré, un vecteur sans rotation vérifie (Fermi–Walker) :
$$\frac{DV^\mu}{d\tau}=(u^\mu a^\nu-a^\mu u^\nu)V_\nu.$$

# 5. Kaluza–Klein

$$ds_5^2=g_{\mu\nu}dx^\mu dx^\nu+(dy+\kappa A_\mu dx^\mu)^2,\qquad y\sim y+2\pi R.$$

> [!success] $R_5=R_4-\dfrac{\kappa^2}4F_{\mu\nu}F^{\mu\nu}$

> [!info]- Connexion de Cartan
> $e^5=dy+\kappa A$, $de^5=\frac\kappa2F_{ab}e^ae^b$. La torsion nulle est résolue par
> $$\omega^5{}_a=\tfrac\kappa2F_{ab}e^b,\qquad\omega^a{}_b=\omega^{(4)a}{}_b-\tfrac\kappa2F^a{}_b\,e^5.$$
> La contraction de $d\omega+\omega\wedge\omega$ donne alors $R_5$.

En intégrant sur $y$, avec $G_4=G_5/2\pi R$ et $\kappa^2=16\pi G_4$ : Einstein plus $-\frac14F^2$. Le dilaton a été gelé, ce qui n’est pas cohérent en général avec ses équations (il faudrait $F^2=0$).

# 6. $e^{A+B}$ quand $A$ et $B$ ne commutent pas

> [!success] Si $[A,B]$ commute avec $A$ et $B$ : $\;e^Ae^B=e^{A+B+\frac12[A,B]}$

> [!info]- Preuve
> $f(t)=e^{tA}e^{tB}$ vérifie $f'=(A+e^{tA}Be^{-tA})f=(A+B+t[A,B])f$. L’exposant $t(A+B)+\frac{t^2}2[A,B]$ commute avec sa dérivée et donne la solution. $\qquad\blacksquare$

En général (BCH) : $\ln(e^Ae^B)=A+B+\tfrac12[A,B]+\tfrac1{12}\big([A,[A,B]]+[B,[B,A]]\big)+\dots$, convergente pour $A,B$ assez petits.
