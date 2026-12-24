---
title: "Supergravité comme théorie de jauge"
tags: [Science, supergravité]
---

# 1. L’algèbre $\mathfrak{osp}(1|4)$

$$\mathcal A=\tfrac12\omega^{ab}J_{ab}+e^aP_a+\psi^\alpha Q_\alpha,$$
$\omega$ connexion de spin, $e$ vierbein, $\psi$ gravitino ; $\ell$ rayon AdS.

$$\begin{aligned}
[J_{ab},J_{cd}]&=\eta_{bc}J_{ad}-\eta_{ac}J_{bd}-\eta_{bd}J_{ac}+\eta_{ad}J_{bc}\\
[J_{ab},P_c]&=\eta_{bc}P_a-\eta_{ac}P_b\\
[P_a,P_b]&=\ell^{-2}J_{ab}\\
[J_{ab},Q_\alpha]&=\tfrac12Q_\beta(\gamma_{ab})^\beta{}_\alpha\\
[P_a,Q_\alpha]&=\tfrac1{2\ell}Q_\beta(\gamma_a)^\beta{}_\alpha\\
\{Q_\alpha,Q_\beta\}&=(C\gamma^a)_{\alpha\beta}P_a-\tfrac1{2\ell}(C\gamma^{ab})_{\alpha\beta}J_{ab}
\end{aligned}$$

(somme sur tous les couples $a,b$).

> [!success] Le coefficient $-\frac1{2\ell}$ est imposé par Jacobi
> Vérifié numériquement sur toute l’algèbre ($\ell$ quelconque, matrices $\gamma$ explicites) : le défaut de Jacobi est nul pour $-\tfrac12$ et non nul pour $+1$, $+\tfrac12$, $-1$.

> [!info]- Preuve analytique
> Poser $\{Q,Q\}=C\gamma^aP_a+\frac\kappa\ell C\gamma^{ab}J_{ab}$ et écrire Jacobi $(P_c,Q,Q)$. La composante sur $P$ donne d’un côté $\frac{2\kappa}{\ell}C\gamma_{cb}P^b$, de l’autre $-\frac1\ell C\gamma_{cb}P^b$. Donc $\kappa=-\tfrac12$.

> [!info]- Limite plate $\ell\to\infty$
> Contraction d’Inönü–Wigner : $[P,P]=0$, $[P,Q]=0$, $\{Q,Q\}=C\gamma^aP_a$ : super-Poincaré.

# 2. Courbures

$F=d\mathcal A+\tfrac12[\mathcal A,\mathcal A]=\tfrac12\hat R^{ab}J_{ab}+\hat T^aP_a+\hat\rho^\alpha Q_\alpha$ avec

$$\boxed{\begin{aligned}
\hat R^{ab}&=R^{ab}+\tfrac1{\ell^2}e^a\wedge e^b+\tfrac1{2\ell}\bar\psi\wedge\gamma^{ab}\psi\\
\hat T^a&=De^a-\tfrac12\bar\psi\wedge\gamma^a\psi\\
\hat\rho&=D\psi+\tfrac1{2\ell}\,e^a\wedge\gamma_a\psi
\end{aligned}}$$

où $R^{ab}=d\omega^{ab}+\omega^a{}_c\wedge\omega^{cb}$, $De^a=de^a+\omega^a{}_b\wedge e^b$, $D\psi=d\psi+\tfrac14\omega^{ab}\gamma_{ab}\wedge\psi$.

> [!info]- Calcul, bloc par bloc
> - $\omega\omega$ : $\tfrac12\,\omega^a{}_c\omega^{cb}J_{ab}$.
> - $\omega e$ (deux fois) : $\omega^a{}_be^bP_a$.
> - $ee$ : $\frac1{2\ell^2}e^ae^bJ_{ab}$.
> - $\omega\psi$ (deux fois) : $\tfrac14\omega^{ab}(\gamma_{ab}\psi)^\beta Q_\beta$.
> - $e\psi$ (deux fois) : $\tfrac1{2\ell}e^a(\gamma_a\psi)^\beta Q_\beta$.
> - $\psi\psi$ : $-\tfrac12\psi^\alpha\psi^\beta\{Q_\alpha,Q_\beta\}$, le signe venant de la règle de [[01-superalgebre]] §3.

## Bianchi (cas plat)

$$DR^{ab}=0,\qquad D\hat T^a=R^a{}_b\wedge e^b+\bar\psi\wedge\gamma^a D\psi,\qquad D(D\psi)=\tfrac14R^{ab}\gamma_{ab}\wedge\psi.$$

> [!info]- Le signe de la torsion
> $d(\bar\psi\gamma^a\psi)=-2\,\bar\psi\gamma^ad\psi$, donc $-\tfrac12D(\bar\psi\gamma^a\psi)=+\bar\psi\gamma^aD\psi$.

# 3. Gravité d’Einstein–Cartan

$$S=\frac1{32\pi G}\int\epsilon_{abcd}\Big(e^ae^bR^{cd}-\frac\Lambda6e^ae^be^ce^d\Big).$$

> [!info]- Équations
> $\delta\omega$ : $D(e^ae^b)=0\Rightarrow T^a=0$ si $e$ est inversible, donc $\omega$ est Levi-Civita.
> $\delta e$ : $\epsilon_{abcd}\,e^b\big(R^{cd}-\frac\Lambda3e^ce^d\big)=0$, soit $G_{\mu\nu}+\Lambda g_{\mu\nu}=0$.

## MacDowell–Mansouri

Avec $\hat R^{ab}=R^{ab}+e^ae^b/\ell^2$ (partie bosonique) :
$$S=\frac{\ell^2}{64\pi G}\int\epsilon_{abcd}\hat R^{ab}\hat R^{cd}=\underbrace{\tfrac{\ell^2}{64\pi G}\int\epsilon RR}_{\text{Euler, topologique}}+S_{EH}\Big|_{\Lambda=-3/\ell^2}.$$

> [!warning] Pas une théorie de Yang–Mills
> L’action utilise $\epsilon_{abcd}$, invariant sous Lorentz mais pas sous $SO(2,3)$ : la symétrie est **brisée** vers $SO(1,3)$. De plus, les translations de jauge ne coïncident avec les difféomorphismes que modulo la courbure.

# 4. Supergravité $N=1$, $D=4$

Freedman–Ferrara–van Nieuwenhuizen et Deser–Zumino (1976), $\kappa^2=8\pi G$ :
$$S=\frac1{2\kappa^2}\int d^4x\,|e|\,\big(R-\bar\psi_\mu\gamma^{\mu\nu\rho}D_\nu\psi_\rho\big),$$
$$\delta e^a_\mu=\tfrac12\bar\epsilon\gamma^a\psi_\mu,\qquad\delta\psi_\mu=D_\mu\epsilon.$$

> [!success] Idée centrale
> SUSY **locale** $\Rightarrow$ les translations deviennent locales (car $\{Q,Q\}\sim P$) $\Rightarrow$ la gravité est obligatoire. Le gravitino (spin $3/2$) est le champ de jauge de la SUSY.

> [!info]- Comparaison des théories de jauge
> | | connexion | courbure | équations |
> |---|---|---|---|
> | Maxwell, $U(1)$ | $A$ | $F=dA$ | $dF=0$, $d{\star}F={\star}J$ |
> | Yang–Mills | $A$ | $dA+A\wedge A$ | $DF=0$, $D{\star}F={\star}J$ |
> | Gravité | $(e,\omega)$ | $(T,R)$ | $T=0$, Einstein |
> | SUGRA | $(e,\omega,\psi)$ | $(\hat T,\hat R,\hat\rho)$ | Einstein + Rarita–Schwinger |
