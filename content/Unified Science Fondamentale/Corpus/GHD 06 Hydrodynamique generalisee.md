---
title: GHD 06 Hydrodynamique generalisee
tags: [GHD, hydrodynamique, Lieb-Liniger, invariants-de-Riemann, Poisson, Gross-Pitaevskii, demi-cercle]
---

# GHD 06 — Hydrodynamique généralisée (Euler, modes normaux, structure hamiltonienne, $T=0$)

> [!abstract] En bref
> - À l'échelle d'Euler, le gaz de Lieb–Liniger (LL) est localement un GGE ([[GHD 04 TBA GGE et susceptibilites]]) ; la densité de rapidités obéit à $\partial_t\rho+\partial_x(v^{\rm eff}\rho)=0$ — **hypothèse LDA**, non démontrée pour LL.
> - **Théorème (D)** : le taux de remplissage $\nu=\rho/\rho_s$ est transporté, $\partial_t\nu+v^{\rm eff}\partial_x\nu=0$ : un *continuum d'invariants de Riemann*.
> - Structure hamiltonienne (Bonnemain–Caudrelier–Doyon, **E**) : crochet de Poisson sur $\rho(x,\theta)$ dont le flot est la GHD.
> - À $T=0$ et couplage faible ($c\ll K$) : $\rho=\frac1{2\pi c}\sqrt{K^2-\theta^2}$, $v^{\rm eff}=\theta/2$, et les bords de la mer de Fermi sont les invariants de Riemann d'Euler–Gross–Pitaevskii ($u\pm2\sqrt{cn}$). Vérifié numériquement (corrections $O(\sqrt\gamma)$).

Statuts : **E** établi (littérature), **D** démontré ici, **N** vérifié numériquement, **C** conjecture, **H** hypothèse. Notations de [[GHD 04 TBA GGE et susceptibilites]] : $\hbar=m=1$, $T(\theta)=\frac1\pi\frac{c}{c^2+\theta^2}$ (symbole de Fourier $\hat T=e^{-c|\xi|}$), $f^{\rm dr}=(1-T\nu)^{-1}f$, $\rho_s=\frac{1^{\rm dr}}{2\pi}$, $\rho=\nu\rho_s$, $v^{\rm eff}=\frac{\theta^{\rm dr}}{1^{\rm dr}}$.

## 1. L'équation de GHD

> [!note] Hypothèse (LDA) — statut **H**
> À l'échelle $x,t\sim\ell\to\infty$, en chaque $(x,t)$ le système est dans un GGE de poids $w(x,t,\theta)$ ; les densités et courants de charges sont ceux de ce GGE : $\langle q_g\rangle=\int g\rho$, $\langle j_g\rangle=\int g\,v^{\rm eff}\rho$.

Les charges conservées $q_g$ (nombre, impulsion, énergie, $\theta^k$) vérifient $\partial_t q_g+\partial_x j_g=0$ pour toute fonction $g(\theta)$ ; avec la LDA c'est équivalent (injectivité de $g\mapsto\int g\cdot$) à
$$\boxed{\partial_t\rho+\partial_x\big(v^{\rm eff}[\nu]\,\rho\big)=0}\qquad(\text{sans force}).$$
Avec un potentiel extérieur $V(x)$ (énergie de quasi-particule $E(x,\theta)=\frac{\theta^2}2+V(x)$) :
$$\partial_t\rho+\partial_x(v^{\rm eff}\rho)+\partial_\theta(a^{\rm eff}\rho)=0,\qquad v^{\rm eff}=\frac{(E_\theta)^{\rm dr}}{1^{\rm dr}},\quad a^{\rm eff}=-\frac{(E_x)^{\rm dr}}{1^{\rm dr}}=-V'(x),$$
car $(V')^{\rm dr}=V'\,1^{\rm dr}$ (constante en $\theta$). Références : Castro-Alvaredo–Doyon–Yoshimura et Bertini–Collura–De Nardis–Fagotti (2016) sans force, Doyon–Yoshimura (2017) avec force. Une dérivation microscopique complète n'existe que pour des modèles particuliers (tiges dures) : l'équation est hypothétique pour LL, mais très bien testée.

> [!info]- Pourquoi la LDA suffit : dérivation à partir des cumulants
> Dans [[GHD 10 Cumulants]] : sous (i) conservation locale, (ii) $\langle j_g\rangle=-D_g\mathfrak f[w]$ avec $\mathfrak f=\int\frac{d\theta}{2\pi}E'\ln(1+e^{-\varepsilon})$, (iii) LDA, on obtient
> $$\partial_t\rho+\partial_x j=-(1-\nu T)^{-1}\Big[(1-\nu)\rho\big((\partial_tw)^{\rm dr}+v^{\rm eff}(\partial_xw)^{\rm dr}\big)\Big],$$
> et comme $\partial\varepsilon=w^{\rm dr}$-dérivée, l'équation devient $\partial_t\varepsilon+v^{\rm eff}\partial_x\varepsilon=0$, équivalente à celle de $\nu=(1+e^\varepsilon)^{-1}$ ci-dessous.

## 2. Modes normaux

**Théorème (D).** Sans force, si $\rho=\nu\rho_s$ est lisse et vérifie la GHD, alors
$$\partial_t\nu+v^{\rm eff}\,\partial_x\nu=0 .$$
Avec force : $\partial_t\nu+v^{\rm eff}\partial_x\nu+a^{\rm eff}\partial_\theta\nu=0$.

> [!success]- Preuve (sans force)
> Pour $g$ indépendante de $x,t$ et $\nu$ dépendant de $x$ : de $g^{\rm dr}=g+T\nu g^{\rm dr}$,
> $$(1-T\nu)\partial_xg^{\rm dr}=T\big(g^{\rm dr}\partial_x\nu\big),\qquad\text{de même}\quad (1-T\nu)\partial_t1^{\rm dr}=T\big(1^{\rm dr}\partial_t\nu\big).$$
> Avec $2\pi\rho=\nu 1^{\rm dr}$ et $2\pi v^{\rm eff}\rho=\nu\theta^{\rm dr}$ :
> $$2\pi\big(\partial_t\rho+\partial_x(v^{\rm eff}\rho)\big)=X+\nu(1-T\nu)^{-1}T\,X=(1-\nu T)^{-1}X,\quad X:=1^{\rm dr}\partial_t\nu+\theta^{\rm dr}\partial_x\nu,$$
> car $1+\nu(1-T\nu)^{-1}T=(1-\nu T)^{-1}$. Comme $(1-\nu T)^{-1}$ est injectif, $X=0$, soit $1^{\rm dr}(\partial_t\nu+v^{\rm eff}\partial_x\nu)=0$ ; or $1^{\rm dr}\ge1$. $\square$
> Réciproque : la même identité montre l'équivalence des deux formes.

**Conséquences.**
- $\nu(x,\theta,t)$ est constant le long des caractéristiques $\dot x=v^{\rm eff}[\nu](\theta)$ ($\theta$ fixé) — mais $v^{\rm eff}$ dépend de tout $\nu$ à $(x,t)$ : la dynamique n'est *pas* un simple transport linéaire.
- Si $V=0$, toute fonctionnelle $\int f(\nu,\theta)\,\rho_s\,dx\,d\theta$ est conservée (en particulier l'entropie de Yang–Yang $\int\rho_sh(\nu)$) : l'Euler-GHD ne produit pas d'entropie ; elle apparaît à l'ordre diffusif, voir [[GHD 07 Transport et Onsager]].
- Le problème de Riemann se résout *explicitement* par patchs dans [[GHD 09 Probleme de Riemann bipartite]] : conséquence directe de ce transport.
- Les fluctuations linéarisées $\delta\nu(x,t,\theta)=\delta\nu(x-v^{\rm eff}t,0,\theta)$ donnent la fonction de structure d'Euler $S_{fg}(x,t)=\int d\theta\,\delta(x-v^{\rm eff}t)\rho(1-\nu)f^{\rm dr}g^{\rm dr}$ ([[GHD 10 Cumulants]], [[GHD 05 Fluctuations]]).

## 3. Structure hamiltonienne (BCD 2024, statut **E**)

Sur les fonctionnelles $F[\rho]=\sum_n\int c_n\prod_i\rho(x_i,\theta_i)$, le crochet
$$\{F,G\}=\int\frac{dx\,d\theta}{2\pi}\,\nu\Big[F'_x\,(G'_\theta)^{\rm dr}-G'_x\,(F'_\theta)^{\rm dr}\Big]$$
est un crochet de Poisson (antisymétrie, Leibniz, Jacobi : annexe E de BCD) et le flot de $H=\int E\rho$ est la GHD. Sans force, les $\tilde Q_f=\int f(\nu,\theta)\rho_s$ sont en involution ; elles **ne sont pas toutes des Casimirs**, ce qui *suggère* sans démontrer l'intégrabilité du champ $(2+1)$-dimensionnel.

Ce que BCD **n'affirment pas** : complétude des flots ; intégrabilité quand $E$ dépend à la fois de $x$ et $\theta$. Le crochet est de type Lie–Poisson pour $\hat\rho=\nu/2\pi$. L'entropie de Yang–Yang est un Casimir (utile pour la structure GENERIC conjecturée, [[GHD 07 Transport et Onsager]]).

> [!question]- Piste P8 (analogie, statut A) : restreindre le crochet aux demi-cercles
> Restreint à la famille $\rho=\frac1{2\pi c}\sqrt{K^2-(\theta-u)^2}$, le crochet de BCD doit donner le crochet hydrodynamique de Gross–Pitaevskii $\{n(x),u(y)\}=\delta'(x-y)$ (à vérifier en calculant $\{Q_f,Q_g\}$ pour $f,g\in\{1,\theta\}$). Cela relierait §3 et §5. Non fait.

## 4. Température nulle : une mer de Fermi

À $T=0$, $\nu=\mathbf 1_{[\theta_-(x,t),\theta_+(x,t)]}(\theta)$. En dérivant $\nu(x,\theta_\pm(x,t),t)=$ const :
$$\partial_t\theta_\pm+v^{\rm eff}(x,\theta_\pm)\,\partial_x\theta_\pm=a^{\rm eff}(x,\theta_\pm).$$
Les bords se transportent à la vitesse effective *au bord*. Le bord se propage à la vitesse du son thermodynamique $c_s=v^{\rm eff}(K)$ pour tout $\gamma$ (fait de TBA à $T=0$).

## 5. Couplage faible : GHD $\to$ Euler–Gross–Pitaevskii

Notons $u=\frac{\theta_++\theta_-}2$, $K=\frac{\theta_+-\theta_-}2$ et $\gamma=c/n$.

**Proposition (D, N).** Si $\nu=\mathbf 1_{[u-K,u+K]}$ avec $K\gg c$, alors à l'ordre dominant en $c/K$, hors d'une couche de largeur $O(c)$ aux bords :
$$\rho(\theta)=\frac1{2\pi c}\sqrt{K^2-(\theta-u)^2},\quad v^{\rm eff}(\theta)=\frac{\theta+u}2,\quad n=\frac{K^2}{4c},\quad v^{\rm eff}(\theta_\pm)=u\pm\sqrt{cn}.$$

> [!success]- Preuve (idée) — détails dans [[GHD 08 Matrices aleatoires et Hermite]]
> Par invariance galiléenne, $u=0$. Le lemme de Poisson donne $(1-T)g\simeq c\,(Hg)'$ sur $[-K,K]$ ($H$ = transformée de Hilbert). Il faut résoudre $c(Hg)'=f$ avec $f=1$ puis $f=\theta$.
> - $f=1$ : $g=1^{\rm dr}=2\pi\rho=\frac1c\sqrt{K^2-\theta^2}$ (demi-cercle).
> - $f=\theta$ : $g=\theta^{\rm dr}=\frac{\theta}{2c}\sqrt{K^2-\theta^2}$ convient car $\frac1\pi\mathrm{PV}\!\int_{-K}^{K}\frac{\alpha\sqrt{K^2-\alpha^2}}{\theta-\alpha}d\alpha=\theta^2-\frac{K^2}2$, donc $c(Hg)'=\theta$.
> Donc $v^{\rm eff}=g/1^{\rm dr}=\theta/2$. *Les deux PV ont été revérifiés numériquement* ($\mathrm{PV}\!\int\frac{\sqrt{K^2-\alpha^2}}{\theta-\alpha}=\pi\theta$ ; $\frac1\pi\mathrm{PV}\!\int\frac{\alpha\sqrt{\cdot}}{\theta-\alpha}=\theta^2-K^2/2$, précision $10^{-11}$).

**Corollaire (D, N).** Sans force, les bords obéissent à
$$\partial_t\theta_\pm+\frac{3\theta_\pm+\theta_\mp}4\,\partial_x\theta_\pm=0 .$$
Comme $K=2\sqrt{cn}$, $\theta_\pm=u\pm2\sqrt{cn}$ et $\frac{3\theta_\pm+\theta_\mp}4=u\pm\sqrt{cn}$ : ce sont les invariants de Riemann $u\pm2c_s$, $c_s=\sqrt{cn}$, du système d'Euler d'un fluide de pression $cn^2/2$,
$$\partial_tn+\partial_x(nu)=0,\qquad\partial_tu+u\partial_xu+c\,\partial_xn=0$$
(limite hydrodynamique de Gross–Pitaevskii, $g=c$). Les valeurs propres du jacobien de $(n,u)$ sont bien $u\pm\sqrt{cn}$ (sympy).

| $\gamma=c/n$ | $K/(2\sqrt{cn})$ | $v^{\rm eff}(K)/(K/2)$ | $\max_{\lvert\theta\rvert<0.8K}\lvert v^{\rm eff}/(\theta/2)-1\rvert$ | $v^{\rm eff}(K)/\sqrt{cn}-1$ | $-\sqrt\gamma/4\pi$ |
|---|---|---|---|---|---|
| $10^{-3}$ | 0,9822 | 1,0155 | 0,69 % | $-2{,}525\cdot10^{-3}$ | $-2{,}516\cdot10^{-3}$ |
| $10^{-2}$ | 0,9530 | 1,0410 | 2,16 % | $-7{,}995\cdot10^{-3}$ | $-7{,}958\cdot10^{-3}$ |
| $10^{-1}$ | 0,8805 | 1,1068 | 6,9 % | $-2{,}549\cdot10^{-2}$ | $-2{,}516\cdot10^{-2}$ |

(Équation de Lieb résolue avec $n=1$, $M=900$ nœuds de Gauss–Legendre ; recalculé ici, accord avec les sources à 3 chiffres.) La dernière colonne est le **test croisé** le plus fort : $c_s=v^{\rm eff}(K)$ reproduit la correction de Bogoliubov $c_s=\sqrt{cn}(1-\frac{\sqrt\gamma}{4\pi})$ ([[GHD 01 Quantification et champ moyen]]). Les corrections à la réduction ci-dessus sont $O(\sqrt\gamma)$.

> [!warning]- Portée de la réduction
> C'est l'ordre « Thomas–Fermi / hydrodynamique » : ni pression quantique, ni ondes dispersives du vrai GP, ni le terme $-\sqrt\gamma/4\pi$. Mais l'identification $c_s=v^{\rm eff}(K)$ est exacte à $T=0$ pour tout $\gamma$.

## 6. Dictionnaire rapide

| Objet | GHD (LL) | Fluide non intégrable |
|---|---|---|
| champs | $\nu(x,\theta)$ (continuum) | $n,u,e$ |
| vitesses caractéristiques | $v^{\rm eff}(\theta)$, continu | 3 vitesses |
| entropie (Euler) | conservée (Casimir) | conservée hors chocs |
| structure | Lie–Poisson (BCD) | Poisson hydrodynamique |

## Voir aussi
- [[GHD 04 TBA GGE et susceptibilites]], [[GHD 05 Fluctuations]] : TBA, covariance (l'ingrédient statique de la GHD).
- [[GHD 07 Transport et Onsager]] : corrections diffusives, Lyapunov.
- [[GHD 08 Matrices aleatoires et Hermite]] : demi-cercle de Lieb, log-gaz.
- [[GHD 09 Probleme de Riemann bipartite]] : solution explicite par patchs.
- [[GHD 10 Cumulants]] : GHD d'Euler à partir des cumulants.
- [[GHD 11 Validation numerique et errata]] : protocole et errata.
- [[QFT 09 Ponts phonons Bogoliubov et Lieb-Liniger]], [[Livre NS1 Lois de conservation Euler Navier-Stokes]] (lois de conservation, invariants de Riemann).

> [!warning]- Erreurs corrigées dans les sources
> Aucune erreur mathématique dans les énoncés d'Euler/GHD (preuves des modes normaux et de la réduction GP revérifiées). Précisions apportées :
> 1. **Statut de la LDA** : le cours (s5) la classe **C**, l'article (§07) **H** ; c'est une hypothèse, non un théorème.
> 2. **Notation $K$** : les sources emploient $K$ pour le noyau $T$ *et* pour la demi-largeur de la mer de Fermi ; nous écrivons $T$ pour le noyau.
> 3. **Normalisation du noyau** : dans les sources $\hat T(\xi)=e^{-c|\xi|}$ (noyau $\frac c{\pi(c^2+x^2)}$, $2\pi$ déjà inclus) ; la thèse écrit $\Delta=\frac{2c}{c^2+x^2}$ et $T=\Delta/2\pi$ : même objet.
> 4. **Corollaire GP** : valable à l'ordre dominant seulement (pas de pression quantique) ; l'« équivalence » avec GP n'est pas exacte.
> 5. **Références** marquées $\dagger$ dans les sources (dérivation microscopique pour tiges dures, etc.) : non revérifiées ici.
