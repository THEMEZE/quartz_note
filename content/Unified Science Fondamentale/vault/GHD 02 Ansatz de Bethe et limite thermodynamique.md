---
title: GHD 02 Ansatz de Bethe et limite thermodynamique
tags: [GHD, Bethe, Gaudin-Yang, dressing, Lieb, couplage-faible]
---

# GHD 02 — Ansatz de Bethe, limite thermodynamique, habillage, couplage faible

> [!abstract] En bref
> - Équations de Bethe de LL : $e^{ik_jL}=\prod_{l\ne j}\frac{k_j-k_l+ic}{k_j-k_l-ic}$ ; rapidités **réelles** ; forme log $L\theta_j+\sum_l\Phi(\theta_j-\theta_l)=2\pi I_j$.
> - **Yang** : ce sont les points critiques d'une action strictement convexe $Y$ ; sa hessienne est la **matrice de Gaudin** $G$ ; unicité de la solution et difféomorphisme nombres quantiques $\leftrightarrow$ rapidités.
> - Limite thermodynamique : $2\pi\rho_s=1^{\rm dr}=(1-T\nu)^{-1}1$, opérateur d'**habillage** borné (lemme HS), équation de **Lieb** ($-$, pas $+$).
> - Couplage faible : Lieb $\to$ équation de Hilbert $\to$ **demi-cercle** $\rho=\frac1{2\pi c}\sqrt{K^2-\theta^2}$, $K=2\sqrt{cn}$ (= Thomas–Fermi, énergie de GP).

Notations : $\Phi(\theta)=2\arctan\frac\theta c$, $\Delta=\Phi'=\frac{2c}{c^2+\theta^2}$, $T=\frac\Delta{2\pi}=\frac1\pi\frac c{c^2+\theta^2}$ (Cauchy, $\int T=1$, $\hat T(\xi)=e^{-c|\xi|}$, voir [[Maths 03 Transformee de Fourier L1 L2]]). $f\star g$ convolution ; $Tf:=T\star f$.

## 1. Deux corps et ansatz

**Prop. (D).** Pour $N=2$, $\psi=Ae^{i(k_1x_1+k_2x_2)}+Be^{i(k_2x_1+k_1x_2)}$ sur $x_1<x_2$ vérifiant le saut de [[GHD 01 Quantification et champ moyen]] : $\frac BA=\frac{q-ic}{q+ic}$, $q=k_1-k_2$, et la périodicité $\psi(x_1,x_2)=\psi(x_2,x_1+L)$ impose
$$e^{ik_1L}=\frac{k_1-k_2+ic}{k_1-k_2-ic},\quad e^{ik_2L}=\frac{k_2-k_1+ic}{k_2-k_1-ic},\quad E=\tfrac12(k_1^2+k_2^2).$$

**Théorème (E, Lieb–Liniger 1963 ; complétude : Dorlas).** Les états propres sont $\psi=\sum_{\sigma\in S_N}A_\sigma e^{i\sum_jk_{\sigma(j)}x_j}$ sur $x_1<\dots<x_N$ (prolongé par symétrie), $A_{\sigma'}/A_\sigma=\frac{k_a-k_b-ic}{k_a-k_b+ic}$ pour une transposition adjacente (pas de diffraction : la matrice $S$ factorise), avec
$$e^{ik_jL}=\prod_{l\ne j}\frac{k_j-k_l+ic}{k_j-k_l-ic},\qquad E=\tfrac12\sum k_j^2,\quad P=\sum k_j.$$

> [!success]- Preuve du cas $N=2$
> Avec $r'=x_2-x_1$, $\psi\propto Ae^{-iqr'/2}+Be^{iqr'/2}$ ; symétrie + saut donnent $\partial_{r'}\psi(0^+)=\frac c2\psi(0)$ : $\frac{iq}2(B-A)=\frac c2(A+B)$, d'où $B/A=\frac{iq+c}{iq-c}=\frac{q-ic}{q+ic}$. Pour $x_1<x_2<x_1+L$, $\psi(x_2,x_1+L)$ est dans le même secteur ; le terme $e^{i(k_1x_1+k_2x_2)}$ y vaut $Be^{ik_1L}$, donc $A=Be^{ik_1L}$ et $e^{ik_1L}=A/B=\frac{q+ic}{q-ic}$.

**Réalité (D).** Toute solution de Bethe ($c>0$) est réelle.
*Preuve.* Soit $j$ avec $\operatorname{Im}k_j$ maximal ; $\operatorname{Im}(k_j-k_l)\ge0$ donne $|k_j-k_l+ic|\ge|k_j-k_l-ic|$, donc le membre de droite est de module $\ge1$ alors que $|e^{ik_jL}|=e^{-L\operatorname{Im}k_j}$ : $\operatorname{Im}k_j\le0$. Idem au minimum ($\ge0$). Donc $\operatorname{Im}k\equiv0$. (Aucune hypothèse sur d'éventuels états liés : contrairement au cas attractif.)

**Forme logarithmique.** Pour $x$ réel, $\frac{x+ic}{x-ic}=-e^{-i\Phi(x)}$ ; le facteur $(-1)^{N-1}$ est absorbé :
$$L\theta_j+\sum_{l=1}^N\Phi(\theta_j-\theta_l)=2\pi I_j,\qquad I_j\in\mathbb Z+\tfrac{N+1}2\text{ distincts};$$
fondamental : $I_j=j-\frac{N+1}2$.

## 2. Action de Yang et matrice de Gaudin

$\Theta(x)=2x\arctan\frac xc-c\ln\big(1+\frac{x^2}{c^2}\big)$ ($\Theta'=\Phi$, $\Theta''=\Delta>0$, $\Theta\ge0$) et pour $I_1<\dots<I_N$ réels
$$Y(\theta)=\sum_j\Big(\frac L2\theta_j^2-2\pi I_j\theta_j\Big)+\sum_{j<l}\Theta(\theta_j-\theta_l).$$

**Théorème (Yang 1969 ; D).**
1. $\nabla Y=0\iff$ Bethe log ; $Y\in C^\infty$, $\operatorname{Hess}Y=G\ge L\,\mathrm{Id}$,
$$G_{jk}=\delta_{jk}\Big(L+\sum_l\Delta(\theta_j-\theta_l)\Big)-\Delta(\theta_j-\theta_k).$$
2. $\nabla Y:\mathbb R^N\to\mathbb R^N$ est un $C^\infty$-difféomorphisme : **solution unique pour tout $I\in\mathbb R^N$** ; $\det G\ge L^N$ est son jacobien.
3. $I_1<\dots<I_N\Rightarrow\theta_1<\dots<\theta_N$.

*Schéma.* $v^\top Gv=L|v|^2+\sum_{j<l}\Delta(\theta_{jl})(v_j-v_l)^2$ ; forte convexité $\Rightarrow$ coercivité, minimiseur unique, $|\nabla Y(a)-\nabla Y(b)|\ge L|a-b|$ $\Rightarrow$ bijectif ; (3) : si $\theta_{j+1}\le\theta_j$ la différence des équations $j+1,j$ donne $2\pi(I_{j+1}-I_j)\le0$ ($\Phi$ croissante).

> [!example]- $N=2$ : $G$ explicite et lien avec Hermite
> $\theta_{1,2}=\mp\vartheta$, $L\vartheta+\Phi(2\vartheta)=\pi$. $G=\begin{pmatrix}L+\Delta&-\Delta\\-\Delta&L+\Delta\end{pmatrix}$, $\Delta=\Delta(2\vartheta)$, valeurs propres $L$ et $L+2\Delta$. Pour $c\to0$ : $2\arctan(2\vartheta/c)\simeq\pi-c/\vartheta$ donne $\vartheta^2\simeq c/L$, $\Delta\simeq\frac c{2\vartheta^2}=\frac L2$, valeurs propres $\{L,2L\}$, $\det G=2L^2=L^2\,2!$ (cas $N=2$ du régime d'Hermite, [[GHD 08 Matrices aleatoires et Hermite]]).

**Rôle de $G$.** Jacobien nombres quantiques $\leftrightarrow$ rapidités ; $\det G$ apparaît dans la norme de Gaudin–Korepin ([[GHD 03 Integrabilite Lax et QISM]]) et dans le déterminant de Fredholm de [[GHD 04 TBA GGE et susceptibilites]].

### Limite $c\to\infty$ : Tonks–Girardeau
**(E)** $\psi_B=\prod_{j<l}\operatorname{sgn}(x_j-x_l)\,\psi_F$ envoie fermions libres sur bosons de cœur dur ; $\theta_j=2\pi I_j/L$ ; le fondamental remplit $|\theta|\le\pi n$ et $E/L=\frac12\int_{-\pi n}^{\pi n}\theta^2\frac{d\theta}{2\pi}=\frac{\pi^2}6n^3$, soit $e(\gamma)\to\frac{\pi^2}3$.

## 3. Limite thermodynamique et habillage

**Hypothèse (C ; rigoureuse pour le fondamental).** $L\to\infty$, $N/L=n$ : $\frac1L\sum\delta_{\theta_j}\rightharpoonup\rho$ ; la fonction de comptage $F(\theta)=\frac1{2\pi}(L\theta+\sum_l\Phi(\theta-\theta_l))$ vérifie $F'/L\to\rho_s$ ; $\nu=\rho/\rho_s\in[0,1]$ (exclusion). En dérivant $F(\theta_j)=I_j$ :
$$2\pi\rho_s=1+\Delta\star\rho,\quad\text{i.e.}\quad\rho_s=\tfrac1{2\pi}+T(\nu\rho_s),\quad 2\pi\rho_s=(1-T\nu)^{-1}1=:1^{\rm dr}.$$
Habillage général : $f^{\rm dr}=f+T(\nu f^{\rm dr})=(1-T\nu)^{-1}f$. Vitesse effective $v^{\rm eff}=\frac{(E')^{\rm dr}}{(p')^{\rm dr}}=\frac{\theta^{\rm dr}}{1^{\rm dr}}$ ; elle vérifie $v^{\rm eff}(\theta)=\theta+\int\Delta(\theta-\alpha)\rho(\alpha)[v^{\rm eff}(\alpha)-v^{\rm eff}(\theta)]d\alpha$.

**Lemme (habillage ; D).** Soit $\nu:\mathbb R\to[0,1]$ mesurable, $\nu\in L^1$, $\nu\not\equiv$ trivial.
- (a) $K_\nu=\nu^{1/2}T\nu^{1/2}$ est auto-adjoint **positif**, Hilbert–Schmidt, $\|K_\nu\|_{HS}^2\le\|\nu\|_1/(\pi c)$ et $\|K_\nu\|<1$.
- (b) $q=\sup_\theta(T\star\nu)(\theta)<1$, $\|T\nu\|_{\infty\to\infty}=q$ ; série de Neumann $f^{\rm dr}=\sum(T\nu)^kf$, $\|f^{\rm dr}\|_\infty\le\|f\|_\infty/(1-q)$ ; $1-\nu T$ inversible sur $L^1$.
- (c) **Symétrie** : $\int\nu f\,g^{\rm dr}=\int\nu f^{\rm dr}g$.
- (d) $\det(1-T\nu)=\det(1-K_\nu)\in(0,1)$ (Fredholm ; $K_\nu$ à trace, $\operatorname{Tr}K_\nu=T(0)\|\nu\|_1$, $T(0)=\frac1{\pi c}$).

> [!success]- Preuve du lemme
> (a) $T(x)^2\le T(0)T(x)=\frac1{\pi c}T(x)$ et $\int T\nu\le1$ : $\|K_\nu\|_{HS}^2=\iint\nu T^2\nu\le\frac1{\pi c}\|\nu\|_1$. Positivité : $\langle h,Th\rangle=\frac1{2\pi}\int e^{-c|\xi|}|\hat h|^2\ge0$. $K_\nu$ compact : $\|K_\nu\|=\lambda$ est valeur propre ; pour $g$ propre, $h=\nu^{1/2}g$ : $\lambda\|g\|^2=\frac1{2\pi}\int e^{-c|\xi|}|\hat h|^2<\|h\|^2\le\|g\|^2$ si $h\ne0$.
> (b) $T\star\nu$ est continue, $\to0$ à l'infini, $<\int T=1$ car $T>0$ partout et $\nu<1$ sur un ensemble de mesure positive ($\nu\in L^1$) ; le sup est atteint donc $<1$.
> (c) $\int\nu fg^{\rm dr}=\langle\nu^{1/2}f,(1-K_\nu)^{-1}\nu^{1/2}g\rangle$, et $(1-K_\nu)^{-1}$ est symétrique.
> (d) $T\nu$ et $K_\nu$ ont mêmes valeurs propres non nulles ($AB$ vs $BA$) ; $K_\nu$ positif de trace finie.

> [!info]- Pourquoi $\nu\in L^1$ est nécessaire ; asymptotique de $\nu=\mathbf 1_{[-K,K]}$ quand $K/c\to\infty$
> Si $\nu\equiv1$, $T$ est la convolution de symbole $e^{-c|\xi|}$, de sup $1$ non atteint : $1-T$ non inversible bornée. Pour $\nu=\mathbf 1_{[-K,K]}$, $K\gg c$ :
> $$\ln\det(1-T_K)\simeq-\frac{\pi K}{3c}+\frac14\ln\frac Kc+\text{cte},\qquad 1-\lambda_{\max}(T_K)\simeq a\frac cK,\ a\simeq1{,}158.$$
> Le premier terme est Kac–Akhiezer : $\frac K\pi\int\ln(1-e^{-c|\xi|})d\xi=-\frac{\pi K}{3c}$ ; $a$ est la valeur de Kwaśnicki pour $|D|$ sur un intervalle ; le terme $\frac14\ln$ est une observation (type Fisher–Hartwig, **N**).
> *Vérifié (N) :* $\ln\det+\frac{\pi K}3$ pour $c=1$, $K=4,8,16,32$ vaut $0{,}504;0{,}654;0{,}814;0{,}980$ (incréments $0{,}150;0{,}160;0{,}166\to\frac14\ln2=0{,}173$ ✔) ; $(1-\lambda_{\max})K=0{,}996;1{,}065;1{,}106;1{,}130$ pour $K=8,\dots,64$, convergence lente vers $\approx1{,}15$ compatible avec $1{,}158$ (non plus précis).

## 4. L'équation de Lieb (état fondamental)

$\nu=\mathbf 1_{[-K,K]}$, $\rho=\rho_K\mathbf 1_{[-K,K]}$ :
$$\boxed{\ \rho_K(\theta)-\int_{-K}^KT(\theta-\alpha)\rho_K(\alpha)d\alpha=\frac1{2\pi},\qquad|\theta|\le K.\ }$$
**Théorème (D).** Solution unique $\rho_K=\frac1{2\pi}\sum_{k\ge0}T_K^k1>0$, paire, croissante en $K$ ; $n(K)=\int\rho_K$ bijection croissante de $(0,\infty)$ sur lui-même ; $\frac EL=\int\frac{\theta^2}2\rho_K=\frac12n^3e(\gamma)$.

**Développement de forte interaction (E : Ristivojevic ; N : trois premiers termes vérifiés).**
$$e(\gamma)=\frac{\pi^2}3\Big(1-\frac4\gamma+\frac{12}{\gamma^2}+\frac{32(\pi^2-15)}{15\gamma^3}+O(\gamma^{-4})\Big).$$
*Vérifié :* écarts aux trois premiers termes $-6{,}4\cdot10^{-3},-3{,}5\cdot10^{-4},-4{,}8\cdot10^{-6}$ pour $\gamma=20,50,200$ ; le terme en $\gamma^{-3}$ prédit $-4{,}5\cdot10^{-6}$ à $\gamma=200$ (résidu $-2{,}6\cdot10^{-7}$) ✔.

> [!warning]- Correction : le signe dans l'équation de Lieb
> La thèse (011.tex l.3755) écrit $\rho+T\star\rho=\frac1{2\pi}$. Le signe correct est **$-$** (équation de seconde espèce issue de $2\pi\rho_s=1+\Delta\star\rho$, $\rho=\rho_s$ sur la mer). Avec $+$ on obtient numériquement $\rho(0)\simeq\frac1{4\pi}$ (à petit $c$, $T\to\delta$) et aucun demi-cercle.

## 5. Couplage faible : équation de Hilbert et demi-cercle

**Lemme (Poisson ; D).** $g\in H^2(\mathbb R)$ : $\|Tg-g+c|D|g\|_{L^2}\le\frac{c^2}2\|g''\|_{L^2}$, où $|D|g=(Hg)'$, $Hg(\theta)=\frac1\pi\mathrm{PV}\!\int\frac{g(\alpha)}{\theta-\alpha}d\alpha$ (symbole $-i\operatorname{sgn}\xi$ ; $|e^{-c|\xi|}-1+c|\xi||\le\frac{c^2\xi^2}2$).

Le demi-cercle a des racines carrées aux bords : le lemme s'applique dans le cœur $|\theta|<K-O(c)$, couche limite de largeur $O(c)$. À l'ordre dominant $(1-T)\rho\simeq c(H\rho)'=\frac1{2\pi}$, et par parité
$$\mathrm{PV}\!\!\int_{-K}^K\frac{\rho(\alpha)}{\theta-\alpha}d\alpha=\frac\theta{2c},\qquad\int\rho=n.$$

**Théorème (D).** L'unique solution bornée est $\rho(\theta)=\frac1{2\pi c}\sqrt{K^2-\theta^2}$, $K=2\sqrt{cn}$. Alors $\frac EL=\frac{K^4}{32c}=\frac c2n^2$ ($e\simeq\gamma$ : énergie de GP) et $v^{\rm eff}(K)\simeq\frac K2=\sqrt{cn}$ (son de Bogoliubov).

> [!success]- Preuve (Plemelj + Liouville)
> $G(z)=\int\frac{\rho(\alpha)}{z-\alpha}d\alpha\sim n/z$. Plemelj : $G(\theta\pm i0)=\frac\theta{2c}\mp i\pi\rho$. $h=G-\frac z{2c}$ vérifie $h(\theta\pm i0)=\mp i\pi\rho$, donc $h^2$ sans saut ; $\rho$ bornée $\Rightarrow h^2$ entière. À l'infini $h^2=\frac{z^2}{4c^2}-\frac nc+O(1/z)$ : Liouville $h^2=\frac{z^2-4cn}{4c^2}$. Donc $G=\frac{z-\sqrt{z^2-K^2}}{2c}$, $K^2=4cn$, $\rho=-\frac1\pi\operatorname{Im}G(\theta+i0)=\frac{\sqrt{K^2-\theta^2}}{2\pi c}$. Énergie : $\int\theta^2\sqrt{K^2-\theta^2}=\frac{\pi K^4}8$, d'où $\frac1{4\pi c}\cdot\frac{\pi K^4}8=\frac{K^4}{32c}$. Normalisation : $\int\rho=\frac{K^2}{4c}=n$ ✔.

> [!info]- Habillage de $\theta$ et vitesse effective ; centre $u$
> Avec $g=\theta^{\rm dr}$ : $c(Hg)'=\theta$ sur $[-K,K]$. Intégrales utiles : $\frac1\pi\mathrm{PV}\!\int_{-K}^K\frac{\sqrt{K^2-\alpha^2}}{\theta-\alpha}d\alpha=\theta$ et $\frac1\pi\mathrm{PV}\!\int\frac{\alpha\sqrt{K^2-\alpha^2}}{\theta-\alpha}d\alpha=\theta^2-\frac{K^2}2$ (car $\frac\alpha{\theta-\alpha}=-1+\frac\theta{\theta-\alpha}$). Donc $g_0=\frac\theta{2c}\sqrt{K^2-\theta^2}$ convient, et $1^{\rm dr}=2\pi\rho=\frac1c\sqrt{K^2-\theta^2}$ ; $v^{\rm eff}=\theta/2$. Pour une mer $[u-K,u+K]$ ($T$ commute aux translations) : $\theta^{\rm dr}=u\,1^{\rm dr}+(\theta-u)^{\rm dr}$, $v^{\rm eff}=\frac{\theta+u}2$.

> [!example]- Corrections numériques au demi-cercle (N, vérifié)
> Lieb exact résolu par Gauss–Legendre ($c=1$) :
>
> | $\gamma$ | $K/(2\sqrt{cn})$ | $\rho(0)/\rho_{\rm semi}(0)$ | $v^{\rm eff}(K)/(K/2)$ |
> |---|---|---|---|
> | $10^{-3}$ | $0{,}982$ | $1{,}005$ | $1{,}016$ |
> | $10^{-2}$ | $0{,}953$ | $1{,}016$ | $1{,}041$ |
> | $10^{-1}$ | $0{,}880$ | $1{,}053$ | $1{,}107$ |
>
> Écarts $O(\sqrt\gamma)$. Tous ces chiffres de la source ont été retrouvés.

> [!question]- Piste : demi-cercle de Lieb vs demi-cercle de Wigner (renvoi RMT)
> Le demi-cercle est la mesure d'équilibre de l'action de Yang à $c\to0$ ($N\to\infty$ avec $cL$ non petit) ; ce n'est **pas** une universalité de Wigner, et les racines de Bethe ne sont pas « GUE ($\beta=2$) » : pour $cL\ll1$ elles sont les zéros d'Hermite (log-gaz $\beta=\infty$). Voir [[GHD 08 Matrices aleatoires et Hermite]] et [[Livre RH3 Matrices aleatoires et corps finis]].

## Voir aussi
- [[GHD 01 Quantification et champ moyen]] : GP, Bogoliubov, LHY : mêmes grandeurs que ci-dessus à $\gamma\ll1$.
- [[GHD 03 Integrabilite Lax et QISM]] : pourquoi les équations de Bethe sont cohérentes (RTT) et norme $\propto\det G$.
- [[GHD 04 TBA GGE et susceptibilites]] : $T>0$, TBA et GGE ; $\ln\det G\leftrightarrow\ln\det(1-T\nu)$.
- [[GHD 05 Fluctuations]], [[GHD 06 Hydrodynamique generalisee]] (limite $T=0\to$ Euler), [[Maths 06 Fourier ponts vers Bethe]], [[Maths 04 Distributions peigne et Poisson]].

> [!warning]- Erreurs corrigées dans les sources
> 1. **Signe de Lieb** (errata n°1) : $\rho-T\rho=\frac1{2\pi}$ et non $\rho+T\rho$ (thèse 011.l.3755). Les sources cours/article utilisent déjà le bon signe.
> 2. **Équation de Hilbert** (errata n°2) : $\mathrm{PV}\!\int\frac{\rho}{k-k'}=\frac k{2c}$, $\rho=\frac1{2\pi c}\sqrt{K^2-k^2}$, $K=2\sqrt{cn}$ ; la thèse avait $\alpha=m/\hbar^2n$ et $\rho=\frac1{\pi Q^2}\sqrt{Q^2-k^2}$ qui s'intègre à $\frac12$. Recalculé ici : normalisation $K^2/4c=n$ ✔.
> 3. **Demi-cercle ≠ GUE** (errata n°4–5) : racines de Bethe = zéros d'Hermite pour $cL\ll1$ (log-gaz $\beta=\infty$) ; le demi-cercle est la solution de Lieb, mesure d'équilibre de l'action de Yang à $c\to0$, non « universalité de Wigner ».
> 4. **Précision** : la source énonce « $\det(1-T\nu)\in(0,1]$ » en annexe C et « $(0,1)$ » dans le lemme ; $(0,1)$ si $\nu\not\equiv0$ (lemme), $=1$ si $\nu=0$.
> 5. La condition « $\nu\not\equiv1$ » du lemme est automatique si $\nu\in L^1$ ; la remarque sur $\nu\equiv1$ ($\notin L^1$) est un contre-exemple, pas un cas du lemme.
> 6. **Conventions** (errata n°8) : $\varepsilon=\theta^2/2$, $c$ = couplage ; vitesse du son $c_s=\sqrt{cn}$.
> 7. L'article précise que la dérivation à deux corps « n'a pas fait l'objet d'un audit » : refaite ci-dessus (§1), cohérente avec le saut $2c$ de la note 01.
