---
title: QFT 06 Champ de Dirac
tags: [qft, dirac, fermions, clifford, spin-statistique]
---

# QFT 06 — Champ de Dirac

> [!abstract] En bref
> - Équation de Dirac $(i\slashed\partial-m)\psi=0$ : racine carrée de Klein–Gordon, algèbre de Clifford $\{\gamma^\mu,\gamma^\nu\}=2\eta^{\mu\nu}$, matrices $4\times4$ minimum.
> - Covariance par $S(\Lambda)=\exp(-\tfrac i4\omega_{\mu\nu}\sigma^{\mu\nu})$, courant conservé $j^\mu=\bar\psi\gamma^\mu\psi$.
> - Spineurs $u,v$ ; **quantification par anticommutateurs** (CAR, [[QFT 04 Espace de Fock CCR CAR]]) : seule voie donnant un hamiltonien borné inférieurement + antiparticules.
> - Propagateur $S_F$, limite non relativiste de Pauli ($g=2$).
> Tout a été revérifié numériquement (voir fin).

## 1. L'équation et l'algèbre de Clifford

On veut $(i\gamma^\mu\partial_\mu)^2=-\Box$, d'où $\{\gamma^\mu,\gamma^\nu\}=2\eta^{\mu\nu}\mathbf 1$. Représentation chirale :
$$\gamma^0=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad\gamma^i=\begin{pmatrix}0&\sigma^i\\-\sigma^i&0\end{pmatrix},\quad(\gamma^0)^\dagger=\gamma^0,\ (\gamma^i)^\dagger=-\gamma^i.$$
**Proposition.** Toute représentation matricielle a $d\ge4$ (et $d$ pair).

> [!success]- Preuve de $d\ge4$
> Pour $\mu\neq\nu$, $\gamma^\mu=-\gamma^\nu\gamma^\mu(\gamma^\nu)^{-1}$ donc $\operatorname{tr}\gamma^\mu=0$ ; $\operatorname{tr}(\gamma^\nu\gamma^\mu)=d\,\eta^{\mu\nu}$ ⇒ les 4 $\gamma^\mu$ sont linéairement indépendantes et de trace nulle. Pour $d=2$ les matrices de trace nulle forment un espace de dimension $3<4$ : impossible. $\gamma^0$ de trace nulle et de carré $1$ a autant de valeurs propres $\pm1$ ⇒ $d$ pair ⇒ $d\ge4$.

Forme hamiltonienne : $H=\vec\alpha\cdot\vec p+\beta m$, $\beta=\gamma^0$, $\vec\alpha=\gamma^0\vec\gamma$ ; $H^2=\vec p^2+m^2$, spectre $\pm E_p$ (branche négative : théorème de la section 3).

> [!info] Théorème (covariance et courant)
> (i) Pour $\Lambda=e^{\omega}$ propre ($\omega_{\mu\nu}=-\omega_{\nu\mu}$), $\sigma^{\mu\nu}=\tfrac i2[\gamma^\mu,\gamma^\nu]$, $S(\Lambda)=\exp(-\tfrac i4\omega_{\mu\nu}\sigma^{\mu\nu})$ vérifie $S^{-1}\gamma^\mu S=\Lambda^\mu{}_\nu\gamma^\nu$ ; l'équation est covariante pour $\psi'(x')=S\psi(x)$.
> (ii) $j^\mu=\bar\psi\gamma^\mu\psi$ ($\bar\psi=\psi^\dagger\gamma^0$) est un quadrivecteur conservé, $j^0=\psi^\dagger\psi\ge0$.

> [!success]- Preuve
> (i) $[\gamma^\mu,\sigma^{\alpha\beta}]=2i(\eta^{\mu\alpha}\gamma^\beta-\eta^{\mu\beta}\gamma^\alpha)$. À l'ordre 1 : $S^{-1}\gamma^\mu S=\gamma^\mu-\tfrac i4\omega_{\alpha\beta}[\gamma^\mu,\sigma^{\alpha\beta}]=\gamma^\mu+\omega^\mu{}_\beta\gamma^\beta$ ; le cas fini s'obtient en intégrant le long de $s\mapsto e^{s\omega}$ (même EDO linéaire). Puis $(i\gamma^\mu\partial'_\mu-m)S\psi=S(i\gamma^\nu\partial_\nu-m)\psi=0$.
> (ii) L'adjointe est $\bar\psi(i\gamma^\mu\overleftarrow\partial_\mu+m)=0$ ; $\partial_\mu j^\mu=im\bar\psi\psi-im\bar\psi\psi=0$. Covariance : $\gamma^0S^\dagger\gamma^0=S^{-1}$ donc $\bar\psi'=\bar\psi S^{-1}$.
> Numérique : Clifford exact, $S^{-1}\gamma^\mu S=\Lambda^\mu{}_\nu\gamma^\nu$ et $\gamma^0S^\dagger\gamma^0=S^{-1}$ vérifiés à $5\cdot10^{-16}$ pour un $\omega$ aléatoire (boosts+rotations).

## 2. Ondes planes : spineurs $u$ et $v$

Sur la couche de masse $p=(E_p,\vec p)$ : $(\slashed p-m)u_s=0$, $(\slashed p+m)v_s=0$ ($s=1,2$), avec

| relation | valeur |
|---|---|
| normalisation | $\bar u_su_{s'}=2m\delta_{ss'}$, $\bar v_sv_{s'}=-2m\delta_{ss'}$, $\bar uv=\bar vu=0$ |
| $u^\dagger u=v^\dagger v$ | $2E_p$ |
| complétude | $\sum_su_s\bar u_s=\slashed p+m$, $\sum_sv_s\bar v_s=\slashed p-m$ |
| solutions | $u\,e^{-ip\cdot x}$ (énergie $+E_p$), $v\,e^{+ip\cdot x}$ (énergie $-E_p$) |

> [!success]- Preuve
> $\slashed p^2=m^2$, $\operatorname{tr}\slashed p=0$ : valeurs propres $\pm m$, multiplicité 2 chacune. $\bar u\slashed p=m\bar u$ donne $m\bar uv=\bar u\slashed pv=-m\bar uv\Rightarrow\bar uv=0$. $X=\sum u\bar u$ vérifie $Xu=2mu$, $Xv=0$ donc $X=2m\Pi_+=\slashed p+m$ ; de même $\sum v\bar v=-2m\Pi_-=\slashed p-m$. $\sum u^\dagger u=\operatorname{tr}[\gamma^0(\slashed p+m)]=4E_p$. (Vérifié numériquement, $10^{-15}$.)

## 3. Quantification : pourquoi les anticommutateurs

$\mathcal L=\bar\psi(i\slashed\partial-m)\psi$, $\pi_\psi=i\psi^\dagger$ (contrainte de 1er ordre), $H_{cl}=\int\psi^\dagger(-i\vec\alpha\cdot\nabla+\beta m)\psi$. Avec
$$\hat\psi(x)=\sum_s\int\frac{d^3p}{(2\pi)^3\sqrt{2E_p}}\big(b_{ps}u_se^{-ip\cdot x}+d^\dagger_{ps}v_se^{ip\cdot x}\big)\ \Rightarrow\ \hat H=\int\frac{d^3p}{(2\pi)^3}E_p\sum_s(b^\dagger b-d\,d^\dagger).$$

> [!info] Théorème (statistique de Fermi)
> (i) Avec des **commutateurs**, $\hat H=\int E_p(b^\dagger b-d^\dagger d)+\text{cte}$ n'est pas borné inférieurement : $(d^\dagger)^n|0\rangle$ a l'énergie $-nE_p+\text{cte}$.
> (ii) Avec des **anticommutateurs** $\{b,b^\dagger\}=\{d,d^\dagger\}=(2\pi)^3\delta_{ss'}\delta^3$ (autres nuls) : $\{\hat\psi_a(t,\vec x),\hat\psi_b^\dagger(t,\vec y)\}=\delta_{ab}\delta^3(\vec x-\vec y)$ et
> $$\hat H=\int\!\frac{d^3p}{(2\pi)^3}E_p\sum_s(b^\dagger b+d^\dagger d)+\text{cte},\qquad\hat Q=\int\psi^\dagger\psi=\int\!\frac{d^3p}{(2\pi)^3}\sum_s(b^\dagger b-d^\dagger d)+\text{cte}.$$
> Particules $b^\dagger|0\rangle$ et antiparticules $d^\dagger|0\rangle$ de charge opposée, $\hat H$ borné inférieurement, Pauli $(b^\dagger)^2=0$.

> [!success]- Preuve
> (i) $-dd^\dagger=-d^\dagger d-\text{cte}$. (ii) $\{\psi,\psi^\dagger\}(\vec r)=\int\frac{d^3p}{(2\pi)^32E_p}[\sum uu^\dagger e^{i\vec p\cdot\vec r}+\sum vv^\dagger e^{-i\vec p\cdot\vec r}]$ ; avec $\sum uu^\dagger=(\slashed p+m)\gamma^0$, $\sum vv^\dagger=(\slashed p-m)\gamma^0$ et $\vec p\to-\vec p$ dans le 2e terme, on obtient $[\slashed p+\slashed{\tilde p}]\gamma^0=2E_p$ ($\tilde p=(E_p,-\vec p)$) donc $\delta^3(\vec r)$. Enfin $-dd^\dagger=d^\dagger d-(2\pi)^3\delta^3(0)$ et $\psi^\dagger\psi\supset b^\dagger b+dd^\dagger$. (Identité $[\slashed p+\slashed{\tilde p}]\gamma^0=2E_p\mathbb 1$ vérifiée numériquement.)

Lien spin–statistique : spin ½ ⇒ CAR. Réciproquement, un champ scalaire quantifié par anticommutateurs violerait la microcausalité. Théorème général de Pauli : Streater–Wightman, Weinberg (cité de mémoire, non démontré ici). Comparer à [[QFT 03 Ligne continue et champ scalaire]] (bosons, CCR).

> [!question]- Piste : interprétation de la mer de Dirac
> La branche $-E_p$ de $H=\vec\alpha\cdot\vec p+\beta m$ à une particule n'est pas « remplie » : en seconde quantification on **réinterprète** $v\,e^{ipx}$ comme l'opérateur de création $d^\dagger$ d'une antiparticule d'énergie $+E_p$. Le gain est technique : les CAR rendent $H$ borné inférieurement sans postuler une mer infinie.

## 4. Propagateur de Feynman

$$S_F(x-y)=\langle0|T\hat\psi(x)\bar{\hat\psi}(y)|0\rangle=\int\frac{d^4p}{(2\pi)^4}\frac{i(\slashed p+m)}{p^2-m^2+i\epsilon}e^{-ip\cdot(x-y)},\qquad(i\slashed\partial-m)S_F=i\delta^4,$$
avec le produit chronologique **fermionique** $T[\psi(x)\bar\psi(y)]=-\bar\psi(y)\psi(x)$ pour $y^0>x^0$.

> [!success]- Preuve
> $\langle\psi(x)\bar\psi(y)\rangle=\int\frac{d^3p}{(2\pi)^32E}(\slashed p+m)e^{-ip(x-y)}$, $\langle\bar\psi_b(y)\psi_a(x)\rangle=\int\frac{d^3p}{(2\pi)^32E}(\slashed p-m)_{ab}e^{ip(x-y)}$. L'intégrale en $p^0$ : pôle $p^0=E-i\epsilon$ (fermeture inférieure, $x^0>y^0$) donne le 1er terme ; pôle $p^0=-E+i\epsilon$ (fermeture supérieure, $x^0<y^0$) donne le 2e, car $\slashed p+m$ en $(-E,-\vec p')$ vaut $-(\slashed p'-m)$ : ce signe $-$ est celui du $T$ fermionique. Enfin $(\slashed p-m)(\slashed p+m)=p^2-m^2$. Le cas scalaire est dans [[QFT 03 Ligne continue et champ scalaire]] ; usage en diagrammes : [[QFT 07 Matrice S et diffusion]].

## 5. Limite non relativiste : $g=2$

Pour une charge $q$, $\vec\pi=\vec p-q\vec A$ : $[\pi_i,\pi_j]=iq(\partial_iA_j-\partial_jA_i)$, donc $\vec\pi\times\vec\pi=iq\vec B$ et $(\vec\sigma\cdot\vec\pi)^2=\vec\pi^2-q\vec\sigma\cdot\vec B$ (identité de Pauli $\sigma\!\cdot\!a\,\sigma\!\cdot\!b=a\!\cdot\!b+i\sigma\!\cdot\!(a\times b)$, vérifiée). Équation de Pauli
$$H=\frac{(\vec p-q\vec A)^2}{2m}-\frac q{2m}\vec\sigma\cdot\vec B+q\Phi\ \Rightarrow\ g=2.$$
Rappel du spin : $\mathfrak{su}(2)$ et revêtement $SU(2)\to SO(3)$ dans [[QFT 08 Jauge Higgs et Weinberg-Salam]] et [[Maths 08 Groupes et algebres de Lie]].

## Voir aussi
[[QFT 04 Espace de Fock CCR CAR]] · [[QFT 05 Electromagnetisme et photons]] · [[QFT 07 Matrice S et diffusion]] · [[QFT 08 Jauge Higgs et Weinberg-Salam]] · [[QFT 01 Mecanique analytique et relativiste]] · [[Maths 07 Relativite et geometrie]]

> [!warning]- Erreurs corrigées dans les sources
> Chaque formule du chapitre a été recalculée (Clifford, $S(\Lambda)$, complétude, $\{\psi,\psi^\dagger\}$, signe de $T$, $g=2$) : **aucune erreur détectée**. Remarques :
> - La source écrit « $\hat H\ge$ const » : correct après normal-ordering (la constante est $-\sum E_p\,\delta^3(0)$, divergente).
> - Précision ajoutée : dans le théorème de la source la dérivation de $\sum_s u u^\dagger=(\slashed p+m)\gamma^0$ repose sur $\bar u=u^\dagger\gamma^0$ ; explicité.
> - Réf. spin–statistique citées de mémoire (non vérifiées).
