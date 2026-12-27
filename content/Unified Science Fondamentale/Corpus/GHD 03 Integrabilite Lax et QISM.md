---
title: GHD 03 Integrabilite Lax et QISM
tags: [GHD, integrabilite, Lax, QISM, Yang-Baxter, NLS, Bethe-algebrique]
---

# GHD 03 — Intégrabilité : paires de Lax, QISM, Bethe algébrique

> [!abstract] En bref
> - Deux énoncés d'isospectralité : Lax matriciel $L_t=[M,L]$, et **courbure nulle** $U_t-V_x+[U,V]=0$ $\Rightarrow$ $\operatorname{tr}T(\lambda)$ (monodromie) conservée.
> - La **NLS défocalisante** est la courbure nulle de $U=-\frac{i\lambda}2\sigma_z+\sqrt cQ$ : sa limite classique de LL est GP ([[GHD 01 Quantification et champ moyen]]). Vérifié symboliquement.
> - À couplage faible, la diffusion inverse = **transformée de Fourier non linéaire** (ordre de Born).
> - **RTT** $\Rightarrow$ $[\tau(\lambda),\tau(\mu)]=0$ ; ABA complète pour la chaîne **XXX** (équations de Bethe, vérifiées numériquement).
> - **Attention** : XXX n'est *pas* LL (même structure de Bethe, autre modèle). LL : Lax quantique de NLS (Izergin–Korepin), norme de Gaudin–Korepin $\propto\det G$.

## 1. Isospectralité

**Prop. (D, Lax matriciel).** Si $L_t=[M,L]$ et $U_t=MU$, $U(0)=\mathrm{Id}$, alors $L(t)=U(t)L(0)U(t)^{-1}$ : spectre et $\operatorname{tr}L^k$ constants. (*Preuve* : $\frac d{dt}(U^{-1}LU)=U^{-1}(L_t-[M,L])U=0$.)

**Prop. (D, courbure nulle et monodromie).** Soit $\Phi_x=U\Phi$, $\Phi_t=V\Phi$ avec $U,V$ $L$-périodiques en $x$. Compatibilité $\Phi_{xt}=\Phi_{tx}\iff U_t-V_x+[U,V]=0$. Alors $T(\lambda,t)=\Phi(L,t)\Phi(0,t)^{-1}$ vérifie $T_t=[V(0),T]$ : $\operatorname{tr}T(\lambda)$ est indépendante de $t$ et engendre les intégrales premières.
*Preuve* : $T_t=V(L)T-TV(0)=[V(0),T]$ car $V(L)=V(0)$ ; trace d'un commutateur nulle.

## 2. Paire de Lax de la NLS défocalisante

**Théorème (D+N).** Avec $Q=\begin{pmatrix}0&q\\r&0\end{pmatrix}$, $U=-\frac{i\lambda}2\sigma_z+\sqrt c\,Q$,
$$V=-\frac{i\lambda^2}4\sigma_z+\frac{\lambda\sqrt c}2Q+W,\qquad W=\begin{pmatrix}-\frac{ic}2qr&\frac{i\sqrt c}2q_x\\-\frac{i\sqrt c}2r_x&\frac{ic}2qr\end{pmatrix},$$
la condition $U_t-V_x+[U,V]=0$ équivaut à
$$iq_t=-\tfrac12q_{xx}+c\,q^2r,\qquad-ir_t=-\tfrac12r_{xx}+c\,r^2q,$$
qui pour $r=\bar q$ est GP, $i\Psi_t=-\frac12\Psi''+c|\Psi|^2\Psi$.

**Vérification indépendante (N).** Les quatre entrées de $U_t-V_x+[U,V]$, après substitution des deux équations, s'annulent identiquement (sympy, recalculé ici).

> [!success]- Preuve : tri par puissances de $\lambda$
> On utilise $[\sigma_z,Q]=2\sigma_zQ$ ($Q$ hors-diagonale).
> - **Ordre $\lambda^2$** : $[-\frac{i\lambda}2\sigma_z,\frac{\lambda\sqrt c}2Q]+[\sqrt cQ,-\frac{i\lambda^2}4\sigma_z]=-\frac{i\lambda^2\sqrt c}2\sigma_zQ+\frac{i\lambda^2\sqrt c}2\sigma_zQ=0$.
> - **Ordre $\lambda^1$** : $[-\frac{i\lambda}2\sigma_z,W]=-i\lambda\sigma_zW_{\rm off}=\frac{\lambda\sqrt c}2\begin{pmatrix}0&q_x\\r_x&0\end{pmatrix}$ compense $-\frac{\lambda\sqrt c}2Q_x$ de $-V_x$.
> - **Ordre $\lambda^0$** : $\sqrt cQ_t-W_x+\sqrt c[Q,W]=0$, avec $[Q,W]=\begin{pmatrix}qW_{21}-W_{12}r&-2W_{11}q\\2W_{11}r&rW_{12}-W_{21}q\end{pmatrix}$. L'entrée $(1,2)$ donne $\sqrt cq_t-\frac{i\sqrt c}2q_{xx}+ic^{3/2}q^2r=0$, soit $iq_t=-\frac12q_{xx}+cq^2r$ ; l'entrée $(2,1)$ la seconde ; les diagonales : $\frac{ic}2(qr)_x-\frac{ic}2(qr)_x=0$.

> [!info]- Construction de $V$ (annexe G.1 de l'article)
> Poser $V=\lambda^2\alpha\sigma_z+\lambda V_1+V_0$, $V_1$ hors-diagonale, $V_0=\begin{pmatrix}a_0&b_0\\c_0&-a_0\end{pmatrix}$ et lire la composante $(1,2)$ à chaque ordre : $b_1=2i\alpha\kappa q$, $c_1=2i\alpha\kappa r$ ($\kappa=\sqrt c$) ; $b_0=-2\alpha\kappa q_x$, $c_0=2\alpha\kappa r_x$ ; $\partial_xa_0=\kappa(c_0q-b_0r)=2\alpha c(qr)_x$ donc $a_0=2\alpha c\,qr$ ; enfin $q_t=-2\alpha q_{xx}+4\alpha c\,q^2r$. Le choix $\alpha=-\frac i4$ donne exactement $V$ ci-dessus et $iq_t=-\frac12q_{xx}+cq^2r$. (Recoupé : mêmes coefficients.)

**Diffusion inverse à l'ordre de Born (D).** Pour $q\to0$, $\Phi_0=e^{-i\lambda x\sigma_z/2}$, $\Phi=\Phi_0\Psi$, $\Psi'=\sqrt c\begin{pmatrix}0&qe^{i\lambda x}\\re^{-i\lambda x}&0\end{pmatrix}\Psi$. Au premier ordre l'entrée hors-diagonale de $\Psi(L)$ est
$$b(\lambda)=\sqrt c\int_0^Lq(y)e^{i\lambda y}dy=\sqrt c\,\hat q(-\lambda).$$
La diffusion inverse est une **transformée de Fourier non linéaire** ; l'analogue classique de la conservation des $a_k^\dagger a_k$ est celle de $|b(\lambda)|^2$ et des autres éléments de monodromie (**A**, cf. [[Maths 06 Fourier ponts vers Bethe]], [[Maths 05 Fourier et mecanique quantique]]).

## 3. Yang–Baxter et relation RTT

**Prop. (E+D).** Soit $R_{ab}(\lambda-\mu)$ vérifiant Yang–Baxter et $L_{aj}$ tels que $R_{ab}(\lambda-\mu)L_{aj}(\lambda)L_{bj}(\mu)=L_{bj}(\mu)L_{aj}(\lambda)R_{ab}(\lambda-\mu)$. Pour $T_a(\lambda)=L_{aN}(\lambda)\cdots L_{a1}(\lambda)$ :
$$R_{ab}(\lambda-\mu)T_a(\lambda)T_b(\mu)=T_b(\mu)T_a(\lambda)R_{ab}(\lambda-\mu)\quad(\text{RTT}),$$
et, si $R(\lambda-\mu)$ est inversible, $\tau(\lambda)=\operatorname{tr}_aT_a(\lambda)$ vérifie $[\tau(\lambda),\tau(\mu)]=0$.
*Preuve.* RTT par récurrence sur $N$ (on fait traverser $R_{ab}$ site par site). Puis $\tau(\lambda)\tau(\mu)=\operatorname{tr}_{ab}T_aT_b=\operatorname{tr}_{ab}R_{ab}^{-1}T_bT_aR_{ab}=\operatorname{tr}_{ab}T_bT_a=\tau(\mu)\tau(\lambda)$ (cyclicité de la trace sur $a\otimes b$ ; $R_{ab}$ n'agit pas sur l'espace physique).

Les coefficients de $\ln\tau$ donnent $\sim N$ charges en involution. C'est le mécanisme qui rend les équations de Bethe cohérentes et qui, à la limite thermodynamique, produit le continuum de charges $Q[f]$ de la GHD ([[GHD 04 TBA GGE et susceptibilites]], [[GHD 06 Hydrodynamique generalisee]]).

## 4. Bethe algébrique : chaîne XXX-$\frac12$

$R(\lambda)=\lambda+iP$, $L_{aj}(\lambda)=\lambda+iP_{aj}$ ($P$ = permutation), $T_a=\begin{pmatrix}A&B\\C&D\end{pmatrix}$, $|0\rangle=|\uparrow\cdots\uparrow\rangle$.

**Prop. (E+N).**
1. $A(\lambda)|0\rangle=(\lambda+i)^N|0\rangle$, $D(\lambda)|0\rangle=\lambda^N|0\rangle$, $C|0\rangle=0$.
2. Pour $x=\lambda-\mu$ :
$$A(\lambda)B(\mu)=\frac{x-i}xB(\mu)A(\lambda)+\frac ixB(\lambda)A(\mu),\qquad D(\lambda)B(\mu)=\frac{x+i}xB(\mu)D(\lambda)-\frac ixB(\lambda)D(\mu).$$
3. $B(\lambda_1)\cdots B(\lambda_M)|0\rangle$ est propre de $\tau$ de valeur propre
$$\Lambda(\lambda)=(\lambda+i)^N\prod_k\frac{\lambda-\lambda_k-i}{\lambda-\lambda_k}+\lambda^N\prod_k\frac{\lambda-\lambda_k+i}{\lambda-\lambda_k}$$
ssi les termes « indésirables » s'annulent, i.e. $\Lambda$ **sans pôle** en $\lambda_k$ :
$$\Big(\frac{\lambda_k+i}{\lambda_k}\Big)^N=\prod_{l\ne k}\frac{\lambda_k-\lambda_l+i}{\lambda_k-\lambda_l-i}.$$
Pour $M=1$ : $\tau B(\mu)|0\rangle=\Lambda B(\mu)|0\rangle+\frac ix[(\mu+i)^N-\mu^N]B(\lambda)|0\rangle$, d'où $(\mu+i)^N=\mu^N$.

**Vérifications (N).** Relations d'échange (2) vérifiées numériquement pour $N=3$ ($\lambda=0{,}37+0{,}2i$, $\mu=-0{,}51+0{,}13i$) à $6\cdot10^{-16}$ (recalculé ici). Source : pour $N=4$, $M=0,1,2$, écart spectre exact de $\tau$ / $\Lambda$ $\le1{,}3\cdot10^{-15}$ et 65 solutions de Bethe pour $M=2$, toutes propres (non relancé).

> [!success]- Pourquoi « $\Lambda$ sans pôle » donne Bethe
> Résidus en $\lambda=\lambda_k$ : premier terme $-i(\lambda_k+i)^N\prod_{l\ne k}\frac{\lambda_k-\lambda_l-i}{\lambda_k-\lambda_l}$, second $+i\lambda_k^N\prod_{l\ne k}\frac{\lambda_k-\lambda_l+i}{\lambda_k-\lambda_l}$. Leur somme est nulle ssi $(\lambda_k+i)^N\prod_{l\ne k}(\lambda_k-\lambda_l-i)=\lambda_k^N\prod_{l\ne k}(\lambda_k-\lambda_l+i)$, c'est l'équation ci-dessus. Les **rapidités sont les pôles** de $\Lambda(\lambda)$ en $\lambda=\lambda_k$ (apparents) et non « zéros et pôles ».

> [!warning]- Correction : XXX n'est pas LL
> La thèse (011.tex l.3893 sqq.) présente la chaîne XXX comme exemple de QISM pour LL, parle de « rapidités = zéros et pôles » et d'un développement en $1/\lambda$ pour les charges locales. Corrections : (i) la chaîne XXX est un **autre** modèle ayant la même structure de Bethe (facteur $\frac{x+ic}{x-ic}$ avec $c=1$) ; (ii) les $\lambda_k$ sont des **pôles** de $\Lambda$ (annulation des résidus) ; (iii) pour LL il faut le Lax quantique du réseau NLS (Izergin–Korepin) dont la limite continue est $L(x,\lambda)=-\frac{i\lambda}2\sigma_z+\sqrt c\begin{pmatrix}0&\psi\\\psi^\dagger&0\end{pmatrix}$ ($\psi$ quantique ; régularisation d'ordre non reproduite ici), et qui redonne les équations de [[GHD 02 Ansatz de Bethe et limite thermodynamique]] avec $\lambda_j=\theta_j$.

## 5. Norme de Gaudin–Korepin

**(E)** $\|\Psi_\theta\|^2=\big(\text{produit explicite en }\theta_j-\theta_k,\ c\big)\times\det G$, $G$ la matrice de Gaudin de [[GHD 02 Ansatz de Bethe et limite thermodynamique]] (Korepin, CMP 86, 391 (1982)). Le préfacteur n'est pas redonné dans les sources (non relu : **non vérifié**). Interprétation : $\det G$ est le jacobien nombres quantiques $\leftrightarrow$ rapidités ; sa limite thermodynamique fait apparaître $\det(1-T\nu)$ ([[GHD 04 TBA GGE et susceptibilites]]).

## Voir aussi
- [[GHD 01 Quantification et champ moyen]] : NLS quantique, GP.
- [[GHD 02 Ansatz de Bethe et limite thermodynamique]] : les équations de Bethe que la QISM réobtient.
- [[GHD 04 TBA GGE et susceptibilites]] : charges $Q[f]$ et GGE.
- [[GHD 06 Hydrodynamique generalisee]] : structure hamiltonienne (Bonnemain–Caudrelier–Doyon).
- [[QFT 07 Matrice S et diffusion]], [[Maths 08 Groupes et algebres de Lie]] (Yang–Baxter, $\mathfrak{su}(2)$), [[Livre YM1 Champs de jauge et instantons]] (courbure nulle).

> [!warning]- Erreurs corrigées dans les sources
> 1. **XXX présenté comme LL** (errata n°10) : corrigé ci-dessus ; rapidités = pôles de $\Lambda$, Lax de LL = Lax quantique NLS.
> 2. **Born (prop. IST)** : la source appelle $b(\lambda)$ « l'entrée hors-diagonale de la matrice de monodromie ». Avec $\Psi(0)=\mathrm{Id}$, $T=\Phi_0(L)\Psi(L)$, donc $T_{12}=e^{-i\lambda L/2}\Psi(L)_{12}$ : $b$ est l'entrée de $\Psi(L)$, à la phase $e^{-i\lambda L/2}$ près. Formule de $b$ inchangée.
> 3. **Convention XXX incohérente** (annexe G.2) : « les termes voulus portent $f(x)=(x+i)/x$ » ; avec $R=\lambda+iP$ le facteur de $A(\lambda)B(\mu)$ est $\frac{x-i}x$ et celui de $D(\lambda)B(\mu)$ est $\frac{x+i}x$ (vérifié numériquement) ; la formule de la prop. est la bonne.
> 4. Lax NLS : aucun défaut ; $r=\bar q$ défocalisant car $c>0$ ($cq^2r=c|q|^2q$).
> 5. La « preuve » de la prop. ABA pour $M$ général est un schéma (Faddeev) ; ici seuls $M=1$ et le critère de pôles sont détaillés.
