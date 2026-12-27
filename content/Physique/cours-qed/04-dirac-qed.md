---
title: "4. Dirac et le lagrangien de la QED"
tags: [qed, dirac, jauge]
---

## 4.1 Équation de Dirac
On cherche une équation du premier ordre $(i\gamma^\mu\partial_\mu-m)\psi=0$ dont les solutions vérifient Klein-Gordon. En appliquant $(i\gamma^\nu\partial_\nu+m)$ :

$$
\{\gamma^\mu,\gamma^\nu\}=2\eta^{\mu\nu}.
$$

La plus petite représentation est de dimension 4. Avec $\bar\psi=\psi^\dagger\gamma^0$, $\mathcal L=\bar\psi(i\cancel{\partial}-m)\psi$. La covariance vient de $S(\Lambda)=\exp(-\frac i4\omega_{\mu\nu}\sigma^{\mu\nu})$, $\sigma^{\mu\nu}=\frac i2[\gamma^\mu,\gamma^\nu]$, qui vérifie $S^{-1}\gamma^\mu S=\Lambda^\mu{}_\nu\gamma^\nu$.

## 4.2 Solutions et quantification

$$
\psi=\int\frac{d^3p}{(2\pi)^3\sqrt{2E}}\sum_s\left(b_{ps}u_s(p)e^{-ip\cdot x}+d^\dagger_{ps}v_s(p)e^{ip\cdot x}\right),
$$

$$
\sum_su\bar u=\cancel{p}+m,\qquad\sum_sv\bar v=\cancel{p}-m.
$$

**Spin-statistique (argument).** Le hamiltonien vaut $\int E\,(b^\dagger b-d\,d^\dagger)$. Avec des commutateurs, il n'est pas borné inférieurement. Avec des **anticommutateurs** $\{b,b^\dagger\}=\{d,d^\dagger\}=(2\pi)^3\delta^3$ :

$$
H=\int\frac{d^3p}{(2\pi)^3}E\sum_s(b^\dagger b+d^\dagger d)+\text{cste}.
$$

D'où le principe de Pauli : $(b^\dagger)^2=0$. Propagateur :

$$
S_F(p)=\frac{i(\cancel{p}+m)}{p^2-m^2+i\epsilon}.
$$

## 4.3 La QED par le principe de jauge
$\bar\psi(i\cancel{\partial}-m)\psi$ est invariant sous $\psi\to e^{i\alpha}\psi$ avec $\alpha$ constant. Exigeons $\alpha(x)$. La dérivée covariante $D_\mu=\partial_\mu+iqA_\mu$ avec $A_\mu\to A_\mu-\partial_\mu\alpha/q$ vérifie $D_\mu\psi\to e^{i\alpha}D_\mu\psi$. Avec $q=-e$ :

$$
\boxed{\mathcal L_{\rm QED}=\bar\psi(i\cancel{D}-m)\psi-\tfrac14F_{\mu\nu}F^{\mu\nu}},\qquad D_\mu=\partial_\mu-ieA_\mu .
$$

Le terme d'interaction est $+e\,\bar\psi\gamma^\mu\psi A_\mu$. Un terme $m_\gamma^2A^2/2$ briserait la symétrie : **la jauge impose la masse nulle du photon** (voir comment la contourner au [[12-yang-mills-higgs|chapitre 12]]).

Identité utile : $[D_\mu,D_\nu]=iqF_{\mu\nu}$.

## 4.4 Limite non relativiste : g = 2
En appliquant $(i\cancel{D}+m)$ :

$$
\left(D^2+m^2+\frac q2\sigma^{\mu\nu}F_{\mu\nu}\right)\psi=0.
$$

On pose $\psi=e^{-imt}\chi$ (grandes composantes) et l'on garde l'ordre dominant :

$$
\boxed{i\partial_t\chi=\left[\frac{(\mathbf p-q\mathbf A)^2}{2m}+qA^0-\frac{q}{2m}\,g\,\mathbf S\cdot\mathbf B\right]\chi,\quad g=2}
$$

(Pauli). La correction $g-2=\alpha/\pi+\dots$ vient des [[11-boucles|boucles]].

**Suite** : [[05-wick-feynman]]
