---
title: "Livre RH3 — Zéros critiques, matrices aléatoires, corps finis, annonces 2026"
tags: [livre, riemann, riemann-von-mangoldt, hardy, montgomery, rmt, hasse, weil, annonces-2026]
---

# Livre RH3 — Zéros critiques, matrices aléatoires, corps finis, annonces 2026

> [!abstract] En bref
> Chapitres 21–22. (1) Comptage $N(T)=\frac{\theta(T)}\pi+1+S(T)$, $S=O(\log T)$ (Riemann–von Mangoldt) ; théorème de Hardy (van der Corput) ; **zéros certifiés** par arithmétique d'intervalles jusqu'à $\gamma\le27$ puis $39$ (scripts relancés ici : résultats identiques). (2) **Matrices unitaires de Haar** : processus déterminantal, noyau sinus, $1-(\frac{\sin\pi u}{\pi u})^2$ ; conjecture et théorème de Montgomery (sous RH, $\hat r$ à support dans $]-1,1[$). (3) **Corps finis** : zêta d'une courbe, Hasse (preuve par forme quadratique positive), Weil admis, RH $\Leftrightarrow$ qualité du comptage. (4) **Annonces de 2026** : tout ce qui concerne 2026 est marqué **non vérifié**.
> Prérequis : [[Livre RH1 Dirichlet et equation fonctionnelle]], [[Livre RH2 Premiers formule explicite et zeros]]. Pont RMT : [[GHD 08 Matrices aleatoires et Hermite]], [[Maths 09 Physique statistique et dictionnaire]]. Contexte : [[Livre 00 Etat de l art et structures communes]].

---

## 1. Stirling avec reste, $\theta$ de Riemann–Siegel, comptage

> [!abstract] Stirling (reste explicite)
> $\Re z>0$ : $\log\Gamma(z)=(z-\frac12)\log z-z+\frac12\log2\pi+R(z)$, $|R(z)|\le\frac\pi{16|z|}$. Preuve : Euler–Maclaurin au premier ordre dans la formule de Gauss donne $R(z)=-\int_0^\infty\frac{\{t\}-1/2}{t+z}dt=-\int_0^\infty\frac{P(t)}{(t+z)^2}dt$, $P=\frac{\{t\}^2-\{t\}}2$, $|P|\le\frac18$, $|t+z|^2\ge t^2+|z|^2$. Dérivée : $\frac{\Gamma'}\Gamma(z)=\log z-\frac1{2z}+O(|z|^{-2})$.

$\theta(t)=\Im\log\Gamma(\frac14+\frac{it}2)-\frac t2\log\pi$, $Z(t)=e^{i\theta(t)}\zeta(\frac12+it)$ réelle, $\theta(t)=\frac t2\log\frac t{2\pi e}-\frac\pi8+O(\frac1t)$, $\theta'(t)=\frac12\log\frac t{2\pi}+O(t^{-2})$.

> [!abstract] Théorème (Riemann–von Mangoldt)
> $T$ non ordonnée : $N(T)=\frac{\theta(T)}\pi+1+S(T)$ ; $S(T)=\frac1\pi\Delta\arg\zeta$ le long de $2\to2+iT\to\frac12+iT$ ; $S(T)=O(\log T)$ ; donc
> $$N(T)=\frac T{2\pi}\log\frac T{2\pi e}+\frac78+S(T)+O\Big(\frac1T\Big).$$

> [!success]- Preuve
> Principe de l'argument pour $\xi$ sur $[-1,2]\times[-T,T]$ : $2N(T)=\frac1{2\pi}\Delta\arg\xi$ ; symétrie $\xi(s)=\xi(1-s)$ et conjugaison : les quatre morceaux ont la même variation, d'où $N=\frac1\pi\Delta_L\arg\xi$. Dans $\xi=\frac{s(s-1)}2\pi^{-s/2}\Gamma(\frac s2)\zeta$ : $\arg s(s-1)$ passe de $0$ à $\pi$, le facteur $\Gamma$ de $0$ à $\theta(T)$, $\zeta$ de $\pi S(T)$.
> $S=O(\log T)$ : sur $\sigma=2$, $|\zeta-1|\le\zeta(2)-1<0{,}65$ donc $\Re\zeta>0$. Sur le segment horizontal, $q$ zéros de $\Re\zeta$ coûtent $|S|\le q+2$ ; ce sont des zéros de $g(s)=\frac12(\zeta(s+iT)+\zeta(s-iT))$ dans $|s-2|\le\frac32$, et Jensen avec $|g(2)|\ge0{,}35$, $|g|=O(T)$ donne $q=O(\log T)$.

Conséquences : $\gamma_n\sim\frac{2\pi n}{\log n}$ ; $N(2T)-N(T)=\frac T{2\pi}\log\frac{2T}{\pi e}+O(\log T)$ ; $\sum_{0<\gamma\le T}\frac1\gamma=\frac{\log^2T}{4\pi}+O(\log T)$ ; écart moyen $\frac{2\pi}{\log(T/2\pi)}$ ; sans hypothèse $\gamma_{n+1}-\gamma_n$ est borné.

> [!example]- Points de Gram et « loi de Gram »
> $g_n$ : $\theta(g_n)=n\pi$. Alors $N(g_n)=n+1+S(g_n)$ et $\zeta(\frac12+ig_n)=(-1)^nZ(g_n)$ est réel, de signe $(-1)^{S(g_n)}$ ; signe de $Z(T)=-(-1)^{N(T)}$ (les zéros hors droite vont par paires de même ordonnée). Si $\Re\zeta>0$ en $g_n$ et $g_{n+1}$ il y a un zéro entre. La « loi de Gram » n'est pas un théorème : première défaillance à $n=126$, $g_{126}=282{,}4547$, $(-1)^{n}Z(g_n)=-0{,}0276$ (recalculé).

---

## 2. Théorème de Hardy (1914)

> [!abstract] Théorème
> $\zeta$ a une infinité de zéros sur $\Re s=\frac12$.

> [!success]- Preuve (deux estimations incompatibles)
> Il suffit que $Z$ change de signe sur $[T,2T]$.
> **Minoration** : $\zeta(\sigma+it)=O(\sqrt t)$ pour $\sigma\ge\frac12$ ; Cauchy, on passe de $\sigma=\frac12$ à $\sigma=2$ : $\int_T^{2T}\zeta(\frac12+it)dt=T+O(\sqrt T)$, donc $\int_T^{2T}|Z|\ge T-C\sqrt T$.
> **Majoration** : $Z=e^{-i\pi/8}W(\frac12+it)\zeta(\frac12+it)(1+O(\frac1t))$ avec $W(s)=\exp(\frac{s-1/2}2\log\frac s{2\pi i}-\frac s2)$, holomorphe : on déplace sur $\sigma=\frac54$ (côtés horizontaux $O(T^{7/8})$), où $W\zeta=(\frac t{2\pi})^{3/8}\sum n^{-5/4}e^{iF_n(t)}+\dots$, $F_n=\frac t2\log\frac t{2\pi e}-t\log n$, $F_n''=\frac1{2t}\ge\frac1{4T}$. Van der Corput : si $F''\ge m>0$ et $0\le G$ croissante $\le M$, $|\int Ge^{iF}|\le\frac{12M}{\sqrt m}$ (preuve : $\{|F'|\le\sqrt m\}$ est un intervalle de longueur $\le\frac2{\sqrt m}$, ailleurs intégration par parties). Donc $\int_T^{2T}Z=O(T^{7/8})$.
> Si $Z$ gardait un signe, $|\int Z|=\int|Z|$ : impossible.

Quantifié : au moins $cT^{1/8}$ zéros critiques de hauteur $\le T$ (intervalles de longueur $Ct^{7/8}$). Hardy–Littlewood : $\gg T$ ; Selberg : $\gg T\log T$ (admis). Moment : $\int_T^{2T}|\zeta(\frac12+it)|^2\ge cT\log T$ (test contre $D=\sum_{n\le T^{1/8}}n^{-s}$ + inégalité $\int_I|\sum a_nn^{-it}|^2=(T+\vartheta4N\log eN)\sum|a_n|^2$).

| Auteurs | Proportion de zéros sur la droite | Statut |
|---|---|---|
| Selberg, 1942 | positive | publié (admis) |
| Levinson, 1974 | $>1/3$ | publié (admis) |
| Conrey, 1989 | $>2/5$ | publié (admis) |
| Pratt–Robles–Zaharescu–Zeindler, 2020 | $>5/12$ | publié (admis) |
| « annonce d'août 2026 » : $>2/3$ | — | **non vérifié** (voir §7) |

Même une proportion $1$ n'impliquerait pas RH (infinité de zéros hors droite encore possible).

---

## 3. Certifier des zéros (preuve assistée par ordinateur)

**Backlund** : si $\Re\zeta(\sigma+iT)>0$ sur $[\frac12,2]$, alors $|S(T)|<\frac12$ et $N(T)$ est l'unique entier à distance $<\frac12$ de $\frac{\theta(T)}\pi+1$.
**Euler–Maclaurin d'ordre 2** ($\sigma>-1$) : $\zeta(s)=\sum_{n\le N}n^{-s}+\frac{N^{1-s}}{s-1}-\frac{N^{-s}}2+\frac{sN^{-s-1}}{12}+R_N$, $|R_N|\le\frac{|s(s+1)|N^{-\sigma-1}}{12(\sigma+1)}$.

> [!abstract] Théorème (avec ordinateur)
> $\zeta$ a exactement 3 zéros avec $0<\gamma\le27$, simples, sur la droite, $10<\gamma_1<18<\gamma_2<23<\gamma_3<27$ (réels : $14{,}13,\ 21{,}02,\ 25{,}01$). Avec $N=300$ : exactement **6** zéros pour $0<\gamma\le39$.

> [!example]- Résultats des scripts (relancés avec `python3 -I`, copie hors dossier)
> | Quantité | $N=200$ (hauteur 27) | $N=300$ (hauteur 39) |
> |---|---|---|
> | $Z(10)$ | $[-1{,}5601,-1{,}5357]$ | $[-1{,}5590,-1{,}5366]$ |
> | $Z(18)$ | $[2{,}3207,2{,}3519]$ | $[2{,}3238,2{,}3487]$ |
> | $Z(23)$ | $[-1{,}4713,-1{,}4379]$ | $[-1{,}4660,-1{,}4430]$ |
> | $Z(27)$ / $Z(28)$ | $[2{,}5082,2{,}6087]$ | $[2{,}7798,2{,}8377]$ |
> | $Z(31{,}7)$, $Z(35)$, $Z(39)$ | — | $[-0{,}9367,-0{,}9144]$, $[2{,}7865,2{,}8664]$, $[-1{,}8035,-1{,}7702]$ |
> | $\min\Re\zeta(\sigma+iT)$, $\sigma\in[\frac12,2]$ | $1{,}3079$ | $0{,}9992$ |
> | $\theta(T)/\pi+1$ | $[2{,}84052,2{,}84978]$ | $[5{,}99838,6{,}00479]$ |
>
> Les valeurs coïncident avec le livre et avec mpmath (siegelz : $Z(10)=-1{,}5492$, $Z(18)=2{,}3368$, $Z(23)=-1{,}4546$, $Z(27)=2{,}5585$, $Z(35)=2{,}8265$). Six changements de signe pour $39$ ; $N(39)=6$ ✓ (zéros $14{,}13;\,21{,}02;\,25{,}01;\,30{,}42;\,32{,}94;\,37{,}59$).
>
> **Réserve déclarée** : la preuve dépend de `mpmath.iv`, de l'interpréteur et de la machine ; un assistant de preuve ou une bibliothèque auditée serait plus convaincant. Le script utilise Stirling avec reste, Euler–Maclaurin, et un $\arctan$ par série encadrée.

Platt–Trudgian : tous les zéros avec $0<\gamma\le3\cdot10^{12}$ sont sur la droite (rigoureux, admis ; **la simplicité de ces zéros, affirmée par le livre, n'a pas été revérifiée ici : non vérifié**). Hauteur finie, donc aucune incidence sur RH.

---

## 4. Matrices unitaires aléatoires (CUE)

$U\in U(N)$ de Haar, angles $\theta_j$ : densité (Weyl, admis) $\frac1{N!(2\pi)^N}\prod_{j<k}|e^{i\theta_k}-e^{i\theta_j}|^2=\frac1{N!}|\det\varphi_m(\theta_j)|^2$, $\varphi_m=\frac{e^{imx}}{\sqrt{2\pi}}$, $0\le m<N$.

> [!abstract] Théorème (déterminantal, ordre 2)
> $\varphi_m$ orthonormées, $K(x,y)=\sum\varphi_m(x)\overline{\varphi_m(y)}$ : $\mathbb E\sum_{j\ne k}f(x_j,x_k)=\iint f\,(K(x,x)K(y,y)-|K(x,y)|^2)$.
> Corollaire : $K(x,x)=\frac N{2\pi}$, $|K(x,y)|=\frac1{2\pi}\big|\frac{\sin(N(x-y)/2)}{\sin((x-y)/2)}\big|$ ; à l'échelle $x=\frac{2\pi u}N$, la densité de paires tend vers
> $$R_2(u)=1-\Big(\frac{\sin\pi u}{\pi u}\Big)^2\sim\frac{\pi^2u^2}3\ (u\to0)\quad(\text{répulsion quadratique}).$$

> [!success]- Preuve du théorème
> Par symétrie le membre de gauche vaut $N(N-1)\mathbb Ef(x_1,x_2)$. Développer les deux déterminants en permutations $\tau,\tau'$ ; intégrer $x_3..x_N$ : $\tau'=\tau$ ou $\tau\circ(12)$ ; avec $a=\tau(1),b=\tau(2)$ il reste $|\varphi_a(x)|^2|\varphi_b(y)|^2-\varphi_a(x)\bar\varphi_b(x)\varphi_b(y)\bar\varphi_a(y)$ ; chaque $(a,b)$ apparaît $(N-2)!$ fois ; on multiplie par $\frac{N(N-1)}{N!}$.

> [!example]- Traces et variance
> $\mathbb E|\mathrm{Tr}\,U^k|^2=\min(|k|,N)$ (on ne retient que $m'-m=k$ : $\max(N-|k|,0)$ couples). Donc pour $f$ réelle $C^2$ : $\mathrm{Var}\sum f(\theta_j)=\sum_{k\ne0}\min(|k|,N)|\hat f_k|^2\to\sum|k||\hat f_k|^2$ (semi-norme $H^{1/2}$ : **rigidité**, variance bornée sans normaliser par $\sqrt N$). Nombre de valeurs propres dans un arc de longueur $\ell$ : $\mathbb E=\frac{N\ell}{2\pi}$, $\mathrm{Var}=\frac{\log N}{\pi^2}+O_\ell(1)$ (points indépendants : variance $\propto N$). Voir [[GHD 08 Matrices aleatoires et Hermite]] pour le GUE et Hermite.

---

## 5. Conjecture et théorème de Montgomery

$L=\frac{\log T}{2\pi}$ (écarts normalisés de moyenne $\approx1$).

> [!abstract] Conjecture (Montgomery) — **non démontrée**
> Pour $0<a<b$ : $\frac1{N(T)}\#\{(\gamma,\gamma')\in]0,T]^2:\ a\le(\gamma-\gamma')L\le b\}\to\int_a^b R_2(u)du$.

> [!abstract] Théorème (Montgomery 1973, sous RH, admis)
> $r$ paire intégrable, $\hat r(\alpha)=\int r(u)e^{-2i\pi\alpha u}du$ à support compact dans $]-1,1[$, $w(u)=\frac4{4+u^2}$ :
> $$\frac1{N(T)}\sum_{0<\gamma,\gamma'\le T}r((\gamma-\gamma')L)\,w(\gamma-\gamma')\to\hat r(0)+\int_{-1}^1|\alpha|\hat r(\alpha)d\alpha.$$

C'est la prédiction $R_2$ (diagonale comprise) pour les tests à spectre restreint : $r(0)+\hat r(0)-\int\hat r(1-|\alpha|)_+=\hat r(0)+\int|\alpha|\hat r$ si $\mathrm{supp}\,\hat r\subset]-1,1[$.

> [!example]- Conséquences
> - **Deux tiers de zéros simples (sous RH)** : avec $r_\lambda=(\frac{\sin\pi\lambda u}{\pi\lambda u})^2$, $\hat r_\lambda=\frac1\lambda(1-\frac{|\alpha|}\lambda)_+$, limite $\frac1\lambda+\frac\lambda3\to\frac43$ ; la diagonale donne $\sum m_\rho\le(\frac43+o(1))N(T)$ ; $\mathbf 1_{m=1}\ge2-m$ $\Rightarrow$ proportion de zéros simples $\ge\frac23$.
> - **Petits écarts (sous la conjecture)** : $\liminf(\gamma_{n+1}-\gamma_n)\frac{\log\gamma_n}{2\pi}=0$ (au moins $c_bN(T)$ couples avec $\frac b2\le(\gamma-\gamma')L\le b$).
> - Figure du livre : histogramme (pas $0{,}2$) des différences des $2000$ premières ordonnées (jusqu'à $\approx2515$, valeur connue $\gamma_{2000}\approx2515{,}29$) comparé à $R_2$ : accord visible mais imparfait à cette hauteur (Odlyzko compare bien plus haut). **Figure non recalculée ici** ; sa légende parle d'« écarts » mais le graphe compare des différences de **toutes les paires** (pas les écarts consécutifs, dont la loi serait celle de Wigner).

> [!question]- Piste (auteur) : opérateur de Hilbert–Pólya
> On cherche un opérateur auto-adjoint dont le spectre serait $\{\gamma\}$ (cela impliquerait RH). Les statistiques suggèrent un système chaotique sans symétrie de renversement du temps (CUE/GUE). Programme heuristique, **pas un théorème**. Sur $\mathbb F_q$, un tel cadre existe vraiment (§6). Lien physique statistique : [[Maths 09 Physique statistique et dictionnaire]] ; gaz de Bose de niveaux $\log p$ : [[Livre RH2 Premiers formule explicite et zeros]].

---

## 6. Corps finis : fonction zêta d'une courbe, Hasse, Weil

$C/\mathbb F_q$ lisse projective géom. irréductible, $N_n=\#C(\mathbb F_{q^n})$, $Z(C,T)=\exp\sum\frac{N_n}nT^n$. $\mathbb P^1$ : $N_n=q^n+1$, $Z=\frac1{(1-T)(1-qT)}$. Points fermés de degré $d$ : $\pi_d$, $N_n=\sum_{d\mid n}d\pi_d$ (orbites de Frobenius), donc $n\pi_n=\sum_{d\mid n}\mu(\frac nd)N_d$ et $Z=\prod_x(1-T^{\deg x})^{-1}$ : **produit eulérien**. Sur $\mathbb A^1$ : $nI_n=\sum_{d\mid n}\mu(\frac nd)q^d$ ($I_n(2)=2,1,2,3,6,9$ pour $n=1..6$ ; irréductibles de degré 4 : $X^4+X+1$, $X^4+X^3+1$, $X^4+X^3+X^2+X+1$), $I_n\sim q^n/n$ avec reste $O(q^{n/2})$ **inconditionnel**.

> [!abstract] Théorème de Hasse (1936)
> $E/\mathbb F_q$ elliptique, $a=q+1-N_1$. Alors $|a|\le2\sqrt q$, $\alpha,\beta$ racines de $X^2-aX+q$ ont $|\alpha|=|\beta|=\sqrt q$, $N_n=q^n+1-\alpha^n-\beta^n$, $Z(E,T)=\frac{1-aT+qT^2}{(1-T)(1-qT)}$.
> **Faits admis** (Silverman) : (a) $\deg[m]=m^2$, $\deg\pi=q$, $\deg$ quadratique ; (b) $\deg(1-\pi^n)=N_n$ ; (c) $\pi^2-a\pi+q=0$.

> [!success]- Preuve
> $Q(m,n)=\deg(m-n\pi)=m^2+bmn+qn^2$ (forme quadratique entière, par (a)), $Q(1,1)=N_1$ donne $b=-a$. $Q\ge0$ sur $\mathbb Z^2$ donc sur $\mathbb R^2$ : discriminant $a^2-4q\le0$ : racines conjuguées de produit $q$, module $\sqrt q$. Pour $N_n$ : $\pi^n=u_n+v_n\pi$ (division par $X^2-aX+q$), $\alpha^n=u_n+v_n\alpha$, et $\deg(u+v\pi)=(u+v\alpha)(u+v\beta)$ (avec $Q(u,-v)$), donc $N_n=\deg(1-\pi^n)=(1-\alpha^n)(1-\beta^n)$.

Équation fonctionnelle de $g=1$ : $Z(E,\frac1{qT})=Z(E,T)$ (vérifié directement). Torsion quadratique : $a(E^d)=-a(E)$, $N_2$ inchangé. Récurrence $s_{n+1}=as_n-qs_{n-1}$.

> [!abstract] Théorème de Weil (1948, admis) et équivalence
> $C$ de genre $g$ : (i) $Z=\frac{P(T)}{(1-T)(1-qT)}$, $P\in\mathbb Z[T]$ de degré $2g$, $P(0)=1$ ; (ii) $Z(\frac1{qT})=q^{1-g}T^{2-2g}Z(T)$ ; (iii) $P=\prod(1-\alpha_iT)$, $|\alpha_i|=\sqrt q$. Avec $T=q^{-s}$ : (iii) $\iff\Re s=\frac12$ pour tous les zéros (zéros $2\pi i/\log q$-périodiques). Corollaire : $|N_n-q^n-1|\le2gq^{n/2}$.
> **Équivalence (élémentaire)** : sous (i),(ii), (iii) $\iff\exists C_0:\ |N_n-q^n-1|\le C_0q^{n/2}\ \forall n$ ; même $\forall n\in n_0\mathbb N$ suffit.

> [!success]- Preuve de la réciproque
> $S_n=\sum\alpha_i^n$, $F(T)=\sum S_nT^{n-1}=\sum_jm_j\frac{\alpha_j}{1-\alpha_jT}$ converge sur $|T|<q^{-1/2}$ ; les pôles $1/\alpha_j$ sont distincts, de résidus $\ne0$, donc hors du disque : $|\alpha_j|\le\sqrt q$. L'équation fonctionnelle rend l'ensemble des $\alpha_i$ stable par $\alpha\mapsto q/\alpha$ : $|\alpha_i|\ge\sqrt q$. (Analogue exact de RH $\Leftrightarrow\psi=x+O(x^{1/2+\varepsilon})$.)

Analogue du PNT : sous (iii), $\pi_n=\frac{q^n}n+O(\frac{q^{n/2}}n)$. Avec seulement $|\alpha_i|\le q^\sigma$, $\sigma\in(\frac12,1)$ : région $1-\sigma\le\Re s\le\sigma$ (comme PNT classique), RH = $\sigma=\frac12$. Existence de points : $N_n>0$ dès que $q^{n/2}>2g$.

> [!example]- Vérifications calculées (entiers exacts, `chk3.py`, `chk4.py`)
> | Donnée | Valeur |
> |---|---|
> | $a_p$ de $y^2=x^3+x+1$, $p=3,5,7,11,13,17,19,23$ | $0,-3,3,-2,-4,0,-1,-4$ ✓ |
> | nombre de premiers $3\le p<3000$, $p\ne31$ | 428 ✓ (disc. $=-16\cdot31$) |
> | $\max|a_p|/(2\sqrt p)$ | $0{,}99167$ ✓ ($0{,}9917$) |
> | moments de $a_p/\sqrt p$, ordres $2,4,6$ | $0{,}958;\ 1{,}870;\ 4{,}630$ ✓ (Sato–Tate : $1,2,5$, Catalan) |
> | histogramme (12 classes) | identique à la figure ✓ |
> | $y^2=x^5+x+1$ sur $\mathbb F_5$ : $N_1..N_4$ | $6,46,126,526$ ✓ |
> | $P(T)$ correspondante | $1+10T^2+25T^4=(1+5T^2)^2$, $|S_2|=20=4\sqrt5^2$, $|S_4|=100$ : bornes de Weil **atteintes** |
> | $y^2=x^3+1$ sur $\mathbb F_5$ | $N_1=6$, $a=0$, $N_2=36$, $Z=\frac{1+5T^2}{(1-T)(1-5T)}$ ✓ |
> | $y^2=x^3+x+1$ sur $\mathbb F_7$ et sa torsion par $d=3$ | $N_1=5$ et $11$ (somme $2q+2$) ✓ |
> | $N_2$ à $p=5$ | $27$ ✓ |
>
> Sato–Tate (densité $\frac2\pi\sin^2\theta$, $a_p=2\sqrt p\cos\theta_p$) est un théorème (Barnet-Lamb–Geraghty–Harris–Taylor, admis) ; moments $2\binom{2k}k-\frac12\binom{2k+2}{k+1}=1,2,5$ (la loi de $2\cos\theta$ est le demi-cercle sur $[-2,2]$, cf. [[GHD 08 Matrices aleatoires et Hermite]]).

> [!question]- Piste : pourquoi cela ne se transpose pas à $\zeta$
> La preuve de Hasse ne contient qu'une idée : un endomorphisme $\pi$ dont le degré est une forme quadratique **définie positive**. Weil la généralise à $C\times C$ (Castelnuovo–Severi/indice de Hodge), Bombieri–Stepanov en donnent une preuve élémentaire, Deligne la pureté en toute dimension. Les $\alpha_i$ sont les valeurs propres de Frobenius sur la cohomologie, $N_n$ vient de Lefschetz–Grothendieck. Pour $\zeta$ nous avons formule explicite, équation fonctionnelle, équivalence « RH $\Leftrightarrow$ comptage », mais **ni objet géométrique de Frobenius ni forme positive** : Li et Weil ([[Livre RH2 Premiers formule explicite et zeros]]) en seraient la traduction — programme, pas théorème. La formule explicite d'une courbe est $N_n=q^n+1-\sum\alpha_i^n$ : somme **finie** de $2g$ termes.

---

## 7. Annonces de 2026 — statut

> [!warning] Tout ce qui suit est **non vérifié**
> Le livre contient des affirmations sur des événements de 2026 (annoncés dans les ch. 21–22). Je n'ai pas pu les vérifier (ni lu les sources primaires, ni le code Lean, ni la prose) ; elles sont recopiées **sans validation**. Elles ne sont utilisées dans aucune preuve. Le livre précise lui-même un conflit d'intérêts (auteur : Claude, d'Anthropic, « auteur d'une partie de ces annonces »), des recherches en ligne des 1er, 2 et 8 décembre 2026 sur des sources en partie secondaires.

| Annonce rapportée par le livre | Statut ici |
|---|---|
| 10 août 2026 : Anthropic annonce une borne inconditionnelle de proportion de zéros critiques passée d'environ $41{,}6\,\%$ (=$5/12$) à $67{,}2\,\%$ ; validée par deux mathématiciens de l'entreprise, examinée par B. Conrey et D. Goldston ; preuve formalisée | **non vérifié** |
| Prépublication L. Alpöge–R. Furman + développement Lean ; autre démonstration par Y. Lamzouri (septembre) | **non vérifié** |
| Pas de publication en revue à comité de lecture trouvée par le livre | **non vérifié** |
| « Preuve Lean de RH » (A. et Claude, 20 nov. 2026) : note de 4 pages, bibliothèque d'environ $17{,}4$ millions de lignes, certification de l'énoncé et de la preuve par la Lean FRO / Mathlib Initiative (21 nov.), réduction ultérieure à $\approx113\,000$ lignes ; vérification par A. Sutherland | **non vérifié** |
| Mise à jour du Clay du 4 déc. 2026 (« moment d'importance historique », pas de prix, compréhension humaine requise) ; RH classé « Active » au 30 nov. | **non vérifié** |
| « Quasi-RH » (OpenAI, 30 sept.–6 oct. 2026) : bandes $\frac18\le\Re s\le\frac78$ puis $\frac1{12}\le\Re s\le\frac{11}{12}$, version en Lean | **non vérifié** |
| Preuve concurrente humaine de 940 pages (groupe de Stanford), incomplète ; extension à l'hypothèse de Riemann généralisée | **non vérifié** |

**Ce qui est vrai quelle que soit la suite** (math. indépendantes des annonces) :
- Une vérification formelle (Lean) garantit qu'une suite de déductions établit un énoncé **formel** ; reste à contrôler (a) que l'énoncé formel traduit RH (définition de $\zeta$ par prolongement, traitement de $s=1$ et des zéros triviaux, $\Re s=\frac12$) et (b) la compréhension humaine. D'où la règle du livre : ne jamais présenter une annonce, une prépublication non validée ou une affirmation d'IA comme une preuve acceptée.
- Même une proportion $1$ de zéros sur la droite ne démontre pas RH ; une région de type $\sigma>\sigma_0$ avec $\sigma_0<1$ (« quasi-RH ») améliorerait le terme d'erreur ($\psi=x+O(x^{\sigma_0+\varepsilon})$, cf. [[Livre RH2 Premiers formule explicite et zeros]]) sans donner RH.
- Statut RH dans le livre : **conjecture** ; le bilan de la partie III place « preuve Lean annoncée et certifiée, non encore acceptée par la communauté » (formulation à relire : **non vérifié**).
- L'exercice 22 (lire l'énoncé Lean publié, répondre sur les définitions) est un exercice de lecture sans corrigé.

> [!question]- Remarque de méthode
> L'état de l'art de ces événements change vite ; le livre l'indique lui-même. Lecteur : si cette note contredit une source primaire datée postérieurement au 8 décembre 2026, la source primaire prime. Cadre commun : [[Livre 00 Etat de l art et structures communes]].

---

## Voir aussi

- [[Livre RH1 Dirichlet et equation fonctionnelle]] — $\zeta$, $\xi$, $\sum\Re\frac1\rho$ ; [[Livre RH2 Premiers formule explicite et zeros]] — formule explicite, Li, Perron.
- [[GHD 08 Matrices aleatoires et Hermite]] — GUE/Hermite ; [[Maths 09 Physique statistique et dictionnaire]] ; [[Maths 02 Operateurs et theorie spectrale]] (Hilbert–Pólya).
- [[Livre F4 Analyse complexe et fonctions entieres]] (argument, Jensen) ; [[Livre PC1 Varietes de dimension 3 et geometrisation]] (chapitre suivant du livre).

> [!warning]- Erreurs corrigées dans les sources
> 1. **Ch. 21, exercice « Les écarts sont bornés », ouverture** : « l'écart tend vers $0$ (Littlewood) » est présenté comme inconditionnel. Faux tel quel : sans hypothèse on ne sait que $\gamma_{n+1}-\gamma_n$ **borné** (l'exercice) ; $\liminf(\gamma_{n+1}-\gamma_n)=0$ est trivial car l'écart moyen $\frac{2\pi}{\log T}\to0$ ; la tendance de **tous** les écarts vers $0$ est, d'après Titchmarsh (§9.12), un résultat de Littlewood **sous RH**. Je ne l'ai pas relu : **non vérifié** ; corrigé en « sous RH, admis ».
> 2. **Ch. 21, légende de la figure de Montgomery** : parle d'« écarts entre les 2000 premières ordonnées » alors que la comparaison avec $1-(\frac{\sin\pi u}{\pi u})^2$ n'a de sens que pour **toutes les paires** (corrélation de paires) ; précisé. Le premier bin $0{,}015$ est inférieur à la prédiction ($\approx0{,}044$) : répulsion plus forte à basse hauteur (non recalculé).
> 3. **Ch. 21, Platt–Trudgian « établit aussi qu'ils sont simples »** : non revérifié ; marqué **non vérifié**.
> 4. **Ch. 21, ouverture de l'exercice « Deux tiers de zéros simples »** et tout le paragraphe « annonces de 2026 » (ch. 21, 22, tableau bilan) : **non vérifié**.
> 5. **Ch. 21, preuve de van der Corput** : la borne finale est $\frac{12M}{\sqrt m}$, mais la preuve donne $\frac6{\sqrt m}(M+G(b)-G(a))\le\frac{12M}{\sqrt m}$ (OK) ; dans l'exercice de dérivée première, la preuve donne en fait $\frac3\ell$ ($\frac2\ell$ + $\frac1\ell$) et non $\frac4\ell$ : borne $4/\ell$ correcte mais non serrée.
> 6. **Cas $q=2,n=2$ (ch. 22, irréductibles de tout degré)** : l'inégalité $q^n-2q^{n/2}>0$ échoue ; le livre le traite à part ($I_2=1$) : correct. Aucune erreur de fond dans le calcul des tableaux (tout recalculé).
> 7. **Vérifié sans correction** : $N(T)$, Hardy (deux estimations), scripts de certification (sorties identiques au livre), formules de Hasse–Weil, équivalence (iii), valeurs $a_p$, moments, genre 2.
