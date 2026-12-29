---
title: "TQC II-a — Champs scalaires neutre et chargé"
tags: [tqc, klein-gordon, noether, propagateur]
---
Retour : [[tqc-index|sommaire TQC]]. Précédent : [[tqc-1-phonons]]. Suite : [[tqc-3-photon]].

## Champ neutre classique

$$
\mathcal L=\tfrac12\eta^{\mu\nu}\partial_\mu\varphi\,\partial_\nu\varphi-V(\varphi),\qquad V=\tfrac12m^2\varphi^2\ \text{(champ libre)}.
$$

L'annulation de $\delta S=-\int d^4x\,\delta\varphi\,[\partial_\mu\frac{\partial\mathcal L}{\partial\partial_\mu\varphi}-\frac{\partial\mathcal L}{\partial\varphi}]$ donne $\Box\varphi+V'(\varphi)=0$, soit Klein–Gordon $(\Box+m^2)\varphi=0$, avec $\Box=\partial_t^2-\Delta$. Moment conjugué : $\Pi=\dot\varphi$. Une translation $y^\mu=x^\mu+\epsilon^\mu$ donne $\delta\varphi=-\epsilon^\mu\partial_\mu\varphi$, et le courant de Noether associé est

$$
T^{\mu\nu}=\frac{\partial\mathcal L}{\partial\partial_\mu\varphi}\partial^\nu\varphi-\eta^{\mu\nu}\mathcal L,\qquad\partial_\mu T^{\mu\nu}=0,\qquad P^\mu=\int d^3x\,T^{0\mu}.
$$

### II-1 et II-2 · Densité hamiltonienne

> [!success]- Démonstration
> $\mathcal L=\tfrac12\dot\varphi^2-\tfrac12(\nabla\varphi)^2-V$. La transformation de Legendre donne
> $$
> \mathcal H=\Pi\dot\varphi-\mathcal L=\tfrac12\dot\varphi^2+\tfrac12(\nabla\varphi)^2+V(\varphi).
> $$
> Or $T^{00}=\frac{\partial\mathcal L}{\partial\dot\varphi}\dot\varphi-\mathcal L$ : c'est la même expression, donc $H=P^0$.

### II-3 · Conservation du tenseur impulsion-énergie

> [!success]- Démonstration
> $\partial\mathcal L/\partial(\partial_\mu\varphi)=\partial^\mu\varphi$, donc $T^{\mu\nu}=\partial^\mu\varphi\,\partial^\nu\varphi-\eta^{\mu\nu}\mathcal L$. Alors
> $$
> \begin{aligned}\partial_\mu T^{\mu\nu}&=(\Box\varphi)\,\partial^\nu\varphi+\partial^\mu\varphi\,\partial_\mu\partial^\nu\varphi-\partial^\nu\big(\tfrac12\partial_\mu\varphi\,\partial^\mu\varphi-V\big)\\&=\partial^\nu\varphi\,\big(\Box\varphi+V'(\varphi)\big).\end{aligned}
> $$
> Sur les solutions, $\partial_\mu T^{\mu\nu}=0$, et $\dot P^\nu=-\int d^3x\,\partial_iT^{i\nu}=0$ si le champ décroît assez vite.

### II-11 · Plusieurs champs, champ complexe

> [!success]- Démonstration
> Si $\mathcal L(\varphi_i,\partial\varphi_i)$ ne dépend pas explicitement de $x$ :
> $$
> \partial^\nu\mathcal L=\sum_i\Big(\frac{\partial\mathcal L}{\partial\varphi_i}\partial^\nu\varphi_i+\frac{\partial\mathcal L}{\partial\partial_\mu\varphi_i}\partial_\mu\partial^\nu\varphi_i\Big)=\partial_\mu\sum_i\frac{\partial\mathcal L}{\partial\partial_\mu\varphi_i}\partial^\nu\varphi_i
> $$
> par Euler–Lagrange. D'où $\partial_\mu T^{\mu\nu}=0$ avec
> $$
> T^{\mu\nu}=\sum_i\frac{\partial\mathcal L}{\partial\partial_\mu\varphi_i}\partial^\nu\varphi_i-\eta^{\mu\nu}\mathcal L .
> $$
> Pour $\mathcal L=\partial^\mu\varphi^*\partial_\mu\varphi-V(\varphi^*\varphi)$, avec $\varphi,\varphi^*$ indépendants :
> $$
> T^{\mu\nu}=\partial^\mu\varphi^*\,\partial^\nu\varphi+\partial^\nu\varphi^*\,\partial^\mu\varphi-\eta^{\mu\nu}\mathcal L .
> $$

## Quantification du champ neutre

$$
\varphi(x)=\int\tilde{dk}\,\big[a(k)e^{-ikx}+a^\dagger(k)e^{ikx}\big],\quad\tilde{dk}=\frac{d^3k}{(2\pi)^32\omega_k},\quad\omega_k=\sqrt{\mathbf k^2+m^2},
$$

$$
[a(k),a^\dagger(p)]=(2\pi)^3\,2\omega_k\,\delta^3(\mathbf k-\mathbf p),\qquad[a,a]=[a^\dagger,a^\dagger]=0 .
$$

### II-4 · Klein–Gordon

> [!success]- Démonstration
> $\Box e^{\mp ikx}=-k^2e^{\mp ikx}$ avec $k^2=\omega_k^2-\mathbf k^2=m^2$. Donc $(\Box+m^2)\varphi=0$ mode par mode.

### II-5 · Invariance de la mesure

> [!success]- Démonstration
> Les zéros de $k^{0\,2}-\omega_k^2$ donnent
> $$
> \delta(k^2-m^2)=\frac{\delta(k^0-\omega_k)+\delta(k^0+\omega_k)}{2\omega_k}.
> $$
> Avec $\theta(k^0)$, l'intégration sur $k^0$ laisse $1/2\omega_k$ :
> $$
> \tilde{dk}=\frac{d^4k}{(2\pi)^3}\,\theta(k^0)\,\delta(k^2-m^2).
> $$
> Sous une transformation de Lorentz orthochrone, $|\det\Lambda|=1$, $k^2$ est invariant et le signe de $k^0$ est conservé sur la couche de masse : $\tilde{dk}$ est invariante.

### II-6 · Commutateur canonique

> [!success]- Démonstration
> $\dot\varphi(y)=\int\tilde{dp}\,(-i\omega_p)\big[a_pe^{-ipy}-a_p^\dagger e^{ipy}\big]$. Seuls $[a,a^\dagger]$ et $[a^\dagger,a]$ contribuent ; à temps égaux les phases temporelles se compensent :
> $$
> [\varphi(\mathbf x,t),\Pi(\mathbf y,t)]=\int\tilde{dk}\,i\omega_k\big(e^{i\mathbf k\cdot(\mathbf x-\mathbf y)}+e^{-i\mathbf k\cdot(\mathbf x-\mathbf y)}\big)=i\,\delta^3(\mathbf x-\mathbf y).
> $$

### II-7 · Parseval en trois dimensions

> [!success]- Démonstration
> Avec $f(\mathbf x)=\int\frac{d^3k}{(2\pi)^3}F(\mathbf k)e^{i\mathbf k\cdot\mathbf x}$ et de même $g$ :
> $$
> \int d^3x\,g^*f=\int\frac{d^3k\,d^3p}{(2\pi)^6}G^*(\mathbf p)F(\mathbf k)\underbrace{\int d^3x\,e^{i(\mathbf k-\mathbf p)\cdot\mathbf x}}_{(2\pi)^3\delta^3(\mathbf k-\mathbf p)}=\int\frac{d^3k}{(2\pi)^3}G^*F .
> $$

### II-8 · Hamiltonien

> [!success]- Démonstration
> Les coefficients de Fourier spatiaux sont
> $$
> \Phi_k=\frac{a_ke^{-i\omega t}+a^\dagger_{-k}e^{i\omega t}}{2\omega_k},\qquad\dot\Phi_k=-\frac i2\big(a_ke^{-i\omega t}-a^\dagger_{-k}e^{i\omega t}\big).
> $$
> Parseval : $H=\frac12\int\frac{d^3k}{(2\pi)^3}\big(\dot\Phi_k^\dagger\dot\Phi_k+\omega_k^2\Phi_k^\dagger\Phi_k\big)$. Les termes $aa$, $a^\dagger a^\dagger$ se compensent, et après $-\mathbf k\to\mathbf k$ :
> $$
> H=\int\tilde{dk}\,\frac{\omega_k}2\big(a_k^\dagger a_k+a_ka_k^\dagger\big).
> $$
> **Vide** : $E_0=\int\tilde{dk}\,\frac{\omega_k}{2}[a_k,a_k^\dagger]$. Avec $(2\pi)^3\delta^3(\mathbf 0)=V$ :
> $$
> \frac{E_0}{V}=\int\frac{d^3k}{(2\pi)^3}\frac{\omega_k}2,
> $$
> divergent comme $\Lambda^4$. L'ordre normal donne $:H:\,=\int\tilde{dk}\,\omega_k\,a_k^\dagger a_k$.

### II-9 · Impulsion

> [!success]- Démonstration
> $P^i=\int d^3x\,T^{0i}=\int d^3x\,\dot\varphi\,\partial^i\varphi$, soit $\mathbf P=-\int d^3x\,\dot\varphi\,\nabla\varphi$. Le même calcul de Fourier donne
> $$
> \mathbf P=\int\tilde{dk}\,\frac{\mathbf k}2\big(a_k^\dagger a_k+a_ka_k^\dagger\big)+\int\tilde{dk}\,\frac{\mathbf k}{2}\big(a_ka_{-k}e^{-2i\omega t}+\text{h.c.}\big).
> $$
> La seconde intégrale a un intégrande impair en $\mathbf k$ (car $[a_k,a_{-k}]=0$) : elle est nulle. Dans le vide, le terme $\int\mathbf k\,d^3k$ s'annule par symétrie (avec une coupure isotrope). D'où
> $$
> P^\mu=\int\tilde{dk}\,k^\mu\,a_k^\dagger a_k .
> $$

### II-10 · Les quanta sont des particules

> [!success]- Démonstration
> $$
> [P^\mu,a_k^\dagger]=\int\tilde{dp}\,p^\mu\,a_p^\dagger\,[a_p,a_k^\dagger]=k^\mu a_k^\dagger .
> $$
> Donc $P^\mu a_k^\dagger|0\rangle=k^\mu a_k^\dagger|0\rangle$ avec $k^2=m^2$ : une particule de masse $m$, sans spin. Comme les $a^\dagger$ commutent, les états sont symétriques : bosons.

## Champ scalaire chargé

$\varphi=(\varphi_1+i\varphi_2)/\sqrt2$, $\mathcal L=\partial^\mu\varphi^*\partial_\mu\varphi-V(\varphi^*\varphi)$, d'où $\Box\varphi+\partial V/\partial\varphi^*=0$. Développement :

$$
\varphi(x)=\int\tilde{dk}\,\big[a_ke^{-ikx}+b_k^\dagger e^{ikx}\big],\qquad a=\frac{a_1+ia_2}{\sqrt2},\ b=\frac{a_1-ia_2}{\sqrt2}.
$$

### II-12 · Énergie et impulsion classiques

> [!success]- Démonstration
> De II-11, $T^{00}=2\dot\varphi^*\dot\varphi-\mathcal L=\dot\varphi^*\dot\varphi+\nabla\varphi^*\cdot\nabla\varphi+V$, et $T^{0i}=\dot\varphi^*\partial^i\varphi+\partial^i\varphi^*\dot\varphi$. Avec $\partial^i=-\partial_i$ :
> $$
> H=\int d^3x\,\big(\dot\varphi^*\dot\varphi+\nabla\varphi^*\cdot\nabla\varphi+V\big),\quad\mathbf P=-\int d^3x\,\big(\dot\varphi^*\nabla\varphi+\nabla\varphi^*\,\dot\varphi\big).
> $$

### II-13 · Deux familles d'oscillateurs

> [!success]- Démonstration
> $$
> [a_k,a_p^\dagger]=\tfrac12\big([a_{1k},a_{1p}^\dagger]+[a_{2k},a_{2p}^\dagger]\big)=(2\pi)^32\omega_k\delta^3(\mathbf k-\mathbf p),
> $$
> de même pour $b$. Et $[a_k,b_p^\dagger]=\tfrac12\big([a_1,a_1^\dagger]+i^2[a_2,a_2^\dagger]\big)=0$.

### II-14 · Hamiltonien du champ chargé

> [!success]- Démonstration
> $\Phi_k=(a_ke^{-i\omega t}+b^\dagger_{-k}e^{i\omega t})/2\omega$. Parseval :
> $$
> H=\int\frac{d^3k}{(2\pi)^3}\big(\dot\Phi_k^\dagger\dot\Phi_k+\omega^2\Phi_k^\dagger\Phi_k\big)=\int\tilde{dk}\,\omega_k\big(a_k^\dagger a_k+b_kb_k^\dagger\big).
> $$
> Vide : $E_0/V=\int\frac{d^3k}{(2\pi)^3}\,\omega_k$, deux fois celui du champ réel. Ordre normal :
> $$
> :H:\,=\int\tilde{dk}\,\omega_k\,(a_k^\dagger a_k+b_k^\dagger b_k),\qquad\mathbf P=\int\tilde{dk}\,\mathbf k\,(a_k^\dagger a_k+b_k^\dagger b_k).
> $$

## Jauge globale et charge

### II-15 · Invariance globale, non-invariance locale

> [!success]- Démonstration
> **Globale** ($\theta$ constant) : $\varphi'=e^{iq\theta}\varphi$ laisse invariants $\varphi^*\varphi$ et $\partial\varphi^*\partial\varphi$.
> **Locale** : $\partial_\mu\varphi'=e^{iq\theta}(\partial_\mu+iq\,\partial_\mu\theta)\varphi$, d'où
> $$
> \mathcal L'=\mathcal L-J^\mu\partial_\mu\theta+q^2(\partial\theta)^2|\varphi|^2,\qquad J^\mu=iq\big(\varphi^*\partial^\mu\varphi-\partial^\mu\varphi^*\varphi\big).
> $$
> $\mathcal L$ n'est pas invariant. Il faut un champ $A_\mu$ compensateur : voir [[tqc-8-jauge-higgs]].

### II-16 · Conservation du courant

> [!success]- Démonstration
> Les termes croisés $\partial\varphi^*\cdot\partial\varphi$ s'annulent :
> $$
> \partial_\mu J^\mu=iq\big(\varphi^*\Box\varphi-\varphi\,\Box\varphi^*\big)=iq\,(-m^2+m^2)\,|\varphi|^2=0
> $$
> (avec un potentiel quelconque $V(\varphi^*\varphi)$ le résultat reste vrai). Donc $Q=\int d^3x\,J^0$ est constante.

### II-17 · Particules et antiparticules

> [!success]- Démonstration
> $Q=iq\int d^3x:\varphi^\dagger\dot\varphi-\dot\varphi^\dagger\varphi:$. Avec $A=a_ke^{-i\omega t}$, $B^\dagger=b^\dagger_{-k}e^{i\omega t}$ : $\Phi=(A+B^\dagger)/2\omega$, $\dot\Phi=-i(A-B^\dagger)/2$. Alors
> $$
> \begin{aligned}\Phi^\dagger\dot\Phi-\dot\Phi^\dagger\Phi&=-\frac{i}{4\omega}\Big[(A^\dagger+B)(A-B^\dagger)+(A^\dagger-B)(A+B^\dagger)\Big]\\&=-\frac{i}{2\omega}\big(A^\dagger A-BB^\dagger\big).\end{aligned}
> $$
> Parseval puis ordre normal :
> $$
> Q=\int\tilde{dk}\,q\,\big(a_k^\dagger a_k-b_k^\dagger b_k\big).
> $$
> $a^\dagger$ crée une particule de charge $+q$, $b^\dagger$ son antiparticule, de même masse et de charge $-q$ ($\pi^\pm$).

## Propagateur de Feynman

Avec source : $(\Box+m^2)\varphi=S$, $\varphi(x)=\int G(x-y)S(y)\,d^4y$, $(\Box+m^2)G=\delta^4$, d'où $G(k)=-1/(k^2-m^2)$. La prescription de Feynman descend le pôle $+\omega_k$ et monte le pôle $-\omega_k$ : $k^2-m^2\to k^2-m^2+i\varepsilon$.

### II-18 · Forme intégrale

> [!success]- Démonstration
> Les pôles sont $k^0=\pm(\omega_k-i\varepsilon)$. Pour $t>0$ on ferme par le bas (sens horaire), seul $k^0=\omega_k$ contribue :
> $$
> \int\frac{dk^0}{2\pi}\,\frac{-e^{-ik^0t}}{k^{0\,2}-\omega_k^2+i\varepsilon}=\frac{i\,e^{-i\omega_kt}}{2\omega_k}.
> $$
> Pour $t<0$ on ferme par le haut : $i\,e^{i\omega_kt}/2\omega_k$. En changeant $\mathbf k\to-\mathbf k$ dans le second terme, avec $x$ à la place de $x-y$ :
> $$
> G_F(x)=i\int\tilde{dk}\,\big[\theta(x^0)\,e^{-ikx}+\theta(-x^0)\,e^{ikx}\big].
> $$

### II-19 · Produit chronologique

$T\{\varphi(x)\varphi^\dagger(y)\}=\theta(x^0-y^0)\,\varphi(x)\varphi^\dagger(y)+\theta(y^0-x^0)\,\varphi^\dagger(y)\varphi(x)$.

> [!success]- Démonstration
> Sur le vide : $\langle0|\varphi(x)\varphi^\dagger(y)|0\rangle$ ne garde que $\langle a\,a^\dagger\rangle$ et vaut $\int\tilde{dk}\,e^{-ik(x-y)}$ ; $\langle0|\varphi^\dagger(y)\varphi(x)|0\rangle$ ne garde que $\langle b\,b^\dagger\rangle$ et vaut $\int\tilde{dk}\,e^{ik(x-y)}$. D'après II-18 :
> $$
> G_F(x-y)=i\,\langle0|T\{\varphi(x)\varphi^\dagger(y)\}|0\rangle .
> $$
> **Lecture** : si $x^0>y^0$, une particule (charge $+q$) est créée en $y$ et détruite en $x$ ; si $y^0>x^0$, une antiparticule est créée en $x$ et se propage jusqu'en $y$. Dans les deux cas, la charge $+q$ va de $y$ vers $x$.

