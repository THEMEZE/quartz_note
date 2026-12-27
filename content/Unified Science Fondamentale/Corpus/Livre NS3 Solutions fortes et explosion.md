---
title: "Livre NS3 — Solutions fortes, Fujita–Kato, Serrin, CKN, explosion et non-unicité"
tags: [livre, navier-stokes, fujita-kato, serrin, caffarelli-kohn-nirenberg, explosion, clay]
---

# Solutions fortes et explosion (ch. 14–16)

> [!abstract] En bref
> - **Ch. 14** (tore $\mathbb T^3$, $f=0$) : solutions fortes ($L^\infty V\cap L^2H^2$), existence locale avec temps $T_0\sim\nu^3/\|\nabla u_0\|^4$, minoration de Leray de l'explosion, petites données ($V$ et $H^{1/2}$, **Fujita–Kato**), **critère de Prodi–Serrin** ($\frac2r+\frac3s=1$, $s>3$), régularité $C^\infty$, reformulation de l'assertion (B) : $T^*(u_0)=\infty$ pour toute donnée lisse. Kato dans $L^3(\mathbb R^3)$.
> - **Ch. 15** : solutions « convenables », critères d'$\varepsilon$-régularité, **CKN** : $\mathcal P^1(S)=0$ (premier critère admis).
> - **Ch. 16** : lecture critique des annonces 2026 (explosion avec/sans force, non-unicité), théorème « une explosion forcée prouve (D) », contraintes (Serrin avec force, profils auto-similaires), preuves assistées par ordinateur (polynôme des rayons).
> **Aucune annonce 2026 n'est vérifiée ici** : voir la section dédiée. Amont : [[Livre NS1 Lois de conservation Euler Navier-Stokes]], [[Livre NS2 Stokes Leray et solutions faibles]].

## 1. Outils sur le tore

Champs de moyenne nulle, $\Lambda^su=\sum|k|^s\hat u_ke^{ik\cdot x}$, $\|u\|_s=\|\Lambda^su\|$ ($\|u\|_1=\|\nabla u\|$), interpolation $\|u\|_{(1-\theta)s+\theta t}\le\|u\|_s^{1-\theta}\|u\|_t^\theta$.

| Lemme | Énoncé |
|---|---|
| Agmon | $\sum_ka_k\le C(|a|_1|a|_2)^{1/2}$ ; $\|u\|_{L^\infty}\le C(\|u\|_1\|u\|_2)^{1/2}$ ; $A(u)=\sum|k||\hat u_k|\le C\|u\|_3$ |
| Sobolev | $\|f\|_{L^p}\le C_s\|f\|_s$, $p=\frac6{3-2s}$, $0\le s<\frac32$ (preuve par ensembles de niveau) |
| Corollaire | $\|u\|_{L^3}\lesssim\|u\|_{1/2}$, $\|u\|_{L^6}\lesssim\|u\|_1$, $\|\nabla u\|_{L^3}\lesssim\|u\|_{3/2}$, $\|u\|_{L^4}^2\lesssim\|u\|^{1/2}\|u\|_1^{3/2}$ |
| Commutateur | $|((u\cdot\nabla)u,\Lambda^{2m}u)|\le C_m\|u\|_m^2A(u)$ |

(Voir [[Livre F2 Hilbert distributions et Sobolev]] pour Sobolev et interpolation ; la théorie de Leray–Hopf de [[Livre NS2 Stokes Leray et solutions faibles]] s'applique telle quelle sur le tore avec $\lambda=|k|^2$.)

## 2. Solutions fortes, existence locale, solution maximale

**Définition.** Solution faible avec $u\in L^\infty(0,T;V)\cap L^2(0,T;H^2)$. Alors $\partial_tu\in L^2H$, $u\in C([0,T];V)$ et, pour $0\le s\le1$ :
$$\tfrac12\tfrac d{dt}\|u\|_s^2+\nu\|u\|_{s+1}^2=-((u\cdot\nabla)u,\Lambda^{2s}u).$$
Pour $s=0$ : $b(u,u,u)=0$ ⇒ égalité d'énergie ; avec $u\in L^4V$, **unicité parmi les Leray–Hopf** ([[Livre NS2 Stokes Leray et solutions faibles]]).

Estimation $H^1$ : $|b(u,u,\Delta u)|\le C_1\|u\|_1^{3/2}\|u\|_2^{3/2}\le C_1\|u\|_1\|u\|_2^2$ (Hölder $6,3,2$), d'où avec $y=\|u\|_1^2$ le **Riccati** $y'+\nu\|u\|_2^2\le\frac c{\nu^3}y^3$.

> [!tip] Existence locale et solution maximale
> Pour $u_0\in V\setminus\{0\}$ : solution forte unique sur $[0,T_0]$, $T_0=\frac{3\nu^3}{8c\|u_0\|_1^4}$, avec $\|u(t)\|_1^2\le2\|u_0\|_1^2$. Sur $[0,T^*[$ maximal, si $T^*<\infty$ :
> $$\|\nabla u(t)\|^4\ge\frac{3\nu^3}{8c\,(T^*-t)}\qquad\text{(Leray)}.$$
> Conséquences : $T^*\le C\|u_0\|^4/\nu^5$ (en prenant la racine et intégrant, avec l'énergie) ; $\int_0^{T^*}\|\nabla u\|^2<\infty$ mais $\int\|\nabla u\|^4=\infty$.

> [!success]- Preuve du temps d'existence
> Sur Galerkin ($-\Delta u_n$ admissible) : $\frac d{dt}(y_n+\delta)^{-2}\ge-\frac{2c}{\nu^3}$, donc $y_n(t)^{-2}\ge y_0^{-2}-2ct/\nu^3\ge\frac14y_0^{-2}$ pour $t\le T_0$ (vérifié : $2cT_0/\nu^3=\frac3{4y_0^2}$). Alors $y_n\le2y_0$ et $\nu\int_0^{T_0}\|u_n\|_2^2\le y_0+\frac c{\nu^3}8y_0^3T_0=4y_0$ (vérifié). Passage à la limite par semi-continuité ; unicité par fort–faible. Minoration : sinon on prolonge depuis $u(t)$ au-delà de $T^*$ (recollement par les modes de Fourier).

Invariance d'échelle : sur $\mathbb R^3$ la durée $\nu^3/\|\nabla u_0\|^4$ est multipliée par $\lambda^{-2}$ comme le temps ; sur le tore pour $u_\lambda=\lambda u(\lambda\cdot)$, $\lambda\in\mathbb N^*$, elle est multipliée par $\lambda^{-8}$ (minoration non optimale pour des données très oscillantes).

> [!tip] Petites données
> - **Dans $V$** : si $\|\nabla u_0\|<\nu/C_1$, $T^*=\infty$ et $\|\nabla u(t)\|\le\|\nabla u_0\|e^{-(\nu-C_1\|\nabla u_0\|)t}$ (car $y'\le-2(\nu-C_1\sqrt y)\|u\|_2^2$).
> - **Fujita–Kato (version torique)** : $\exists\varepsilon_0$ indépendant de $\nu$ tel que $\|u_0\|_{1/2}\le\varepsilon_0\nu$ ⇒ $T^*=\infty$, $\|u(t)\|_{1/2}$ décroissante, $\nu\int_0^\infty\|u\|_{3/2}^2\le\|u_0\|_{1/2}^2$. *Clé* : $|((u\cdot\nabla)u,\Lambda u)|\le C_2\|u\|_{1/2}\|u\|_{3/2}^2$ (Hölder $6,3,2$ + $\|u\|_1^2\le\|u\|_{1/2}\|u\|_{3/2}$), donc $\frac12\frac d{dt}\|u\|_{1/2}^2+(\nu-C_2\|u\|_{1/2})\|u\|_{3/2}^2\le0$ ; puis $\int\|u\|_{L^6}^4<\infty$ et Serrin $(r,s)=(4,6)$ ($\frac24+\frac36=1$) impose $T^*=\infty$.
> La petitesse porte sur $\|u_0\|_{1/2}/\nu$, nombre sans dimension (« Reynolds critique ») ; le gradient initial peut être grand.
> - **Grandes solutions globales** : les champs de Beltrami $u=e^{-\nu t}A(\sin z+\cos y,\dots)$ ([[Livre NS1 Lois de conservation Euler Navier-Stokes]]) sont globaux pour tout $A$ : la petitesse est suffisante, pas nécessaire.

## 3. Critère de Prodi–Serrin

> [!tip] Théorème (prolongement)
> $3<s\le\infty$, $\frac2r+\frac3s=1$ ($r\ge2$). Si $T^*<\infty$ alors $\int_0^{T^*}\|u\|_{L^s}^r\,dt=\infty$.
> *Preuve* : $|b(u,u,\Delta u)|\le\|u\|_{L^s}\|\nabla u\|_{L^q}\|u\|_2$, $\frac1q=\frac12-\frac1s$ ; interpolation $L^2/L^6$ avec $\theta=\frac3s$ : $\|\nabla u\|_{L^q}\le C\|u\|_1^{1-3/s}\|u\|_2^{3/s}$ ; Young (exposants $\frac2{1\pm3/s}$, $\frac2{1-3/s}=r$) : $y'\le2C_\nu\|u\|_{L^s}^ry$, Grönwall contredit la minoration de Leray.

**Corollaire (Prodi–Serrin faible).** Une solution de Leray–Hopf $z\in L^r(L^s)$ avec $\frac2r+\frac3s=1$, $s>3$ et $u_0\in V$ est la solution forte. La condition est invariante d'échelle ($\|u_\lambda\|_{L^rL^s}=\|u\|_{L^rL^s}$) ; l'énergie ne donne que $\frac2r+\frac3s=\frac32$. Le cas limite $L^\infty_tL^3_x$ est dû à **Escauriaza–Seregin–Šverák** (admis ; la preuve du livre ne l'atteint pas : l'exposant de Young explose quand $s\to3$). Vitesses d'explosion dans $L^s$ ($s>3$) : $\|u(t)\|_{L^s}\ge c_s\nu^\alpha(T^*-t)^{-\beta}$, $\alpha=\frac{s+3}{2s}$, $\beta=\frac{s-3}{2s}$ ; $c_s\sim\beta$ s'effondre quand $s\to3$ (Seregin 2012 : $\|u\|_{L^3}\to\infty$, admis, sans taux).

> [!info]- Régularité $C^\infty$, vitesse en $L^\infty$, régularité tardive, instants singuliers
> - **Régularité** : $u_0\in C^\infty$ et $u$ forte sur $[0,T]$ ⇒ $u\in C^\infty(\mathbb T^3\times[0,T])$ (estimations $H^m$ via le commutateur ; $m=2$ : $C\|u\|_2^{5/2}\|u\|_3^{1/2}$ et $\|u\|_2^{4/3}\in L^1$ ; $m\ge3$ : $A(u)\le C\|u\|_3\in L^1$).
> - **Leray en $L^\infty$** : $\|u(t)\|_{L^\infty}\ge\frac{\sqrt\nu}{10K\sqrt{T^*-t}}$. Preuve : Duhamel avec le noyau d'Oseen, $N(h)\le M+2K\sqrt{h/\nu}\,N(h)^2$ ; pour $h\le\nu/(100K^2M^2)$, $N=2M$ est impossible ; sinon $\int\|u\|_\infty^2<\infty$ contre Serrin $(2,\infty)$.
> - **Régularité après un temps fini** (Leray) : pour $u_0\in H$, il existe une solution de Leray–Hopf forte sur $[T_1,\infty[$, $T_1=3C_1^2\|u_0\|^2/\nu^3$ (l'ensemble où $\|\nabla u\|\ge\nu/2C_1$ est de mesure $\le2C_1^2\|u_0\|^2/\nu^3$).
> - **Instants singuliers** (Leray, Scheffer) : l'ensemble $\Sigma$ des temps singuliers est de mesure de Hausdorff $\frac12$ nulle ($\sum\sqrt{b_j-a_j}\le\frac{\|u_0\|^2}{4c'\nu^{5/2}}$ sur les composantes du complémentaire).

> [!example]- Reformulation de (B) sur le tore
> Après changement d'unité ($\tilde u=2\pi u(\cdot/2\pi)$, $\tilde\nu=4\pi^2\nu$, $\tilde p=4\pi^2p(\cdot/2\pi)$) et réduction galiléenne à la moyenne nulle : **(B) ⇔ pour tout $\nu>0$ et tout $u_0\in C^\infty(\mathbb T^3)$ (div et moyenne nulles), $T^*(u_0)=\infty$.** Donc pour réfuter (B) il suffit d'une donnée lisse avec $T^*<\infty$ : l'écart d'unicité de NS1 (remarque « fort–faible ») est comblé sur le tore. Restent non traités : (D) (avec force) et $\mathbb R^3$ (voir Tao, admis).

## 4. Kato dans $L^3(\mathbb R^3)$ (petites données)

Formulation mild $u=y+B(u,u)$, $y=S(\nu t)u_0$, $B(u,v)=-\int_0^t\nabla O(\cdot,\nu(t-\sigma))*(u\otimes v)d\sigma$ ([[Livre NS2 Stokes Leray et solutions faibles]]). Espace $X=\{\sup_t(\nu t)^{1/4}\|u(t)\|_{L^6}<\infty\}$ ; lemme du point fixe quadratique : si $\|B(u,v)\|\le\eta\|u\|\|v\|$ et $4\eta\|y\|<1$, solution unique dans la boule de rayon $2\|y\|$.

> [!tip] Théorème (Kato)
> $\exists\varepsilon_1$ : $u_0\in L^3$ à divergence nulle, $\|u_0\|_{L^3}\le\varepsilon_1\nu$ ⇒ solution mild globale dans $X$, unique dans la boule de rayon $2\|y\|_X$. $\|B\|_X\le(C'/\nu)\|u\|_X\|v\|_X$ car $\int_0^t(t-\sigma)^{-3/4}\sigma^{-1/2}d\sigma=B(\tfrac14,\tfrac12)t^{-1/4}$ (exposants exactement invariants d'échelle). Continuité en $L^3$ à $t=0$ et régularité pour $t>0$ : vraies, **admises** (Kato 1984).

| Énoncé (tore ou $\mathbb R^3$, sans force) | Statut dans le livre |
|---|---|
| Existence locale + unicité dans $V$ | démontré |
| Petites données ($V$, $H^{1/2}$) globales | démontré |
| Prodi–Serrin $s>3$ | démontré |
| Cas limite $s=3$ (ESS) | admis |
| Petites données $L^3(\mathbb R^3)$ (mild) | démontré |
| $T^*=\infty$ pour toute donnée lisse (= (B)) | **au cœur de Clay** |

## 5. Régularité partielle : Caffarelli–Kohn–Nirenberg (ch. 15)

**Solutions convenables** (tore, $\nu=1$, $f=0$) : $u\in L^\infty L^2\cap L^2H^1$, $p\in L^{3/2}$, NS au sens des distributions et **inégalité d'énergie locale** pour tout $\varphi\ge0$ test :
$$2\iint|\nabla u|^2\varphi\le\iint|u|^2(\partial_t\varphi+\Delta\varphi)+\iint(|u|^2+2p)\,u\cdot\nabla\varphi$$
(égalité pour les solutions lisses : multiplier par $2u\varphi$). Existence pour tout $u_0\in H$ par régularisation de Leray $J_\varepsilon=e^{\varepsilon^2\Delta}$, avec $u\in L^{10/3}$, $p\in L^{5/3}$ (Calderón–Zygmund admis pour $p=-\sum T_{ij}(u_iu_j)$, $T_{ij}\sim\xi_i\xi_j/|\xi|^2$). *« Toute solution de Leray–Hopf est convenable » : non connu.*

Cylindres $Q_r(z)=B_r(x)\times(t-\frac78r^2,t+\frac18r^2)$ ; quantités invariantes d'échelle
$$A(r)=\tfrac1r\operatorname{ess\,sup}\!\int_{B_r}|u|^2,\ E(r)=\tfrac1r\!\iint_{Q_r}|\nabla u|^2,\ C(r)=\tfrac1{r^2}\!\iint_{Q_r}|u|^3,\ D(r)=\tfrac1{r^2}\!\iint_{Q_r}|p|^{3/2}.$$

> [!tip] Chaîne d'estimations (prouvées)
> Interpolation : $C(\theta r)\le c(\theta^{-2}A^{3/4}E^{3/4}+\theta^3A^{3/2})$ ; pression : $D(\tau r)\le c(\tau D(r)+\tau^{-2}\tilde C(r))$, $\tilde C\le cA^{3/4}E^{3/4}$ ; Caccioppoli : $A(\frac r2)+E(\frac r2)\le c(C^{2/3}+A^{1/2}E^{1/2}C^{1/3}+C^{1/3}D^{2/3})$.
> **Critère I (admis, CKN/Lin/Ladyzhenskaya–Seregin)** : $C(r)+D(r)\le\varepsilon_0$ ⇒ $z$ régulier.
> **Critère II** : $\limsup_{r\to0}E(r;z)<\varepsilon_1$ ⇒ $z$ régulier. *Preuve* : avec $\Phi=A+D^{4/3}$, $\Phi(\theta\rho)\le c_1\theta^{4/3}\Phi(\rho)+c_2(\theta)\varepsilon^{1/4}(\Phi(\rho)+1)$, itération géométrique, puis Critère I.

> [!tip] Taille de l'ensemble singulier $S$
> - Vitali parabolique (facteur 6, vérifié : $I_r(t)\subset(s-\frac{39}8\rho^2,s+\frac{33}8\rho^2)\subset I_{6\rho}(s)$).
> - **Type Scheffer** : $u\in L^{10/3}$, $p\in L^{5/3}$ ⇒ $\mathcal P^{5/3}(S)=0$ (Hölder : $r^{5/3}\le c\iint m$).
> - **CKN** : $\mathcal P^1(S)=0$ pour toute solution convenable (via le critère II : $r\le\frac2{\varepsilon_1}\iint_{Q_r}|\nabla u|^2$).
> Interdit les courbes singulières ; **pas** un point isolé. L'énergie est sur-critique (voir [[Livre NS1 Lois de conservation Euler Navier-Stokes]]) ; le gain de $\frac53$ à $1$ vient du second critère.

## 6. Explosion, non-unicité et annonces 2026 (ch. 16)

### 6.1 Ce qui est démontré dans le livre

> [!tip] Une explosion forcée suffit pour (D) (tore)
> Soit $u_0$ lisse périodique, $f$ lisse sur $\mathbb T^3\times[0,T^*]$, $(u,p)$ lisse périodique sur $[0,T^*[$ avec $u$ **non bornée**. Alors (D) est vrai.
> *Preuve* : prolonger $f$ (Borel + troncature en temps) ; si $(v,q)$ admissible existait, $w=u-v$ : $\frac12\frac d{dt}\|w\|^2+\nu\|\nabla w\|^2=-\int(w\cdot\nabla)v\cdot w\le M\|w\|^2$ ($p-q$ **périodique** annule le terme de pression), $w=0$ ; or $v$ est bornée sur le compact $\mathbb T^3\times[0,T^*]$ : contradiction. Sans périodicité de $p$, la solution parasite $u=a(t)$, $p=-a'(t)\cdot x$ détruit l'unicité (et $u_b=u(x-b,t)+b'$, $p_b=p(x-b,t)-b''\cdot x$).
> Logique : explosion **sans force** ⇒ (D) vrai **et** (B) faux ; explosion avec force seulement ⇒ rien sur (B). Sur $\mathbb R^3$, l'argument demande en plus le contrôle à l'infini de la pression (non traité, admis).

> [!tip] Contraintes sur toute explosion (tore, moyennes nulles, force lisse)
> Serrin avec force : $\int_0^{T^*}\|u\|_{L^s}^r<\infty$ ⇒ $u$ bornée. Donc : énergie bornée ($\|u(t)\|\le\|u_0\|+\int\|f\|$) mais $\int\|u\|_{L^\infty}^2=\int\|\nabla u\|^4=\infty$ ; $\|\nabla u\|^2+1\ge c(T^*-t)^{-1/2}$ ; $\limsup(T^*-t)^{1/2}\|u\|_\infty\ge\sqrt{\nu/2}$ (si $\|u\|_\infty\le M(T^*-t)^{-1/2}$ avec $M^2<\nu/2$, alors $y\lesssim(T^*-t)^{-M^2/\nu}$, exposant $<\frac12$, contradiction). Un profil $u=\tau^{-\alpha}U(x/\tau^\beta)$ avec $\alpha=\frac{1+\delta}2$ et $\beta>\delta$, $\beta\ge\frac{1+\delta}3$ respecte énergie et dissipation intégrable : **ces budgets n'interdisent aucun taux** ; c'est un test de cohérence (nécessaire), jamais de validité.

> [!warning] Le piège de la force
> Tout champ lisse à divergence nulle résout NS si l'on **définit** $f$ comme le résidu. La question est la régularité de $f$ **jusqu'à** $T^*$. Pour $u=(T-t)^{-1/2}U(x/\sqrt{T-t})$, $p=(T-t)^{-1}P$ : $f=(T-t)^{-3/2}R(y)$ ; si $f$ est borné près de $(0,T)$ alors $R\equiv0$ (profil exact de Leray, $a=\frac12$ de NS1), et si $U\in L^3$ alors $U=0$ (Nečas–Růžička–Šverák, admis). Une explosion à force lisse ne peut pas être un profil auto-similaire exact de $L^3$.
> Auto-similarité **discrète** ($u=\lambda u(\lambda x,\lambda^2t)$, $\lambda<1$) : bornée près de $(0,0)$ ⇒ $u=0$ (itération) ; sous ESS, aucune solution de Leray–Hopf sans force n'est DSS avec $\|u\|_{L^3}$ continue finie. Cela ne contredit pas une annonce « sans force » : l'écart à l'auto-similarité exacte est précisément la question à poser. Budget : $\|\nabla u(\lambda^2t)\|^2=\lambda^{-1}\|\nabla u(t)\|^2$ mais $\int\|\nabla u\|^2$ converge (série géométrique $\lambda^kD_0$).

### 6.2 Preuves assistées par ordinateur

> [!info]- Polynôme des rayons (Newton–Kantorovitch) et exemples vérifiés
> $F\in C^1$, $\|AF(\bar x)\|\le Y$, $\|\mathrm{Id}-ADF(\bar x)\|\le Z_1$, $\|A(DF(x)-DF(\bar x))\|\le Z_2\|x-\bar x\|$ sur $\bar B(\bar x,r)$. Si $P(r)=Z_2r^2-(1-Z_1)r+Y<0$, **unique zéro** dans la boule ($T=\mathrm{Id}-AF$ contractante, envoie la boule dans elle-même).
> Exemples (recalculés exactement) :
> - $-u''+u=\frac25u^2+\cos t$, $\bar u=\frac12\cos t$, algèbre de Wiener ($\|uv\|\le\|u\|\|v\|$, $\|L^{-1}\|\le1$) : $Y=\frac3{50}$, $Z_1=\frac25$, $Z_2=\frac45$, $P(\frac3{20})=-\frac3{250}<0$ ⇒ solution avec $|u-\frac12\cos t|\le\frac3{20}$.
> - $x^2-2$, $\bar x=\frac32$, $A=\frac13$ : $P(\frac1{10})=-\frac1{100}$ ⇒ zéro dans $[1{,}4;1{,}6]$ ; avec $\bar x=1{,}4142$ : $|\sqrt2-1{,}4142|\le1{,}4\cdot10^{-5}$ (valeur réelle $1{,}356\cdot10^{-5}$).
> - $u'+u=\frac15u^2+\cos t$ : $Y\le0{,}0724$, $Z_1\le0{,}2829$, $Z_2=\frac25$, $r=0{,}11$ : $P<-0{,}0016$.
> Arithmétique d'intervalles : $x\in I,y\in J\Rightarrow xy\in I\cdot J$ (sommets) ; le **problème de dépendance** ($x(1-x)$ donne $[0,1]$ au lieu de $[0,\frac14]$) : encadrement correct mais sa finesse dépend de l'écriture. Partie finie/queue : $\mathrm{Id}-A(\mathrm{Id}-K)=[\Pi-B\Pi(\mathrm{Id}-K)\Pi]+B\Pi K(\mathrm{Id}-\Pi)+(\mathrm{Id}-\Pi)K$ (calcul fini + estimation analytique de queue).

| Un contrôle formel réussi établit | Reste à vérifier séparément |
|---|---|
| l'énoncé formel suit des axiomes déclarés | que l'énoncé est celui du problème |
| cohérence des définitions | qu'elles traduisent les notions visées |
| absence de lacune dans le code | axiomes ajoutés, mécanismes de confiance, calculs hors assistant |
| correction **du code** | correction du texte rédigé en parallèle |

Grille de lecture d'une annonce : (1) énoncé exact (domaine, force, norme, assertion A–D) ; (2) unicité dans la bonne classe ; (3) contraintes (énergie, Serrin, ensemble singulier, profils interdits : nécessaires, jamais suffisantes) ; (4) reproductibilité (données et programmes publics) ; (5) qui d'indépendant a lu quoi.

### 6.3 Annonces 2026

> [!warning] Affirmé par la source, non vérifié
> Tout ce qui suit est **rapporté par la source** (état des lieux « au 8 décembre 2026 », recherches en ligne en partie sur sources secondaires) ; **je ne l'ai pas vérifié** (aucune lecture des textes, aucune consultation des dépôts ni des pages officielles) :
> - **OpenAI, 8 septembre** : force lisse à support compact, solution lisse sur $\mathbb R^3\times[0,1)$ depuis le repos, énergie bornée, non bornée dans $L^\infty$ quand $t\to1$, avec code Lean (vise (C),(D)). Statut Clay : « Active ». Réécriture Lei–Ren en deux parties (la seconde annonce $\|u(t)\|_\infty\ge c(1-t)^{-(1+\delta)/2}$) ; une prépublication (réf. « Bastounis » de la source) relève des écarts texte/formalisation (ex. $m+4$ vs $m+5$ dérivées) sans prétendre à la fausseté du résultat.
> - **Alpöge–Buckmaster, 20 novembre** (sans force, avec formalisation Lean) : stratégie décrite par T. Tao comme solution approchée auto-similaire discrète construite numériquement + argument perturbatif ; certificat numérique non publié au 22 novembre (empreinte seule), vérification en arithmétique d'intervalles **hors** Lean ; l'auteur de la source n'a pas trouvé trace d'une publication du certificat au 8 décembre ; une mise à jour Clay du 4 décembre concernerait l'hypothèse de Riemann et non NS ; une prépublication « A Simplified Proof of Finite-time Blowup of Navier–Stokes with Smooth Forcing » est citée avec un identifiant arXiv (2611.41379) que la source n'a pas lue.
> - **Non-unicité de Leray–Hopf sans force** et autres : prépublications 2026 non lues.
> - **Conflit d'intérêts déclaré par la source** : rédigée par Claude (Anthropic), employeur de L. Alpöge ; la presse indiquerait que Claude a assisté ce travail.
> - Règle Clay citée : publication qualifiée, deux ans, acceptation générale (MathWorld, non vérifié).
> **Ce qui est solide indépendamment** : une explosion forcée lisse suffirait pour (D) (théorème ci-dessus) mais **ne dit rien de (A)/(B)** ; seule une explosion **sans force** réfuterait (B). Le tableau des niveaux « annonce < prépublication < formalisation < évaluation par les pairs < acceptation » est un cadre de lecture, pas un verdict.

| Énoncé | Statut (selon la source, 8 déc.) |
|---|---|
| Existence faible, unicité 2D, fort–faible | démontré ([[Livre NS2 Stokes Leray et solutions faibles]]) |
| Solutions fortes, Serrin $s>3$ | démontré |
| $\mathcal P^1(S)=0$ | démontré modulo critère I admis |
| Explosion forcée ⇒ (D) | démontré |
| Existence d'une explosion forcée | annoncée, *non vérifié* |
| Explosion sans force (contre (A),(B)) | annoncée, certificat non publié selon la source, *non vérifié* |
| Non-unicité Leray–Hopf sans force | prépublications, *non vérifié* |

Questions ouvertes citées : structure de l'ensemble des données explosives (fermé dans $V$), généricité de la régularité, taux, unicité après singularité. La partie suivante du livre change de sujet : [[Livre RH1 Dirichlet et equation fonctionnelle]].

## Voir aussi
- [[Livre NS1 Lois de conservation Euler Navier-Stokes]] (énoncé Clay, critique d'échelle), [[Livre NS2 Stokes Leray et solutions faibles]] (Leray–Hopf, Oseen).
- [[Livre F2 Hilbert distributions et Sobolev]], [[Livre F6 Probabilites et calcul]] (Grönwall, calcul), [[Livre 00 Etat de l art et structures communes]] (statut des problèmes du millénaire).
- [[Livre RH1 Dirichlet et equation fonctionnelle]], [[Livre PC2 Flot de Ricci et Perelman]] (autre cas « singularités + chirurgie / régularité partielle »).

> [!warning]- Erreurs corrigées dans les sources
> Formules centrales revérifiées par calcul exact (Riccati : $T_0$, borne $4y_0$ ; $B(\frac14,\frac12)$ ; Vitali $\frac{39}8,\frac{33}8$ ; tous les polynômes des rayons ; reconstruction des exposants de CKN critère II terme à terme). Pas d'erreur de fond trouvée ; points à corriger ou à relativiser (trois) :
> 1. **Critère I d'$\varepsilon$-régularité (ch. 15)** : la conclusion « $u$ bornée sur $B_{r/2}(x)\times(t-\frac18r^2,t+\frac18r^2)$ » va au-delà de ce que donnent les énoncés usuels (CKN, Lin : $u$ bornée sur un cylindre **$Q_{r/2}(z)$**, soit ici $(t-\frac7{32}r^2,t+\frac1{32}r^2)$). La partie future jusqu'à $t+\frac18r^2$ (sommet de $Q_r$) n'est pas justifiée. Énoncé corrigé : bornée sur $Q_{r/2}(z)$ ; seul compte que $z$ soit régulier (voisinage), ce qui suffit à tous les usages (critère II, Scheffer, CKN). Le critère est admis dans la source.
> 2. **Exercice « ansatz de Leray » (ch. 11, rappel)** : voir [[Livre NS1 Lois de conservation Euler Navier-Stokes]] ($U\in\mathcal S$ non nul n'existe pas).
> 3. **Annonces 2026** : toutes les dates, attributions, identifiants (dont « arXiv 2611.41379 », qui n'est pas de forme évidemment vérifiable ici), le statut « Active » et la mise à jour Clay du 4 décembre sont **repris tels quels, non vérifiés**. La source est datée du 8 décembre ; nous sommes le 23 décembre 2026 : l'état des annonces a pu changer.
