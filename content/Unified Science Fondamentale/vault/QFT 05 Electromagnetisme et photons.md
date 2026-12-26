---
title: QFT 05 Electromagnetisme et photons
tags: [qft, electromagnetisme, photon, jauge, gupta-bleuler, etats-coherents]
---

# QFT 05 — Électromagnétisme et photons

> [!abstract] En bref
> - Maxwell covariant ($c=1$, Heaviside–Lorentz), lagrangien $-\tfrac14F^2-J\cdot A$, contrainte $\pi^0=0$ (invariance de jauge).
> - **Deux quantifications** : jauge de Coulomb (2 photons transverses, non covariante) et Gupta–Bleuler (covariante, norme indéfinie, condition de Lorenz sur la partie $a$).
> - **États cohérents** $|\alpha\rangle=D(\alpha)|0\rangle$ : un courant classique conservé fait évoluer le vide en état cohérent ; $\langle\alpha|\hat A|\alpha\rangle$ résout Maxwell classique.
> - Prérequis : [[QFT 03 Ligne continue et champ scalaire]] (champ $m=0$), [[QFT 04 Espace de Fock CCR CAR]] (Fock), [[QFT 02 Oscillateur et phonons]] (oscillateur).

## 1. Maxwell covariant

Métrique $(+,-,-,-)$, $A^\mu=(\Phi,\vec A)$, $J^\mu=(\rho,\vec J)$, $F^{\mu\nu}=\partial^\mu A^\nu-\partial^\nu A^\mu$ avec $F^{0i}=-E^i$, $F^{ij}=-\epsilon^{ijk}B^k$ (vérifié : redonne les 4 équations ci-dessous).

$$\partial_\mu F^{\mu\nu}=J^\nu,\qquad \partial_\mu\tilde F^{\mu\nu}=0\quad(\tilde F^{\mu\nu}=\tfrac12\epsilon^{\mu\nu\rho\sigma}F_{\rho\sigma})$$

soit $\nabla\!\cdot\!\vec E=\rho$, $\nabla\times\vec B-\partial_t\vec E=\vec J$, $\nabla\!\cdot\!\vec B=0$, $\nabla\times\vec E+\partial_t\vec B=0$. La seconde est l'identité de Bianchi ($F=dA$), vraie pour tout potentiel. Cadre géométrique : [[Maths 07 Relativite et geometrie]]; mécanique lagrangienne : [[QFT 01 Mecanique analytique et relativiste]].

**Proposition (Lagrangien).** $\mathcal L=-\tfrac14F_{\mu\nu}F^{\mu\nu}-J_\mu A^\mu=\tfrac12(\vec E^2-\vec B^2)-\rho\Phi+\vec J\cdot\vec A$ donne $\partial_\mu F^{\mu\nu}=J^\nu$ ; invariant sous $A_\mu\to A_\mu+\partial_\mu\Lambda$ (à une divergence près) si $\partial_\mu J^\mu=0$. De plus $\pi^0=\partial\mathcal L/\partial\dot A_0=0$ : contrainte, donc seulement **2 degrés de liberté physiques**.

> [!success]- Preuve
> $\partial\mathcal L/\partial(\partial_\mu A_\nu)=-F^{\mu\nu}$ et $\partial\mathcal L/\partial A_\nu=-J^\nu$ ; Euler–Lagrange : $-\partial_\mu F^{\mu\nu}=-J^\nu$.
> Sous $A\to A+\partial\Lambda$, $F$ est inchangé et $\delta\mathcal L=-J^\mu\partial_\mu\Lambda=-\partial_\mu(J^\mu\Lambda)+\Lambda\,\partial_\mu J^\mu$.

## 2. Jauge de Coulomb : photons libres

Jauge $\nabla\cdot\vec A=0$ (donc $\vec A=\vec A_\perp$), vide : $\vec E=-\partial_t\vec A$, $\vec\pi=\dot{\vec A}=-\vec E$.

> [!info] Théorème (photons libres)
> $$\hat{\vec A}(x)=\int\frac{d^3k}{(2\pi)^3\sqrt{2\omega_k}}\sum_{\lambda=1,2}\vec\epsilon_\lambda(\vec k)\big(a_{\vec k\lambda}e^{-ik\cdot x}+a^\dagger_{\vec k\lambda}e^{ik\cdot x}\big),\quad \omega_k=|\vec k|,\ \vec\epsilon_\lambda\!\cdot\!\vec k=0,\ \vec\epsilon_\lambda\!\cdot\!\vec\epsilon_{\lambda'}=\delta_{\lambda\lambda'}$$
> avec $[a_{\vec k\lambda},a^\dagger_{\vec p\lambda'}]=(2\pi)^3\delta^3(\vec k-\vec p)\delta_{\lambda\lambda'}$, $\hat H=\tfrac12\!\int(\vec E^2+\vec B^2)=\int\!\frac{d^3k}{(2\pi)^3}\omega_k\sum_\lambda a^\dagger a$ (hors énergie du vide) et
> $$[\hat A_i(t,\vec x),\hat E_j(t,\vec y)]=-i\,\delta^\perp_{ij}(\vec x-\vec y),\qquad\delta^\perp_{ij}(\vec r)=\int\frac{d^3k}{(2\pi)^3}\Big(\delta_{ij}-\frac{k_ik_j}{\vec k^2}\Big)e^{i\vec k\cdot\vec r}.$$

Photon : masse nulle, hélicité $\pm1$. Prix à payer : covariance de Lorentz non manifeste → section 3.

> [!success]- Schéma de preuve
> Par mode transverse on retrouve le champ scalaire sans masse ([[QFT 03 Ligne continue et champ scalaire]]). $\sum_\lambda\epsilon^i_\lambda\epsilon^j_\lambda=\delta_{ij}-\hat k_i\hat k_j$ (projecteur transverse) fournit $\delta^\perp$ : le commutateur canonique $-i\delta_{ij}\delta^3$ est incompatible avec $\nabla\cdot\hat A=0$ (prendre $\partial_i$ de chaque côté). Le signe $-i$ vient de $\vec\pi=-\vec E$.

## 3. Quantification covariante : Gupta–Bleuler

On ajoute la fixation de jauge de Feynman–Fermi : $\mathcal L_{GF}=-\tfrac14F^2-\tfrac12(\partial_\mu A^\mu)^2$. Alors $\pi^\mu=-\dot A^\mu$ (à une dérivée spatiale près) est non nul pour tout $\mu$ et $\Box A^\mu=0$ dans le vide.

> [!info] Théorème (Gupta–Bleuler)
> Avec $A^\mu=\int\frac{d^3k}{(2\pi)^3\sqrt{2\omega}}\sum_{\lambda=0}^{3}\epsilon^\mu_\lambda(a_{k\lambda}e^{-ikx}+a^\dagger_{k\lambda}e^{ikx})$, $\epsilon_\lambda\!\cdot\!\epsilon_{\lambda'}=\eta_{\lambda\lambda'}$ et
> $$[a_{k\lambda},a^\dagger_{p\lambda'}]=-\eta_{\lambda\lambda'}(2\pi)^3\delta^3(\vec k-\vec p)\ \Longleftrightarrow\ [A_\mu(t,\vec x),\dot A_\nu(t,\vec y)]=-i\eta_{\mu\nu}\delta^3(\vec x-\vec y),$$
> la métrique de Fock est **indéfinie** ($\lambda=0$ : norme $<0$). On impose $\partial_\mu A^{\mu(+)}(x)|\psi\rangle=0$ ($A^{(+)}$ = partie en $a$). Alors $\langle\psi|\partial_\mu A^\mu|\psi\rangle=0$ et sur $\mathcal H_{\rm phys}$ : (i) $\langle\hat H\rangle=\sum_{\lambda=1,2}\int\omega\langle a^\dagger_\lambda a_\lambda\rangle\ge0$ ; (ii) $\langle\psi|\psi\rangle\ge0$, avec égalité sur les états « de jauge » (équivalents au vide).

> [!success]- Preuve (un mode, $\vec k=k\hat z$)
> $\epsilon_0=(1,0,0,0)$, $\epsilon_3=(0,0,0,1)$, $k\cdot\epsilon_0=\omega$, $k\cdot\epsilon_3=-\omega$ : la condition de Lorenz devient $b\psi=0$, $b=a_{k3}-a_{k0}$. Le hamiltonien est $\hat H=\int\omega(\sum_{i=1}^3a_i^\dagger a_i-a_0^\dagger a_0)$.
> (i) $b\psi=0\Rightarrow\langle\psi|b^\dagger=0\Rightarrow\langle a_3^\dagger a_3\rangle=\langle a_3^\dagger a_0\rangle=\langle a_0^\dagger a_0\rangle$ : modes $0$ et $3$ s'annulent dans $\langle H\rangle$.
> (ii) $b'=\tfrac12(a_3+a_0)$ : $[b,b^\dagger]=1-1=0$, $[b',b'^\dagger]=0$, $[b,b'^\dagger]=\tfrac12(1+1)=1$. Donc $b=\partial/\partial b'^\dagger$ et $\ker b$ = fonctions de $b^\dagger$ seul : $\psi=\psi_T\otimes\sum_nc_n(b^\dagger)^n\Omega$. Or $b^n(b^\dagger)^n\Omega=(b^\dagger)^nb^n\Omega=0$ ($n\ge1$), donc $\|\psi\|^2=|c_0|^2\|\psi_T\|^2\ge0$ ; les composantes $n\ge1$ sont de norme nulle (états de jauge).
> Contrôle de la décomposition de $\mathcal H_{\rm phys}$ pour tous les modes simultanément : non refait ici (Itzykson–Zuber, Weinberg ; cité de mémoire, non vérifié).

À retenir : (a) $A^\mu$ covariant a 4 « photons », 2 non physiques ; (b) la condition de Lorenz doit porter sur la partie positive-fréquence seule (sur $A$ complet elle est incompatible avec les CCR) ; (c) les états de norme nulle sont des transformations de jauge. Suite non abélienne : [[QFT 08 Jauge Higgs et Weinberg-Salam]].

## 4. États cohérents et champ classique

$D(\alpha)=e^{\alpha a^\dagger-\bar\alpha a}$, $|\alpha\rangle=D(\alpha)|0\rangle=e^{-|\alpha|^2/2}\sum_n\frac{\alpha^n}{\sqrt{n!}}|n\rangle$.

| propriété | énoncé |
|---|---|
| (i) | $a|\alpha\rangle=\alpha|\alpha\rangle$ ; $D(\alpha)^\dagger aD(\alpha)=a+\alpha$ |
| (ii) | $\lvert\langle\alpha\vert\beta\rangle\rvert^2=e^{-\lvert\alpha-\beta\rvert^2}$ (non orthogonaux) |
| (iii) | $\frac1\pi\int|\alpha\rangle\langle\alpha|\,d^2\alpha=\mathbf 1$ (sur-complet) |
| (iv) | $N$ suit une loi de Poisson de moyenne $\lvert\alpha\rvert^2$ |
| (v) | $e^{-i\omega tN}|\alpha\rangle=|\alpha e^{-i\omega t}\rangle$ ; $\Delta x\Delta p=\hbar/2$ ; $\langle x\rangle,\langle p\rangle$ suivent l'orbite classique |

> [!success]- Preuve
> $[a,\alpha a^\dagger-\bar\alpha a]=\alpha$ donc (BCH s'arrêtant) $D^\dagger aD=a+\alpha$ et $a|\alpha\rangle=D(a+\alpha)|0\rangle=\alpha|\alpha\rangle$. La série vient de $D=e^{-|\alpha|^2/2}e^{\alpha a^\dagger}e^{-\bar\alpha a}$. (iv) : $|\langle n|\alpha\rangle|^2=e^{-|\alpha|^2}|\alpha|^{2n}/n!$. (iii) en polaires : $\frac1\pi\int e^{-r^2}\frac{r^{n+m}e^{i(m-n)\theta}}{\sqrt{n!m!}}r\,dr\,d\theta=\delta_{nm}$. (v) $e^{-i\omega tN}$ multiplie $\alpha^n$ par $e^{-in\omega t}$. Vérifié numériquement (recouvrement $|\langle\alpha|\beta\rangle|^2$ : accord à $10^{-16}$).

> [!info] Théorème (source classique ⇒ état cohérent)
> $\hat H=\hbar\omega a^\dagger a+\hbar(fa+\bar fa^\dagger)$ a pour fondamental $|\alpha_0\rangle$, $\alpha_0=-\bar f/\omega$, d'énergie $-\hbar|f|^2/\omega$. Pour $A^\mu$ couplé à un courant classique conservé ($-\int J\cdot A$), le vide évolue vers un état cohérent multi-mode (à une phase près), $\langle N\rangle=\sum_{k\lambda}|\alpha_{k\lambda}|^2$, $\alpha_{k\lambda}\propto\tilde J\cdot\epsilon^*$.

> [!success]- Preuve
> $\hbar\omega(a^\dagger+f/\omega)(a+\bar f/\omega)=\hbar\omega a^\dagger a+\hbar\bar fa^\dagger+\hbar fa+\hbar|f|^2/\omega$, donc $\hat H=\hbar\omega b^\dagger b-\hbar|f|^2/\omega$, $b=a+\bar f/\omega$, et $b|\alpha_0\rangle=0$. (Vérifié numériquement en troncature de Fock : énergie $-|f|^2/\omega$ et recouvrement $1$ à $10^{-15}$.)
> Source dépendante du temps : $H_I(s)=\hbar(f(s)e^{-i\omega s}a+\bar f(s)e^{i\omega s}a^\dagger)$ ; les commutateurs sont des nombres, Magnus s'arrête à l'ordre 2 : $U_I(t)=e^{i\varphi(t)}D(\alpha(t))$, $\alpha(t)=-i\int_0^t\bar f(s)e^{i\omega s}ds$. Modes indépendants ⇒ déplacement multi-mode.

Le champ classique (antenne, laser) est donc $\langle\alpha|\hat A|\alpha\rangle$ : équation de Heisenberg linéaire = Maxwell. Pont optique quantique ↔ électrodynamique classique ; mêmes états déplacés pour les phonons ([[QFT 09 Ponts phonons Bogoliubov et Lieb-Liniger]]).

## Voir aussi
- [[QFT 06 Champ de Dirac]] (couplage à la matière), [[QFT 07 Matrice S et diffusion]] (propagateur du photon, QED)
- [[QFT 08 Jauge Higgs et Weinberg-Salam]] (jauge non abélienne), [[Livre YM1 Champs de jauge et instantons]]
- [[QFT 03 Ligne continue et champ scalaire]], [[QFT 04 Espace de Fock CCR CAR]], [[Maths 05 Fourier et mecanique quantique]]

> [!warning]- Erreurs corrigées dans les sources
> Section vérifiée ligne à ligne (algèbre, signes de $F^{0i}$, $[b,b'^\dagger]$, complétion du carré, Magnus) : **aucune erreur de fond détectée**. Précisions apportées :
> - Gupta–Bleuler : la source ne démontre la positivité que pour un mode (erratum n°9 de la source) ; la preuve multi-mode est renvoyée à la littérature (non vérifiée ici).
> - Précision ajoutée : la condition de Lorenz ne peut être imposée qu'à la partie $A^{(+)}$ (sinon contradiction avec les CCR).
> - Les références (Itzykson–Zuber, Weinberg, Streater–Wightman) sont citées de mémoire dans la source : non vérifiées.
