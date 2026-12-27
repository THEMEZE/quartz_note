---
title: "Livre F3 — Opérateurs, spectre, théorème spectral, gap"
tags: [livre, fondations, operateurs, spectre, compacts, theoreme-spectral, gap-de-masse]
---

# Livre F3 — Opérateurs et théorie spectrale

> [!abstract] En bref
> Chapitre 5 du livre. Spectre d'un opérateur borné ; **opérateurs compacts** (alternative de Fredholm, théorème de Hilbert–Schmidt, laplacien de Dirichlet) ; **auto-adjoints bornés** (quotient de Rayleigh, calcul fonctionnel, théorème spectral multiplicatif, Riesz–Markov) ; **non bornés** (domaine, critère $A\pm i$ surjectifs, théorème spectral général, groupes unitaires) ; **gap spectral** et ses trois formulations équivalentes.
> But : fixer la définition mathématique précise du « gap de masse » de Yang–Mills ([[Livre YM2 Axiomes reseau et ecart de masse]]). Prérequis : [[Livre F1 Espaces metriques normes et Lebesgue]] (Neumann, Riesz, application ouverte) et [[Livre F2 Hilbert distributions et Sobolev]] (Riesz, Lax–Milgram, Rellich, Fourier).

$H$ : Hilbert complexe séparable. Côté physique : [[Maths 02 Operateurs et theorie spectrale]], [[Maths 05 Fourier et mecanique quantique]].

---

## 1. Spectre d'un opérateur borné

$\sigma(A)=\{\lambda\in\mathbb C:\ A-\lambda\text{ non inversible}\}$ ; fermé, inclus dans $\{\lvert\lambda\rvert\le\lVert A\rVert\}$ (Neumann). En dimension infinie un point du spectre n'est **pas** forcément une valeur propre.

| Opérateur | Spectre | Valeurs propres |
|---|---|---|
| $Af=xf$ sur $L^2(0,1)$ | $[0,1]$ | aucune ($xf=\lambda f$ p.p. $\Rightarrow f=0$) ; non compact |
| Décalage $S$ sur $\ell^2(\mathbb N)$, $S^*x=(x_1,x_2,\dots)$ | disque unité fermé | $S$ : aucune ; $S^*$ : $\lvert\lambda\rvert<1$ ($x_n=\lambda^nx_0$) |
| Projecteur $P\ne0,\mathrm{Id}$ | $\{0,1\}$ | $0,1$ ; $(P-\lambda)^{-1}=\frac P{1-\lambda}-\frac{\mathrm{Id}-P}\lambda$ |
| Volterra $V$ (sur $C$ ou $L^2$) | $\{0\}$ | aucune ($Vf=0\Rightarrow f=0$) ; $\lVert V^n\rVert=1/n!$ (sur $C$) |

Pour le décalage : $\sigma(S)\supset$ disque ouvert car $\sigma(S^*)=\overline{\sigma(S)}$, puis fermeture ; $\lVert S\rVert=1$ fournit l'inclusion.

> [!tip]- Volterra : norme $\ne$ rayon spectral
> Sur $C([0,1])$ : $V^nf(t)=\int_0^t\frac{(t-s)^{n-1}}{(n-1)!}f(s)ds$ (récurrence + Fubini), $\lVert V^n\rVert=1/n!$, donc $\mathrm{Id}-\lambda V$ est inversible $\forall\lambda$, d'inverse $g+\lambda\int_0^te^{\lambda(t-s)}g$. Sur $L^2(0,1)$ : $V^*Vf(x)=\int_x^1\!\int_0^tf$, valeurs propres $\lambda_k=((k+\frac12)\pi)^{-2}$ (fonctions $\cos((k+\frac12)\pi x)$, $f(1)=0$, $f'(0)=0$), donc $\lVert V\rVert=\frac2\pi$ (vérifié numériquement : $0{,}636619\ldots$) alors que le rayon spectral est $0$. Pour un non auto-adjoint, spectre $\not\Rightarrow$ norme. La condition $\lVert u\rVert<1$ de Neumann est suffisante, non nécessaire : la bonne quantité est $\lim\lVert u^n\rVert^{1/n}$.

## 2. Opérateurs compacts

$K$ compact : image de toute suite bornée a une sous-suite convergente.

- (a) rang fini $\Rightarrow$ compact ; (b) limite en norme de compacts est compacte (diagonale + $\varepsilon/3$), $BK$, $KB$ compacts ; (c) $x_n\rightharpoonup x\Rightarrow Kx_n\to Kx$ **fortement** ; (d) $K^*$ compact ($\lVert K^*y\rVert^2=\langle y,KK^*y\rangle$).
- Identité en dim. infinie : non compacte (suite orthonormée) ; diagonal $e_n\mapsto a_ne_n$ compact $\iff a_n\to0$.

> [!abstract] Alternative de Fredholm
> $K$ compact, $T=\mathrm{Id}-K$ : $\dim\ker T<\infty$, $\operatorname{Im}T$ fermée, et **$T$ injectif $\iff$ surjectif**.
> *Preuve.* $\ker T$ : $K=\mathrm{Id}$ dessus, boule compacte $\Rightarrow$ dimension finie (Riesz). Image fermée : $\lVert Tx\rVert\ge c\lVert x\rVert$ sur $(\ker T)^\perp$ (sinon $x_n$ unitaires, $Tx_n\to0$, $Kx_n\to$ extraction, $x_n\to x$ unitaire dans le noyau, absurde). Injectif non surjectif : $R_n=\operatorname{Im}T^n$ fermés strictement décroissants, $x_n\in R_n$ unitaires $\perp R_{n+1}$, $Kx_n-Kx_m=x_n-(Tx_n+x_m-Tx_m)$ avec parenthèse dans $R_{n+1}$ : $\lVert Kx_n-Kx_m\rVert\ge1$, contradiction. Réciproque par $K^*$ et $\ker T^*=(\operatorname{Im}T)^\perp$.

**Corollaire** : $\lambda\ne0$ dans $\sigma(K)$ est valeur propre de multiplicité finie ; pour tout $\varepsilon>0$ il n'y a qu'un nombre fini de valeurs propres de module $\ge\varepsilon$ (construction de $x_n\in F_n=\operatorname{Vect}(e_1..e_n)$, $x_n\perp F_{n-1}$, $\lVert Kx_n-Kx_m\rVert\ge\varepsilon$).

## 3. Auto-adjoints bornés

> [!abstract] Quotient de Rayleigh
> $A=A^*$ borné, $H\ne0$, $m=\inf_{\lVert x\rVert=1}\langle x,Ax\rangle$, $M=\sup_{\lVert x\rVert=1}\langle x,Ax\rangle$ : $\sigma(A)\subset[m,M]$, $m,M\in\sigma(A)$, $\lVert A\rVert=\max(\lvert m\rvert,\lvert M\rvert)$.

*Schéma.* $\lambda=a+ib$ : $\lVert(A-\lambda)x\rVert^2=\lVert(A-a)x\rVert^2+b^2\lVert x\rVert^2$ (spectre réel). $\lambda>M$ : Lax–Milgram. $M\in\sigma$ : $B=M-A\ge0$, $\lVert Bx\rVert^2\le\lVert B\rVert\langle x,Bx\rangle$ (Cauchy–Schwarz pour la forme positive), donc suite minimisante $\Rightarrow Bx_n\to0$. Norme : polarisation $4\operatorname{Re}\langle y,Ax\rangle\le N(\lVert x+y\rVert^2+\lVert x-y\rVert^2)=4N$.

> [!abstract] Hilbert–Schmidt
> $K$ compact auto-adjoint : base hilbertienne de vecteurs propres, valeurs propres réelles, non nulles de multiplicité finie, accumulation seulement en $0$.
> *Preuve.* $F=\overline{\bigoplus\ker(K-\mu)}$ stable, $F^\perp$ aussi ; $K'=K|_{F^\perp}$ compact auto-adjoint ; si $K'\ne0$, $\pm\lVert K'\rVert\in\sigma(K')$ est non nul donc valeur propre : absurde. Donc $F^\perp\subset\ker K\subset F$.

**Min-max (Courant–Fischer)** pour $K\ge0$ compact, $\mu_1\ge\mu_2\ge\dots$ : $\mu_n=\max_{\dim E=n}\min_{x\in E,\lVert x\rVert=1}\langle x,Kx\rangle$ (tout $E$ de dim. $n$ contient $x\perp e_1,\dots,e_{n-1}$).

> [!abstract] Laplacien de Dirichlet
> $\Omega\subset\mathbb R^d$ ouvert borné : base hilbertienne $(\varphi_n)$ de $L^2(\Omega)$, $\varphi_n\in H^1_0$, $0<\lambda_1\le\lambda_2\le\dots\to\infty$, $-\Delta\varphi_n=\lambda_n\varphi_n$ dans $\mathcal D'$.
> *Preuve.* $T:f\mapsto u\in H^1_0$ (Poincaré + Lax–Milgram) est borné $L^2\to H^1$, **compact** sur $L^2$ (Rellich, [[Livre F2 Hilbert distributions et Sobolev]]), symétrique, positif, injectif ; Hilbert–Schmidt, $\lambda_n=1/\mu_n$.
> Et $\lambda_n(\Omega)=\min_{\dim E=n,\,E\subset H^1_0}\max_{u\in E}\frac{\lVert\nabla u\rVert^2}{\lVert u\rVert^2}$, d'où **monotonie** : $\Omega\subset\Omega'\Rightarrow\lambda_n(\Omega')\le\lambda_n(\Omega)$ (confiner augmente les niveaux).

> [!example]- $\zeta(2)$ comme trace (vérifié)
> Sur $]0,\pi[$, $-u''=f$, $u(0)=u(\pi)=0$ : noyau de Green $G(x,y)=\min(x,y)(\pi-\max(x,y))/\pi$, base propre $\varphi_n=\sqrt{2/\pi}\sin nx$, $T\varphi_n=n^{-2}\varphi_n$. Trace : $\sum n^{-2}=\int_0^\pi\frac{x(\pi-x)}\pi dx=\frac{\pi^2}6$. Relie une valeur de $\zeta$ à un spectre, **sans rien dire** sur les zéros : l'idée de Hilbert–Pólya (opérateur dont le spectre serait les ordonnées des zéros) est tout autre chose ([[Livre RH3 Matrices aleatoires et corps finis]]).

## 4. Calcul fonctionnel, Riesz–Markov, théorème spectral borné

- **Calcul continu** : $A=A^*$ borné : unique morphisme isométrique $C(\sigma(A))\to\mathcal L(H)$, $1\mapsto\mathrm{Id}$, $\lambda\mapsto A$, $\bar f(A)=f(A)^*$, $f\ge0\Rightarrow f(A)\ge0$. Preuve : $\sigma(P(A))=P(\sigma(A))$, $\lVert P(A)\rVert^2=\lVert\bar PP(A)\rVert=\max_{\sigma(A)}\lvert P\rvert^2$ (Rayleigh), Weierstrass.
- **Riesz–Markov** ($K$ compact métrique) : $\ell:C(K)\to\mathbb C$ positive $\Rightarrow\ell(f)=\int fd\mu$, $\mu$ borélienne finie unique. (Mesure extérieure $\mu^*(E)=\inf_{U\supset E}\sup\{\ell(f):0\le f\le1,\operatorname{supp}f\subset U\}$, partition de l'unité, Carathéodory.)
- **Mesure spectrale** : $\langle x,f(A)x\rangle=\int fd\mu_x$, $\mu_x(\sigma)=\lVert x\rVert^2$.
- **Théorème spectral (forme multiplicative)** : $\exists(Y,\nu)$ $\sigma$-fini, $h$ réelle bornée mesurable, $W:H\to L^2(Y,\nu)$ unitaire, $WAW^{-1}=M_h$. *Preuve* : sous-espaces cycliques $H_x=\overline{\{f(A)x\}}\cong L^2(\mu_x)$ ($C(K)$ dense dans $L^2(\mu)$) ; $H=\bigoplus H_{x_k}$ par Gram–Schmidt sur une suite dense.
- **Calcul borélien** : $f(A)=W^{-1}M_{f\circ h}W$, indépendant de $W$ ; convergence simple bornée $\Rightarrow f_n(A)x\to f(A)x$ ; tout borné commutant avec $A$ commute avec $f(A)$.

## 5. Opérateurs non bornés

- Domaine **dense** $D(A)$ ; $D(A^*)=\{y:\exists z,\ \langle y,Ax\rangle=\langle z,x\rangle\ \forall x\in D(A)\}$. **Symétrique** : $\langle y,Ax\rangle=\langle Ay,x\rangle$ sur $D(A)$ ; **auto-adjoint** : $A=A^*$, *domaines compris*. Spectre : $\lambda$ tel que $A-\lambda:D(A)\to H$ n'est pas bijectif d'inverse borné.
- **Critère fondamental** : $A$ symétrique est auto-adjoint $\iff A+i$ et $A-i$ surjectifs. ($\Leftarrow$ : $\ker(A^*-i)=(\operatorname{Im}(A+i))^\perp=0$ ; $\Rightarrow$ : $\lVert(A\pm i)x\rVert^2=\lVert Ax\rVert^2+\lVert x\rVert^2$, image fermée, orthogonal $=\ker(A\mp i)=0$.)
- **Théorème spectral général** : $A=A^*$ est unitairement équivalent à $M_h$ ($h$ réelle mesurable, domaine $\{g\in L^2:hg\in L^2\}$). *Schéma* : $R=(A+i)^{-1}$, $C=RR^*=(A^2+1)^{-1}\in\,]0,1]$ injectif ; $P_n=\mathbf 1_{]\frac1{n+1},\frac1n]}(C)$, $\sum P_n=\mathrm{Id}$ ; sur $P_nH$, $A$ est borné auto-adjoint ; on applique le cas borné à chaque $A_n$.
- **Conséquences** : (a) $\lambda\in\sigma(A)\iff\nu(\lvert h-\lambda\rvert<\varepsilon)>0\ \forall\varepsilon$, donc $\sigma(A)\subset\mathbb R$ ; (b) $\inf\sigma(A)=\inf_{x\in D(A),\lVert x\rVert=1}\langle x,Ax\rangle$ ; (c) $U(t)=e^{-itA}$ groupe unitaire fortement continu, $iU'x=AUx$ sur $D(A)$ (moitié du théorème de **Stone**, réciproque **[admise]**). C'est pourquoi la mécanique quantique exige l'**auto-adjonction** et pas seulement la symétrie ([[Maths 05 Fourier et mecanique quantique]]).
- **Critère de Weyl** : $\lambda\in\sigma(A)\iff\exists x_n\in D(A)$ unitaires, $(A-\lambda)x_n\to0$.

> [!example]- L'impulsion sur un segment : le domaine change tout
> $Au=-iu'$ sur $H^1(0,1)$. Avec $D(A_0)=\{u(0)=u(1)=0\}$ : $A_0^*$ a pour domaine **$H^1$ entier** ; $A_0$ symétrique non auto-adjoint. Avec $D(A_\theta)=\{u(1)=e^{i\theta}u(0)\}$ : auto-adjoint (terme de bord nul ; $(A_\theta\pm i)u=f\Leftrightarrow u'=\pm u+if$, condition au bord résoluble car $\lvert e^{\pm1}\rvert\ne1$), spectre $\{\theta+2\pi n\}$, vecteurs $e^{i(\theta+2\pi n)x}$ formant une base. Même expression différentielle, spectres différents : les conditions aux limites sont de la physique.

> [!example]- Oscillateur harmonique $H=-\frac{d^2}{dx^2}+x^2$
> $a=\frac d{dx}+x$, $a^\dagger=-\frac d{dx}+x$ : $H=a^\dagger a+1$, $[a,a^\dagger]=2$, $Ha^\dagger=a^\dagger(H+2)$. $\psi_0=e^{-x^2/2}$ ($a\psi_0=0$), $\psi_n=(a^\dagger)^n\psi_0$ : $H\psi_n=(2n+1)\psi_n$. Complétude : si $f\perp x^ne^{-x^2/2}$, $F(\xi)=\int fe^{-x^2/2}e^{-ix\xi}$ est analytique entière de dérivées nulles en $0$, donc $F=0$ et $f=0$. Réalisation auto-adjointe via les coefficients : spectre $\{2n+1\}$, gap $2$ (valeurs propres vérifiées numériquement : $1{,}0000,\,3{,}0000,\,5{,}0000,\,7{,}0000$). Pont avec les phonons : [[Maths 05 Fourier et mecanique quantique]].

> [!example]- Particule libre massive et critère de Weyl
> $\omega_m$ : multiplication de Fourier par $\sqrt{\lvert\xi\rvert^2+m^2}$ sur son domaine naturel : auto-adjoint (multiplication réelle, $g=f/(h\pm i)$), spectre $[m,\infty[$ (image essentielle), **aucune valeur propre** (ensembles de niveau = sphères, de mesure nulle). Avec le vide d'énergie $0$, le spectre de la théorie a un **gap $m$** (« gap de masse ») ; pour $m=0$ (photon) pas de gap. La difficulté de Yang–Mills : le lagrangien classique n'a pas de terme de masse ([[Livre YM1 Champs de jauge et instantons]]).

## 6. Gap spectral

> [!abstract] Définition et trois formulations
> $\mathsf H\ge0$ auto-adjoint, $\Omega$ unitaire engendrant $\ker\mathsf H$ (le **vide**). Gap $\ge\Delta>0$ : $\sigma(\mathsf H)\subset\{0\}\cup[\Delta,\infty)$. Équivalent à (b) $\langle x,\mathsf Hx\rangle\ge\Delta\lVert x\rVert^2$ pour $x\perp\Omega$, et à (c) $\lVert e^{-t\mathsf H}x\rVert\le e^{-\Delta t}\lVert x\rVert$ pour $x\perp\Omega$, $t\ge0$.
> Conséquence directe : $\lVert e^{-t\mathsf H}-\Pi\rVert\le e^{-\Delta t}$, $\Pi$ projecteur sur $\mathbb C\Omega$.

*Schéma.* $\Omega^\perp$ réduit $\mathsf H$ ; $\mathsf H'=\mathsf H|_{\Omega^\perp}$ sans noyau ; si $\sigma(\mathsf H')\cap\,]0,\Delta[=\varnothing$, un éventuel $0\in\sigma(\mathsf H')$ serait isolé donc valeur propre (représentation multiplicative), exclu ; donc $h'\ge\Delta$ p.p. et $e^{-th'}\le e^{-t\Delta}$. Réciproquement une fonction portée par $\{h'<\Delta'\}$ contredit (c) pour $t$ grand.

> [!warning]- Correction : décroissance des corrélations (remarque après le théorème du gap)
> **Source** : « $\lvert\langle x,e^{-t\mathsf H}y\rangle\rvert\le e^{-\Delta t}\lVert x\rVert\lVert y\rVert$ » présenté comme « corrélations avec tout état orthogonal au vide ».
> **Version correcte** : ceci n'est vrai que si $x$ ou $y$ est orthogonal à $\Omega$ ; sinon, pour $x=y=\Omega$ le membre de gauche vaut $1>e^{-\Delta t}$. La forme générale est la **corrélation connexe** :
> $$\big\lvert\langle x,e^{-t\mathsf H}y\rangle-\langle x,\Omega\rangle\langle\Omega,y\rangle\big\rvert\le e^{-\Delta t}\lVert x\rVert\lVert y\rVert,$$
> car $e^{-t\mathsf H}-\Pi=e^{-t\mathsf H}(\mathrm{Id}-\Pi)$ est de norme $\le e^{-\Delta t}$.

> [!example]- Chaîne d'Ising 1D : Perron–Frobenius et gap (vérifié numériquement)
> $T$ réelle symétrique à coefficients $>0$, $M$ sa plus grande valeur propre : $M$ simple, vecteur propre $>0$, $\lvert\lambda\rvert<M$ pour les autres ($\lvert\lambda\rvert\le\langle\lvert y\rvert,T\lvert y\rvert\rangle\le M$ ; égalité $\Rightarrow\lvert y\rvert>0$ ; $\lambda=-M$ exclu par le signe des termes diagonaux). Pour $T_{ss'}=e^{\beta ss'}$ : valeurs propres $2\cosh\beta$ (vecteur $(1,1)/\sqrt2$) et $2\sinh\beta$ ; avec $S=\operatorname{diag}(1,-1)$,
> $$\langle s_0s_r\rangle=\frac{\operatorname{Tr}(ST^rST^{N-r})}{\operatorname{Tr}T^N}\xrightarrow[N\to\infty]{}(\tanh\beta)^r=e^{-\Delta r},\qquad\Delta=-\ln\tanh\beta=-\ln\frac{2\sinh\beta}{2\cosh\beta}.$$
> Vérification numérique ($\beta=0{,}8$, $r=3$, $N=400$) : $0{,}292804$ des deux côtés. Longueur de corrélation $1/\Delta$, divergente quand $\beta\to\infty$. Le gap de la matrice de transfert est exactement ce qu'on cherche (sans la dimension 1 ni la dimension finie) pour Yang–Mills sur réseau ([[Livre YM2 Axiomes reseau et ecart de masse]]) ; voir aussi [[Maths 09 Physique statistique et dictionnaire]].

> [!tip]- Stabilité d'un gap sous perturbation bornée, et ses limites
> $\mathsf H$ auto-adjoint, $\mathsf V$ borné auto-adjoint, $v=\lVert\mathsf V\rVert$ : $\mathsf H+\mathsf V$ (domaine $D(\mathsf H)$) est auto-adjoint (critère $\pm i\mu$, $\mu>v$ : $\lVert\mathsf V(\mathsf H\pm i\mu)^{-1}\rVert\le v/\mu<1$) ; $\lVert(\mathsf H-z)^{-1}\rVert\le1/\operatorname{dist}(z,\sigma(\mathsf H))$ ; tout $z\in\sigma(\mathsf H+\mathsf V)$ est à distance $\le v$ de $\sigma(\mathsf H)$. Gap $\Delta>2v\Rightarrow\sigma\subset[-v,v]\cup[\Delta-v,\infty)$, deux blocs séparés d'au moins $\Delta-2v$. **Inutilisable** pour $\mathsf V=\sum_{x\in\Lambda}\mathsf v_x$ : $v\sim\lvert\Lambda\rvert$. Il faut des méthodes uniformes en volume (développements en amas, localité).

> [!question]- Piste : un gap doit être uniforme en volume
> Sur un cercle de longueur $L$, $\mathsf H=k^2+m^2$, $k\in\frac{2\pi}L\mathbb Z$ : l'écart entre les deux premières valeurs est $(2\pi/L)^2\to0$ ; de même $\sqrt{m^2+(2\pi/L)^2}-m\to0$ pour $\sqrt{k^2+m^2}$. À volume fini, un écart est **automatique** (spectre discret) et sans signification ; le gap de masse est l'énergie du premier état excité mesurée depuis le vide, bornée **uniformément en $L$** et dans la limite de maille nulle. C'est la difficulté de [[Livre YM2 Axiomes reseau et ecart de masse]] (voir [[Livre 00 Etat de l art et structures communes]]).

---

## Voir aussi
- [[Livre F1 Espaces metriques normes et Lebesgue]], [[Livre F2 Hilbert distributions et Sobolev]] — prérequis directs.
- [[Livre F4 Analyse complexe et fonctions entieres]] — suite du livre (chap. 6).
- [[Livre YM1 Champs de jauge et instantons]], [[Livre YM2 Axiomes reseau et ecart de masse]] — gap de masse.
- [[Livre NS2 Stokes Leray et solutions faibles]] — opérateur de Stokes, Galerkin par bases propres.
- [[Livre RH3 Matrices aleatoires et corps finis]] — spectre et zéros (Hilbert–Pólya).
- [[Maths 02 Operateurs et theorie spectrale]], [[Maths 05 Fourier et mecanique quantique]], [[Maths 06 Fourier ponts vers Bethe]].
- [[GHD 08 Matrices aleatoires et Hermite]] — oscillateur harmonique et polynômes d'Hermite.

> [!warning]- Erreurs corrigées dans les sources
> Relecture complète du chapitre 5 (cours, compléments, exercices, test) ; preuves vérifiées (Fredholm, Rayleigh, Hilbert–Schmidt, Riesz–Markov, spectral borné/non borné, critère $A\pm i$, gap) et calculs numériques : $\lVert V\rVert_{L^2}=2/\pi$, $\zeta(2)$ par la trace, spectre de l'oscillateur, corrélations d'Ising, puits delta. Une seule inexactitude réelle :
> - **Remarque (c) du théorème du gap** : borne de corrélation énoncée sans l'hypothèse d'orthogonalité au vide ; fausse pour $x=y=\Omega$. Corrigée par la **corrélation connexe** (voir encadré ci-dessus).
> Précisions mineures :
> - **Critère de surjectivité** pour $\mathsf H+\mathsf V$ : la source applique le critère à $(\mathsf H+\mathsf V)/\mu$ ; correct car $(\mathsf H+\mathsf V)/\mu\pm i=(\mathsf H+\mathsf V\pm i\mu)/\mu$, rendu explicite.
> - **Théorème spectral général** : l'estimation « $\lVert R^*y\rVert\le(n+1)\lVert x\rVert$ » est valide mais non optimale ; on a $\lVert R^*y\rVert^2=\langle y,x\rangle\le(n+1)\lVert x\rVert^2$, i.e. $\lVert R^*y\rVert\le\sqrt{n+1}\lVert x\rVert$.
> - **Idée de Hilbert–Pólya** : la source la décrit à juste titre comme une heuristique (« attribuée ») ; aucun énoncé vérifié ici sur les zéros.
