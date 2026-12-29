---
title: "Relativité générale"
tags: [Science, gravitation]
---

# 1. Structure

Variété lorentzienne $(M,g)$, connexion de Levi-Civita ($\nabla g=0$, $T=0$) :
$$\Gamma^\rho_{\mu\nu}=\tfrac12g^{\rho\sigma}(\partial_\mu g_{\sigma\nu}+\partial_\nu g_{\sigma\mu}-\partial_\sigma g_{\mu\nu}).$$
Géodésiques : $\ddot x^\rho+\Gamma^\rho_{\mu\nu}\dot x^\mu\dot x^\nu=0$. Déviation : $\dfrac{D^2\xi^\rho}{d\tau^2}=-R^\rho{}_{\mu\sigma\nu}u^\mu\xi^\sigma u^\nu$ (la marée, c’est la courbure).

# 2. Action et équations ($c=1$)

$$S=\frac1{16\pi G}\int\sqrt{-g}\,(R-2\Lambda)\,d^4x+S_m,\qquad T_{\mu\nu}=-\frac2{\sqrt{-g}}\frac{\delta S_m}{\delta g^{\mu\nu}},$$
$$\boxed{G_{\mu\nu}+\Lambda g_{\mu\nu}=8\pi G\,T_{\mu\nu}}$$

> [!info]- Variation
> $\delta\sqrt{-g}=-\tfrac12\sqrt{-g}\,g_{\mu\nu}\delta g^{\mu\nu}$, et $g^{\mu\nu}\delta R_{\mu\nu}$ est une divergence (Palatini). Sur une variété à bord, il faut le terme de Gibbons–Hawking–York.

$\nabla_\mu G^{\mu\nu}=0$ (Bianchi contractée, [[13-noether]] §3) impose $\nabla_\mu T^{\mu\nu}=0$.

# 3. Solutions

> [!example]- Schwarzschild, $r_s=2GM$
> $$ds^2=-\Big(1-\frac{r_s}r\Big)dt^2+\Big(1-\frac{r_s}r\Big)^{-1}dr^2+r^2d\Omega^2.$$
> $r=r_s$ : horizon (singularité de coordonnées). $r=0$ : singularité vraie, $R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}=12r_s^2/r^6$.

> [!example]- Kerr, $a=J/M$
> $\Delta=r^2-r_sr+a^2$, horizons $r_\pm=GM\pm\sqrt{(GM)^2-a^2}$ pour $a\le GM$. Ergosphère et processus de Penrose.

> [!example]- FLRW
> $ds^2=-dt^2+a(t)^2d\Sigma_k^2$, $\;H^2=\dfrac{8\pi G}3\rho-\dfrac k{a^2}+\dfrac\Lambda3$.

# 4. Ondes et limite linéaire

$g=\eta+h$, jauge de Lorenz : $\Box\bar h_{\mu\nu}=-16\pi G\,T_{\mu\nu}$. Deux polarisations $+,\times$ (hélicités $\pm2$). Détection directe : LIGO, 2015.

# 5. Trous noirs et quantique

$$T_H=\frac{\hbar}{8\pi GMk_B},\qquad S_{BH}=\frac{k_BA}{4G\hbar}.$$

> [!question] Paradoxe de l’information
> Voir [[05-gravitation-quantique]] §3.

> [!info]- Kaluza–Klein
> La gravité 5D sur un cercle donne en 4D : gravité, Maxwell et un scalaire (radion).
