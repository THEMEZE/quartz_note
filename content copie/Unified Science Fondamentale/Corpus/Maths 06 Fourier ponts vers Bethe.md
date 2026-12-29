---
title: "Maths 06 : Fourier, EDP et ponts vers Bethe"
tags: [maths, fourier, edp, d-alembert, lieb-liniger, bethe, wiener-hopf, ist, errata, pistes]
---

# Fourier, EDP et ponts vers les états de Bethe

> [!abstract] En bref
> **A.** Fourier et EDP linéaires : d'Alembert (preuves, Cauchy, images, énergie, solutions faibles), table « EDP $\to$ EDO en $k$ » (corde, Schrödinger, chaleur, Helmholtz, Maxwell).
> **B.** Ponts vers Lieb–Liniger : le noyau de Lieb est le multiplicateur $e^{-c|\xi|}$ ; état à deux corps en espace de Fourier ; **autodualité** des fermions piégés et du GUE ; quart de période ; formule de trace de l'IST $=$ Plancherel non linéaire.
> **C.** Les quatre pistes de recherche de l'auteur, avec statuts et vérifications refaites. **D.** Errata de l'annexe (20 points) et corrections nouvelles.
> Outils : [[Maths 03 Transformee de Fourier L1 L2]], [[Maths 04 Distributions peigne et Poisson]], [[Maths 05 Fourier et mecanique quantique]].

## A. Fourier et EDP

### A.1 Équation de d'Alembert

Corde de masse linéique $\mu$, tension $F$ : $\partial_t^2y=c^2\partial_x^2y$, $c=\sqrt{F/\mu}$ (exemple : $F=50$ N, $\mu=0{,}02$ kg/m, $c=50$ m/s).

> [!success] Théorème de d'Alembert
> $y\in C^2(\mathbb R^2)$ est solution ssi $y=f(x-ct)+g(x+ct)$, $f,g\in C^2$, uniques à une constante additive opposée près.
> **Cauchy** : $y(x,0)=y_0\in C^2$, $\partial_ty(x,0)=v_0\in C^1$ ont l'unique solution $C^2$
> $$y(x,t)=\tfrac12[y_0(x-ct)+y_0(x+ct)]+\tfrac1{2c}\int_{x-ct}^{x+ct}v_0(s)ds.$$

> [!info]- Preuve 1 (changement de variables)
> ($\Leftarrow$) $\partial_t^2f(x-ct)=c^2f''=c^2\partial_x^2f(x-ct)$. ($\Rightarrow$) $u=x-ct$, $v=x+ct$ (jacobien $2c$), $w(u,v)=y(\frac{u+v}2,\frac{v-u}{2c})$ : $\partial_x=\partial_u+\partial_v$, $\partial_t=c(\partial_v-\partial_u)$, $\partial_x^2-\frac1{c^2}\partial_t^2=4\partial_u\partial_v$. Donc $\partial_u\partial_vw=0$ (Schwarz) : $\partial_vw$ ne dépend pas de $u$ ($\mathbb R$ intervalle), $\partial_vw=G'(v)$, $w=f(u)+G(v)$.
> Unicité : $f-\tilde f(u)=-(g-\tilde g)(v)$ pour tous $(u,v)$ : constantes.

> [!info]- Preuve 2 (factorisation) — et une rédaction à corriger dans le cours
> $\partial_t^2-c^2\partial_x^2=(\partial_t-c\partial_x)(\partial_t+c\partial_x)$. Soit $z=(\partial_t+c\partial_x)y$ : $(\partial_t-c\partial_x)z=0$, et $\frac d{dt}z(x_0-ct,t)=\partial_tz-c\partial_xz=0$ : $z$ est constante sur $x+ct=\text{cte}$, $z=h(x+ct)$. Solution particulière de $(\partial_t+c\partial_x)y=h(x+ct)$ : $y_p=\frac1{2c}H(x+ct)$, $H'=h$ ; homogène : $f(x-ct)$.
> Le texte du cours contient une première phrase fausse (« $z$ est constante sur les droites $x-ct=$ cte ») corrigée immédiatement par « Reprenons… » ; seule la version ci-dessus est à retenir.

> [!info]- Preuve de la formule de Cauchy
> $f=\frac12y_0-\frac1{2c}V$, $g=\frac12y_0+\frac1{2c}V$ avec $V'=v_0$ : $f+g=y_0$ et $\partial_ty|_0=c(g'-f')=c\cdot v_0/c=v_0$. Unicité par le théorème de d'Alembert.

**Domaine.** Sur $\Omega\subsetneq\mathbb R^2$ la conclusion peut être fausse : il faut que l'intersection de $\Omega$ avec chaque droite $u=$ cte ou $v=$ cte soit connexe (vrai dans la bande $[0,L]\times\mathbb R$).

> [!success] Énergie et unicité (bande)
> $y\in C^2([0,L]\times[0,T])$, $y(0,t)=y(L,t)=0$ (ou $\partial_xy=0$) : $\mathcal E=\frac12\int_0^L(\mu\,\partial_ty^2+F\,\partial_xy^2)dx$ est constante. Le problème aux limites avec données $(y_0,v_0)$ a au plus une solution.

*Preuve* : $\dot{\mathcal E}=\int\partial_ty(\mu\partial_t^2y-F\partial_x^2y)dx+F[\partial_xy\,\partial_ty]_0^L=0$.

> [!success] Corde fixée aux deux bouts (méthode des images)
> Données compatibles ($y_0(0)=y_0(L)=0$, $y_0''(0)=y_0''(L)=0$, $v_0(0)=v_0(L)=0$) prolongées en fonctions impaires $2L$-périodiques : la solution est la restriction de d'Alembert, $2L/c$-périodique en temps. Réflexion : $g(s)=-f(-s)$ en $x=0$.

**Séparation des variables** : $X''+\lambda X=0$, $X(0)=X(L)=0$ donne $\lambda_N=(N\pi/L)^2$, $\omega_N=N\pi c/L$, $f_N=Nf_1$, $f_1=c/2L$. La solution générale est $y=\sum_N[a_N\cos\omega_Nt+\frac{b_N}{\omega_N}\sin\omega_Nt]\varphi_N$, $\varphi_N=\sqrt{2/L}\sin\frac{N\pi x}L$, avec $\mathcal E=\frac12\sum\mu(b_N^2+\omega_N^2a_N^2)$ (Parseval). L'ansatz produit n'est pas une restriction : on **projette** sur la base propre de $A_D=-d^2/dx^2$. Tout est détaillé (théorie spectrale, forçage, résonance, Green) dans [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]] et [[Maths 02 Operateurs et theorie spectrale]] ; ici seulement le lien : $\sin(k_Nx)\cos\omega_Nt=\frac12[\sin k_N(x-ct)+\sin k_N(x+ct)]$ (deux ondes contra-propagatives).

> [!example]- Forçage de Melde : réponse et résonance
> $y(0,t)=ae^{i\omega t}$, $y(\ell,t)=0$, $\ell=0{,}5$ m, $k=\omega/c$ : si $\sin k\ell\ne0$, $Y(x)=a\frac{\sin k(\ell-x)}{\sin k\ell}$ unique ; si $\sin k\ell=0$ ($f=Nf_1$, $f_1=50$ Hz) aucune solution de cette forme (résonance), $k^2\in\sigma(A_D)$. Avec amortissement ($k=k_r+ik_i$) : $|\sin k\ell|^2=\sin^2k_r\ell+\sinh^2k_i\ell\ge\sinh^2k_i\ell>0$, amplitude finie $\propto1/k_i$. Le maximum de $|\sin k(\ell-x)|$ vaut $1$ dès que $f\ge f_1/2$. Attention au signe temporel : notation $e^{+i\omega t}$ comme [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]] ; voir le tableau d'incohérences de [[Maths 03 Transformee de Fourier L1 L2]].

**Solutions faibles** : $f\in L^1_{\rm loc}$, $f(x-ct)$ résout d'Alembert dans $\mathcal D'$ ([[Maths 04 Distributions peigne et Poisson]]). Énergie finie ($H^1\times L^2$) : formule de d'Alembert avec $y_0\in H^1_{\rm loc}$, $v_0\in L^2_{\rm loc}$.

### A.2 Principe : EDP linéaire à coefficients constants $\to$ EDO en $k$

$\mathcal F_x$ envoie $\partial_x\mapsto i\gamma k$ ([[Maths 03 Transformee de Fourier L1 L2]]).

| EDP | Équation en $k$ | Solution |
|---|---|---|
| d'Alembert | $\ddot{\tilde y}+c^2\gamma^2k^2\tilde y=0$ | $\tilde y=Ae^{-ic\gamma kt}+Be^{ic\gamma kt}$, soit $F(x-ct)+G(x+ct)$ |
| Schrödinger libre | $i\hbar\partial_t\tilde\psi=\frac{p^2}{2m}\tilde\psi$ | $\tilde\psi_0(p)e^{-ip^2t/2m\hbar}$ |
| chaleur $\partial_tu=D\partial_x^2u$ | $\partial_t\tilde u=-D\gamma^2k^2\tilde u$ | $\tilde u_0e^{-D\gamma^2k^2t}$, $u=G_t*u_0$, $G_t=\frac{e^{-x^2/4Dt}}{\sqrt{4\pi Dt}}$ |
| Helmholtz $(\Delta+k_0^2)u=-s$ | $\tilde u=\tilde s/(|\bm k|^2-k_0^2)$ | pôles sur $|\bm k|=k_0$ : $k_0\to k_0+i0$ (onde sortante), $G=\frac{e^{ik_0r}}{4\pi r}$ |
| Maxwell (vide) | $\bm k\cdot\tilde{\bm E}=0$, $\partial_t^2\tilde{\bm E}=-c^2|\bm k|^2\tilde{\bm E}$ | ondes planes transversales, $\omega=c|\bm k|$, 2 polarisations |

Les facteurs oscillants (Schrödinger, unitaire, réversible) deviennent des exponentielles décroissantes (chaleur, irréversible) par $t\to-i\tau$, $D=\hbar/2m$. Schémas numériques : [[Calcul 02 Equation de la chaleur et schemas]]. Étalement du paquet : [[Maths 05 Fourier et mecanique quantique]].

> [!warning] Convention dans la ligne d'Alembert
> Le cours écrit $\tilde y=Ae^{-ickt}+Be^{ickt}$ « avec $\gamma=1$ » : sans cette hypothèse, la pulsation est $c\gamma|k|$. Voir aussi le signe temporel (physique $e^{-i\omega t}$ contre $e^{+i\Omega t}$ de Melde).

## B. Ponts vers Lieb–Liniger

Modèle $H_N=-\sum_j\partial_{x_j}^2+2c\sum_{i<j}\delta(x_i-x_j)$ ($\hbar=2m=1$). Statuts : $\mathrm{D}$ dérivé ici, $\mathrm{N}$ vérifié numériquement. Suite : [[GHD 01 Quantification et champ moyen]], [[GHD 02 Ansatz de Bethe et limite thermodynamique]].

### B.1 Le noyau de Lieb comme multiplicateur de Fourier

$K(\lambda)=\frac{2c}{c^2+\lambda^2}$, $\mathcal T=K*/2\pi$.

> [!success] Symbole
> Pour $\gamma=1$, $\alpha=1$ : $\mathcal F[\mathcal Tf]=e^{-c|\xi|}\mathcal Ff$ : $\mathcal T$ est le multiplicateur $\hat{\mathcal T}(\xi)=e^{-c|\xi|}\in(0,1]$ (indépendant de $\alpha$). $1-\mathcal T$ (équation de Lieb $\rho-\mathcal T\rho=\frac1{2\pi}$ à volume infini) a pour symbole $1-e^{-c|\xi|}\sim c|\xi|$ en $0$ : autoadjoint, positif, **non inversible à inverse borné** sur $L^2(\mathbb R)$ (spectre continu accumulé en $0$). L'inversion n'a de sens qu'à rapidités confinées $[-q,q]$ (déterminant de Fredholm) ou habillée $(1-\mathcal T\nu)^{-1}$, $0\le\nu<1$ ($\|\mathcal T\nu\|<1$).

*Preuve* : $\int e^{-c|x|}e^{-i\lambda x}dx=\frac{2c}{c^2+\lambda^2}$ ([[Maths 04 Distributions peigne et Poisson]]), donc par inversion $\int K(\lambda)e^{-i\xi\lambda}d\lambda=2\pi e^{-c|\xi|}$ ; la convolution donne le multiplicateur $\hat K/2\pi$. Vérifié N : $2\pi e^{-c\xi}$ à $10^{-6}$ pour $c=1{,}3$, $\xi=0{,}5;1;2$.

### B.2 État à deux corps en espace de Fourier

Coordonnée relative $x=x_1-x_2$ : $-\psi''+c\,\delta(x)\psi=k^2\psi$, $k=(k_1-k_2)/2$. Saut $\psi'(0^+)-\psi'(0^-)=c\,\psi(0)$ ; solution paire de Bethe $\psi_k=\cos k|x|+\frac c{2k}\sin k|x|$.

> [!success] Équation de Bethe à deux corps dans l'espace $q$ ($\alpha=(2\pi)^{-1/2}$, $\gamma=1$, $\psi_k(0)=1$)
> $$(q^2-k^2)\tilde\psi_k(q)=-c\,\alpha\,\psi_k(0),\qquad \tilde\psi_k(q)=\sqrt{\tfrac\pi2}[\delta(q-k)+\delta(q+k)]-\frac c{\sqrt{2\pi}}\,\mathrm{PV}\frac1{q^2-k^2}.$$

*Preuve* : $\delta\psi=\psi(0)\delta$ a pour transformée $\alpha\psi(0)$ ; $\cos kx$ a pour transformée $\sqrt{2\pi}\cdot\frac12[\delta(q-k)+\delta(q+k)]$ ; $\sin k|x|=\operatorname{sgn}(x)\sin kx$ a pour transformée $-2k\alpha\,\mathrm{PV}\frac1{q^2-k^2}$ (table de [[Maths 04 Distributions peigne et Poisson]] et décalage en fréquence : $\frac1{2i}[S(q-k)-S(q+k)]$). Cohérence : $\beta\int\tilde\psi_k=1$ car $\mathrm{PV}\!\int\frac{dq}{q^2-k^2}=0$.
L'interaction de contact est de rang un en Fourier ($\delta\mapsto$ constante) : c'est ce qui rend le problème soluble par ondes planes ; le pôle principal porte le déphasage de Bethe.

> [!warning] Correction : déphasage $\theta=-2\arctan(\lambda/c)$ avec $\lambda=k_1-k_2=2k$
> La source écrit $\theta=-2\arctan(k/c)$ **avec** $k=(k_1-k_2)/2$ : facteur 2 manquant. De $\psi_k=A\cos(k|x|-\delta)$, $\tan\delta=\frac c{2k}$, on obtient $2\delta=\pi-2\arctan\frac{2k}c$, i.e. $\theta=-2\arctan\frac{k_1-k_2}c$ modulo $2\pi$, la forme standard de Lieb–Liniger. **Vérifié** ($c=1{,}3$, $k=0{,}7$) : $2\delta=1{,}49676=\pi-2\arctan(2k/c)$ ; la forme « $-2\arctan(k/c)$ » donne $-0{,}988$ : incompatible.

### B.3 Autodualité des fermions piégés et du GUE

> [!success] Théorème
> $\Psi_N=\frac1{\sqrt{N!}}\det[\varphi_{j-1}(x_i)]$ (état fondamental de $N$ fermions libres dans $\frac12(p^2+x^2)$). Alors $\mathcal F^{\otimes N}\Psi_N=(-i)^{N(N-1)/2}\Psi_N$. Donc $|\Psi_N|^2=Z_N^{-1}\prod_{i<j}(x_i-x_j)^2e^{-\sum x_i^2}$ (loi des valeurs propres du GUE) est égale à la loi des **impulsions**, et $\rho_N=\sum_{n<N}\varphi_n^2$ vérifie $\rho_N^{\rm pos}=\rho_N^{\rm imp}$.

*Preuve* : multilinéarité du déterminant et $\mathcal F\varphi_n=(-i)^n\varphi_n$ ([[Maths 05 Fourier et mecanique quantique]]) : phase $\prod_{j=0}^{N-1}(-i)^j=(-i)^{N(N-1)/2}$ ; $\det[\varphi_{j-1}(x_i)]\propto\Delta(x)e^{-\sum x^2/2}$.
**Vérifié** N ($N=5$) : $\max|\rho^{\rm pos}-\rho^{\rm imp}|=2{,}6\cdot10^{-12}$. Exact à $N$ fini ; faux pour les $\beta$-ensembles de Hermite avec $\beta\ne2$ (pas de structure de Slater). Le demi-cercle $\rho_N(x)\simeq\frac1\pi\sqrt{2N-x^2}$ (Plancherel–Rotach, cité de mémoire ; normalisation $\int=N$ vérifiée) décrit aussi la distribution d'impulsions. Matrices aléatoires : [[GHD 08 Matrices aleatoires et Hermite]], [[Livre RH3 Matrices aleatoires et corps finis]].

### B.4 Quart de période

> [!success] Quart de période
> $H=\frac12(P^2+X^2)$ ($\hbar=m=\omega=1$) : $e^{-itH}=e^{-it/2}\mathcal F_t$, donc $\psi(\pi/2)=e^{-i\pi/4}\mathcal F\psi(0)$ : la densité spatiale à $T/4$ est la distribution d'impulsion initiale, pour tout état libre initial. Pour $N$ particules sans interaction : $|\Psi(\cdot,T/4)|^2=|\mathcal F^{\otimes N}\Psi_0|^2$.
> **Tonks–Girardeau** ($c=\infty$) : $|\Psi_B|=|\Psi_F|$ à tout instant (Bose–Fermi), donc la densité bosonique à $T/4$ est la distribution d'impulsions du **fermion libre associé** = distribution des **rapidités** initiales (pas l'impulsion bosonique).

> [!warning] Convention de masse
> Cette proposition utilise $m=1$ ($H=\frac12(P^2+X^2)$) tandis que $H_N$ de Lieb–Liniger a $2m=1$. Avec $2m=1$ et $V=\frac12m\omega^2x^2$, l'orbite dans le plan $(x,\lambda)$ est une ellipse ; elle devient un cercle après changement d'échelle de $\lambda$ (ou de $x$), et le quart de période reste $T/4=\pi/2\omega$ (non revérifié). À expliciter dans toute application.

### B.5 La diffusion inverse comme Fourier non linéaire

NLS focalisante $i\psi_t=-\psi_{xx}-2|\psi|^2\psi$, Zakharov–Shabat $v_x=(-i\lambda\sigma_3+Q)v$, $Q=\begin{pmatrix}0&q\\-\bar q&0\end{pmatrix}$ ; données $a(\lambda),b(\lambda)$, $|a|^2+|b|^2=1$ ($\lambda$ réel). Born : $b(\lambda)\simeq\tilde q(2\lambda)$ ($\alpha=\gamma=1$) : exactement Fourier.

> [!success] Plancherel comme limite de la formule de trace (Zakharov–Shabat 1972, cité de mémoire)
> $$\|q\|_2^2=-\frac1\pi\int_{\mathbb R}\ln|a(\lambda)|^2d\lambda+4\sum_j\operatorname{Im}\lambda_j,\qquad-\ln|a|^2=-\ln(1-|b|^2)=|b|^2+O(|b|^4).$$
> Au niveau de Born : $\frac1\pi\int|\tilde q(2\lambda)|^2d\lambda=\|q\|_2^2$ (Plancherel non normalisé : $\|\tilde q\|^2=2\pi\|q\|^2$, d'où le facteur $\frac12$ de $\lambda\mapsto2\lambda$).

Exemple $q=A\,\mathrm{sech}\,x$, $a=\Gamma(\frac12-i\lambda)^2/[\Gamma(\frac12-i\lambda+A)\Gamma(\frac12-i\lambda-A)]$ (Satsuma–Yajima, cité de mémoire) ; sans soliton pour $A<\frac12$ : $-\frac1\pi\int\ln|a|^2=2A^2=\|q\|^2$ à $10^{-12}$ (N, $A=0{,}3;\,0{,}4$) ; mais $\frac1\pi\int|b|^2=0{,}13263;\,0{,}18329$ : le poids perdu par rapport à Born est $0{,}0474;\,0{,}1367$.

## C. Pistes de recherche (statuts de l'auteur)

Statuts : D dérivé, N numérique, **C** conjecture, A analogie, † référence non vérifiée.

> [!question]- Piste 1 : $\det(1-\mathcal T_K)$, Kac–Akhiezer, Fisher–Hartwig, bosons
> **Contexte.** L'équation de Lieb confinée à $[-K,K]$ fait intervenir $\det(1-\mathcal T_K)$, opérateur de Wiener–Hopf tronqué de symbole $\sigma(\xi)=1-e^{-c|\xi|}$ ; sa croissance gouverne la norme de Gaudin et les corrections de taille finie.
> **Terme dominant (D).** Kac–Akhiezer, $\sigma>0$ lisse : $\ln\det\simeq2K\frac1{2\pi}\int\ln\sigma\,d\xi$, et $\int_{\mathbb R}\ln(1-e^{-c|\xi|})d\xi=-\pi^2/3c$ : $-\pi K/3c$.
> **Observation (N), $c=1$.** $r(K)=\ln\det(1-\mathcal T_K)+\pi K/3c$ = $0{,}654;\,0{,}814;\,0{,}980;\,1{,}149;\,1{,}319$ pour $K=8,\dots,128$ ; $(r(2K)-r(K))/\ln2=0{,}2305;\,0{,}2388;\,0{,}2437;\,0{,}2460\to\frac14$ ; dépendance en $K/c$ seulement (vérifiée : $c=2,K=32$ contre $c=1,K=16$ : accord à $10^{-12}$).
> **Conjecture (C).** $\ln\det(1-\mathcal T_K)=-\frac{\pi K}{3c}+\frac14\ln\frac Kc+C_0+o(1)$, $C_0\approx0{,}104$.
> **Arguments.** (a) $\sigma\sim c|\xi|$ en $0$ : singularité Fisher–Hartwig $|\xi|^{2\alpha}$, $\alpha=\frac12$ ; Toeplitz à symbole $|z-1|^{2\alpha}$ : $n^{\alpha^2}$ † (Fisher–Hartwig, Deift–Its–Krasovsky), soit $\frac14$ : cohérent (A, la version Wiener–Hopf continue demande un argument séparé). (b) Analogie physique (A) : $-\sum\ln(1-e^{-c|\xi|})$ est l'énergie libre d'un gaz de bosons de dispersion $|\xi|$ à température $1/c$ ; $-\pi K/3c$ est $-\ln Z$ d'un champ conforme ($c_{\rm CFT}=1$) sur une longueur $2K$ ; $\frac14\ln K$ : bord ou mode zéro.
> **Objections.** Kac–Akhiezer exige $\sigma>0$ ; ici $\sigma(0)=0$ ; le $\frac14$ pourrait être un exposant effectif de convergence lente. La constante n'est pas identifiée ($\ln[G(\frac32)^2/G(2)]$ n'est pas la bonne).
> **Vérification proposée.** Quadrature adaptative jusqu'à $K/c\sim10^3$ ; variante $\sigma_s=1-e^{-c|\xi|^s}$ (prédiction $s^2/4$) ; factorisation de Wiener–Hopf de $1-e^{-c|\xi|}$.
> **Refaite ici (N).** Même quadrature de Gauss–Legendre : 900 nœuds reproduisent le tableau (à $10^{-8}$ pour $K\le64$) ; pour $K=128$, 1500 nœuds donnent $r=1{,}31957$ (contre $1{,}31921$ à 900 nœuds), donc dernier quotient $0{,}2465$ (contre $0{,}2460$) et résidu $r-\frac14\ln K=0{,}1066$ ; la suite $0{,}1211;\,0{,}1133;\,0{,}1090;\,0{,}1066$ a des écarts successifs $0{,}0078;\,0{,}0043;\,0{,}0024$ (rapport $\approx0{,}55$), extrapolation $\approx0{,}104$ : compatible avec $C_0\approx0{,}104\pm0{,}003$. La constante de Fisher–Hartwig $\ln[G(\frac32)^2/G(2)]=0{,}1339$ est confirmée **différente** de $0{,}104$. $K=256$ avec 900 nœuds donne une valeur fausse ($0{,}48$ dans `chk2.py`) : sous-échantillonnage, ne pas l'utiliser.
> **Références.** Kac–Akhiezer, Widom, Böttcher–Silbermann, Deift–Its–Krasovsky †, Gaudin/Korepin ; voir [[GHD 02 Ansatz de Bethe et limite thermodynamique]].

> [!question]- Piste 2 : imagerie au quart de période à $c$ fini
> **Énoncé (C).** Avec $\nu$ fonction de remplissage de l'état initial dans le piège, la densité à $T/4$ serait $\rho(x,T/4)\approx\int d\lambda\,\delta(x-\lambda)\rho_s^{\rm init}\nu$ à des corrections en $1/c$ et en gradient. Cas limites : $c=0$ (condensat libre) $\to$ impulsion bosonique ; $c=\infty$ $\to$ rapidités (exact, §B.4). Existe-t-il une interpolation exacte en GHD ?
> **Argument de l'auteur.** GHD en piège : $\partial_t\nu+v^{\rm eff}\partial_x\nu+a^{\rm eff}\partial_\lambda\nu=0$. À $c=\infty$ : $v^{\rm eff}=\lambda$, $a^{\rm eff}=-x$, rotation rigide de période $T$ dans le plan $(x,\lambda)$, le quart de période échange $x$ et $\lambda$.
> **Objection / précision (nouvelle).** La source note $a^{\rm eff}=-(V')^{\rm dr}/(1)^{\rm dr}$ « -type ». Or l'habillage est linéaire et agit de la même façon sur les deux fonctions constantes : $(V')^{\rm dr}=V'\cdot1^{\rm dr}$, donc le rapport vaut $-V'(x)$ **pour tout $c$** (accord avec $\dot\lambda=-V'$, Hamilton avec $\lambda\equiv k$ et $p'(\lambda)=1$ ; formule générale de Doyon–Yoshimura citée de mémoire †). Ce n'est donc **pas** $a^{\rm eff}$ qui sort le flot de la rotation à $c$ fini, mais $v^{\rm eff}\ne\lambda$ dès que $\nu\ne0$ ; l'écart est $O(1/c)$ à l'ordre un et son effet cumulé sur $T/4$ est à quantifier. La GHD ne décrit pas les effets quantiques de taille finie. Dérivé, non vérifié numériquement.
> **Vérification proposée.** Simulation GHD en piège (schéma semi-lagrangien), comparer $\rho(x,T/4)$ à $\int\nu\rho_s\,d\lambda$ pour $c\in\{1,10,100\}$. Réfs : Minguzzi–Gangardt 2005 †, Wilson et al. 2020 †, Doyon–Yoshimura 2017 †. Voir [[GHD 06 Hydrodynamique generalisee]].

> [!question]- Piste 3 : défaut de non-linéarité de la formule de trace
> **Observation (N).** $q=A\,\mathrm{sech}\,x$ : $\Delta(A)=\|q\|^2-\frac1\pi\int|b|^2d\lambda=0{,}047;\,0{,}137;\,0{,}207$ pour $A=0{,}3;\,0{,}4;\,0{,}45$ (zéro au niveau de Born), rapports $\Delta/\|q\|^2=0{,}26;\,0{,}43;\,0{,}51$. Recalculé : $0{,}0474;\,0{,}1367;\,0{,}2073$ et $0{,}263;\,0{,}427;\,0{,}512$.
> **Question (C).** Comment $\Delta(q)=\frac1\pi\int[-\ln(1-|b|^2)-|b|^2]d\lambda\ge0$ se comporte-t-il pour des données aléatoires à phases indépendantes (gaz classique) ? Pour des champs gaussiens d'énergie $n$ et de spectre $S(k)$, le quotient $\Delta/\|q\|^2$ ne dépend-il que de $\gamma=c/n$ dans la limite classique ?
> **Lien.** Écart entre la distribution de rapidités du GGE classique et le spectre de Fourier de $\psi$ (Bogoliubov) : validité de « Bogoliubov $=$ rapidités à faible $c$ ». Vérification : transfert pour Zakharov–Shabat sur réalisations aléatoires, comparé à la TBA à $\gamma\ll1$. Réfs : Zakharov–Shabat †, Ablowitz–Segur †, Fokas †. Voir [[GHD 04 TBA GGE et susceptibilites]], [[QFT 09 Ponts phonons Bogoliubov et Lieb-Liniger]].

> [!question]- Piste 4 : sommes de Bethe, Poisson, bords, analogue discret
> **Motivation.** $a\sum f(na)-\int f$ est super-polynomialement petit pour $f\in\mathcal S$ ([[Maths 04 Distributions peigne et Poisson]]) ; les sommes de Bethe $\frac1L\sum_jf(\lambda_j)-\int\rho f$ ne le sont pas ($1/L^2$ ou $1/L$).
> **Énoncé (C).** Avec la fonction de comptage $z_L(\lambda_j)=I_j/L$ : $\sum_jf(\lambda_j)=L\int\rho_Lf+\sum_{m\ne0}L\int\rho_L f\,e^{2\pi imLz_L}d\lambda$ ; pour $f$ analytique les termes $m\ne0$ sont exponentiellement petits à l'intérieur ; les corrections d'Euler–Maclaurin viennent des bords $\pm q$.
> **Analogue discret (A).** À $N$ fini, $F_N$ et la matrice de Grünbaum $T_N$ ont des vecteurs propres communs ([[Maths 03 Transformee de Fourier L1 L2]]) ; reproduire le théorème d'autodualité avec le déterminant de Slater de $N$ vecteurs de $T_N$ sur $\mathbb Z_M$ : la loi du « GUE discret » (Hahn/Krawtchouk) est-elle invariante par $F_M^{\otimes N}$ ? (C, non testé.)
> **Vérification.** Corrections de Bethe à $c$ fini par régression en $1/L$ avec séparation bord/intérieur ; test numérique de l'invariance du DPP discret. Réfs : Euler–Maclaurin ; Korepin et al. † ; Grünbaum 1982 †.

## D. Errata de l'annexe (s10) et vérifications

**Les 20 points de l'annexe** (16 erreurs, 4 lacunes) ; où : [[Maths 03 Transformee de Fourier L1 L2]] (T3), [[Maths 04 Distributions peigne et Poisson]] (T4), [[Maths 05 Fourier et mecanique quantique]] (T5).

| # | Type | Correction | Note |
|---|---|---|---|
| 1 | erreur | dilatation $\mathcal F[f(\cdot/a)]=|a|\tilde f(ak)$ | T3 |
| 2 | erreur | Poisson : $\tilde f$, facteur $1/\alpha$, nœuds $2\pi n/\gamma a$ | T4 |
| 3 | erreur | $\delta\in\mathcal S'$ et non $\mathcal S$ | T4 |
| 4 | erreur | Plancherel : $\langle\tilde f,\tilde g\rangle=\frac{\bar\alpha}\beta\langle f,g\rangle$ ; unitaire ssi $|\alpha|=|\beta|$ | T3 |
| 5 | erreur | $\overline{\mathcal F}=\mathcal F^{-1}\to\mathcal F^*=\mathcal F^{-1}$ | T3 |
| 6 | erreur | diagramme d'unitaires $\to$ carré $L^1/C_0$ et Zak | T3 |
| 7 | erreur | $\mathcal F[g]$ : intégrer $g$ sur $\mathbb R$ (ou $\mathsf P_ag$ sur $[0,a]$) | T3 |
| 8 | erreur | Riesz–Fischer : base $e^{2\pi inx/a}$ | T3 |
| 9 | erreur | signe $e^{+i\pi\sigma_x/4}\sigma_ye^{-i\pi\sigma_x/4}=-\sigma_z$ | T5 |
| 10 | erreur | $\mathcal F=e^{i\pi/4}e^{-i\frac\pi2H}$, valeurs propres $(-i)^n$ | T5 |
| 11 | erreur | $\|a^\dagger\varphi\|^2=(\lambda+1)\|\varphi\|^2$ | T5 |
| 12 | erreur | coquille $\mathcal F^{-1}D\mathcal F^{-1}\to\mathcal FD\mathcal F^{-1}$ | T3 |
| 13 | erreur | espace test : $\mathcal S$ et non $C_c^\infty$ | T4 |
| 14 | erreur | $\langle p|p'\rangle$ : $\beta=\bar\alpha$ | T5 |
| 15 | erreur | fermeture $\iff$ base : orthonormalité requise | T5 |
| 16 | erreur | continuité : $|\omega(x)|\le k\|x\|$ ; $p^{-1}+q^{-1}=1$ | T5 |
| 17 | manque | lemme de $N$ (simplicité, complétude) | T5 |
| 18 | manque | Riemann–Lebesgue, inversion, Plancherel, densité | T3 |
| 19 | manque | convolution, « morphisme d'algèbres » à constante près | T3 |
| 20 | manque | domaines, autoadjonction, Weyl, SvN, unicité de $\mathcal F$ | T5 |

(T3 = Maths 03, T4 = Maths 04, T5 = Maths 05.)

## Voir aussi
- [[Maths 03 Transformee de Fourier L1 L2]], [[Maths 04 Distributions peigne et Poisson]], [[Maths 05 Fourier et mecanique quantique]].
- [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]] : corde, forçage, Green ; convention $\mathcal F_{\alpha,\sigma}$.
- [[GHD 02 Ansatz de Bethe et limite thermodynamique]], [[GHD 03 Integrabilite Lax et QISM]], [[GHD 06 Hydrodynamique generalisee]], [[GHD 08 Matrices aleatoires et Hermite]].
- [[QFT 09 Ponts phonons Bogoliubov et Lieb-Liniger]], [[Livre RH3 Matrices aleatoires et corps finis]], [[Calcul 02 Equation de la chaleur et schemas]].

> [!warning]- Erreurs corrigées dans les sources
> 1. **Déphasage à deux corps** : $-2\arctan(k/c)$ avec $k=(k_1-k_2)/2$ est faux d'un facteur $2$ ; correct : $-2\arctan((k_1-k_2)/c)=-2\arctan(2k/c)$ (vérifié).
> 2. **Piste 2** : $a^{\rm eff}=-V'(x)$ pour tout $c$ par linéarité de l'habillage ; seul $v^{\rm eff}$ rompt la rotation (dérivé, non vérifié numériquement ; la formule générale de GHD est citée de mémoire).
> 3. **Masse** : oscillateur à $m=1$ (§7 de l'article) contre Lieb–Liniger à $2m=1$ (§8) ; changement d'échelle à expliciter.
> 4. **Conventions $\alpha$** : $\alpha=(2\pi)^{-1/2}$ (§8.2–8.3) et $\alpha=1$ (§8.1, §8.5) selon la sous-section ; sans conséquence pour les multiplicateurs ($e^{-c|\xi|}$ indépendant de $\alpha$).
> 5. **Vérification numérique de Mehler** (tableau de l'article) non reproductible depuis les scripts ; résultat exact reverifié ([[Maths 05 Fourier et mecanique quantique]]).
> 6. **Piste 1** : tableau confirmé à 900 nœuds ; le dernier point ($K=128$) est sous-résolu (1500 nœuds : $1{,}31957$) ; $K=256$ à 900 nœuds est aberrant.
> 7. Cours, preuve 2 de d'Alembert : première affirmation fausse corrigée dans le texte même (voir ci-dessus).
> 8. Les 20 points de l'annexe (§D). Références marquées † ou « citées de mémoire » : non vérifiées à la source.
> Convention de Fourier : cohérente entre article, cours et [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]] à renommage près ($\gamma=\sigma$) ; deux vraies divergences de forme : collision du symbole $\gamma$ (amortissement chez Melde) et signe en temps ($e^{+i\Omega t}$ chez Melde, $e^{-i\omega t}$ physique) ; table dans [[Maths 03 Transformee de Fourier L1 L2]].
