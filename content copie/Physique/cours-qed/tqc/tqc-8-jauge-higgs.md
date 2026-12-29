---
title: "TQC IV — Théories de jauge, Goldstone, Higgs, Weinberg–Salam"
tags: [tqc, jauge, higgs, goldstone]
---
Retour : [[tqc-index|sommaire TQC]]. Précédent : [[tqc-7-groupes]]. Voir aussi [[12-yang-mills-higgs]] et le [[laboratoires|laboratoire]].

## La dérivée covariante en électromagnétisme

$L=\tfrac12mv^2-q(\Phi-\mathbf v\cdot\mathbf A)$ donne $\mathbf p=m\mathbf v+q\mathbf A$ et $H=(\mathbf p-q\mathbf A)^2/2m+q\Phi$.

### IV-1 · Schrödinger couplé

> [!success]- Démonstration
> On substitue $\mathbf p\to-i\hbar\nabla$ et $H\to i\hbar\partial_t$ :
> $$
> i\hbar\Big(\partial_t+\frac{iq}{\hbar}\Phi\Big)\psi=-\frac{\hbar^2}{2m}\Big(\nabla-\frac{iq}{\hbar}\mathbf A\Big)^2\psi .
> $$
> Tout revient à remplacer $\partial_\mu$ par $D_\mu=\partial_\mu+\frac{iq}{\hbar}A_\mu$, avec $A_\mu=(\Phi,-\mathbf A)$.

### IV-2 · Force de Lorentz relativiste

> [!success]- Démonstration
> Avec $L=-mc^2\sqrt{1-v^2/c^2}-q(\Phi-\mathbf v\cdot\mathbf A)$ :
> $$
> \mathbf p=\frac{\partial L}{\partial\mathbf v}=\gamma m\mathbf v+q\mathbf A,\qquad\frac{d\mathbf p}{dt}=\nabla L=-q\nabla\Phi+q\nabla(\mathbf v\cdot\mathbf A).
> $$
> Comme en Ra-4, $d\mathbf A/dt=\partial_t\mathbf A+(\mathbf v\cdot\nabla)\mathbf A$, d'où
> $$
> \frac{d(\gamma m\mathbf v)}{dt}=q(\mathbf E+\mathbf v\wedge\mathbf B).
> $$

### IV-3 · Du crochet de Poisson à la dérivée covariante

> [!success]- Démonstration
> $L=-\tfrac m2U_\mu U^\mu-qU_\mu A^\mu$ donne $\Pi_\mu=-mU_\mu-qA_\mu$. Ici $\{\Pi_\mu,x^\nu\}=\delta_\mu^\nu$, et la règle $\{\,,\}\to\frac i\hbar[\,,]$ donne $[\hat\Pi_\mu,\hat x^\nu]=-i\hbar\,\delta_\mu^\nu$. Réalisation : $\hat x^\nu=x^\nu$, $\hat\Pi_\mu=-i\hbar\partial_\mu$. Donc
> $$
> m\hat U_\mu=-\hat\Pi_\mu-qA_\mu=i\hbar\Big(\partial_\mu+\frac{iq}\hbar A_\mu\Big)=i\hbar D_\mu .
> $$
> Pour Dirac : $\mathcal L=\bar\psi(i\cancel D-m)\psi=\bar\psi(i\cancel\partial-m)\psi-q\,\bar\psi\cancel A\psi$.

## Leçons de l'électromagnétisme

Jauge U(1) : $\psi\to\psi'=e^{-iq\theta}\psi$.

### IV-4 à IV-6 · Covariance et courbure

> [!success]- La dérivée ordinaire n'est pas covariante (IV-4)
> $$
> \partial_\mu\psi'=e^{-iq\theta}\partial_\mu\psi-iq\,(\partial_\mu\theta)\,\psi'\ne e^{-iq\theta}\partial_\mu\psi .
> $$

> [!success]- Loi de transformation du potentiel (IV-5)
> On impose $D'_\mu\psi'=e^{-iq\theta}D_\mu\psi$ :
> $$
> (\partial_\mu+iqA'_\mu)\,e^{-iq\theta}\psi=e^{-iq\theta}\big(\partial_\mu-iq\,\partial_\mu\theta+iqA'_\mu\big)\psi,
> $$
> d'où $A'_\mu=A_\mu+\partial_\mu\theta$.

> [!success]- Le champ est une courbure (IV-6)
> Les dérivées secondes et les termes $iq(A_\mu\partial_\nu+A_\nu\partial_\mu)$ se compensent :
> $$
> [D_\mu,D_\nu]\psi=iq\,(\partial_\mu A_\nu-\partial_\nu A_\mu)\,\psi=iq\,F_{\mu\nu}\psi .
> $$
> $A_\mu$ joue le rôle d'une connexion, $F_{\mu\nu}$ celui du tenseur de Riemann.

## Jauge non abélienne

$[T_a,T_b]=iC^c{}_{ab}T_c$, $\psi'=R_\theta\psi$ avec $R_\theta=e^{-ig\theta^aT_a}$, $D_\mu=\partial_\mu+igA_\mu$, $A_\mu=A^a_\mu T_a$.

### IV-7 · Transformation du potentiel

> [!success]- Démonstration
> $D'_\mu(R\psi)=RD_\mu\psi$ pour tout $\psi$ impose $(\partial R)+igA'R=igRA$ :
> $$
> A'_\mu=RA_\mu R^{-1}+\frac ig(\partial_\mu R)R^{-1}.
> $$
> Pour $R\simeq1-ig\theta^aT_a$ : $\delta A=-ig[\theta,A]+\partial\theta$, soit
> $$
> \delta A^a_\mu=\partial_\mu\theta^a+g\,C^a{}_{bc}\,\theta^bA^c_\mu,\qquad\text{SU(2) :}\ \delta\mathbf W_\mu=\partial_\mu\boldsymbol\theta+g\,\boldsymbol\theta\wedge\mathbf W_\mu .
> $$

### IV-8 et IV-9 · Le champ de force

$[D_\mu,D_\nu]\psi=igF_{\mu\nu}\psi$.

> [!success]- Expression (IV-8)
> $$
> [D_\mu,D_\nu]=ig(\partial_\mu A_\nu-\partial_\nu A_\mu)-g^2[A_\mu,A_\nu],\qquad[A_\mu,A_\nu]=i\,C^a{}_{bc}A^b_\mu A^c_\nu\,T_a .
> $$
> $$
> F^a_{\mu\nu}=\partial_\mu A^a_\nu-\partial_\nu A^a_\mu-g\,C^a{}_{bc}A^b_\mu A^c_\nu .
> $$
> Pour SU(2) : $\mathbf F_{\mu\nu}=\partial_\mu\mathbf W_\nu-\partial_\nu\mathbf W_\mu-g\,\mathbf W_\mu\wedge\mathbf W_\nu$.

> [!success]- Variation (IV-9)
> De $D'=RDR^{-1}$ suit $F'=RFR^{-1}\simeq F-ig\theta^b F^c[T_b,T_c]$, donc
> $$
> \delta F^a_{\mu\nu}=g\,C^a{}_{bc}\,\theta^b F^c_{\mu\nu},\qquad\text{SU(2) :}\ \delta\mathbf F=g\,\boldsymbol\theta\wedge\mathbf F .
> $$

### IV-10 et IV-11 · Représentation adjointe et métrique

Adjointe : $(T_a)^k{}_j=i\,C^k{}_{aj}$, métrique $g_{ab}=\mathrm{Tr}(T_aT_b)=-C^n{}_{am}C^m{}_{bn}$.

> [!success]- L'adjointe représente l'algèbre (IV-10)
> Jacobi est vraie pour toutes matrices (voir Rb-7). Appliquée à $T_a,T_b,T_c$, avec $[T_a,[T_b,T_c]]=-C^m{}_{bc}C^n{}_{am}T_n$ :
> $$
> C^n{}_{am}C^m{}_{bc}+C^n{}_{cm}C^m{}_{ab}+C^n{}_{bm}C^m{}_{ca}=0.
> $$
> Alors, pour les matrices adjointes,
> $$
> [T_a,T_b]^n{}_c=-\big(C^n{}_{am}C^m{}_{bc}-C^n{}_{bm}C^m{}_{ac}\big)=-C^m{}_{ab}C^n{}_{mc}=iC^m{}_{ab}(T_m)^n{}_c .
> $$
> Et $\delta F^n=gC^n{}_{am}\theta^aF^m=-ig\theta^a(T_a)^n{}_mF^m$ : $F$ se transforme dans l'adjointe.

> [!success]- Métrique de SU(2) (IV-11)
> $C^c{}_{ab}=\epsilon_{abc}$, donc $g_{ab}=-\epsilon_{amn}\epsilon_{bnm}=\epsilon_{amn}\epsilon_{bmn}=2\delta_{ab}$ : $\kappa=2$.

Lagrangien de Yang–Mills : $\mathcal L=-\frac1{4\kappa}\mathrm{Tr}\,F_{\mu\nu}F^{\mu\nu}=-\tfrac14F^a_{\mu\nu}F^{a\,\mu\nu}$.

### IV-12 · Invariance de jauge

> [!success]- Démonstration
> $\mathrm{Tr}(RFR^{-1}RF R^{-1})=\mathrm{Tr}(RFFR^{-1})=\mathrm{Tr}(FF)$ par cyclicité. Développé, $\mathcal L$ contient des termes en $gW^3$ et $g^2W^4$ : les bosons de jauge non abéliens **interagissent entre eux**.

## Brisure spontanée de symétrie

Le lagrangien est invariant, l'état fondamental ne l'est pas. Pour $\phi=(\varphi_1+i\varphi_2)/\sqrt2$, $R^2=\varphi_1^2+\varphi_2^2$ :
$$
V=\frac\lambda4(R^2-v^2)^2,\qquad v^2=\mu^2/\lambda .
$$

![[mexicain.png]]

Vide : $\boldsymbol\varphi_0=(v,0)$. Excitations : $\boldsymbol\varphi=\boldsymbol\varphi_0+\mathbf h$.

### IV-13 et IV-14 · Le chapeau mexicain

> [!success]- Le vide est chargé (IV-13)
> $\phi\to e^{-iq\theta}\phi$ est la rotation d'angle $-q\theta$, soit $e^{-i\theta Q}$ avec $Q=q\begin{pmatrix}0&i\\-i&0\end{pmatrix}$. Alors $iQ\,(v,0)^t=(0,qv)^t\ne0$ : le générateur est brisé, et $iQ\boldsymbol\varphi_0$ pointe le long de la vallée.

> [!success]- Spectre (IV-14)
> $R^2-v^2=2vh_1+h^2$ (avec $h^2=h_1^2+h_2^2$), donc
> $$
> \mathcal L=\tfrac12(\partial h_1)^2+\tfrac12(\partial h_2)^2-V,\qquad V=\mu^2h_1^2+\lambda v\,h_1h^2+\frac\lambda4(h^2)^2 .
> $$
> $m_1=\sqrt2\,\mu$ ; $h_2$ est de masse nulle : le boson de Goldstone.

### IV-15 à IV-17 · SO(n)

> [!success]- Matrice de masse (IV-15)
> $\partial_iR=\varphi_i/R$, d'où $\partial_iV=V'\varphi_i/R$ puis
> $$
> \partial_i\partial_jV=V''\,\frac{\varphi_i\varphi_j}{R^2}+\frac{V'}R\Big(\delta_{ij}-\frac{\varphi_i\varphi_j}{R^2}\Big).
> $$
> En $\varphi_0$, $V'(v)=0$ et $V''(v)=2\mu^2$ : $M_{ij}=2\mu^2\varphi^0_i\varphi^0_j/v^2$. Pour $\varphi^0=v\,\delta_{i1}$, seul $h_1$ est massif.

> [!success]- Symétrie résiduelle (IV-16)
> Les rotations entre axes $i,j\ne1$ laissent $\varphi_0$ fixe : SO(n−1) survit. Générateurs : $\frac{n(n-1)}2-\frac{(n-1)(n-2)}2=n-1$. C'est le nombre de Goldstones, et la dimension de la sphère des vides $S^{n-1}=\mathrm{SO}(n)/\mathrm{SO}(n-1)$.

> [!success]- Potentiel exact autour du vide (IV-17)
> $R^2-v^2=2\boldsymbol\varphi_0\cdot\mathbf h+\mathbf h^2$, donc
> $$
> V=\lambda(\boldsymbol\varphi_0\cdot\mathbf h)^2+\lambda(\boldsymbol\varphi_0\cdot\mathbf h)\,\mathbf h^2+\frac\lambda4(\mathbf h^2)^2,
> $$
> qui redonne IV-14 pour $\boldsymbol\varphi_0=(v,0)$.

### IV-18 et IV-19 · SU(2) vu comme sous-groupe de SO(4)

$$
H=\frac1{\sqrt2}\begin{pmatrix}\varphi_3+i\varphi_4\\\varphi_1+i\varphi_2\end{pmatrix},\qquad H^\dagger H=\tfrac12\boldsymbol\varphi^2,\qquad H_0=\frac1{\sqrt2}\begin{pmatrix}0\\v\end{pmatrix}.
$$

> [!success]- Les trois générateurs sont brisés (IV-18)
> $$
> \delta H_0=-\frac i2\boldsymbol\theta\cdot\boldsymbol\sigma\,H_0=\frac{v}{2\sqrt2}\begin{pmatrix}-\theta_y-i\theta_x\\i\theta_z\end{pmatrix},
> $$
> donc $\delta\varphi_1=0$, $\delta\varphi_2=\frac{\theta_z}2v$, $\delta\varphi_3=-\frac{\theta_y}2v$, $\delta\varphi_4=-\frac{\theta_x}2v$. Trois directions indépendantes : trois Goldstones $h_2,h_3,h_4$.

> [!success]- Matrices réelles (IV-19)
> En séparant parties réelle et imaginaire de $-\frac i2\theta\,\sigma_aH$, on obtient $\delta\boldsymbol\varphi=\frac\theta2M_a\boldsymbol\varphi$, soit $T_a=\frac i2M_a$ avec
> $$\begin{gathered}M_1=\begin{pmatrix}0&0&0&1\\0&0&-1&0\\0&1&0&0\\-1&0&0&0\end{pmatrix},\ M_2=\begin{pmatrix}0&0&1&0\\0&0&0&1\\-1&0&0&0\\0&-1&0&0\end{pmatrix},\\[4pt] M_3=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix}.\end{gathered}
> $$
> C'est la même action écrite en coordonnées réelles, donc $[T_a,T_b]=i\epsilon_{abc}T_c$ : une représentation réelle de dimension 4 de SU(2).

## Théorème de Goldstone

> [!abstract] Énoncé
> Si le vide $\phi_0$ brise $K$ générateurs indépendants, il y a $K$ bosons scalaires de masse nulle.

> [!success]- Démonstration générale
> On écrit $\phi$ en composantes réelles $\varphi\in\mathbb R^n$, le groupe agissant par $\delta\varphi=\theta^aA_a\varphi$.
> **Sous-algèbre préservant le vide.** $\mathcal A_0=\{X:A_X\varphi_0=0\}$ est un sous-espace, stable par commutateur : $[A_a,A_b]\varphi_0=0$.
> **Rang.** $f:X\mapsto A_X\varphi_0$ est linéaire de noyau $\mathcal A_0$, donc $\dim\mathrm{Im}f=D-d=K$.
> **Masse nulle.** L'invariance $V(e^{\theta A_X}\varphi)=V(\varphi)$ donne, pour tout $\varphi$, $\partial_iV\,(A_X\varphi)_i=0$. On dérive par rapport à $\varphi_j$ et on évalue en $\varphi_0$, où $\partial V=0$ :
> $$
> M_{ji}\,(A_X\varphi_0)_i=0,\qquad M_{ij}=\partial_i\partial_jV(\varphi_0).
> $$
> Les $K$ vecteurs indépendants de $\mathrm{Im}f$ sont dans le noyau de la matrice de masse.

## Le mécanisme de Higgs

$$
\mathcal L=(D_\mu\phi)^\dagger(D^\mu\phi)-V-\tfrac14F_{\mu\nu}F^{\mu\nu},\qquad D_\mu=\partial_\mu+iqA_\mu .
$$

### IV-20 · Terme cinétique, jauge quelconque

> [!success]- Démonstration
> Avec $\phi=(v+h_1+ih_2)/\sqrt2$ :
> $$
> D_\mu\phi=\frac1{\sqrt2}\Big[(\partial_\mu h_1-qA_\mu h_2)+i\big(\partial_\mu h_2+qA_\mu(v+h_1)\big)\Big].
> $$
> Le module carré vaut
> $$
> \tfrac12(\partial\mathbf h)^2+q(v+h_1)A\cdot\partial h_2-qh_2\,A\cdot\partial h_1+\tfrac12q^2A^2\big(v^2+2vh_1+\mathbf h^2\big).
> $$
> On lit $m_\gamma=qv$.

### IV-21 et IV-22 · Jauge unitaire

On choisit en chaque point $\theta=\alpha/q$, où $\alpha$ est la phase de $\phi$ : $\phi=(v+h)/\sqrt2$.

> [!success]- Terme cinétique (IV-21)
> $h_2=0$ dans IV-20 :
> $$
> |D\phi|^2=\tfrac12(\partial h)^2+\tfrac12q^2(v+h)^2A_\mu A^\mu .
> $$

> [!success]- Lagrangien complet (IV-22)
> $V=\frac\lambda4(2vh+h^2)^2=\lambda v^2h^2+\lambda vh^3+\frac\lambda4h^4$, avec $\lambda v^2=\mu^2$ :
> $$
> \begin{aligned}\mathcal L={}&\tfrac12(\partial h)^2-\tfrac12(\sqrt2\mu)^2h^2-\tfrac14F^2+\tfrac12(qv)^2A^2\\&+q^2vh\,A^2+\tfrac12q^2h^2A^2-\lambda vh^3-\frac\lambda4h^4 .\end{aligned}
> $$
> Degrés de liberté : $2+2$ avant, $1+3$ après. Le photon a « avalé » le Goldstone.

### IV-23 · La jauge unitaire de SU(2) existe

> [!success]- Démonstration
> On cherche $R=\begin{pmatrix}a^*&b\\-b^*&a\end{pmatrix}\in$ SU(2) avec $H=RH_0$, $H_0=(0,R_h)^t/\sqrt2$, $R_h=v+h=\sqrt{\boldsymbol\varphi^2}$. Cela donne $\varphi_3+i\varphi_4=bR_h$ et $\varphi_1+i\varphi_2=aR_h$. Avec $a=\cos\frac\theta2e^{i\alpha}$, $b=\sin\frac\theta2e^{i\beta}$ :
> $$
> \begin{gathered}e^{i\alpha}=\frac{\varphi_1+i\varphi_2}{\sqrt{\varphi_1^2+\varphi_2^2}},\\[4pt]e^{i\beta}=\frac{\varphi_3+i\varphi_4}{\sqrt{\varphi_3^2+\varphi_4^2}},\\[4pt]\cos\frac\theta2=\frac{\sqrt{\varphi_1^2+\varphi_2^2}}{R_h},\\[4pt]\sin\frac\theta2=\frac{\sqrt{\varphi_3^2+\varphi_4^2}}{R_h}.\end{gathered}
> $$
> La jauge $R^{-1}$ ramène donc $H$ à $(0,v+h)^t/\sqrt2$ partout (une phase est arbitraire là où son module est nul).

### IV-24 · Masse des bosons de SU(2)

> [!success]- Démonstration
> $$
> D_\mu H=\Big(\partial_\mu+\frac{ig}2\mathbf W_\mu\cdot\boldsymbol\sigma\Big)H=\frac1{\sqrt2}\begin{pmatrix}\frac{ig}2(W^1_\mu-iW^2_\mu)(v+h)\\\partial_\mu h-\frac{ig}2W^3_\mu(v+h)\end{pmatrix}.
> $$
> Le module carré vaut
> $$
> |DH|^2=\tfrac12(\partial h)^2+\frac{g^2}8(v+h)^2\,\mathbf W_\mu\cdot\mathbf W^\mu .
> $$
> Le terme $\tfrac12m_W^2\mathbf W^2$ donne pour les trois bosons $m_W=gv/2$.

## Le modèle de Weinberg–Salam

> [!info] Complément
> Le polycopié fourni s'arrête aux titres de cette section ; ce qui suit la complète.

Groupe $SU(2)_L\times U(1)_Y$, charge $Q=T_3+Y/2$, $D_\mu=\partial_\mu+igW^a_\mu T_a+ig'\frac Y2B_\mu$. Fermions : $L=(\nu_L,e_L)$ avec $Y=-1$, $e_R$ avec $Y=-2$ ; $Q_L=(u_L,d_L)$ avec $Y=\frac13$, $u_R$ avec $Y=\frac43$, $d_R$ avec $Y=-\frac23$. Higgs : doublet avec $Y=1$.

$$
\mathcal L=-\tfrac14\mathbf W^2-\tfrac14B^2+\sum_f\bar f\,i\cancel D f+|DH|^2-V(H)-\big(y_e\,\bar LHe_R+\dots+\text{h.c.}\big).
$$

> [!success]- Brisure et mélange
> Sur $H_0$ :
> $$
> |DH_0|^2=\frac{g^2v^2}4W^+_\mu W^{-\mu}+\frac{v^2}8\big(gW^3-g'B\big)^2,\qquad W^\pm=\frac{W^1\mp iW^2}{\sqrt2}.
> $$
> Avec $\tan\theta_W=g'/g$, $Z=c_WW^3-s_WB$ et $A=s_WW^3+c_WB$ :
> $$
> m_W=\frac{gv}2,\qquad m_Z=\frac{v}{2}\sqrt{g^2+g'^2}=\frac{m_W}{c_W},\qquad m_A=0 .
> $$
> $Q=T_3+Y/2$ annule $H_0$ : $U(1)_{\rm em}$ survit.

> [!success]- Couplages des fermions
> En remplaçant $W^3,B$ par $A,Z$, le coefficient de $A$ est $g\,s_W(T_3+Y/2)$, d'où $e=gs_W=g'c_W$ :
> $$
> \mathcal L_{\rm int}=-eQ\,\bar f\cancel Af-\frac{g}{c_W}\bar f\gamma^\mu\big(T_3P_L-Qs_W^2\big)fZ_\mu-\frac g{\sqrt2}\big(\bar\nu_L\cancel W^+e_L+\text{h.c.}\big).
> $$
> Yukawa : $\bar LHe_R\to\frac{v+h}{\sqrt2}\bar e_Le_R$, donc $m_e=y_ev/\sqrt2$ et un couplage au Higgs $\propto m/v$.

> [!success]- Constante de Fermi
> À basse énergie, l'échange d'un $W$ donne $G_F/\sqrt2=g^2/8m_W^2=1/2v^2$, soit $v=(\sqrt2G_F)^{-1/2}\simeq246$ GeV. Avec $m_W\simeq80{,}36$ et $m_Z\simeq91{,}19$ GeV : $\sin^2\theta_W=1-m_W^2/m_Z^2\simeq0{,}223$.

