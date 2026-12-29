---
title: "TD 8 — Corde quantique et effet Casimir"
tags: [td, corde, casimir, quantification]
---
[[td-index|Sommaire des TD]] · Précédent : [[td-7-higgs]] · Suivant : [[td-9-thomson-quantique]] · Voir [[01-corde-quantique]], [[tqc-1-phonons]]

Corde de masse linéique $\rho$, tension $T$, fixée en $0$ et $\ell_0$ ; $c=\sqrt{T/\rho}$.

## 8.1 Corde classique

> [!success]- Solution 1–3 : lagrangien et onde
> $\ell=\int_0^{\ell_0}\sqrt{1+\varphi'^2}\,dx\simeq\ell_0+\tfrac12\int\varphi'^2$. Énergie potentielle $T(\ell-\ell_0)$, d'où
> $$
> \mathcal L=\frac\rho2(\partial_t\varphi)^2-\frac T2(\partial_x\varphi)^2=\frac{\rho c^2}{2}\,\partial^\mu\varphi\,\partial_\mu\varphi .
> $$
> $\delta\int dt\,dx\,\mathcal L=-\rho c^2\int\delta\varphi\,\Box\varphi=0$ donne $\partial_t^2\varphi-c^2\partial_x^2\varphi=0$.

> [!success]- Solution 4 : impulsion-énergie
> $T^{\mu\nu}=\rho c^2\left[\partial^\mu\varphi\,\partial^\nu\varphi-\tfrac12g^{\mu\nu}\,\partial_\sigma\varphi\,\partial^\sigma\varphi\right]$. Alors
> $$
> \partial_\nu T^{\mu\nu}=\rho c^2\left[(\partial_\nu\partial^\mu\varphi)\,\partial^\nu\varphi+\partial^\mu\varphi\,\Box\varphi-\partial_\sigma\varphi\,\partial^\mu\partial^\sigma\varphi\right]=0 .
> $$

> [!success]- Solution 5 : énergie, impulsion, forces aux extrémités
> $P^\mu=\int T^{\mu0}dx/c$ :
> $$
> E=\int_0^{\ell_0}\frac\rho2\left[(\partial_t\varphi)^2+c^2(\partial_x\varphi)^2\right]dx,\qquad P^1=-\int_0^{\ell_0}\rho\,\partial_t\varphi\,\partial_x\varphi\,dx .
> $$
> $T^{11}=T^{00}$ (particularité sans masse à $1+1$ dimensions). Comme $\partial_0T^{10}+\partial_1T^{11}=0$, $dP^1/dt=T^{11}(0,t)-T^{11}(\ell_0,t)$.
>
> Aux extrémités $\partial_t\varphi=0$ : $T^{11}=T\varphi'^2/2$. La tension, inclinée de $\theta\simeq\varphi'$, a pour composante horizontale $T\cos\theta\simeq T-T\varphi'^2/2$. La corde tire donc le point $0$ avec $T-T^{11}(0)$ et le point $A$ avec $T^{11}(\ell_0)-T$.

## 8.2 Corde quantique

$$
\hat\varphi=\sum_n\sqrt{\frac{\hbar}{\ell_0\rho\,\omega_n}}\sin k_nx\,(\alpha_n+\alpha_n^\dagger),\qquad\hat\pi=i\sum_n\sqrt{\frac{\hbar\rho\,\omega_n}{\ell_0}}\sin k_nx\,(\alpha_n^\dagger-\alpha_n).
$$

> [!success]- Solution 1 : commutateurs
> Hermiticité immédiate. $[\alpha_n+\alpha_n^\dagger,\alpha_m^\dagger-\alpha_m]=2\delta_{nm}$, donc
> $$
> \begin{gathered}[\hat\varphi(x),\hat\pi(y)]=\frac{2i\hbar}{\ell_0}\sum_n\sin k_nx\,\sin k_ny=i\hbar\,\delta(x-y),\\[4pt][\hat\varphi,\hat\varphi]=[\hat\pi,\hat\pi]=0 .\end{gathered}
> $$

> [!success]- Solution 2, 3 : hamiltonien
> $\hat H=\int\left[\hat\pi^2/2\rho+T(\partial_x\hat\varphi)^2/2\right]dx$. L'orthogonalité tue les termes croisés :
> $$
> \hat H=\sum_n\frac{\hbar\omega_n}{4}\left[(\alpha_n+\alpha_n^\dagger)^2-(\alpha_n^\dagger-\alpha_n)^2\right]=\sum_n\hbar\omega_n\left(\alpha_n^\dagger\alpha_n+\tfrac12\right).
> $$
> Sur $|1_\nu\rangle=\alpha_\nu^\dagger|0\rangle$ : $\langle\hat H\rangle=E_0+\hbar\omega_\nu$.

> [!success]- Solution 4 : force du brin gauche
> En $x=\ell_0$, $\sin k_n\ell_0=0$ : $\hat\pi$ ne contribue pas. $\partial_x\hat\varphi(\ell_0)$ porte $k_n(-1)^n$, et
> $$
> \langle0|T^{11}(\ell_0)|0\rangle=\frac T2\sum_n\frac{\hbar k_n^2}{\ell_0\rho\,\omega_n}=\frac{\pi\hbar c}{2\ell_0^2}\sum_{n\ge0}n,
> $$
> d'où $F_g=-T+\dfrac{\pi\hbar c}{2\ell_0^2}\sum n$.

> [!success]- Solution 5 (a, b) : l'effet Casimir
> On régularise : $\sum n\,\chi(nL_c/\ell_0)=\sum g(n)$. À droite, brin de longueur $L\to\infty$ :
> $$
> \begin{gathered}\frac1{L^2}\int_0^\infty dn\;n\,\chi\!\left(\frac{nL_c}{L}\right)\overset{n=xL/\ell_0}{=}\frac1{\ell_0^2}\int_0^\infty x\,\chi\!\left(\frac{xL_c}{\ell_0}\right)dx,\\[4pt]F_d=T-\frac{\pi\hbar c}{2\ell_0^2}\int_0^\infty g .\end{gathered}
> $$
> Euler-Maclaurin avec $g(0)=0$, $g'(0)=1$, $g'''(0)=3\chi''(0)(L_c/\ell_0)^2=0$ : $\sum g-\int g=-\tfrac1{12}$. La tension et la coupure disparaissent :
> $$
> \boxed{F=F_g+F_d=-\frac{\pi\hbar c}{24\,\ell_0^2}}
> $$
> **Force de Casimir**, attractive vers l'extrémité $0$. Origine : les conditions aux limites modifient le spectre des fluctuations du vide ; la force est la différence des pressions de point zéro des deux côtés. Le résultat ne dépend pas de $\chi$.

> [!success]- Solution 5 (c) : température finie
> $\langle\alpha_n^\dagger\alpha_n\rangle=1/(e^{\beta\hbar\omega_n}-1)$, chaque mode est pondéré par $1+2n_B$. Le brin infini donne l'intégrale $\int_0^\infty x\,dx/(e^x-1)=\pi^2/6$. Avec $\theta=\beta\hbar c\pi/\ell_0$ :
> $$
> F(T)=-\frac{\pi\hbar c}{24\ell_0^2}+\frac{\pi\hbar c}{\ell_0^2}\sum_{n\ge1}\frac{n}{e^{n\theta}-1}-\frac{\pi(k_BT)^2}{6\hbar c}.
> $$
> **Basse température** : correction dominante $-\pi(k_BT)^2/6\hbar c$ (la pression thermique du brin long). **Haute température** ($\theta\to0$) : $\sum n/(e^{n\theta}-1)=\dfrac{\pi^2}{6\theta^2}-\dfrac1{2\theta}+\dfrac1{24}+O(e^{-4\pi^2/\theta})$, et tout se simplifie :
> $$
> F\simeq-\frac{k_BT}{2\ell_0}.
> $$
> $\hbar$ a disparu : force entropique classique, dérivée de $-\tfrac12k_BT\ln\ell_0$ dans l'énergie libre. Vérifié numériquement dans `python/verif_td.py`.

