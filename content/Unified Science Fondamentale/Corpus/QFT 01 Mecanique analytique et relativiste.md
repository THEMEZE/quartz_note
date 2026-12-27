---
title: "QFT 01 : Mécanique analytique et relativiste"
tags: [qft, lagrange, hamilton, liouville, poisson, ostrogradsky, relativité, lorentz, jauge]
---

# Mécanique analytique et particule relativiste

> [!abstract] En bref
> Euler–Lagrange (point critique de l'action), Legendre $\to$ Hamilton, Liouville (volume de phase conservé), crochet de Poisson $\to$ règle de quantification $[\hat A,\hat B]=i\hbar\widehat{\{A,B\}}$.
> Extensions utiles à la QFT : champs, dérivées d'ordre supérieur (Ostrogradsky : hamiltonien non borné), forme de Cartan.
> Particule relativiste $L=-m\sqrt{1-v^2}$, couplage minimal $P^\mu\to P^\mu+qA^\mu$, force de Lorentz, invariance de jauge $U(1)$.
> Conventions : $c=\hbar=1$ (sauf mention), $\eta=\mathrm{diag}(+,-,-,-)$, crochet **standard** $\{A,B\}=\sum_i(\partial_{q_i}A\,\partial_{p_i}B-\partial_{p_i}A\,\partial_{q_i}B)$. Suite : [[QFT 02 Oscillateur et phonons]]. Géométrie de Minkowski : [[Maths 07 Relativite et geometrie]].

## 1. Euler–Lagrange

Système à $r$ degrés de liberté $q\in\mathbb R^r$, $L=T-V$, $S[q]=\int_{t_1}^{t_2}L(q,\dot q,t)\,dt$.

> [!note] Théorème (première variation)
> $L\in C^2$, $\eta\in C^2$, $\eta(t_1)=\eta(t_2)=0$ :
> $$\frac{d}{d\varepsilon}S[q+\varepsilon\eta]\Big|_0=\sum_i\int\eta_i\Big(\frac{\partial L}{\partial q_i}-\frac{d}{dt}\frac{\partial L}{\partial\dot q_i}\Big)dt .$$
> Donc $q$ critique $\iff$ $\frac{d}{dt}\frac{\partial L}{\partial\dot q_i}=\frac{\partial L}{\partial q_i}$.

*Preuve* : dériver sous $\int$, intégrer par parties (crochet $[\partial_{\dot q}L\,\eta]$ nul), lemme fondamental du calcul des variations (mollifieur).

**Champs.** $S[\phi]=\int d^4x\,\mathcal L(\phi,\partial_\mu\phi,x)$, $\delta\phi$ à support compact :
$\ \partial_\mu\frac{\partial\mathcal L}{\partial(\partial_\mu\phi)}-\frac{\partial\mathcal L}{\partial\phi}=0.$ Avec dérivées d'ordre $N$ :
$$\sum_{k=0}^N(-1)^k\partial_{\mu_1}\cdots\partial_{\mu_k}\Big[\frac{\partial\mathcal L}{\partial(\partial_{\mu_1}\cdots\partial_{\mu_k}\phi)}\Big]=0\quad(k\text{ IPP successives}).$$
Exemple : $\mathcal L=\frac12(\Box\phi)^2\Rightarrow\Box^2\phi=0$.

> [!info]- Modes normaux (cas $r<\infty$ du problème des phonons)
> $L=\frac12\dot q^{\top}T\dot q-\frac12q^{\top}Vq$, $T,V$ symétriques définies positives. Alors il existe $(e_a)$ avec $e_a^\top Te_b=\delta_{ab}$, $e_a^\top Ve_b=\omega_a^2\delta_{ab}$ et $q(t)=\sum_a(A_a\cos\omega_at+B_a\sin\omega_at)e_a$.
> *Preuve* : $S=T^{-1/2}VT^{-1/2}$ symétrique définie positive, $Su_a=\omega_a^2u_a$ orthonormée, $e_a=T^{-1/2}u_a$ ; les amplitudes $c_a=e_a^\top Tq$ vérifient $\ddot c_a=-\omega_a^2c_a$.
> Exemple (deux masses couplées) : $m_1\ddot x_1=-k_1x_1+k_0(x_2-x_1)$, $m_2\ddot x_2=-k_2x_2-k_0(x_2-x_1)$. Généralisation $r=\infty$ : [[QFT 02 Oscillateur et phonons]].

> [!info]- Oscillateur harmonique classique
> $m\ddot x=-kx$, $\omega=\sqrt{k/m}$ : $x=a\cos(\omega t+\varphi)$ avec $a\cos\varphi=x_0$, $a\sin\varphi=-v_0/\omega$ (soit $ae^{i\varphi}=x_0-iv_0/\omega$), $E=\frac12ka^2=\frac12m\omega^2a^2$ constante ($\dot E=m\dot x(\ddot x+\omega^2x)=0$, $a^2=x_0^2+v_0^2/\omega^2$).

### Ostrogradsky : pourquoi on évite les dérivées d'ordre supérieur

> [!note] Théorème (Ostrogradsky)
> $L(q,\dot q,\ddot q)\in C^3$, $\partial^2L/\partial\ddot q^2\ne0$. Avec $Q_1=q$, $Q_2=\dot q$, $P_2=\partial L/\partial\ddot q$, $P_1=\partial L/\partial\dot q-\frac{d}{dt}\partial L/\partial\ddot q$ :
> $$H=P_1Q_2+P_2A(Q_1,Q_2,P_2)-L(Q_1,Q_2,A),\qquad A:\ P_2=\partial L/\partial\ddot q\ \text{résolu en }\ddot q,$$
> et Hamilton pour $(Q,P)$ $\iff$ Euler–Lagrange d'ordre 4. $H$ est **affine en $P_1$**, donc non borné inférieurement.

*Schéma* : $\dot Q_2=\partial_{P_2}H=A=\ddot q$ (car $\partial_{P_2}[P_2A-L]=A$), $\dot P_1=-\partial_{Q_1}H=\partial_qL$, $\dot P_2=-\partial_{Q_2}H=\partial_{\dot q}L-P_1$ ; éliminer $P$ redonne $\partial_qL-\frac{d}{dt}\partial_{\dot q}L+\frac{d^2}{dt^2}\partial_{\ddot q}L=0$. Conséquence : théories effectives (gravité...) à traiter perturbativement, pas comme théories fondamentales stables.

## 2. Hamilton, Liouville, Poisson

Si $\partial^2L/\partial\dot q\partial\dot q>0$ et $L$ coercive en $\dot q$, $p=\partial L/\partial\dot q$ est un difféomorphisme et $H=\sum p_i\dot q_i-L$ est la transformée de Legendre convexe.

> [!note] Équations de Hamilton
> $\dot q_i=\partial_{p_i}H$, $\dot p_i=-\partial_{q_i}H$, $\partial_tH=-\partial_tL$ $\iff$ Euler–Lagrange.
> *Preuve* : $dH=\sum(\dot q_i\,dp_i-\dot p_i\,dq_i)-\partial_tL\,dt$ en utilisant $\partial_{q_i}L=\dot p_i$ ; identifier les coefficients.
> Variationnellement : $S=\int(p\dot q-H)dt$ varié indépendamment en $q$ ($\delta q|_{t_{1,2}}=0$) et $p$ redonne les mêmes équations.

> [!note] Théorème de Liouville
> $X_H=(\partial_pH,-\partial_qH)$ ($C^1$, complet) : $\nabla\!\cdot X_H=0$ et $\det D\Phi_t\equiv1$ : le flot conserve $d^rq\,d^rp$.
> *Preuve* : Schwarz ($\partial_q\partial_pH-\partial_p\partial_qH=0$), puis formule de Liouville $\frac{d}{dt}\det D\Phi_t=\mathrm{tr}(DX_H)\det D\Phi_t$.
> Corollaire (Poincaré) : si $\mathrm{vol}\{H\le E\}<\infty$, presque tout point revient arbitrairement près de sa position initiale (théorème cité, non revu ici).

**Crochet de Poisson** $\{A,B\}=\sum_i(\partial_{q_i}A\,\partial_{p_i}B-\partial_{p_i}A\,\partial_{q_i}B)$, $\{q_i,p_j\}=\delta_{ij}$ : bilinéaire, antisymétrique, Leibniz, Jacobi. Évolution : $\dot A=\{A,H\}+\partial_tA$.

**Pont quantique.** Heisenberg : $\dot A=\frac i\hbar[H,A]+\partial_tA$ ; par comparaison $\{A,H\}\leftrightarrow\frac1{i\hbar}[A,H]$, d'où
$$[\hat A,\hat B]=i\hbar\,\widehat{\{A,B\}},\qquad[\hat Q_i,\hat P_j]=i\hbar\,\delta_{ij}.$$
Groenewold–van Hove : impossible pour tous les polynômes ; vrai (quantification de Weyl) pour les degrés $\le2$, ce qui suffit pour les hamiltoniens quadratiques de ce cours (oscillateurs, champs libres, [[QFT 03 Ligne continue et champ scalaire]]).

> [!warning]- Correction : convention de signe du crochet (manuscrit et cours S)
> **Source** : le manuscrit et le cours S écrivent $\{H,A\}_S=\sum(\partial_pH\,\partial_qA-\partial_pA\,\partial_qH)$, $\dot A=\{H,A\}_S$, puis « $[Q_i,P_j]=i\hbar\{q_i,p_j\}=i\hbar\delta_{ij}$ ».
> **Problème** : $\{H,A\}_S$ est le crochet standard $\{A,H\}$ ; avec cette convention $\{q_i,p_j\}_S=-\delta_{ij}$ (calcul : $\partial_pq\,\partial_qp-\partial_pp\,\partial_qq=-1$), donc la règle écrite donnerait $[Q,P]=-i\hbar$.
> **Correct** : la règle de S, $[H,A]=-i\hbar\{H,A\}_S$, est juste ; elle équivaut à $[\hat A,\hat B]=i\hbar\widehat{\{A,B\}}$ avec le crochet standard. Utilisé ici partout.

> [!info]- Complément : forme de Cartan (Piron)
> Sur $\mathbb R^{2r+1}\ni(p,q,t)$, $\omega=p\,dq-H\,dt$. Alors $d\omega=(dp+\partial_qH\,dt)\wedge(dq-\partial_pH\,dt)$, et pour une courbe $\sigma$ de tangente $\xi=(\dot p,\dot q,1)$ :
> $$d\omega(Y,\xi)=0\ \forall Y\iff\dot p=-\partial_qH,\ \dot q=\partial_pH .$$
> L'action $\int_\sigma\omega$ est alors stationnaire à extrémités fixes (Stokes : $\int_{\sigma+Y}\omega-\int_\sigma\omega=\int_S d\omega$). Noether : si $\mathcal L_\xi\omega=0$, $\mathcal L_\xi=\iota_\xi d+d\iota_\xi$ donne $d(\sigma^*\iota_\xi\omega)=0$, soit $\partial_\mu J^\mu=0$ (démonstration en coordonnées : [[QFT 03 Ligne continue et champ scalaire]]).

## 3. Particule libre relativiste

$ds^2=d\tau^2=\eta_{\mu\nu}dx^\mu dx^\nu=dt^2-d\vec x^2$, $U^\mu=\gamma(1,\vec v)$, $\gamma=(1-v^2)^{-1/2}$, $d/d\tau=\gamma\,d/dt$.

> [!note] Deux lagrangiens équivalents
> (i) $S=-m\int\sqrt{\eta_{\mu\nu}\dot x^\mu\dot x^\nu}\,d\sigma$ (invariant de reparamétrisation) a les mêmes extrémales, paramétrées par la longueur d'arc, que $\frac m2\int\eta_{\mu\nu}\dot x^\mu\dot x^\nu d\tau$ sous la contrainte $\dot x^2=1$ : $dP_\mu/d\tau=0$, $P^\mu=mU^\mu$.
> (ii) Paramétré par $t$ : $L=-m\sqrt{1-v^2}$, $\vec p=\gamma m\vec v$, $H=\gamma m=\sqrt{m^2+\vec p^2}$, $p^\mu p_\mu=m^2$.

*Calcul* : $H=\vec p\cdot\vec v-L=\gamma mv^2+m/\gamma=\gamma m$ ; $H^2-\vec p^2=m^2\gamma^2(1-v^2)=m^2$.

## 4. Couplage électromagnétique

Potentiel $A^\mu=(\Phi,\vec A)$, $A_\mu=(\Phi,-\vec A)$, $F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu$, $\vec E=-\nabla\Phi-\partial_t\vec A$, $\vec B=\nabla\times\vec A$.

> [!note] Force de Lorentz
> Avec $L=\frac m2U_\mu U^\mu+qU_\mu A^\mu$ : $\Pi_\mu=mU_\mu+qA_\mu=P_\mu+qA_\mu$ (substitution minimale) et
> $$\frac{dP_\mu}{d\tau}=qU^\alpha F_{\mu\alpha},\qquad F_{0i}=E^i,\ F_{ij}=-\epsilon_{ijk}B^k,\qquad\frac{d\varepsilon}{dt}=q\vec E\cdot\vec v,\quad\frac{d\vec p}{dt}=q(\vec E+\vec v\times\vec B).$$

*Preuve* : $\frac{d}{d\tau}(P_\mu+qA_\mu)=qU^\alpha\partial_\mu A_\alpha$ et $\frac{dA_\mu}{d\tau}=U^\alpha\partial_\alpha A_\mu$. Composantes : $F_{0i}=\partial_tA_i-\partial_iA_0=-\partial_tA^i-\partial_i\Phi=E^i$ ; $\mu=0$ : $\dot P_0=qU^iF_{0i}=q\gamma\vec v\cdot\vec E$ ; $\mu=j$ : $\dot P_j=qU^0F_{j0}+qU^iF_{ji}=-q\gamma(\vec E+\vec v\times\vec B)^j$ et $P_j=-p^j$.

> [!note] Hamiltonien d'une charge
> $L_t=-m\sqrt{1-v^2}-q\Phi+q\vec v\cdot\vec A$, $\vec\Pi=\gamma m\vec v+q\vec A$, $H=\sqrt{m^2+(\vec\Pi-q\vec A)^2}+q\Phi$.
> *Preuve* : $H=\vec\Pi\cdot\vec v-L_t=\gamma mv^2+m/\gamma+q\Phi=\gamma m+q\Phi$.

**Jauge $U(1)$.** $A_\mu\to A_\mu+\partial_\mu\Lambda$ change l'action de $q[\Lambda]_{\rm bord}$ : équations et $F_{\mu\nu}$ inchangés ; $\Pi_\mu\to\Pi_\mu+q\partial_\mu\Lambda$ mais $P_\mu$ invariant.
Quantique ($P_\mu\leftrightarrow i\partial_\mu$) : $P_\mu=\Pi_\mu-qA_\mu\ \leadsto\ i\partial_\mu-qA_\mu=i\,D_\mu$ avec
$$D_\mu=\partial_\mu+iqA_\mu,\qquad\psi\to e^{-iq\Lambda}\psi\ \Rightarrow\ D'_\mu\psi'=e^{-iq\Lambda}D_\mu\psi .$$
Suite : [[QFT 03 Ligne continue et champ scalaire]] (champ chargé), [[QFT 05 Electromagnetisme et photons]], [[QFT 08 Jauge Higgs et Weinberg-Salam]].

> [!warning]- Correction : $D_\mu=\partial_\mu+qA_\mu$ (manuscrit) et signe du couplage
> **(a) Facteur $i$.** Le manuscrit et S écrivent $D_\mu=\partial_\mu+qA_\mu$ (sans $i$). En théorie quantique, $D_\mu=\partial_\mu+iqA_\mu$ : le $i$ vient de $P_\mu\leftrightarrow i\partial_\mu$. Vérification : $(\partial+iqA+iq\partial\Lambda)(e^{-iq\Lambda}\psi)=e^{-iq\Lambda}(\partial+iqA)\psi$ ; sans $i$ la covariance de jauge est fausse (le facteur $e^{-iq\Lambda}$ est une phase).
> **(b) Signe dans la source corrigée.** Le texte de la source écrit « $-i\partial_\mu\to-i\partial_\mu-qA_\mu$ » puis $D_\mu=\partial_\mu+iqA_\mu$ : incohérent, car $-i(\partial_\mu-iqA_\mu)$ donnerait $D=\partial-iqA$. Avec $P_\mu=+i\partial_\mu$ (signature $+---$, $P_i=-p^i=i\partial_i$), la bonne substitution est $i\partial_\mu\to i\partial_\mu-qA_\mu$.
> **(c) Signes relatifs des deux lagrangiens.** Le lagrangien quadratique $\frac m2U^2+qU\!\cdot\!A$ et le lagrangien en temps $t$ $-m\sqrt{1-v^2}-q\Phi+q\vec v\cdot\vec A$ s'écrivent $-m\,d\tau-qA_\mu dx^\mu$ pour le second (car $A_\mu dx^\mu=\Phi\,dt-\vec A\cdot d\vec x$), et correspondent à $\frac m2U^2+qU\!\cdot\!A$ à un **signe global opposé** ; le terme « forme de couplage $+q\int A_\mu dx^\mu$ » de la source n'est donc cohérent qu'avec $+\frac m2U^2$, pas avec $-m\sqrt{\cdot}$. Les deux donnent la même force de Lorentz (vérifié à la main pour $\mu=j$ avec $\Phi$ statique : $d\vec p/d\tau=-q\gamma\nabla\Phi$), mais il faut ne pas mélanger.
> **(d)** Le manuscrit garde $c$ explicite ($F_{0i}=E_i/c$, $A^0=\Phi/c$) ; ici $c=1$, la conversion est $x^0=ct$.

## Voir aussi

- [[QFT 02 Oscillateur et phonons]] : quantification canonique appliquée à un oscillateur puis à une chaîne.
- [[QFT 03 Ligne continue et champ scalaire]] : champs, Noether, tenseur énergie-impulsion.
- [[QFT 05 Electromagnetisme et photons]] : $F_{\mu\nu}$ comme champ dynamique.
- [[Maths 07 Relativite et geometrie]], [[Maths 05 Fourier et mecanique quantique]] (Heisenberg, $[X,P]$).
- [[00 Index]]

> [!warning]- Erreurs corrigées dans les sources
> 1. **Signe du crochet de Poisson** et de la règle $[Q,P]=i\hbar\{q,p\}$ (manuscrit §1, S rév. 1) : convention standard adoptée (errata n°1, vérifié par calcul).
> 2. **$D_\mu=\partial_\mu+qA_\mu$** sans $i$ (errata n°2) et **incohérence de signe** « $-i\partial_\mu\to-i\partial_\mu-qA_\mu$ » dans la source corrigée (non listée dans l'errata).
> 3. **Cohérence des signes de couplage** entre les deux lagrangiens (point (c) ci-dessus), non listée dans l'errata.
> 4. Manuscrit avec $c$ explicite : unifié à $c=1$ (errata n°3).
> 5. Le principe de Poincaré (récurrence) et Groenewold–van Hove sont cités sans preuve (non vérifié).
> Vérifié à la main : Hamilton/Ostrogradsky (éliminations), composantes de $F_{\mu\nu}$, $H=\gamma m+q\Phi$, covariance de $D_\mu$.
