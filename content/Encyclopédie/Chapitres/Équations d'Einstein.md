---
title: "Équations d'Einstein"
type: chapitre
domaine: "Relativité et gravitation"
niveau: 4
niveau_label: "Master 2"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Relativité générale]]"
related:
  - "[[Courbure]]"
sources:
  - "[[Unified Science Fondamentale/The Theory of Everything/sources/Unified Science Fondamentale/ChatGPT-Tenseur de Fermi et Einstein|ChatGPT-Tenseur de Fermi et Einstein]]"
paths:
  - "[[Parcours E]]"
tags:
  - encyclopedie
  - chapitre
---

# Équations d'Einstein

> [!abstract] G = 8πT
> **Relativité et gravitation** · niveau 4 (Master 2) · statut : rédigé (à relire)

## Prérequis

- [[Relativité générale]] (n4)

## Contenu déjà rédigé

- [[Unified Science Fondamentale/The Theory of Everything/sources/Unified Science Fondamentale/ChatGPT-Tenseur de Fermi et Einstein|ChatGPT-Tenseur de Fermi et Einstein]]

Convention de [[Courbure]] : $R^\rho{}_{\sigma\mu\nu}=\partial_\mu\Gamma^\rho_{\nu\sigma}-\partial_\nu\Gamma^\rho_{\mu\sigma}+\Gamma^\rho_{\mu\lambda}\Gamma^\lambda_{\nu\sigma}-\Gamma^\rho_{\nu\lambda}\Gamma^\lambda_{\mu\sigma}$ (la forme $F=dA+A\wedge A$).

## 1. Équations
$$G_{\mu\nu}+\Lambda g_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu},\qquad G_{\mu\nu}=R_{\mu\nu}-\tfrac12Rg_{\mu\nu}.$$

## 2. Principe variationnel
$S=\dfrac{c^3}{16\pi G}\displaystyle\int(R-2\Lambda)\sqrt{-g}\,d^4x+S_{mat}$, $T_{\mu\nu}=-\dfrac{2c}{\sqrt{-g}}\dfrac{\delta S_{mat}}{\delta g^{\mu\nu}}$.
>[!tip]+ La stationnarité donne les équations.
>*Démonstration.* $\delta\sqrt{-g}=-\tfrac12\sqrt{-g}\,g_{\mu\nu}\delta g^{\mu\nu}$ et $\delta R=R_{\mu\nu}\delta g^{\mu\nu}+g^{\mu\nu}\delta R_{\mu\nu}$. Le dernier terme est une divergence (identité de Palatini) : il ne contribue pas si l'on fixe le bord convenablement (terme de Gibbons–Hawking–York, admis). Reste $\dfrac{c^3}{16\pi G}(G_{\mu\nu}+\Lambda g_{\mu\nu})=\dfrac{T_{\mu\nu}}{2c}$. $\square$

## 3. Cohérence
L'identité de Bianchi contractée $\nabla^\mu G_{\mu\nu}=0$ impose $\nabla^\mu T_{\mu\nu}=0$ ([[Deuxième théorème de Noether]]). Les équations ne fixent donc $g$ qu'à un difféomorphisme près, comme en [[Théories de jauge|jauge]].

## 4. La constante vient de Newton
Avec $\Lambda=0$, la trace donne $R_{\mu\nu}=\dfrac{8\pi G}{c^4}(T_{\mu\nu}-\tfrac12Tg_{\mu\nu})$. Pour une poussière lente $T_{00}\simeq\rho c^2$, donc $R_{00}\simeq4\pi G\rho/c^2$. En champ faible statique $R_{00}\simeq\Delta\Phi/c^2$, d'où $\Delta\Phi=4\pi G\rho$. $\square$

## 5. Cosmologie (FLRW plat)
$ds^2=-c^2dt^2+a(t)^2d\vec x^2$, fluide parfait ($\rho$ densité de masse, $P$ pression) :
$$H^2=\frac{8\pi G}3\rho+\frac{\Lambda c^2}3,\qquad\dot\rho+3H\Big(\rho+\frac P{c^2}\Big)=0,\quad H=\frac{\dot a}a.$$
>[!example]- Trois époques ($\Lambda=0$ pour les deux premières)
>Poussière : $a\propto t^{2/3}$. Rayonnement ($P=\rho c^2/3$) : $a\propto t^{1/2}$. $\Lambda$ seule : $a\propto e^{t\sqrt{\Lambda c^2/3}}$.

[[Tenseur énergie-impulsion]] · [[Gravitation quantique]]

## Pour continuer

- (fin de branche)

## Notions liées

- [[Courbure]]

## Parcours

- [[Parcours E]] — De la géométrie à la relativité générale
