---
title: "TQC 0 — Mécanique lagrangienne et oscillateur quantique"
tags: [tqc, lagrangien, oscillateur]
---
Plan du cours de P. Salati (chapitre de révision). Retour : [[tqc-index|sommaire TQC]]. Suite : [[tqc-1-phonons]].

Unités $c=\hbar=1$, métrique $\eta_{\mu\nu}=\mathrm{diag}(+,-,-,-)$, sommation sur les indices répétés.

## Principe variationnel

L'oscillateur $m\ddot x=-kx$ a pour solution $x=a\cos(\omega t+\varphi)$, $\omega^2=k/m$, et pour énergie $E=\tfrac12 m\dot x^2+\tfrac12kx^2=\tfrac12ka^2$. Il dérive de $L=T-V$. En général, pour $r$ coordonnées indépendantes $q_i$,

$$
S=\int_{t_1}^{t_2}L(q,\dot q,t)\,dt,\qquad \delta S=\int dt\sum_i\delta q_i\left[\frac{\partial L}{\partial q_i}-\frac{d}{dt}\frac{\partial L}{\partial\dot q_i}\right],
$$

de sorte que $\delta S=0$ à extrémités fixes équivaut aux équations d'Euler–Lagrange.

### Ra-1 · Deux oscillateurs couplés

Masses $m_1,m_2$ reliées aux parois par $k_1,k_2$ et entre elles par $k_0$. Écrire $L$ et les équations du mouvement.

> [!success]- Démonstration
> Les allongements des trois ressorts sont $x_1$, $x_2-x_1$, $-x_2$ :
> $$
> L=\tfrac12m_1\dot x_1^2+\tfrac12m_2\dot x_2^2-\tfrac12k_1x_1^2-\tfrac12k_0(x_2-x_1)^2-\tfrac12k_2x_2^2 .
> $$
> Euler–Lagrange pour $x_1$ puis $x_2$ :
> $$
> m_1\ddot x_1=-k_1x_1+k_0(x_2-x_1),\qquad m_2\ddot x_2=-k_2x_2-k_0(x_2-x_1).
> $$
> **Modes propres** (cas symétrique $m_i=m$, $k_1=k_2=k$) : $x_\pm=x_1\pm x_2$ découplent le système, avec $\omega_+^2=k/m$ et $\omega_-^2=(k+2k_0)/m$.

## Formalisme hamiltonien

Moment conjugué $p_i=\partial L/\partial\dot q_i$ (supposé inversible en $\dot q_i$) ; transformation de Legendre $H(q,p,t)=\sum_i p_i\dot q_i-L$.

### Ra-2 · Équations de Hamilton et théorème de Liouville

Montrer $\dot q_i=\partial H/\partial p_i$, $\dot p_i=-\partial H/\partial q_i$, $\partial_tH=-\partial_tL$, et que le flot dans l'espace des phases est incompressible.

> [!success]- Démonstration
> $$
> dH=\sum_i\Big(\dot q_i\,dp_i+p_i\,d\dot q_i-\frac{\partial L}{\partial q_i}dq_i-\frac{\partial L}{\partial\dot q_i}d\dot q_i\Big)-\frac{\partial L}{\partial t}dt .
> $$
> Les termes en $d\dot q_i$ se compensent par définition de $p_i$, et Euler–Lagrange donne $\partial L/\partial q_i=\dot p_i$ :
> $$
> dH=\sum_i(\dot q_i\,dp_i-\dot p_i\,dq_i)-\partial_tL\,dt .
> $$
> On identifie les coefficients. Pour le champ de vitesse $v=(\dot q_i,\dot p_i)$ :
> $$
> \nabla\cdot v=\sum_i\left(\frac{\partial^2H}{\partial q_i\partial p_i}-\frac{\partial^2H}{\partial p_i\partial q_i}\right)=0 .
> $$
> Un élément de volume transporté par le flot conserve donc son volume (Liouville).

### Ra-3 · Principe variationnel dans l'espace des phases

Avec $S=\int(\sum p_i\dot q_i-H)\,dt$ et $\delta q_i(t_1)=\delta q_i(t_2)=0$, calculer $\delta S$.

> [!success]- Démonstration
> $$
> \delta S=\int_{t_1}^{t_2}dt\sum_i\Big(\dot q_i\,\delta p_i+p_i\,\delta\dot q_i-\partial_{q_i}H\,\delta q_i-\partial_{p_i}H\,\delta p_i\Big).
> $$
> Par parties, $\int p_i\,\delta\dot q_i\,dt=[p_i\delta q_i]_{t_1}^{t_2}-\int\dot p_i\,\delta q_i\,dt$, et le crochet est nul :
> $$
> \delta S=\sum_i\int dt\,\Big[\delta q_i\big(-\dot p_i-\partial_{q_i}H\big)+\delta p_i\big(\dot q_i-\partial_{p_i}H\big)\Big].
> $$
> $\delta q_i$ et $\delta p_i$ étant arbitraires, $\delta S=0$ redonne Hamilton. Aucune condition sur $\delta p_i$ aux bords n'est nécessaire.

### Crochets de Poisson

Pour $A(q,p,t)$, la règle de dérivation composée et Hamilton donnent

$$
\frac{dA}{dt}=\{H,A\}+\partial_tA,\qquad \{H,A\}=\sum_i\left(\frac{\partial H}{\partial p_i}\frac{\partial A}{\partial q_i}-\frac{\partial A}{\partial p_i}\frac{\partial H}{\partial q_i}\right).
$$

La quantification remplace $\{H,A\}$ par $\tfrac{i}{\hbar}[H,A]$, d'où $[Q_i,P_j]=i\hbar\,\delta_{ij}$.

## Particule relativiste dans un champ électromagnétique

Libre : $L=\tfrac m2\eta_{\mu\nu}U^\mu U^\nu$ avec $U^\mu=dx^\mu/d\tau$, d'où $dP^\mu/d\tau=0$. Chargée, avec $A^\mu=(V,\mathbf A)$ :

$$
\begin{gathered}L=\frac m2U_\mu U^\mu+qU_\mu A^\mu,\\[4pt]\Pi_\mu=mU_\mu+qA_\mu,\\[4pt]\frac{d}{d\tau}\big(P_\mu+qA_\mu\big)=qU^\alpha\partial_\mu A_\alpha .\end{gathered}
$$

### Ra-4 · Force de Lorentz, calcul vectoriel

Montrer $d\mathbf P/dt=q(\mathbf E+\mathbf v\wedge\mathbf B)$ et $d\mathcal E/dt=\mathbf F\cdot\mathbf v$.

> [!success]- Démonstration
> On a $U^\alpha A_\alpha=\gamma(V-\mathbf v\cdot\mathbf A)$ et $d/d\tau=\gamma\,d/dt$. La composante spatiale (indice haut, $\partial^i=-\partial_i$) donne
> $$
> \frac{d}{dt}\big(\mathbf P+q\mathbf A\big)=-q\nabla V+q\nabla(\mathbf v\cdot\mathbf A)\big|_{\mathbf v}.
> $$
> Or $d\mathbf A/dt=\partial_t\mathbf A+(\mathbf v\cdot\nabla)\mathbf A$ et $\nabla(\mathbf v\cdot\mathbf A)-(\mathbf v\cdot\nabla)\mathbf A=\mathbf v\wedge(\nabla\wedge\mathbf A)$. Avec $\mathbf E=-\nabla V-\partial_t\mathbf A$ et $\mathbf B=\nabla\wedge\mathbf A$ :
> $$
> \frac{d\mathbf P}{dt}=q(\mathbf E+\mathbf v\wedge\mathbf B).
> $$
> Enfin $\mathcal E^2=\mathbf P^2+m^2$ implique $\mathcal E\,d\mathcal E=\mathbf P\cdot d\mathbf P$, donc $\dot{\mathcal E}=\mathbf v\cdot\mathbf F=q\,\mathbf E\cdot\mathbf v$.

### Ra-5 · La même chose avec le tenseur de Faraday

En développant $dA_\mu/d\tau=U^\alpha\partial_\alpha A_\mu$, l'équation du mouvement devient covariante :

$$
\frac{dP^\mu}{d\tau}=qF^{\mu\alpha}U_\alpha,\qquad F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu .
$$

Retrouver Ra-4 à partir de ses composantes.

> [!success]- Démonstration
> On lit $F^{i0}=-\partial_iV-\partial_tA^i=E^i$ et $F^{ij}=-\partial_iA^j+\partial_jA^i=-\epsilon_{ijk}B^k$, avec $U_0=\gamma$, $U_j=-\gamma v^j$.
>
> **$\mu=i$** : $\gamma\,\dot P^i=q\big(\gamma E^i+\gamma\,\epsilon_{ijk}v^jB^k\big)$, soit $\dot{\mathbf P}=q(\mathbf E+\mathbf v\wedge\mathbf B)$.
>
> **$\mu=0$** : $F^{0j}=-E^j$, donc $\gamma\,\dot P^0=q\gamma\,\mathbf v\cdot\mathbf E$. La force magnétique ne travaille pas.

## Oscillateur harmonique quantique

$H=P^2/2m+kX^2/2$. Avec $\hat X=\sqrt{m\omega/\hbar}\,X$, $\hat P=P/\sqrt{m\hbar\omega}$ et $a=(\hat X+i\hat P)/\sqrt2$ :

$$
H=\hbar\omega\left(N+\tfrac12\right),\qquad N=a^\dagger a .
$$

### Ra-6 · Algèbre de l'oscillateur

Montrer $[a,a^\dagger]=1$, $[N,a]=-a$, $[N,a^\dagger]=a^\dagger$.

> [!success]- Démonstration
> De $[X,P]=i\hbar$ suit $[\hat X,\hat P]=i$. Alors
> $$
> [a,a^\dagger]=\tfrac12[\hat X+i\hat P,\hat X-i\hat P]=\tfrac12\big(-i[\hat X,\hat P]+i[\hat P,\hat X]\big)=1 .
> $$
> $$
> [N,a]=[a^\dagger,a]\,a=-a,\qquad [N,a^\dagger]=a^\dagger[a,a^\dagger]=a^\dagger .
> $$
> Vérification de $H$ : $a^\dagger a=\tfrac12(\hat X^2+\hat P^2+i[\hat X,\hat P])=\tfrac12(\hat X^2+\hat P^2-1)$.

> [!success]- Spectre et espace de Fock
> Soit $N|n\rangle=n|n\rangle$ normé. D'abord $n=\|a|n\rangle\|^2\ge0$. Ensuite $Na|n\rangle=(n-1)a|n\rangle$. Si $n\notin\mathbb N$, les $a^k|n\rangle$ ne s'annulent jamais et atteignent des valeurs propres négatives : contradiction. Donc $n\in\mathbb N$ et il existe $|0\rangle$ avec $a|0\rangle=0$.
>
> Cette équation s'écrit $(x+\partial_x)\varphi_0=0$ en variable réduite : solution unique $\varphi_0=\pi^{-1/4}e^{-x^2/2}$, donc pas de dégénérescence. Enfin $\|a^\dagger|n\rangle\|^2=\langle n|(N+1)|n\rangle=n+1$, d'où par récurrence
> $$
> |n\rangle=\frac{(a^\dagger)^n}{\sqrt{n!}}|0\rangle,\qquad E_n=\hbar\omega\left(n+\tfrac12\right).
> $$

## Schémas de Schrödinger et de Heisenberg

Schrödinger : opérateurs fixes, $|n,t\rangle=e^{-iE_nt}|n\rangle$. Heisenberg : états fixes, $A_H=e^{iHt}A_Se^{-iHt}$, donc $\dot A_H=i[H,A_H]+(\partial_tA)_H$. Les éléments de matrice sont identiques.

### Ra-7 · Évolution des opérateurs de l'oscillateur

> [!success]- Démonstration
> $[P^2,X]=-2iP$ et $[X^2,P]=2iX$, d'où
> $$
> \dot X_H=i\,[P^2/2m,X]_H=\frac{P_H}{m},\qquad\dot P_H=i\,[kX^2/2,P]_H=-kX_H .
> $$
> De même $[H,a]=\omega[N,a]=-\omega a$ :
> $$
> \dot a_H=-i\omega a_H,\quad \dot a_H^\dagger=i\omega a_H^\dagger\;\Rightarrow\; a_H(t)=a\,e^{-i\omega t},\quad a_H^\dagger(t)=a^\dagger e^{i\omega t}.
> $$

