---
title: QFT 07 Matrice S et diffusion
tags: [qft, matrice-S, dyson, wick, feynman, diffusion, moller, lippmann-schwinger, theoreme-optique]
---

# QFT 07 — Matrice $S$ et diffusion

> [!abstract] En bref
> - **QFT (formel)** : série de Dyson $U=T\exp(-i\!\int H_I)$, théorème de Wick, règles de Feynman de $\lambda\phi^4$, section efficace $2\to2$ à l'arbre ($\sigma=\lambda^2/32\pi s$).
> - **Mécanique quantique (rigoureux)** : opérateurs de Møller, critère de Cook, résolvante et opérateur $T$, Lippmann–Schwinger, Born/Rutherford, théorème optique.
> - Le second est le cadre rigoureux dont le premier est la généralisation formelle (Haag : la représentation d'interaction n'existe pas en QFT).
> - **3 erreurs corrigées** (Wick « $n$ impair », signe de $G_0^\pm$, signe dans le théorème optique) + 2 précisions.

# Partie A — Interactions en QFT

## A.1 Dyson

$H=H_0+H_{\rm int}$, $H_I(t)=e^{iH_0t}H_{\rm int}e^{-iH_0t}$, $|\psi_I\rangle=e^{iH_0t}|\psi_S\rangle$, $i\partial_t|\psi_I\rangle=H_I|\psi_I\rangle$.

> [!info] Théorème (Dyson) — rigoureux si $H_I$ borné fortement continu
> $$U(t,t_0)=T\exp\Big(-i\!\int_{t_0}^tH_I\Big)=\sum_{n\ge0}\frac{(-i)^n}{n!}\int_{[t_0,t]^n}T\{H_I(t_1)\cdots H_I(t_n)\}\,dt_1\cdots dt_n,$$
> série normalement convergente, $U$ unitaire, $U(t,t_0)=\mathbf 1-i\int_{t_0}^tH_I(s)U(s,t_0)ds$.

> [!success]- Preuve
> L'équation intégrale est l'équation d'évolution intégrée ; l'itérer donne l'intégrale sur le simplexe $t_0<t_n<\dots<t_1<t$ ; symétriser ($n!$ permutations) donne $T$ et $1/n!$. Si $\|H_I\|\le C$, terme $n$ de norme $\le(C|t-t_0|)^n/n!$. Unitarité : $\partial_t(U^\dagger U)=0$.

> [!warning]- Statut en théorie des champs
> $H_I$ non borné : divergences UV, série de Dyson au mieux asymptotique (Dyson 1952), théorème de Haag (1955) : pas d'équivalence unitaire entre champ libre et champ en interaction sur un même espace de Hilbert. On procède formellement + renormalisation, contrôlée par Ward et LSZ. (Références citées de mémoire, non vérifiées.) Piste rigoureuse : [[Livre YM2 Axiomes reseau et ecart de masse]].

**Matrice $S$** : $\hat S=U(+\infty,-\infty)$, $S_{fi}=\langle f|\hat S|i\rangle$, $\hat S=\mathbf 1+i(2\pi)^4\delta^4(P_f-P_i)\mathcal M$.

## A.2 Théorème de Wick

$\phi=\phi^++\phi^-$ (annihilation/création) ; $:\cdot:$ place les $\phi^-$ à gauche.

> [!info] Théorème (Wick, champ scalaire libre)
> $T\{\phi_1\cdots\phi_n\}=\,:\!\phi_1\cdots\phi_n\!:+\sum_{\text{contractions}}:\!(\cdots)\!:\prod D_F$, somme sur toutes les familles de $k\ge1$ paires disjointes $(i,j)\to D_F(x_i-x_j)$. En particulier
> $$\langle0|T\{\phi_1\cdots\phi_{N}\}|0\rangle=\sum_{\text{appariements parfaits}}\prod D_F\quad(N\text{ pair}),\qquad=0\ \text{si le nombre de champs }N\text{ est impair.}$$
> Fermions : signe de la permutation qui rend les contractées adjacentes ($S_F$ de [[QFT 06 Champ de Dirac]]).

> [!success]- Preuve
> $n=2$ : pour $x^0>y^0$, $\phi(x)\phi(y)=:\!\phi\phi\!:+[\phi^+(x),\phi^-(y)]$ avec $[\phi^+(x),\phi^-(y)]=D(x-y)$ (nombre) ; sinon on échange : $T\phi\phi=:\!\phi\phi\!:+D_F$. Récurrence : $x_1^0>\dots>x_n^0$ (le cas général par symétrie de $T$ et de $:\,:$) ; on commute $\phi_1^+$ à droite à travers chaque $\phi_j^-$, laissant $[\phi_1^+,\phi_j^-]=D(x_1-x_j)=D_F$ (car $x_1^0>x_j^0$) : ce sont les contractions de $\phi_1$.

## A.3 Règles de Feynman de $\lambda\phi^4$

$\mathcal L_{\rm int}=-\frac\lambda{4!}\phi^4$, $\mathcal H_{\rm int}=+\frac\lambda{4!}\phi^4$ ; ordre $n$ : $\frac{(-i)^n}{n!}\int\prod d^4x_k\langle f|T\{\prod:\!\mathcal H_{\rm int}(x_k)\!:\}|i\rangle$.

| élément | facteur |
|---|---|
| propagateur interne (impulsion $p$) | $\dfrac{i}{p^2-m^2+i\epsilon}$ |
| sommet à 4 pattes | $-i\lambda$ |
| ligne externe | $1$ |
| chaque sommet | $(2\pi)^4\delta^4(\sum p)$ |
| boucle | $\int\frac{d^4k}{(2\pi)^4}$ |
| symétrie | $1/S$, $S=|\mathrm{Aut}|$ |

**Diffusion $2\to2$ à l'arbre.** $i\mathcal M=-i\lambda+O(\lambda^2)$ ; $\Gamma=\frac1{2M}\int|\mathcal M|^2d\Phi_n$ ; pour deux particules de masse nulle, CM :
$$\frac{d\sigma}{d\Omega}=\frac{|\mathcal M|^2}{64\pi^2s}\ \Rightarrow\ \sigma=\frac{\lambda^2}{32\pi s}\quad(\text{particules identiques : facteur }\tfrac12).$$

> [!success]- Preuve (vérifiée numériquement)
> Terme $n=1$ : $\frac{-i\lambda}{4!}\langle p_3p_4|:\!\phi^4\!:|p_1p_2\rangle=-i\lambda\frac{4!}{4!}(2\pi)^4\delta^4$. Flux $4E_1E_2|v_1-v_2|=2s$ ($E_i=\sqrt s/2$, $|\Delta v|=2$). Phase 2 corps $d\Phi_2=\frac{|\vec p_f|}{16\pi^2\sqrt s}d\Omega=\frac{d\Omega}{32\pi^2}$. Donc $d\sigma=\frac{|\mathcal M|^2}{2s}\frac{d\Omega}{32\pi^2}$ ; intégré avec $\frac12$ : $\frac{\lambda^2\cdot4\pi}{2\cdot64\pi^2s}=\frac{\lambda^2}{32\pi s}$.

> [!info]- Divergences, renormalisation, LSZ, QED
> - Boucle à 1 ordre : $\int\frac{d^4k}{(2\pi)^4}\frac1{(k^2-m^2)((k+p)^2-m^2)}$ divergente en $\log$ ; $\lambda\to\lambda_{\rm ren}(\mu)$, $\mu\,d\lambda/d\mu=\frac{3\lambda^2}{16\pi^2}+O(\lambda^3)$ (valeur standard citée de mémoire, non revérifiée).
> - LSZ : $S_{fi}$ = partie amputée, sur couche, des fonctions de Green $\langle0|T\phi(x_1)\cdots\phi(x_n)|0\rangle$.
> - QED : avec $D_\mu=\partial_\mu+iqA_\mu$, sommet $-iq\gamma^\mu$, photon $\frac{-i\eta_{\mu\nu}}{k^2+i\epsilon}$ (Feynman), électron $S_F$ : voir [[QFT 05 Electromagnetisme et photons]], [[QFT 06 Champ de Dirac]].

# Partie B — Diffusion en mécanique quantique

Cadre : $H=H_0+V$ sur $L^2(\mathbb R^3)$, $H_0=-\frac1{2m}\Delta$, $\hbar=1$. Spectre/opérateurs non bornés : [[Maths 02 Operateurs et theorie spectrale]] ; ondes planes : [[Maths 05 Fourier et mecanique quantique]].

## B.1 Møller et matrice $S$

$\Omega_\pm=\text{s-lim}_{t\to\mp\infty}e^{iHt}e^{-iH_0t}$, $S=\Omega_-^\dagger\Omega_+$.

> [!info] Théorème (critère de Cook)
> Si $\int^{\pm\infty}\|Ve^{-iH_0t}\varphi\|dt<\infty$ pour $\varphi$ dans un ensemble dense, $\Omega_\pm$ existent et sont des isométries ; $H\Omega_\pm=\Omega_\pm H_0$, donc $[S,H_0]=0$ ; si $\operatorname{Ran}\Omega_+=\operatorname{Ran}\Omega_-$ (complétude asymptotique), $S$ est unitaire.

> [!success]- Preuve
> $\frac d{dt}e^{iHt}e^{-iH_0t}\varphi=ie^{iHt}Ve^{-iH_0t}\varphi$, norme intégrable ⇒ suite de Cauchy ; extension par densité (opérateurs unitaires, limite isométrique). Entrelacement : $e^{iHs}\Omega_\pm=\Omega_\pm e^{iH_0s}$ puis dérivation. $SH_0=\Omega_-^\dagger H\Omega_+=H_0S$. Unitarité : $S^\dagger S=\Omega_+^\dagger P_{\operatorname{Ran}\Omega_-}\Omega_+=\mathbf 1$.

> [!warning]- Correction : portée du critère de Cook
> La source affirme que pour $|V|\le C(1+|x|)^{-1-\delta}$, $\|Ve^{-iH_0t}\varphi\|=O(t^{-1-\delta})$. C'est vrai pour $\varphi$ **dans l'ensemble dense adéquat** (ex. $\hat\varphi\in C_c^\infty(\mathbb R^3\setminus\{0\})$, qui se propage à vitesse $\ge$ const $>0$), pas pour tout $\varphi\in L^2$. Pour Coulomb ($1/r$) le critère échoue (décroissance en $1/t$) : phase logarithmique de Dollard (cité de mémoire).

## B.2 Résolvante et opérateur $T$

$R_0(z)=(H_0-z)^{-1}$, $R(z)=(H-z)^{-1}$, $T(z)=V-VR(z)V$.

**Identités** ($V$ borné, $z\notin\operatorname{spec}$) : $R=R_0-R_0VR=R_0-RVR_0$, $R=R_0-R_0TR_0$, $VR=TR_0$, $T=V-VR_0T=(1+VR_0)^{-1}V$. Série de Born $T=V-VR_0V+\cdots$ si $\|VR_0\|<1$. (Vérifiées numériquement sur matrices aléatoires, $10^{-15}$.)

> [!success]- Preuve
> $R_0^{-1}-R^{-1}=-V$ ⇒ $R-R_0=R_0(R_0^{-1}-R^{-1})R=-R_0VR$ ; reporter $R=R_0-RVR_0$ : $R-R_0=-R_0(V-VRV)R_0=-R_0TR_0$. Puis $H-z=(1+VR_0)(H_0-z)$ ⇒ $R=R_0(1+VR_0)^{-1}$, $VR=1-(1+VR_0)^{-1}$, $T=(1+VR_0)^{-1}V$ ; $TR_0=VR$ car $(1+VR_0)^{-1}$ et $VR_0$ commutent.

## B.3 Lippmann–Schwinger et section efficace

$\langle x|\vec p\rangle=e^{i\vec p\cdot\vec x}/(2\pi)^{3/2}$, $E_p=p^2/2m$, $k=\sqrt{2mE}$, et **$G_0^\pm(E)=(E-H_0\pm i0)^{-1}=-R_0(E\pm i0)$**.

> [!info] Théorème (Lippmann–Schwinger ; statut : standard, non redémontré en entier)
> (i) $|\psi_p^\pm\rangle=\Omega_\pm|\vec p\rangle=|\vec p\rangle+G_0^\pm(E_p)V|\psi_p^\pm\rangle$, $V|\psi_p^+\rangle=T(E_p+i0)|\vec p\rangle$.
> (ii) noyau de $G_0^+$ : $-\frac m{2\pi}\frac{e^{ik|x-y|}}{|x-y|}$ ; $\psi_p^+\sim\frac1{(2\pi)^{3/2}}\big(e^{i\vec p\cdot\vec x}+f\frac{e^{ikr}}r\big)$,
> $$f(\vec p',\vec p)=-4\pi^2m\langle\vec p'|T(E_p+i0)|\vec p\rangle,\qquad\frac{d\sigma}{d\Omega}=|f|^2.$$
> (iii) $\langle\vec p'|S|\vec p\rangle=\delta^3(\vec p'-\vec p)-2\pi i\,\delta(E_{p'}-E_p)\langle\vec p'|T(E_p+i0)|\vec p\rangle$.

> [!success]- Esquisse
> (i) $(H_0+V-E)\psi=0$ ⇒ $\psi=\varphi+G_0V\psi$ ; $V\psi=V\varphi+VG_0V\psi$ ⇒ $V\psi=T\varphi$ (avec $G_0=-R_0$). (ii) $(\Delta+k^2)\frac{e^{ikr}}{4\pi r}=-\delta^3$ et $G_0^+=2m(k^2+\Delta)^{-1}$ ; $|x-y|\simeq r-\hat x\cdot y$ ⇒ $f=-\frac m{2\pi}(2\pi)^3\langle\vec p'|V\psi\rangle$. (iii) : $\Omega_\pm-1$ comme intégrale en temps puis Sokhotski $(x\pm i0)^{-1}=\mathrm{PV}\frac1x\mp i\pi\delta(x)$ (Reed–Simon III, de mémoire).

> [!warning]- Correction : signe de $G_0^\pm$
> La source écrit $G_0^\pm(E)=(E-H_0\pm i0)^{-1}=-R_0(E\mp i0)$. **Faux** : avec $z=E\pm i0$, $E-H_0\pm i0=z-H_0=-(H_0-z)$, donc $G_0^\pm=-R_0(E\pm i0)$ (vérifié numériquement). La source est d'ailleurs incohérente avec elle-même : elle utilise ensuite $V\psi_p^+=T(E_p+i0)\varphi$, qui exige $G_0^+=-R_0(E+i0)$, et le noyau sortant $e^{+ikr}$.

**Born / Rutherford.** $T\simeq V$ : $f_B=-\frac m{2\pi}\tilde V(\vec q)$, $\vec q=\vec p'-\vec p$, $|\vec q|=2p\sin\frac\theta2$. Yukawa $V=g\,e^{-\mu r}/r$ : $\tilde V=\frac{4\pi g}{q^2+\mu^2}$, $\frac{d\sigma}{d\Omega}=\frac{4m^2g^2}{(q^2+\mu^2)^2}\xrightarrow{\mu\to0}\frac{m^2g^2}{4p^4\sin^4(\theta/2)}$ (Rutherford). (Intégrale $\int_0^\infty e^{-\mu r}\sin qr\,dr=\frac q{q^2+\mu^2}$ vérifiée.)

## B.4 Théorème optique

> [!info] Théorème
> Si $S$ unitaire : $\operatorname{Im}f(\vec p,\vec p)=\dfrac k{4\pi}\sigma_{\rm tot}$.

> [!success]- Preuve
> $S=\mathbf 1-2\pi i\,\delta(E-H_0)T$ (sur couche). $S^\dagger S=\mathbf 1$ ⇒ $\;i(T^\dagger-T)=-2\pi\,T^\dagger\delta(E-H_0)T$, soit $2\operatorname{Im}T_{pp}=-2\pi\int d^3p'\delta(E_{p'}-E_p)|T_{p'p}|^2$. Avec $d^3p'=mk\,dE\,d\Omega'$ : $\operatorname{Im}T_{pp}=-\pi mk\int|T_{p'p}|^2d\Omega'$. Comme $T=-f/(4\pi^2m)$ : $\operatorname{Im}f(0)=4\pi^3m^2k\int\frac{|f|^2}{16\pi^4m^2}d\Omega=\frac k{4\pi}\sigma_{\rm tot}$.

> [!warning]- Correction : signe dans la preuve du théorème optique
> La source écrit $i(T^\dagger-T)=+2\pi T^\dagger\delta T$, puis passe à $-2\operatorname{Im}\langle p|T|p\rangle=\dots$ : les deux lignes sont **incompatibles**, car $i(T^\dagger-T)=+2\operatorname{Im}T$ sur la diagonale. Version correcte : $i(T^\dagger-T)=-T^\dagger(2\pi\delta)T$ (vérifié : pour $S=1-iT$ unitaire, $i(T^\dagger-T)+T^\dagger T=0$ à $10^{-16}$). Le résultat final $\operatorname{Im}f(0)=\frac k{4\pi}\sigma_{\rm tot}>0$ de la source est juste.

Analogue QFT : $2\operatorname{Im}\mathcal M(i\to i)=\sum_f\int|\mathcal M_{i\to f}|^2d\Phi_f$ (unitarité de $\hat S$, section A).

## Pont QFT ↔ mécanique quantique

- Le même $d\sigma/d\Omega=|f|^2$ s'écrit en QFT (CM, masses nulles) $|\mathcal M|^2/64\pi^2s$, i.e. $f=\mathcal M/(8\pi\sqrt s)$ ; $T\leftrightarrow-\mathcal M$ à des facteurs de normalisation près (la source l'énonce comme « même formule » : c'est la même $d\sigma=|f|^2d\Omega$ avec des normalisations d'états différentes).
- Un boson massif $\mu$ échangé à l'arbre donne le potentiel statique $g\,e^{-\mu r}/r$ (portée $1/\mu$, Yukawa) ; $W,Z$ : [[QFT 08 Jauge Higgs et Weinberg-Salam]]. Le déphasage à deux corps de Lieb–Liniger relève de la même logique : [[QFT 09 Ponts phonons Bogoliubov et Lieb-Liniger]], [[GHD 02 Ansatz de Bethe et limite thermodynamique]].

> [!question]- Piste : unitarité et analyticité
> Le théorème optique relie la partie absorptive de l'amplitude avant à $\sigma_{\rm tot}$ ; avec l'analyticité de $f$ en $E$ on obtient des relations de dispersion — non traité dans les sources.

## Voir aussi
[[QFT 04 Espace de Fock CCR CAR]] · [[QFT 03 Ligne continue et champ scalaire]] · [[QFT 05 Electromagnetisme et photons]] · [[QFT 06 Champ de Dirac]] · [[Maths 02 Operateurs et theorie spectrale]] · [[Maths 03 Transformee de Fourier L1 L2]]

> [!warning]- Erreurs corrigées dans les sources
> 1. **Wick** : « $=0$ pour $n$ impair » à propos de $\langle T\phi_1\cdots\phi_{2n}\rangle$ est faux tel qu'écrit ($n=1$ donne $D_F\ne0$) ; correct : nul pour un nombre **impair de champs**.
> 2. **$G_0^\pm=-R_0(E\mp i0)$** : signe inversé ; correct $-R_0(E\pm i0)$ (voir B.3).
> 3. **Théorème optique** : signe de $i(T^\dagger-T)=\dots$ (voir B.4).
> 4. Précision : critère de Cook vrai sur un ensemble dense de $\varphi$, pas sur tout $L^2$.
> 5. Propagateur de Yukawa « $i/(q^2+\mu^2)$ en limite statique » : $\frac i{q_0^2-\vec q^2-\mu^2}\to\frac{-i}{\vec q^2+\mu^2}$ ; signe $-$ manquant (c'est lui qui rend le potentiel attractif).
> 6. Pont « même formule » : clarifié via $f=\mathcal M/(8\pi\sqrt s)$.
> Non vérifié : $\beta$ de $\lambda\phi^4$, LSZ, Haag/Dyson (de mémoire).
