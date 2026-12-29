---
title: "Maths 04 : Distributions tempérées, peigne de Dirac et formule de Poisson"
tags: [maths, distributions, dirac, peigne, poisson, fourier, schwartz]
---

# Distributions tempérées, peigne de Dirac, formule de Poisson

> [!abstract] En bref
> Le bon cadre pour transformer $\delta$, $1$, $e^{i\gamma k_0x}$, $\operatorname{sgn}$, $\mathrm{PV}\,1/x$ est $\mathcal S'$ (duale de $\mathcal S$), **pas** $C_c^\infty$ : $\mathcal F$ n'envoie pas $C_c^\infty$ dans lui-même.
> On démontre : $\mathcal F:\mathcal S'\to\mathcal S'$ bijective, table de transformées usuelles (toutes constantes en $\alpha,\beta,\gamma$), **formule de Poisson** $\sum_nf(x-na)=\frac1{a\alpha}\sum_m\tilde f(k_m)e^{i\gamma k_mx}$, transformée du peigne, sommes de Riemann exponentiellement précises.
> Prérequis : [[Maths 03 Transformee de Fourier L1 L2]] (conventions $(\alpha,\beta,\gamma)$, $\gamma=2\pi\alpha\beta$). Usage : [[Maths 05 Fourier et mecanique quantique]] (bras–kets), [[Maths 06 Fourier ponts vers Bethe]] (sommes de Bethe), [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]] (§7.9 : mêmes transformées, notation $\sigma=\gamma$).

## 1. Distributions tempérées

> [!success] Définition
> $T\in\mathcal S'$ : forme linéaire sur $\mathcal S$ continue pour les semi-normes $p_{a,b}$, i.e. $|\langle T,\varphi\rangle|\le C\sum_{a,b\le m}p_{a,b}(\varphi)$. Appariement **bilinéaire** $\langle T,\varphi\rangle$.

Exemples (établis) : toute $f\in L^p$ ($1\le p\le\infty$) via $\langle f,\varphi\rangle=\int f\varphi$ ; fonctions à croissance polynomiale ; $\delta_{x_0}$ et ses dérivées ; $\mathrm{PV}\frac1x$ ; le peigne $\mathrm{III}_a=\sum_n\delta_{na}$ (car $|\sum_n\varphi(na)|\le C(p_{0,0}+p_{2,0})(\varphi)$).
On a $\mathcal S\subset L^2\subset\mathcal S'$ : c'est le triplet de Gelfand de [[Maths 05 Fourier et mecanique quantique]].

**Opérations** (par dualité) : $\langle T',\varphi\rangle=-\langle T,\varphi'\rangle$ ; $\langle xT,\varphi\rangle=\langle T,x\varphi\rangle$ ; $\langle\mathcal FT,\varphi\rangle=\langle T,\mathcal F\varphi\rangle$.

> [!success] $\mathcal F$ sur $\mathcal S'$
> $\mathcal F:\mathcal S'\to\mathcal S'$ est bijective ($\mathcal F^{-1}$ définie de même), prolonge $\mathcal F$ de $\mathcal S$, $L^1$, $L^2$ (pour $f\in L^1$ : $\int\tilde f\varphi=\int f\tilde\varphi$, Fubini), et
> $$\mathcal F[T']=i\gamma k\,\mathcal FT,\qquad \mathcal F[xT]=\tfrac i\gamma\,\partial_k\,\mathcal FT .$$

*Preuve* : continuité de la transposée par la stabilité de $\mathcal S$ ; bijectivité par l'inversion sur $\mathcal S$. Pour la dérivée : $\langle\mathcal FT',\varphi\rangle=-\langle T,(\tilde\varphi)'\rangle=-\langle T,-i\gamma\mathcal F[x\varphi]\rangle=i\gamma\langle\mathcal FT,x\varphi\rangle$ (dualité de [[Maths 03 Transformee de Fourier L1 L2]]).

> [!warning] Correction : $C_c^\infty$ n'est pas le bon espace test
> L'annexe définit les distributions comme duales de $C_c^\infty$ puis « $\mathcal F[\phi]$ par son action sur $C_c^\infty$ ». Impossible : si $\varphi\ne0$ est à support compact, $\tilde\varphi$ est analytique (entière), donc à support non borné, donc $\tilde\varphi\notin C_c^\infty$. De même, l'annexe écrit « comme $\delta\in\mathcal S$ alors $\mathcal F^{-1}$ est définie » : $\delta\notin\mathcal S$ (ce n'est pas une fonction) ; c'est $\delta\in\mathcal S'$ qui justifie le calcul.

## 2. Transformées usuelles

> [!success] Table (toutes conventions)
> | $T$ | $\mathcal FT$ |
> |---|---|
> | $\delta$ | $\alpha\cdot\mathbf 1$ |
> | $\mathbf 1$ | $\beta^{-1}\delta$ |
> | $e^{i\gamma k_0x}$ | $\beta^{-1}\delta(k-k_0)$ |
> | $e^{-\kappa|x|}$ ($\kappa>0$) | $\dfrac{2\alpha\kappa}{\kappa^2+\gamma^2k^2}$ |
> | $\operatorname{sgn}x$ | $-\dfrac{2i\alpha}{\gamma}\,\mathrm{PV}\dfrac1k$ |
>
> En particulier ($\gamma=2\pi\alpha\beta$) : $\int e^{-iyx}dx=2\pi\delta(y)$ et $\delta(\gamma u)=\delta(u)/\gamma$.

*Preuve* : $\langle\mathcal F\delta,\varphi\rangle=\tilde\varphi(0)=\alpha\int\varphi$. $\langle\mathcal F\mathbf 1,\varphi\rangle=\int\tilde\varphi=\varphi(0)/\beta$ (inversion en $0$). $e^{-\kappa|x|}$ : calcul direct ; $\operatorname{sgn}=\lim_{\kappa\to0}e^{-\kappa|x|}\operatorname{sgn}x$ dans $\mathcal S'$, $\int\operatorname{sgn}(x)e^{-i\gamma kx}dx=-2i\int_0^\infty\sin(\gamma kx)dx=-\frac{2i}{\gamma}\mathrm{PV}\frac1k$. Enfin $\alpha\int e^{-i\gamma kx}dx=\mathcal F\mathbf 1=\delta/\beta$ donne $\int e^{-i\gamma kx}dx=\frac{2\pi}\gamma\delta(k)$.

**Vérifié numériquement** (ma vérification, $\alpha=0{,}7$, $\gamma=1{,}3$, fonction test $\varphi(k)=e^{-(k-1/2)^2}(1+k)$, sans parité) :
$\langle\mathcal F\mathbf 1,\varphi\rangle=\int\tilde\varphi=2{,}634881$ contre $\varphi(0)/\beta=2{,}634881$ ; $\langle\mathcal F\operatorname{sgn},\varphi\rangle=\int\operatorname{sgn}\,\tilde\varphi$ contre $-\frac{2i\alpha}\gamma\mathrm{PV}\!\int\frac{\varphi(k)}k dk$ : $-3{,}52899i$ contre $-3{,}52912i$ (écart $10^{-4}$ dû à la discrétisation de $\tilde\varphi$ sur grille de pas $0{,}02$). Transformée de $\frac{2c}{c^2+\lambda^2}$ : $2\pi e^{-c|\xi|}$ à $10^{-6}$ (troncature).

> [!info]- Composition avec $\delta$ et changements d'échelle
> Pour $f$ à zéros simples isolés : $\delta(f(x))=\sum_{y\in f^{-1}(0)}\frac{\delta(x-y)}{|f'(y)|}$ (changement de variable local $u=f(x)$, établi). Cas utile : $\delta(\gamma k)=\delta(k)/\gamma$, et pour le peigne $\mathrm{III}_1(\lambda x)=\lambda^{-1}\mathrm{III}_{1/\lambda}(x)$ ($\lambda>0$).

> [!tip]- Lien avec la mécanique quantique
> $\langle x|p\rangle=\alpha e^{i\gamma px}$ et $\langle p|p'\rangle=\frac{2\pi|\alpha|^2}\gamma\delta(p-p')$ se lisent sur la ligne $e^{i\gamma k_0x}$ de la table. Détails dans [[Maths 05 Fourier et mecanique quantique]].

## 3. Formule sommatoire de Poisson

> [!success] Théorème (Poisson)
> $f\in\mathcal S$, $a>0$, $k_m=\dfrac{2\pi m}{\gamma a}$. Pour tout $x\in\mathbb R$ :
> $$\sum_{n\in\mathbb Z}f(x-na)=\frac1{a\alpha}\sum_{m\in\mathbb Z}\tilde f(k_m)\,e^{i\gamma k_mx}.$$

*Schéma* : $P(x)=\sum_nf(x-na)$ converge normalement ainsi que toutes ses dérivées, donc $P\in C^\infty$ est $a$-périodique. Ses coefficients de Fourier sont $c_m=\frac1a\int_{\mathbb R}fe^{-i\gamma k_mx}dx=\tilde f(k_m)/(a\alpha)$ (déroulement $\sum_n\int_0^a=\int_{\mathbb R}$, $\gamma k_m=2\pi m/a$). $|c_m|=O(m^{-2})$ : la série converge normalement vers une fonction continue de mêmes coefficients ; la différence est continue périodique à coefficients nuls, donc nulle (Fejér, voir [[Maths 03 Transformee de Fourier L1 L2]]).

> [!warning] Correction : la formule de l'annexe est fausse
> L'annexe énonce $\sum_nf(x-na)=\frac1a\sum_nf(\frac na)e^{i\gamma nx/a}$ : $f$ à droite au lieu de $\tilde f$, pas de facteur $1/\alpha$, nœuds $n/a$ au lieu de $2\pi n/(\gamma a)$ ; la « preuve » par $\delta_af=f(a)\delta_a$ est incomplète.
> **Vérifié** ($a=1{,}7$, $x=0{,}45$, $f=e^{-x^2/2}(1+x)$, $\alpha=0{,}7$, $\gamma=1{,}3$) : écart entre les deux membres $1{,}8\cdot10^{-12}$ (script des sources relancé).

**Cas $\gamma=2\pi$, $\alpha=1$** (forme classique, $x=0$) : $a\sum_nf(na)=\sum_m\tilde f(m/a)$.

> [!success] Transformée du peigne
> $\mathrm{III}_a\in\mathcal S'$ et
> $$\mathcal F\,\mathrm{III}_a=\frac{2\pi\alpha}{\gamma a}\sum_m\delta\Big(k-\frac{2\pi m}{\gamma a}\Big)=\frac1{\beta a}\,\mathrm{III}_{1/(\alpha\beta a)}.$$
> Équivalent : $\sum_ne^{i\gamma ank}=\frac{2\pi}{\gamma a}\sum_m\delta(k-k_m)$. Pour $\alpha=\beta=1,\gamma=2\pi,a=1$ : $\mathcal F\,\mathrm{III}_1=\mathrm{III}_1$ (le peigne est son propre transformé).

*Preuve* : pour $\varphi\in\mathcal S$, Poisson en $x=0$ appliqué à $g=\tilde\varphi$, avec $\mathcal F[\tilde\varphi](k)=\frac\alpha\beta\varphi(-k)$ ($\mathcal F^2=\frac\alpha\beta\Pi$) : $\langle\mathcal F\mathrm{III}_a,\varphi\rangle=\sum_n\tilde\varphi(na)=\frac1{a\beta}\sum_m\varphi(k_m)$. (Les deux écritures de l'annexe $\widetilde{\mathrm{III}}_1(x)=\alpha\mathrm{III}_1(\alpha\beta x)$ et $\widetilde{\mathrm{III}}_a=\frac1{\beta a}\mathrm{III}_{1/(\alpha\beta a)}$ sont cohérentes avec cet énoncé.)

**Vérifié numériquement** (ma vérification, mêmes $\alpha,\gamma$, $a=1{,}1$, $\varphi$ ci-dessus) : $\sum_n\tilde\varphi(na)=2{,}3953503$ et $\frac1{a\beta}\sum_m\varphi(k_m)=2{,}3953503$.

| Dualité | Côté $x$ | Côté $k$ |
|---|---|---|
| périodisation $\leftrightarrow$ échantillonnage | $\mathsf P_ag=\sum g(\cdot+na)$ | $c_m=\tilde g(k_m)/a\alpha$ |
| peigne | $\mathrm{III}_a$ (pas $a$) | $\frac1{\beta a}\mathrm{III}_{1/\alpha\beta a}$ (pas $2\pi/\gamma a$) |
| translation $\leftrightarrow$ phase | $\tau_a$ | $e^{-i\gamma ka}$ |

## 4. Sommes de Riemann exponentiellement précises

> [!success] Corollaire
> $f\in\mathcal S$ : $\big|a\sum_nf(na)-\int f\big|=O(a^N)$ pour tout $N$. Si $f$ est analytique dans la bande $|\operatorname{Im}x|<s$ et y décroît : $O(e^{-2\pi s/a})$. Pour la gaussienne, exactement
> $$a\sum_ne^{-(na)^2/2}-\sqrt{2\pi}=2\sqrt{2\pi}\sum_{m\ge1}e^{-2\pi^2m^2/a^2}.$$

*Preuve* : Poisson ($\gamma=2\pi,\alpha=1$) : $a\sum f(na)=\sum_m\tilde f(m/a)$ ; le terme $m=0$ est $\int f$, le reste est $O(a^N)$ car $\tilde f\in\mathcal S$ ; analytique : $|\tilde f(\xi)|\le Ce^{-2\pi s|\xi|}$ par déformation de contour.

**Vérifié** ($a=1$ ; $1{,}5$ ; $2$) : erreurs numériques $1{,}3412\cdot10^{-8}$ ; $7{,}7636\cdot10^{-4}$ ; $3{,}6055\cdot10^{-2}$, identiques à la formule exacte (à $10^{-15}$ près en valeur absolue pour $a\le1{,}5$).

> [!example]- Application : remplacer $\sum_j$ par $L\int dk/2\pi$
> Pour des particules libres sur un anneau de longueur $L$, $k_j=2\pi I_j/L$ : $\frac1L\sum_jg(k_j)-\int\frac{dk}{2\pi}g(k)=O(e^{-cL})$ pour $g$ analytique sur toute la droite. Les corrections en $1/L$ des sommes de Bethe ne viennent donc **pas** de l'intérieur du domaine mais de ses bords $\pm q$ (voir la piste 4 de [[Maths 06 Fourier ponts vers Bethe]] ; contexte : [[GHD 02 Ansatz de Bethe et limite thermodynamique]]).

> [!info]- Poisson et Zak
> $\mathcal Z_af(x,\theta)$ en $\theta=0$ est $\mathsf P_af/\sqrt{2\pi}$ : Poisson est la restriction de la transformée de Zak (quasi-moment $\theta=0$) ; le cas général $\theta\neq0$ donne Poisson pour $f(x)e^{i\theta x/a}$ (théorie de Bloch, [[Maths 03 Transformee de Fourier L1 L2]]).

## 5. Solutions faibles d'EDP (lien avec d'Alembert)

> [!success] Solutions au sens des distributions
> $f\in L^1_{\rm loc}(\mathbb R)$ : $y(x,t)=f(x-ct)$ est solution de $\partial_t^2y=c^2\partial_x^2y$ **au sens des distributions** : $\iint y(\partial_t^2\phi-c^2\partial_x^2\phi)dxdt=0$ pour tout $\phi\in C_c^\infty(\mathbb R^2)$. Un front en créneau se propage donc.

*Preuve* : $u=x-ct$, $v=x+ct$, $dxdt=\frac{dudv}{2c}$, $\partial_t^2-c^2\partial_x^2=-4c^2\partial_u\partial_v$ ; $\int\partial_v(\partial_u\psi)dv=0$ pour $\psi$ à support compact. Suite dans [[Maths 06 Fourier ponts vers Bethe]].

## Voir aussi
- [[Maths 03 Transformee de Fourier L1 L2]] : $L^1$, $L^2$, Schwartz, Zak.
- [[Maths 05 Fourier et mecanique quantique]] : $\delta$ comme bra $\langle x|$, relation de fermeture.
- [[Maths 06 Fourier ponts vers Bethe]] : noyau de Lieb, sommes de Bethe (piste 4).
- [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]] : transformées de $\cos,\sin$, $e^{i\Omega t}$ en $\mathcal F_{\alpha,\sigma}$.
- [[Maths 02 Operateurs et theorie spectrale]] : spectre continu, mesure spectrale.
- [[GHD 02 Ansatz de Bethe et limite thermodynamique]] : sommes de Bethe $\to$ intégrales.

> [!warning]- Erreurs corrigées dans les sources
> 1. Espace test : $C_c^\infty$ $\to$ $\mathcal S$ (la transformée d'une fonction à support compact n'est pas à support compact) ; $\delta\in\mathcal S'$, pas $\mathcal S$.
> 2. Formule de Poisson : $f\to\tilde f$, facteur $1/\alpha$, nœuds $2\pi n/(\gamma a)$ (annexe erronée ; version corrigée vérifiée à $2\cdot10^{-12}$).
> 3. Preuve de $\int e^{\pm i\gamma(x-x')k}dk=\frac{2\pi}\gamma\delta$ : calcul formel seulement, rendu rigoureux par $\mathcal F\mathbf 1=\beta^{-1}\delta$ dans $\mathcal S'$.
> 4. Conventions : aucune incohérence entre l'article, le cours (partie 04) et [[content/Unified Science Fondamentale/Corpus/Corde de Melde etude complete]] sur la table des transformées (mêmes formules avec $\gamma\leftrightarrow\sigma$) ; voir le tableau des incohérences de [[Maths 03 Transformee de Fourier L1 L2]] (signe en temps, collision de $\gamma$).
> 5. Vérifications additionnelles (non présentes dans les sources) : pairings $\mathbf 1$, $\operatorname{sgn}$ et peigne, ci-dessus.
> Aucune autre erreur détectée dans les énoncés de cette note.
