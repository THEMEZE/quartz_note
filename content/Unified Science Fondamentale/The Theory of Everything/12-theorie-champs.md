---
title: "Théorie des champs, classique et quantique"
tags: [Science, QFT]
---

Signature $(-,+,+,+)$, $\hbar=c=1$.

# 1. Classique

$S=\int d^4x\,\mathcal L(\phi,\partial\phi)$, $\delta S=0$ donne
$$E(\phi):=\frac{\partial\mathcal L}{\partial\phi}-\partial_\mu\pi^\mu=0,\qquad\pi^\mu=\frac{\partial\mathcal L}{\partial(\partial_\mu\phi)}.$$

| champ | spin | lagrangien libre | équation |
|---|---|---|---|
| scalaire | 0 | $-\frac12(\partial\phi)^2-\frac12m^2\phi^2$ | $(\Box-m^2)\phi=0$ |
| Dirac | 1/2 | $-\bar\psi(\gamma^\mu\partial_\mu+m)\psi$ | $(\gamma^\mu\partial_\mu+m)\psi=0$ |
| Maxwell | 1 | $-\frac14F^2$ | $\partial_\mu F^{\mu\nu}=0$ |
| Proca | 1 | $-\frac14F^2-\frac12m^2A^2$ | $\partial_\mu F^{\mu\nu}=m^2A^\nu$ |
| Rarita–Schwinger | 3/2 | $-\frac12\bar\psi_\mu\gamma^{\mu\nu\rho}\partial_\nu\psi_\rho$ | $\gamma^{\mu\nu\rho}\partial_\nu\psi_\rho=0$ |
| Fierz–Pauli | 2 | Einstein linéarisé | $G^{(1)}_{\mu\nu}=0$ |

# 2. Quantification canonique

$[\hat\phi(t,\mathbf x),\hat\pi(t,\mathbf y)]=i\delta^3(\mathbf x-\mathbf y)$, $\pi=\dot\phi$, et
$$\hat\phi(x)=\int\frac{d^3k}{(2\pi)^3\sqrt{2\omega_k}}\big(a_{\mathbf k}e^{ik\cdot x}+a^\dagger_{\mathbf k}e^{-ik\cdot x}\big),\quad[a_{\mathbf k},a^\dagger_{\mathbf q}]=(2\pi)^3\delta^3(\mathbf k-\mathbf q).$$
L’espace de Fock est engendré par les $a^\dagger$ sur $|0\rangle$. Les champs de spin demi-entier se quantifient avec des **anticommutateurs** (théorème spin–statistique).

> [!info]- Propagateur de Feynman
> $$\langle0|T\phi(x)\phi(y)|0\rangle=\int\frac{d^4p}{(2\pi)^4}\frac{-i\,e^{ip(x-y)}}{p^2+m^2-i\epsilon}.$$

# 3. Fonctionnelle génératrice

$$Z[J]=\int\mathcal D\phi\;e^{iS[\phi]+i\int J\phi},\qquad\langle T\phi_1\cdots\phi_n\rangle=\frac{(-i)^n}{Z[0]}\frac{\delta^nZ}{\delta J_1\cdots\delta J_n}\Big|_0.$$

$W=-i\ln Z$ engendre les diagrammes connexes ; sa transformée de Legendre $\Gamma$, les diagrammes irréductibles. LSZ relie les corrélateurs à la matrice $S$. Sens de $\mathcal D\phi$ : [[11-integrale-de-chemin]].

# 4. Théories de jauge quantiques

L’orbite de jauge rend l’intégrale divergente : on fixe la jauge (Faddeev–Popov), avec des fantômes $c,\bar c$.

> [!success] Symétrie BRST et cohomologie
> $$sA_\mu=D_\mu c,\quad sc=-\tfrac12[c,c],\quad s\bar c=B,\quad sB=0,\qquad s^2=0.$$
> Les observables physiques sont $H^0(s)=\ker s/\mathrm{Im}\,s$. Fixer la jauge, c’est ajouter un terme $s$-exact, qui ne change donc rien.

> [!info]- Modèle standard
> Groupe $SU(3)\times SU(2)\times U(1)$. Le mécanisme de Higgs brise $SU(2)\times U(1)_Y\to U(1)_{em}$ et donne leur masse aux $W^\pm,Z$. L’annulation des anomalies de jauge contraint les charges des fermions.
