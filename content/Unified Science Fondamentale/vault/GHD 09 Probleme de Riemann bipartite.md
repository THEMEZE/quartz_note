---
title: GHD 09 Probleme de Riemann bipartite
tags: [GHD, Riemann, patch, contour, auto-similarite, Lieb-Liniger, tranche]
---

# GHD 09 — Le problème de Riemann bipartite pour Lieb–Liniger

> [!abstract] En bref
> - Gaz à droite ($x>0$), vide à gauche, état initial $\nu_0(\theta)\mathbf 1_{x>0}$. La GHD est invariante d'échelle $(x,t)\to(\lambda x,\lambda t)$ : on cherche $\nu(\xi,\theta)$, $\xi=x/t$.
> - **Théorème (D)** : la solution est le *patch* $\nu^*(\xi,\theta)=\nu_0(\theta)\mathbf 1_{F(\theta)<\xi}$, avec $F(\theta)=v^{\rm eff}[\nu_0\mathbf 1_{(-\infty,\theta)}](\theta)$ **explicite**, $C^1$-difféomorphisme croissant, $F'\ge1-\nu_{\max}$ (monotonie par homotopie + lemme d'annulation).
> - Lois exactes : $dj_h/d\xi=\xi\,dq_h/d\xi$ et $\int(q_h^*-q_h^0\mathbf 1_{\xi>0})d\xi=-j_h^0$.
> - Une *tranche* découpée dans le front a un profil $\Pi(\theta)=\int\rho\,dx$ **conservé exactement** (lu dans l'expansion libre), avec un point anguleux linéaire en $\theta_+=F^{-1}(\xi_+)$. L'asymétrie se mesure par l'autoconvolution maximale.
> - Tout est recalculé ici (identités à $10^{-6}$, valeurs expérimentales $\theta_\pm$, $F'$, $N_{\rm tranche}$ retrouvées).

Statuts : **E** établi, **D** démontré, **N** vérifié numériquement, **C** conjecture. Notations : [[GHD 06 Hydrodynamique generalisee]] ; $T(u)=\frac c{\pi(c^2+u^2)}$, $T_\nu f=T\star(\nu f)$, $h^{\rm dr}=(1-T_\nu)^{-1}h$, $w=1^{\rm dr}$, $u=\theta^{\rm dr}$, $\rho_s=\frac w{2\pi}$, $\rho=\nu\rho_s$, $v^{\rm eff}=u/w$, $q_h=\int\rho h$, $j_h=\int\rho v^{\rm eff}h$.

**Hypothèse (H)** : $\nu_0$ continue, $0\le\nu_0\le\nu_{\max}<1$, $\nu_0\in L^1\cap L^\infty$, décroissance gaussienne (vraie pour les états thermiques : $\varepsilon$ borné inférieurement).

## 1. Habillage et monotonie de $v^{\rm eff}$

**Lemme 1 (D).** Si $0\le\nu\le\nu_{\max}<1$ : $\|T_\nu\|_{L^\infty\to L^\infty}\le\nu_{\max}$, $(1-T_\nu)^{-1}=\sum T_\nu^n$ et $1\le w\le\frac1{1-\nu_{\max}}$. Si seulement $0\le\nu\le1$ à support borné $I$, $\|P_ITP_I\|_{L^2}<1$ et $1-T_\nu$ est inversible sur $L^2(I)$.
*Preuve* : $\|T_\nu f\|_\infty\le\nu_{\max}\|f\|_\infty\int T$ ; Neumann ; $T\nu\ge0$ donne $w\ge1$. Deuxième partie : $\langle f,Tf\rangle=\int e^{-c|s|}|\hat f|^2<\|f\|^2$ (à $2\pi$ près) pour $f\neq0$ à support borné ($\hat f$ analytique) ; noyau borné donc Hilbert–Schmidt, sup du spectre atteint $<1$ ; $T\nu\sim\nu^{1/2}T\nu^{1/2}$.

**Lemme 2 (monotonie, D).** Sous (H), $\beta\mapsto v(\beta)=v^{\rm eff}[\nu](\beta)$ est $C^1$ et
$$v'(\beta)=\frac1{w(\beta)}\Big[1+\int T'(\beta-\alpha)\,\nu(\alpha)w(\alpha)\big(v(\alpha)-v(\beta)\big)d\alpha\Big],\qquad v'\ge\frac1w\ge1-\nu_{\max}>0 .$$

> [!success]- Preuve
> *Identité.* $w'=\int T'(\beta-\alpha)\nu w$, $u'=1+\int T'(\beta-\alpha)\nu u$ ; $v'=\frac{u'w-uw'}{w^2}=\frac1w(u'-vw')$ et $u(\alpha)=v(\alpha)w(\alpha)$.
> *Positivité par homotopie.* $\nu_s=s\nu$, $s\in[0,1]$ ; $\mathcal S=\{s:v_s\ \text{croissante}\}\ni0$ ($v_0=\beta$). Si $s\in\mathcal S$ : pour $\alpha>\beta$, $T'(\beta-\alpha)>0$ ($T'(u)=-\frac{2cu}{\pi(c^2+u^2)^2}$) et $v(\alpha)-v(\beta)\ge0$ ; pour $\alpha<\beta$ les deux signes s'inversent : l'intégrande est $\ge0$ et $v_s'\ge1/w_s\ge1-\nu_{\max}$ uniformément. $\mathcal S$ est fermé (limite simple de fonctions croissantes) et ouvert (borne uniforme + continuité en norme sup de $s\mapsto v_s'$, car $(1-sT_\nu)^{-1}$ est analytique en $s$ dans $\mathcal L(L^\infty)$). Connexité : $\mathcal S=[0,1]$. $\square$

*Vérification (N).* Identité de $v'$ vs dérivée directe (état thermique $c=0{,}23333$, $n=56$, $T=560$ nK) : accord à 6 chiffres ($v'(0)=0{,}579690$ des deux façons, recalculé). $v'\ge1/w>0$ sur 6 états thermiques ($c=0{,}3;1;4$, $T=0{,}5;3$) : $\min v'$ entre $0{,}80$ et $0{,}92$ ; sur 18 remplissages aléatoires $\min v'\ge0{,}788$ (recalculé ; les sources écrivent $\ge0{,}79$) ; tous monotones.

## 2. Contour, auto-similarité, solution

Un *patch* est $\nu(x,\theta)=\nu_0(\theta)\mathbf 1_\Gamma(x,\theta)$ ; pour Riemann $\Gamma_t=\{x>V(\theta)t\}$. Sur la fibre $\theta$, le bord $x_b=V(\theta)t$ doit se déplacer à la vitesse effective de l'état local, qui ne contient que les fibres $\alpha$ présentes en $\xi=V(\theta)$, i.e. $V(\alpha)<V(\theta)$ :
$$V(\theta)=v^{\rm eff}\big[\nu_0\mathbf 1_{\{\alpha:V(\alpha)<V(\theta)\}}\big](\theta).\tag{PF}$$
La valeur de $\nu$ au point $\alpha=\theta$ lui-même est sans effet (continuité de $h^{\rm dr}$ en $\beta$).

Pour $\nu_\theta:=\nu_0\mathbf 1_{(-\infty,\theta)}$ (remplissage « coupé en $\theta$ ») : $F(\theta):=v^{\rm eff}[\nu_\theta](\theta)=\frac{\theta^{\rm dr}_{\nu_\theta}(\theta)}{1^{\rm dr}_{\nu_\theta}(\theta)}$.

**Lemme 3 (annulation, D).** $\Phi(\theta,\beta):=v^{\rm eff}[\nu_\theta](\beta)$ vérifie $\partial_\theta\Phi|_{\beta=\theta}=0$, donc $F'(\theta)=\partial_\beta\Phi|_{\beta=\theta}\ge1-\nu_{\max}>0$.
*Preuve* : $\partial_\theta\nu_\theta=\nu_0(\theta)\delta_\theta$ ; de $h^{\rm dr}=h+T\nu_\theta h^{\rm dr}$ : $\partial_\theta h^{\rm dr}(\beta)=T^{\rm dr}(\beta,\theta)\nu_0(\theta)h^{\rm dr}(\theta)$, $T^{\rm dr}=(1-T\nu_\theta)^{-1}T$. Alors $\partial_\theta v(\beta)=\nu_0(\theta)T^{\rm dr}(\beta,\theta)\frac{w(\theta)}{w(\beta)}\big(v(\theta)-v(\beta)\big)$, nul en $\beta=\theta$ ; puis Lemme 2.

**Théorème (solution de Riemann, D).** Sous (H), $F$ est un $C^1$-difféomorphisme strictement croissant de $\mathbb R$ sur $\mathbb R$, $F'\ge1-\nu_{\max}$. Avec $\theta^*=F^{-1}$,
$$\boxed{\nu^*(\xi,\theta)=\nu_0(\theta)\,\mathbf 1_{\{\theta<\theta^*(\xi)\}}=\nu_0(\theta)\mathbf 1_{\{F(\theta)<\xi\}}}$$
est solution auto-similaire de la GHD (chaque bord de fibre suit sa caractéristique), et c'est la seule solution patch auto-similaire à frontière $V$ croissante. Densités : $q_h^*(\xi)=\int\frac{\nu_0w_\xi}{2\pi}h\,\mathbf 1_{\theta<\theta^*(\xi)}d\theta$, $w_\xi=1^{\rm dr}$ pour $\nu_{\theta^*(\xi)}$.

> [!success]- Preuve
> Lemme 3 : $F'\ge1-\nu_{\max}$, donc $F$ difféo de $\mathbb R$. *Existence* : si $V=F$, $\{\alpha:F(\alpha)<F(\theta)\}=(-\infty,\theta)$ (monotonie), et le second membre de (PF) vaut $F(\theta)$. À l'intérieur du patch $\nu$ est constant en $x$ : transport trivial. *Unicité (classe croissante)* : si $V$ croissante résout (PF), $\{V(\alpha)<V(\theta)\}=(-\infty,\theta)$ à mesure nulle près, donc $V=\Phi(\theta,\theta)=F$. $\square$

> [!warning] Portée de l'unicité (**C**)
> N'exclut pas des solutions de (PF) à $V$ non monotone ni des solutions non-patch : exige l'unicité entropique du problème de Riemann pour la GHD, **non démontrée**. Dans la dynamique de contour discrète, le principe de comparaison (§5) interdit tout croisement.

**Limite de Tonks–Girardeau (D, N).** $c\to\infty$ : $T\to0$, $v^{\rm eff}\to\theta$, $F\to\theta$, $n^*(\xi)\to\frac1{2\pi}\int_{\theta<\xi}\nu_0$ (fermions libres). Recalcul ($n_0=2$, $T=560$ nK, grille $h=0{,}2$) :

| $c$ | $10^2$ | $10^3$ | $10^4$ |
|---|---|---|---|
| $\sup\lvert F-\theta\rvert$ | 1,686 | 0,2381 | 0,02399 |
| $\sup\lvert n-n_{\rm TG}\rvert$ | $7{,}53\cdot10^{-2}$ | $7{,}97\cdot10^{-3}$ | $8{,}00\cdot10^{-4}$ |

Convergence $O(1/c)$ pour $n$ (rapport $\approx10$ par décade) ; pour $F$ le premier saut est plus faible ($\times7$) : régime asymptotique pas encore atteint à $c=10^2$.

## 3. Lois de conservation exactes

**Proposition (D).** Pour $h\in\{1,\theta,\theta^2/2\}$ : $q_h^*,j_h^*$ absolument continues et
$$\frac{dj_h^*}{d\xi}=\xi\frac{dq_h^*}{d\xi},\qquad\int_{\mathbb R}\big(q_h^*(\xi)-q_h^0\mathbf 1_{\xi>0}\big)d\xi=-j_h^0 .$$
Donc pour $N$ et $E$ (courants nuls par parité) l'intégrale est nulle ; pour l'impulsion $\int q_P^*d\xi=-P_0$ avec $P_0=j_P^0>0$ la **pression**.

*Preuve* : $\partial_tq+\partial_xj=0$ appliqué à $q(x/t)$ donne $-\xi q'+j'=0$. Avec $g=q^*-q^0\mathbf 1_{\xi>0}$, $g'=q^{*\prime}-q^0\delta_0$ : $\int g=[\xi g]-\int\xi g'=-\int\xi q^{*\prime}=-\int j^{*\prime}=-j^0$ (bord nul : décroissance gaussienne).

*Vérification (N, recalculée, paramètres expérimentaux de §6).* $j_P(+\infty)-j_P(-\infty)=1279{,}0067$ vs $\sum\xi\,dq=1279{,}0890$ (écart relatif $6\cdot10^{-5}$, $h=0{,}1$, sous-échantillonné $\times3$) ; sources : $1279{,}022$ vs $1279{,}007$ ($1{,}2\cdot10^{-5}$). Pour $N$ et $E$ le résidu est $+0{,}243$ et $+2{,}96$ (sources $-0{,}23$, $-2{,}7$) : $O(h^2)$, la résolution exige $h\lesssim c/4\approx0{,}06$. L'« écart relatif » de $1{,}0$ que le script imprime pour $N,E$ n'a pas de sens (le courant est nul : on compare un résidu à zéro).

## 4. Tranche, profil $\Pi(\theta)$, point anguleux

À $t_0$, on isole $x\in[x_0-\frac\ell2,x_0+\frac\ell2]$, $\xi_\pm=x_\pm/t_0>0$, puis on laisse évoluer. $\Pi(\theta):=\int\rho\,dx$.

**Proposition (D).** Pour un support en $x$ borné, $\Pi(\theta)$ est indépendant de $t$ ($\frac d{dt}\int\rho\,dx=-\int\partial_x(v\rho)dx=0$ à $\theta$ fixé). Le profil à $t_0$ vient du théorème :
$$\boxed{\Pi(\theta)=\frac{\nu_0(\theta)\,t_0}{2\pi}\int_{\max(F(\theta),\xi_-)}^{\xi_+}w_\xi(\theta)\,d\xi}\quad(\Pi=0\ \text{si}\ F(\theta)\ge\xi_+).$$

**Théorème (point anguleux, D).** Avec $\theta_\pm=F^{-1}(\xi_\pm)$ : $\Pi$ est continue, égale à $\frac{\nu_0(\theta)t_0}{2\pi}\int_{\xi_-}^{\xi_+}w_\xi(\theta)d\xi$ pour $\theta\le\theta_-$, nulle pour $\theta\ge\theta_+$, et
$$\Pi(\theta)=\frac{\nu_0(\theta_+)t_0}{2\pi}\,w_{\xi_+}(\theta_+)\,F'(\theta_+)\,(\theta_+-\theta)+O\big((\theta_+-\theta)^2\big),\qquad\theta\uparrow\theta_+ .$$
Pente non nulle : annulation linéaire. Mesuré avec la résolution $\ell/\tau$ de l'expansion, le point anguleux est lissé sur $\Delta\theta\simeq\frac{\ell}{t_0F'(\theta_+)}$ (heuristique **C**, vérifiée numériquement).

**Lecture par l'expansion.** *Cas libre* ($v=\theta$), $\rho_0$ à support $|x-x_0|\le\ell/2$, $\partial_\theta\rho_0$ borné : $\big|\tau\tilde n(x_0+\tau\theta,\tau)-\Pi(\theta)\big|\le\frac{\ell^2}{4\tau}\|\partial_\theta\rho_0\|_\infty$ (**D** ; avec $s=\tau(\theta-\theta')$, $\tau\tilde n=\int\rho_0(x_0+s,\theta-s/\tau)ds$ ; les sources écrivent $\frac{\ell^2}{2\tau}$, majoration valide mais non optimale). *Cas interactif* : $\tau\tilde n\to\Pi$ ($\tau\to\infty$) — **C**, étayé par la dynamique de contour (erreur cumulée $0{,}24;\,0{,}16;\,0{,}10;\,0{,}051;\,0{,}048$ pour $\tau=10,\dots,160$ : décroissance $\sim1/\tau$ puis plateau $\approx0{,}05$ dû à la discrétisation en $\theta$).

## 5. Asymétrie et schéma numérique

Pour $f\in L^2$ réel, $(R_sf)(\theta)=f(2s-\theta)$ :
$$\delta^2(s)=\frac{\|f-R_sf\|_2^2}{4\|f\|_2^2}=\frac12\Big(1-\frac{(f\star f)(2s)}{\|f\|_2^2}\Big).$$
(D) $0\le\delta^2\le\frac12$ si $f\ge0$ ; $\delta^2(s)=0$ ssi $f$ symétrique par rapport à $s$ (égalité de Cauchy–Schwarz) ; $s^*=\frac12\arg\max_y(f\star f)(y)$, calculable par FFT en $O(N\log N)$. S'applique à $\Pi$.

**Schéma.** Grille uniforme en $\theta$ (pas $h$, Nyström/trapèze, $O(h^2)$, demi-poids au nœud de coupe) ; pour chaque coupe $j$, système $(I-K\nu_j)[w,u]=[1,\theta]$ sur le bloc $j\times j$, $F_j=u_j/w_j$. **Dynamique de contour** : $M$ fibres de bords $a_i<b_i$, $\dot a_i=v^{\rm eff}_{[a_i]}(\theta_i)$, Heun (RK2) à pas géométrique ; entre ruptures l'état est constant (intégrales exactes). **Comparaison (D)** : $v$ croissante et deux fibres $\theta_1<\theta_2$ de même bord gauche $\Rightarrow\dot a_1<\dot a_2$ : les bords ne se croisent jamais.

## 6. Application expérimentale (paramètres hypothétiques †)

$^{87}$Rb, $T=560$ nK, $n_0=56\ \mu{\rm m}^{-1}$, unités $\hbar=m=1$, $\mu$m : vitesse $0{,}73002\ \mu$m/ms, temps $1{,}3698$ ms, énergie $5{,}58$ nK ; $c=0{,}23333\ \mu{\rm m}^{-1}$ ($a_s=5{,}3$ nm, $\omega_\perp/2\pi=2{,}56$ kHz : on retrouve $c=2a_s/a_\perp^2\approx0{,}233$), $\gamma=4{,}17\cdot10^{-3}$. Tranche $x_0=18\ \mu$m, $\ell=24\ \mu$m, $t_0=18$ ms : $\xi_\pm=0{,}333;\,1{,}667\ \mu$m/ms.

| grandeur | sources | recalculé |
|---|---|---|
| $\theta_-,\theta_+$ | 2,81 ; 5,07 | 2,810 ; 5,069 |
| $F'(\theta_+)$ | 0,83 | 0,831 |
| $\Delta\theta=\ell/(t_0v_uF')$ | 2,2 | 2,20 |
| $N_{\rm tranche}$ | 822,33 | 822,33 ($\ell n_0=1344$ : $39\,\%$ retirés) |
| $\mu(n_0,T)$ | « chapitre : 65 nK » | **84,44 nK** (grilles $h=0{,}1$ et $0{,}05$ : $84{,}436$ et $84{,}439$) |

Le $\mu$ de $65$ nK du chapitre de thèse n'est **pas** reproduit : $84{,}4$ nK est robuste en $h$ ; l'écart vient d'une autre valeur de $c$, $T$ ou définition de $\mu$ — non résolu. (Ordre de grandeur : $cn\cdot5{,}58\ {\rm nK}=72{,}9$ nK, plus correction thermique.) Maximum de $\Pi=80{,}6$ en $\theta\approx-1{,}2$ ; asymétrie $\min\delta^2=0{,}012$ en $\theta_s\approx-1{,}9$ (non recalculé) : $\Pi$ quasi symétrique malgré la coupure en $\theta_+$.

## Voir aussi
- [[GHD 06 Hydrodynamique generalisee]] (transport de $\nu$, modes normaux), [[GHD 04 TBA GGE et susceptibilites]] (état thermique initial).
- [[GHD 02 Ansatz de Bethe et limite thermodynamique]] (habillage, Hilbert–Schmidt), [[GHD 08 Matrices aleatoires et Hermite]] (limites $c\to0$).
- [[GHD 11 Validation numerique et errata]] ; [[Livre NS1 Lois de conservation Euler Navier-Stokes]] (problème de Riemann classique, onde de détente).

> [!warning]- Erreurs corrigées dans les sources
> 1. **Script `t6.py`** : l'étiquette imprimée « (n0=56) » est fausse ; le calcul est fait avec $n_0=2$ (comme dans le tableau de l'article).
> 2. **Borne $\min v'\ge0{,}79$** (18 remplissages aléatoires) : recalcul $0{,}788$ ; écrire $\gtrsim0{,}79$.
> 3. **Résidus $N,E$** : « écart relatif » imprimé par `t3.py` $=1$ non significatif (courants nuls) ; la quantité pertinente est le résidu absolu $O(h^2)$.
> 4. **Constante de la borne libre** $\frac{\ell^2}{2\tau}$ $\to$ $\frac{\ell^2}{4\tau}$ (la preuve donne $\frac{\ell^2}{4\tau}$).
> 5. **Lemme 1** : l'identité $\langle f,Tf\rangle=\int e^{-c|s|}|\hat f|^2ds$ omet le facteur $\frac1{2\pi}$ (Plancherel) ; sans conséquence.
> 6. **$\mu=65$ nK** : non reproduit ($84{,}4$ nK), question laissée ouverte par les sources ; paramètres expérimentaux marqués † (non vérifiés).
> 7. **Unicité** : formulée dans la classe des patchs croissants seulement ; l'unicité entropique reste **C**.
