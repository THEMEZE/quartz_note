---
title: "Mécanique quantique, quantification canonique, WKB"
tags: [Science, quantique]
---

# 1. Postulats

États : rayons d’un Hilbert $\mathcal H$. Observables : opérateurs **auto-adjoints** (pas seulement symétriques). Probabilités : mesure spectrale (Born). Évolution : $i\hbar\,\partial_t\psi=H\psi$, $U(t)=e^{-iHt/\hbar}$.

> [!info]- Stone
> Groupes unitaires à un paramètre fortement continus $\leftrightarrow$ opérateurs auto-adjoints. C’est la porte d’entrée de [[13-noether]].

# 2. Quantification canonique

Règle de Dirac : $\{f,g\}\mapsto\dfrac1{i\hbar}[\hat f,\hat g]$, avec $[\hat q,\hat p]=i\hbar$.

> [!warning] La règle ne peut pas être exacte pour toutes les observables
> Groenewold–van Hove : aucune quantification ne respecte tous les crochets de polynômes en $(q,p)$. Il reste des ambiguïtés d’ordre.

> [!info]- Unicité
> Stone–von Neumann : en nombre **fini** de degrés de liberté, les représentations irréductibles régulières des relations de Weyl sont équivalentes. En théorie des champs c’est faux (théorème de Haag).

> [!example]- Oscillateur harmonique
> $a=\sqrt{\frac{m\omega}{2\hbar}}\big(q+\frac{ip}{m\omega}\big)$, $[a,a^\dagger]=1$, $H=\hbar\omega(a^\dagger a+\tfrac12)$, $E_n=\hbar\omega(n+\tfrac12)$. Un champ libre est une famille d’oscillateurs.

# 3. WKB

Poser $\psi=e^{iS/\hbar}$, $S=S_0+\frac\hbar iS_1+\dots$ dans Schrödinger stationnaire :
- ordre $\hbar^0$ : $S_0'^2=p(x)^2=2m(E-V)$ (**Hamilton–Jacobi**),
- ordre $\hbar^1$ : $S_1=-\frac12\ln p$ (conservation du flux).

$$\psi\simeq\frac{C_+}{\sqrt{p}}e^{\frac i\hbar\int p\,dx}+\frac{C_-}{\sqrt p}e^{-\frac i\hbar\int p\,dx}.$$

> [!warning]- Validité
> $|d\lambda/dx|\ll1$ avec $\lambda=\hbar/p$. Faux aux points tournants : raccordement par les fonctions d’Airy.

> [!success] Résultats
> Bohr–Sommerfeld (deux points tournants lisses) : $\oint p\,dx=2\pi\hbar\,(n+\tfrac12)$.
> Effet tunnel, barrière opaque : $T\approx\exp\big(-\tfrac2\hbar\int_{x_1}^{x_2}\sqrt{2m(V-E)}\,dx\big)$.
