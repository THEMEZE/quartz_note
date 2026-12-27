---
title: "Maths 07 : Relativité et géométrie"
tags: [maths, relativité, minkowski, maxwell, levi-civita, courbure, einstein, d-alembert, errata]
---

# Relativité et géométrie : de Minkowski à Einstein

> [!abstract] En bref
> L'opérateur de d'Alembert de la corde ([[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]], [[Maths 06 Fourier ponts vers Bethe]]) est le prototype d'un opérateur **invariant par le groupe de Lorentz** : c'est la métrique $\eta=\mathrm{diag}(1,-1,-1,-1)$.
> On prouve : invariance de $\Box$, Maxwell covariant, unicité de la connexion de Levi-Civita, équation des géodésiques, symétries et Bianchi de la courbure, forme divergence de $\Box_g$ (lemme de Jacobi), et on situe les équations d'Einstein (limite newtonienne, ondes).
> **Corrections majeures** : signe de la Bianchi contractée, « $R=0\Rightarrow$ plat » faux, conventions de signature des équations d'Einstein (voir fin).
> Conventions : signature $(+,-,-,-)$, $x^\mu=(ct,x,y,z)$, sommation d'Einstein.

## 1. Minkowski : quadrivecteurs, Lorentz

$\eta_{\mu\nu}=\eta^{\mu\nu}=\mathrm{diag}(1,-1,-1,-1)$, $x\cdot y=\eta_{\mu\nu}x^\mu y^\nu$ (non défini positif) : $x^2>0$ genre temps, $=0$ genre lumière, $<0$ genre espace. $x_\mu=\eta_{\mu\nu}x^\nu=(ct,-\mathbf x)$.

**Groupe de Lorentz** $\mathrm O(1,3)=\{\Lambda\in GL_4(\mathbb R):\Lambda^{\mathsf T}\eta\Lambda=\eta\}$, $x'^\mu=\Lambda^\mu{}_\nu x^\nu$ ; avec les translations : groupe de Poincaré. Composantes : $\det\Lambda=\pm1$, $\Lambda^0{}_0\ge1$ ou $\le-1$ ; le sous-groupe physique connexe est $\mathrm{SO}^+(1,3)$ (propre, orthochrone). Son revêtement universel est $SL(2,\mathbb C)$ (spineurs, voir [[Maths 08 Groupes et algebres de Lie]]).

> [!success] Théorème 1 (dérivées covariantes)
> Sous $x'=\Lambda x$ : $\partial'_\mu=(\Lambda^{-1})^\nu{}_\mu\partial_\nu$ (loi **inverse** de celle des coordonnées), et $\partial^\mu:=\eta^{\mu\nu}\partial_\nu$ se transforme **comme** $x^\mu$. Explicitement $\partial_\mu=(\tfrac1c\partial_t,\nabla)$, $\partial^\mu=(\tfrac1c\partial_t,-\nabla)$.

*Preuve* : règle de la chaîne $\partial'_\mu=\frac{\partial x^\nu}{\partial x'^\mu}\partial_\nu$. De $\Lambda^{\mathsf T}\eta\Lambda=\eta$ : $\eta\Lambda^{-1}=\Lambda^{\mathsf T}\eta$, donc $\eta^{-1}(\Lambda^{-1})^{\mathsf T}=\Lambda\eta^{-1}$, ce qui est la loi des vecteurs pour $\partial^\mu$.

> [!success] Théorème 2 (invariance de $\Box$)
> $\Box:=\partial_\mu\partial^\mu=\eta^{\mu\nu}\partial_\mu\partial_\nu=\frac1{c^2}\partial_t^2-\Delta$ vérifie $\Box'=\Box$ sous Lorentz et translations. Si $\phi'(x')=\phi(x)$ (scalaire), $(\Box\phi)'(x')=(\Box\phi)(x)$ : $\Box\phi=0$ et Klein–Gordon $(\Box+m^2c^2/\hbar^2)\phi=0$ ont la même forme dans tout référentiel inertiel.

*Preuve* : $\Box'=\eta^{\mu\nu}(\Lambda^{-1})^\rho{}_\mu(\Lambda^{-1})^\sigma{}_\nu\partial_\rho\partial_\sigma=(\Lambda^{-1}\eta^{-1}\Lambda^{-\mathsf T})^{\rho\sigma}\partial_\rho\partial_\sigma$ et $\Lambda^{\mathsf T}\eta\Lambda=\eta$ s'inverse en $\Lambda^{-1}\eta^{-1}\Lambda^{-\mathsf T}=\eta^{-1}$.

> [!info]- Boost et coordonnées caractéristiques (vérifié à la main)
> Boost de vitesse $v_b$ selon $x$, $\beta=v_b/c$, $\gamma=(1-\beta^2)^{-1/2}$ : $x'=\gamma(x-v_bt)$, $ct'=\gamma(ct-\beta x)$. Avec $u=x-ct$, $w=x+ct$ (notées $u,v$ dans la source ; on évite ici la collision avec la vitesse $v$) :
> $$u'=\gamma(1+\beta)\,u,\qquad w'=\gamma(1-\beta)\,w,\qquad u'w'=uw=x^2-c^2t^2 .$$
> Une onde $f(x-ct)$ reste une onde $\tilde f(x'-ct')$ **de même célérité** ; l'effet Doppler est le facteur $\gamma(1\pm\beta)=\sqrt{(1\pm\beta)/(1\mp\beta)}$ sur la phase.
> Attention au signe : $\partial_x^2-\frac1{c^2}\partial_t^2=4\,\partial_u\partial_w$, donc avec $\Box=\frac1{c^2}\partial_t^2-\Delta$ on a $\Box=-4\,\partial_u\partial_w$ (la source écrit « $4\partial_u\partial_v=\Box$ à une constante près » : vrai à la constante $-1$ près).
> L'équation de la corde, écrite avec le $c$ du milieu, **n'est pas** relativiste : elle distingue le référentiel du milieu. Le vide électromagnétique, lui, n'en distingue aucun.

## 2. Électromagnétisme covariant

Avec $A^\mu=(\varphi/c,\mathbf A)$, $F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu$. En composantes : $F_{0i}=E^i/c$, $F_{ij}=-\varepsilon_{ijk}B^k$, et $F_{\mu\nu}F^{\mu\nu}=2(B^2-E^2/c^2)$ (invariant).

$$\partial_\mu F^{\mu\nu}=\mu_0J^\nu\ (J^\mu=(c\rho,\mathbf j)),\qquad \partial_{[\lambda}F_{\mu\nu]}=0 .$$

- La seconde (Bianchi) est une **identité** car $F=\mathrm dA$ et $\mathrm d^2=0$ ; elle contient $\nabla\!\cdot\!\mathbf B=0$ et $\nabla\times\mathbf E+\partial_t\mathbf B=0$.
- La première contient Gauss et Ampère–Maxwell ; l'antisymétrie de $F$ donne $\partial_\nu J^\nu=0$ (conservation de la charge).
- Jauge de Lorenz $\partial_\mu A^\mu=0$ : $\partial_\mu F^{\mu\nu}=\Box A^\nu-\partial^\nu(\partial\!\cdot\!A)$ devient $\Box A^\nu=\mu_0J^\nu$ : **des équations de d'Alembert** (sources $\mu_0J^\nu$).
- Invariance de jauge $A_\mu\to A_\mu+\partial_\mu\chi$ : $F$ inchangé car $\partial_\mu\partial_\nu\chi=\partial_\nu\partial_\mu\chi$ ; la jauge de Lorenz laisse la liberté $\Box\chi=0$.

Quantification (photons, polarisations, jauge de Coulomb) : [[QFT 05 Electromagnetisme et photons]] ; relativité en mécanique analytique : [[QFT 01 Mecanique analytique et relativiste]] ; champ de Klein–Gordon : [[QFT 03 Ligne continue et champ scalaire]].

## 3. Variétés, tenseurs, métriques

> [!info] Définitions
> **Variété** $M^n$ : espace topologique séparé, à base dénombrable, muni d'un atlas de cartes $\varphi_\alpha:U_\alpha\to\mathbb R^n$ (homéomorphismes sur des ouverts) de changements de cartes $C^\infty$. $T_pM$ : dérivations en $p$ (base $\partial_\mu$), $T_p^*M$ : dual (base $\mathrm dx^\mu$). Tenseur de type $(r,s)$ : forme multilinéaire sur $(T^*)^r\times T^s$, composantes transformées par les jacobiennes (bases duales : [[Maths 01 Algebre lineaire et Hilbert]]).
> **Métrique** : champ de tenseurs symétriques non dégénérés $g=g_{\mu\nu}\mathrm dx^\mu\otimes\mathrm dx^\nu$ de signature constante ; riemannienne $(+\cdots+)$, lorentzienne $(+,-,-,-)$. Un **espace-temps** est une variété lorentzienne $(M^4,g)$ ; Minkowski : $g=\eta$ sur $\mathbb R^4$.

Cadre topologique (cartes, fibrés, groupes de Lie comme variétés) : [[Livre F5 Groupes de Lie topologie et varietes]].

## 4. Connexion de Levi-Civita et géodésiques

**Connexion** $\nabla$ : $\nabla_XY$ est $C^\infty$-linéaire en $X$, additive en $Y$, avec $\nabla_X(fY)=X(f)Y+f\nabla_XY$ ; $\nabla_{\partial_\mu}\partial_\nu=\Gamma^\lambda_{\mu\nu}\partial_\lambda$. **Sans torsion** : $\nabla_XY-\nabla_YX=[X,Y]$ ($\Gamma^\lambda_{\mu\nu}=\Gamma^\lambda_{\nu\mu}$). **Compatible** : $X\,g(Y,Z)=g(\nabla_XY,Z)+g(Y,\nabla_XZ)$.

> [!success] Théorème 3 (Levi-Civita)
> Il existe une **unique** connexion sans torsion compatible avec $g$ ; 
> $$\Gamma^\lambda_{\mu\nu}=\tfrac12g^{\lambda\rho}\big(\partial_\mu g_{\nu\rho}+\partial_\nu g_{\mu\rho}-\partial_\rho g_{\mu\nu}\big).$$

*Schéma* (posons $\Gamma_{\rho,\lambda\mu}=g_{\rho\sigma}\Gamma^\sigma_{\lambda\mu}$, symétrique en $\lambda\mu$) : la compatibilité s'écrit $\partial_\lambda g_{\mu\nu}=\Gamma_{\nu,\lambda\mu}+\Gamma_{\mu,\lambda\nu}$ ; on permute cycliquement, on forme $\partial_\mu g_{\nu\lambda}+\partial_\nu g_{\lambda\mu}-\partial_\lambda g_{\mu\nu}=2\Gamma_{\lambda,\mu\nu}$ (vérifié : les autres termes s'annulent par symétrie). Existence : la formule se transforme comme une connexion et satisfait les deux conditions (calcul de changement de carte, non reproduit).

**Dérivée covariante** : $\nabla_\mu V^\lambda=\partial_\mu V^\lambda+\Gamma^\lambda_{\mu\nu}V^\nu$, $\nabla_\mu\omega_\nu=\partial_\mu\omega_\nu-\Gamma^\lambda_{\mu\nu}\omega_\lambda$, $\nabla g=0$. En coordonnées inertielles de Minkowski, $\Gamma=0$ et on retrouve le Théorème 1.

> [!success] Théorème 4 (géodésiques)
> Les extrémales de $S=\frac12\int g_{\mu\nu}\dot x^\mu\dot x^\nu\,\mathrm d\tau$ (paramètre affine ; mêmes courbes que celles de la longueur $\int\sqrt{|g_{\mu\nu}\dot x^\mu\dot x^\nu|}\,\mathrm d\tau$ pour les courbes non nulles) vérifient $\ddot x^\lambda+\Gamma^\lambda_{\mu\nu}\dot x^\mu\dot x^\nu=0$, soit $\nabla_{\dot x}\dot x=0$.

*Preuve* : Euler–Lagrange $\frac{\mathrm d}{\mathrm d\tau}(g_{\lambda\nu}\dot x^\nu)=\frac12\partial_\lambda g_{\mu\nu}\dot x^\mu\dot x^\nu$ donne $g_{\lambda\nu}\ddot x^\nu+\partial_\mu g_{\lambda\nu}\dot x^\mu\dot x^\nu-\frac12\partial_\lambda g_{\mu\nu}\dot x^\mu\dot x^\nu=0$ ; on symétrise le second terme en $(\mu\nu)$ : on reconnaît $\Gamma_{\lambda,\mu\nu}$ ; on multiplie par $g^{\rho\lambda}$. Les particules libres suivent des géodésiques (principe d'équivalence).

Application de $\mathcal L$ lagrangienne et relativité spéciale : [[QFT 01 Mecanique analytique et relativiste]].

## 5. Courbure

$R(X,Y)Z=\nabla_X\nabla_YZ-\nabla_Y\nabla_XZ-\nabla_{[X,Y]}Z$ ; en composantes
$$R^\rho{}_{\sigma\mu\nu}=\partial_\mu\Gamma^\rho_{\nu\sigma}-\partial_\nu\Gamma^\rho_{\mu\sigma}+\Gamma^\rho_{\mu\lambda}\Gamma^\lambda_{\nu\sigma}-\Gamma^\rho_{\nu\lambda}\Gamma^\lambda_{\mu\sigma},$$
$R_{\mu\nu}=R^\rho{}_{\mu\rho\nu}$ (Ricci), $R=g^{\mu\nu}R_{\mu\nu}$, $G_{\mu\nu}=R_{\mu\nu}-\frac12Rg_{\mu\nu}$ (Einstein).

| | Énoncé | Origine |
|---|---|---|
| (i) | $R_{\rho\sigma\mu\nu}=-R_{\sigma\rho\mu\nu}=-R_{\rho\sigma\nu\mu}=R_{\mu\nu\rho\sigma}$ | déf. ; $\nabla g=0$ |
| (ii) | $R_{\rho[\sigma\mu\nu]}=0$ | sans torsion |
| (iii) | Bianchi $\nabla_{[\lambda}R_{\rho\sigma]\mu\nu}=0$ | Jacobi sur $[\nabla,[\nabla,\nabla]]$ |
| (iv) | $\nabla^\mu G_{\mu\nu}=0$ | contraction de (iii) |
| (v) | $R^\rho{}_{\sigma\mu\nu}\equiv0$ **(tenseur de Riemann)** $\iff$ localement plat | (admis : Wald, Carroll) |

> [!success] Bianchi contractée (version corrigée)
> De (iii) en contractant $g^{\rho\mu}$ (avec $R_{\sigma\nu}=R^\rho{}_{\sigma\rho\nu}$) :
> $$\nabla^\rho R_{\rho\sigma\mu\nu}=\nabla_\mu R_{\sigma\nu}-\nabla_\nu R_{\sigma\mu}.$$
> Puis $g^{\sigma\nu}$ : $\nabla^\rho R_{\rho\mu}=\nabla_\mu R-\nabla^\sigma R_{\sigma\mu}$, soit $2\nabla^\rho R_{\rho\mu}=\nabla_\mu R$, i.e. $\nabla^\mu G_{\mu\nu}=0$.

> [!warning]- Correction : signe de la Bianchi contractée et énoncé (v)
> **Source** : « $\nabla^\rho R_{\rho\sigma\mu\nu}+\nabla_\mu R_{\sigma\nu}-\nabla_\nu R_{\sigma\mu}=0$, puis $g^{\sigma\nu}$ : $2\nabla^\rho R_{\rho\mu}=\nabla_\mu R$ ».
> **Faux** : avec ce signe, la contraction donnerait $\nabla^\rho R_{\rho\mu}+\nabla_\mu R-\nabla^\sigma R_{\sigma\mu}=0$, soit $\nabla_\mu R=0$, ce qui est faux en général. Vérifié symboliquement (sympy) sur une métrique lorentzienne diagonale générique 3D à coefficients polynomiaux : l'identité $\nabla^\rho R_{\rho\sigma\mu\nu}=\nabla_\mu R_{\sigma\nu}-\nabla_\nu R_{\sigma\mu}$ est exacte (erreur $0$), la version de la source échoue (erreur $\approx1{,}8$) ; et $\nabla^\mu G_{\mu\nu}=0$ est vérifié (erreur $0$).
> **Énoncé (v)** : la source écrit « $R=0$ ssi la métrique est localement plate » alors que $R$ désigne le scalaire. **Faux** : $R=0$ n'implique pas la platitude (ex. métrique de Schwarzschild : $R_{\mu\nu}=0$ mais Riemann $\neq0$). La bonne condition est la nullité du **tenseur de Riemann** (équivalente à l'existence de coordonnées où $g=\eta$).

## 6. L'équation d'onde sur un espace-temps courbe

> [!success] Lemme (Jacobi)
> $\Gamma^\lambda_{\lambda\mu}=\partial_\mu\ln\sqrt{|\det g|}$.

*Preuve* : $\Gamma^\lambda_{\lambda\mu}=\frac12g^{\lambda\rho}(\partial_\lambda g_{\mu\rho}+\partial_\mu g_{\lambda\rho}-\partial_\rho g_{\lambda\mu})=\frac12g^{\lambda\rho}\partial_\mu g_{\lambda\rho}$ (1er et 3e termes s'annulent), et $\partial_\mu\ln|\det g|=g^{\lambda\rho}\partial_\mu g_{\lambda\rho}$ (Jacobi : $\delta\det g=\det g\,\mathrm{tr}(g^{-1}\delta g)$).

> [!success] Théorème 5 (d'Alembert covariant)
> Pour un scalaire $\phi$ :
> $$\Box_g\phi:=g^{\mu\nu}\nabla_\mu\nabla_\nu\phi=\frac1{\sqrt{|g|}}\,\partial_\mu\big(\sqrt{|g|}\,g^{\mu\nu}\partial_\nu\phi\big).$$
> Il se réduit à $\eta^{\mu\nu}\partial_\mu\partial_\nu$ en espace plat ; $\Box_g\phi=0$ et $(\Box_g+\xi R+m^2)\phi=0$ (Klein–Gordon, $\hbar=c=1$) sont invariantes par difféomorphismes.

*Preuve* : $\nabla_\mu\nabla_\nu\phi=\partial_\mu\partial_\nu\phi-\Gamma^\lambda_{\mu\nu}\partial_\lambda\phi$. Avec $\partial g^{-1}=-g^{-1}(\partial g)g^{-1}$ et le lemme : $g^{\mu\nu}\Gamma^\lambda_{\mu\nu}=-\partial_\mu g^{\mu\lambda}-g^{\lambda\rho}\partial_\rho\ln\sqrt{|g|}$. Donc $\Box_g\phi=g^{\mu\lambda}\partial_\mu\partial_\lambda\phi+(\partial_\mu g^{\mu\lambda}+g^{\lambda\rho}\partial_\rho\ln\sqrt{|g|})\partial_\lambda\phi$, qui est le développement de la forme divergence. $\blacksquare$
*Vérification* : les deux membres coïncident (erreur $10^{-167}$ à précision 30 chiffres) sur une métrique 3D générique (sympy) ; le lemme est vérifié de même.

> [!example]- Exemples : plat en sphériques, conforme 2D, sphère
> - $\mathbb R^3$ riemannien en sphériques : $\sqrt g=r^2\sin\theta$, $\Delta\phi=\frac1{r^2}\partial_r(r^2\partial_r\phi)+\frac1{r^2\sin\theta}\partial_\theta(\sin\theta\,\partial_\theta\phi)+\frac1{r^2\sin^2\theta}\partial_\varphi^2\phi$.
> - **Dimension 2, métrique conforme** $g=\Omega^2\eta$ : $\sqrt{|g|}=\Omega^2$, $g^{\mu\nu}=\Omega^{-2}\eta^{\mu\nu}$, donc $\Box_g=\Omega^{-2}\Box_\eta$ : les ondes à 2D se propagent le long des mêmes caractéristiques $x\pm ct$ quel que soit $\Omega$ (invariance conforme ; c'est la raison pour laquelle l'action de la corde relativiste devient d'Alembert en jauge conforme, voir [[Maths 08 Groupes et algebres de Lie]], SUSY et cordes).
> - $-\Delta_g$ sur une variété riemannienne **compacte connexe** : essentiellement autoadjoint, résolvante compacte, spectre discret $0=\lambda_0<\lambda_1\le\cdots\to\infty$ ([[Maths 02 Operateurs et theorie spectrale]], opérateurs compacts) ; sur $S^2$ : $\ell(\ell+1)$ de multiplicité $2\ell+1$ (harmoniques sphériques, représentation $D^\ell$ de $SO(3)$ : [[Maths 08 Groupes et algebres de Lie]]).
> (La source oublie « connexe » : sinon $\lambda_0=0$ est multiple.)

## 7. Équations d'Einstein

$$G_{\mu\nu}+\Lambda g_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu}\qquad(\text{signature }(-,+,+,+)).$$
Conservation $\nabla^\mu T_{\mu\nu}=0$ compatible avec $\nabla^\mu G_{\mu\nu}=0$. Action d'Einstein–Hilbert (même signature) $S=\frac{c^4}{16\pi G}\int(R-2\Lambda)\sqrt{|g|}\,\mathrm d^4x+S_{\rm mat}$, variée par rapport à $g^{\mu\nu}$, avec $\delta\sqrt{|g|}=-\frac12\sqrt{|g|}g_{\mu\nu}\delta g^{\mu\nu}$ et $g^{\mu\nu}\delta R_{\mu\nu}$ = divergence totale.

> [!warning]- Correction : convention de signature des équations d'Einstein
> **Source** : signature $(+,-,-,-)$ annoncée, mais équations écrites $G_{\mu\nu}+\Lambda g_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu}$ et $S=+\frac{c^4}{16\pi G}\int(R-2\Lambda)\sqrt{|g|}$, qui sont celles de $(-,+,+,+)$.
> **Vérifié** (sympy, même métrique test) : $R_{\mu\nu}[-g]=R_{\mu\nu}[g]$, $G_{\mu\nu}[-g]=G_{\mu\nu}[g]$, $R[-g]=-R[g]$. Donc en $(+,-,-,-)$ (avec la même convention de Riemann) : $G_{\mu\nu}-\Lambda g_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu}$ et $S=-\frac{c^4}{16\pi G}\int(R+2\Lambda)\sqrt{|g|}\,\mathrm d^4x+S_{\rm mat}$ (conséquence directe de $R[-g]=-R[g]$ ; l'action n'est pas revérifiée par variation). Ne pas mélanger : un $\Lambda>0$ (de Sitter) change de signe apparent. Notation : $\Lambda$ désigne aussi les matrices de Lorentz (§1).

> [!info]- Limite newtonienne et ondes gravitationnelles (cohérentes en $(+,-,-,-)$)
> Champ faible statique : $g_{00}=1+2\Phi/c^2$, $g_{ij}=-\delta_{ij}(1-2\Phi/c^2)$. Alors $\Gamma^i_{00}=-\frac12g^{ij}\partial_jg_{00}=\partial_i\Phi/c^2$ ; la géodésique lente ($\dot x^0=c$) donne $\ddot{\mathbf x}=-\nabla\Phi$. De $G_{00}\simeq\frac2{c^2}\Delta\Phi$ et $T_{00}=\rho c^2$ : $\Delta\Phi=4\pi G\rho$ (Poisson).
> Ondes : $g=\eta+h$, jauge de Lorenz $\partial^\mu\bar h_{\mu\nu}=0$ : $\Box\bar h_{\mu\nu}=-\frac{16\pi G}{c^4}T_{\mu\nu}$, **la même équation de d'Alembert**. (Cette forme est identique dans les deux signatures, car $h\to-h$ et $\Box\to-\Box$ ensemble ; non revérifié symboliquement, seulement par ce raisonnement.)
> Preuve complète de la limite faible : non reproduite ici (source : esquisse).

Suite géométrique du programme : flot de Ricci et géométrisation, [[Livre PC1 Varietes de dimension 3 et geometrisation]], [[Livre PC2 Flot de Ricci et Perelman]] (la courbure de Ricci y joue le rôle de source) ; connexions de jauge et courbure $F=\mathrm dA+A\wedge A$ : [[Livre YM1 Champs de jauge et instantons]], [[QFT 08 Jauge Higgs et Weinberg-Salam]].

## Voir aussi

- [[Maths 08 Groupes et algebres de Lie]] : Lorentz, $SL(2,\mathbb C)$, spin, SUSY.
- [[Maths 09 Physique statistique et dictionnaire]] : dictionnaire math–physique, parcours de lecture.
- [[Maths 06 Fourier ponts vers Bethe]], [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]] : d'Alembert sur la corde.
- [[QFT 01 Mecanique analytique et relativiste]], [[QFT 03 Ligne continue et champ scalaire]], [[QFT 05 Electromagnetisme et photons]].
- [[Livre F5 Groupes de Lie topologie et varietes]], [[Livre PC2 Flot de Ricci et Perelman]], [[00 Index]].

> [!warning]- Erreurs corrigées dans les sources
> 1. **Bianchi contractée** : mauvais signe dans $\nabla^\rho R_{\rho\sigma\mu\nu}+\nabla_\mu R_{\sigma\nu}-\nabla_\nu R_{\sigma\mu}=0$ ; correct : $\nabla^\rho R_{\rho\sigma\mu\nu}=\nabla_\mu R_{\sigma\nu}-\nabla_\nu R_{\sigma\mu}$ (vérifié sympy). Avec le signe de la source on obtiendrait $\nabla R=0$.
> 2. **Théorème « propriétés » (v)** : « $R=0$ ssi plat » est faux pour le scalaire ; c'est le **tenseur de Riemann** qui doit s'annuler.
> 3. **Équations d'Einstein** : formules en $(-,+,+,+)$ présentées avec la signature $(+,-,-,-)$ ; en $(+,-,-,-)$ : $G-\Lambda g=8\pi GT/c^4$, action $-\frac{c^4}{16\pi G}\int(R+2\Lambda)\sqrt{|g|}$.
> 4. **Boost** : $\Box=-4\partial_u\partial_w$ (et non $+4$) pour $\Box=\frac1{c^2}\partial_t^2-\Delta$ ; la source parle de « constante près », sans signe ; en outre $v$ désigne à la fois une coordonnée caractéristique et la vitesse.
> 5. **Spectre de $-\Delta_g$** : il faut « compacte connexe » pour $\lambda_0=0$ simple.
> 6. Précision : la source note $O(1,3)$ pour Lorentz et se sert des représentations de spin ; il faut $SO^+(1,3)$ (propre orthochrone) puis son revêtement $SL(2,\mathbb C)$ pour les spineurs.
> Vérifié sans erreur : formule de Levi-Civita, Christoffel contractés (lemme), forme divergence de $\Box_g$ (sympy), équation des géodésiques, loi de transformation des dérivées, invariance de $\Box$, transformation $u',w'$ des coordonnées caractéristiques, limite newtonienne (calcul à la main).
