---
title: "7. Pourquoi le ciel est bleu"
tags: [optique, rayleigh, polarisation]
---

## 7.1 Une molécule
![[anim_dipole.gif]]

Dipôle induit $\mathbf p=\alpha\mathbf E_0\cos\omega t$. En zone lointaine, le potentiel retardé donne

$$
\mathbf E_{\rm ray}=\frac{\mu_0}{4\pi r}\,\hat{\mathbf n}\times(\hat{\mathbf n}\times\ddot{\mathbf p}(t-r/c)).
$$

**Preuve.** $\mathbf A(\mathbf r,t)=\frac{\mu_0}{4\pi r}\int\mathbf J(\mathbf r',t-r/c)\,d^3r'$ à l'ordre dipolaire, et $\int\mathbf J=\dot{\mathbf p}$ par conservation de la charge. Puis $\mathbf E_{\rm ray}=-(\partial_t\mathbf A)_\perp$. $\blacksquare$

L'intégration de $\sin^2\Theta$ (égale à $8\pi/3$) donne Larmor : $P=\ddot p^2/6\pi\varepsilon_0c^3$. Divisé par le flux incident $\varepsilon_0cE_0^2/2$ :

$$
\boxed{\sigma=\frac{\omega^4|\alpha|^2}{6\pi\varepsilon_0^2c^4}=\frac{128\pi^5}{3}\frac{\alpha'^2}{\lambda^4}},\qquad\alpha'=\frac{\alpha}{4\pi\varepsilon_0}.
$$

## 7.2 Du microscopique au mesurable
Lorentz-Lorenz : $\dfrac{n^2-1}{n^2+2}=\dfrac{N\alpha'4\pi}{3}$, d'où

$$
\sigma(\lambda)=\frac{24\pi^3}{\lambda^4N^2}\left(\frac{n^2-1}{n^2+2}\right)^2F_K,\qquad F_K=\frac{6+3\rho}{6-7\rho}\simeq1{,}05.
$$

$F_K$ (facteur de King) corrige l'anisotropie de N$_2$ et O$_2$ ; $\rho$ est le taux de dépolarisation.

| $\lambda$ (nm) | $\sigma$ (m²) | $\tau$ zénithale, niveau de la mer |
|---|---|---|
| 450 | $1{,}03\times10^{-30}$ | 0,221 |
| 550 | $4{,}5\times10^{-31}$ | 0,097 |
| 650 | $2{,}3\times10^{-31}$ | 0,049 |

![[rayleigh.png]]

## 7.3 Pourquoi les molécules s'ajoutent en intensité

$$
I\propto\Big|\sum_je^{i\mathbf q\cdot\mathbf r_j}\Big|^2,\qquad\langle I\rangle\propto N\,S(q),
$$

où $S(q)$ est le facteur de structure. Pour un gaz parfait, les positions sont indépendantes et $S=1$ (hors direction avant). Einstein et Smoluchowski : en général $S(q\to0)=nk_BT\kappa_T$, la diffusion vient des **fluctuations de densité**. Gaz parfait : $S=1$. Eau : $S\approx0{,}06$. Cristal parfait à $T=0$ : $S=0$.

Vers l'avant, les ondes restent en phase : cette partie cohérente construit l'indice de réfraction du [[09-rayon-vert|chapitre 9]].

## 7.4 Polarisation
Pour une lumière incidente naturelle, en moyennant sur les deux polarisations :

$$
\frac{d\sigma}{d\Omega}\propto\frac{1+\cos^2\Theta}{2},\qquad P(\Theta)=\frac{\sin^2\Theta}{1+\cos^2\Theta}.
$$

Polarisation totale à $90^\circ$ du Soleil en diffusion simple idéale ; en pratique environ 75 à 80 % au mieux (diffusion multiple, sol, anisotropie).

## 7.5 Pourquoi pas violet ?
La couleur perçue est $\int I(\lambda)\,\bar x,\bar y,\bar z(\lambda)\,d\lambda$ avec

$$
I\propto B_\lambda(5772\,\mathrm K)\,\lambda^{-4}.
$$

Trois effets : le Soleil émet moins dans le violet ; l'œil y est peu sensible ; les trois cônes traduisent ce mélange large comme un bleu désaturé, et non comme une couleur monochromatique.

## 7.6 Bilan énergétique du ciel
Un photon bleu a une chance non négligeable ($1-e^{-0{,}22}\approx20$ %) d'être diffusé, même au zénith : la voûte entière devient source.

**Suite** : [[08-coucher-orange]] · **Labo** : [[laboratoires]]
