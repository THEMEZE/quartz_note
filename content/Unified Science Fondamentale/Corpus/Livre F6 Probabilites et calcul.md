---
title: "Livre F6 — Probabilités et initiation à la théorie du calcul"
tags: [livre, fondations, probabilites, gaussiennes, wick, tcl, turing, p-np, circuits, bpp]
---
)
# Livre F6 — Probabilités et calcul

> [!abstract] En bref
> Chapitre 10 du livre, dernier chapitre des fondations. Deux langages. **Hasard** : espace probabilisé, indépendance, Borel–Cantelli, Hoeffding, loi forte (moment d'ordre 4), vecteurs gaussiens, **Wick–Isserlis**, TCL (Lindeberg). **Machines** : Turing, indécidabilité de HALT, classes $\mathsf P\subset\mathsf{NP}\subset\mathsf{EXP}$, réductions, $\mathsf{BPP}$ et amplification, circuits et comptage de Shannon.
> Servent : mesures gaussiennes de la théorie des champs ([[Livre YM2 Axiomes reseau et ecart de masse]]), heuristiques sur les premiers ([[Livre RH2 Premiers formule explicite et zeros]], [[Livre RH3 Matrices aleatoires et corps finis]]) et toute la partie $\mathsf P$ vs $\mathsf{NP}$ ([[Livre PNP1 Calculabilite P NP et reductions]], [[Livre PNP2 Circuits et barrieres]]).

Prérequis : mesure et Fubini ([[Livre F1 Espaces metriques normes et Lebesgue]]), Fourier ([[Livre F2 Hilbert distributions et Sobolev]]). Côté IA : [[IA 01 Algebre et probabilites]], [[IA 04 Theorie de l apprentissage]] (Hoeffding $\to$ PAC).

---

## 1. Le langage probabiliste

$(\Omega,\mathcal A,\mathbb P)$ espace mesuré de masse 1 ; $X$ mesurable, loi $\mathbb P_X$, $\mathbb EX=\int X\,d\mathbb P$. Tribus indépendantes : $\mathbb P(\bigcap A_i)=\prod\mathbb P(A_i)$ pour $J$ fini, $A_i\in\mathcal A_i$.

- **(a)** Des familles stables par intersection finie indépendantes engendrent des tribus indépendantes ($\lambda$-systèmes/Dynkin). **(b)** $X\perp Y\Rightarrow\mathbb P_{(X,Y)}=\mathbb P_X\otimes\mathbb P_Y$ et $\mathbb E f(X)g(Y)=\mathbb Ef(X)\mathbb Eg(Y)$ ($f,g$ bornées).

> [!abstract] Borel–Cantelli
> (a) $\sum\mathbb P(A_n)<\infty\Rightarrow$ p.s. un nombre fini des $A_n$ a lieu ($\mathbb E\sum\mathbf 1_{A_n}<\infty$). (b) Indépendants et $\sum\mathbb P(A_n)=\infty\Rightarrow$ p.s. une infinité ($\mathbb P(\bigcap_N^MA_n^c)=\prod(1-\mathbb P(A_n))\le e^{-\sum_N^M\mathbb P(A_n)}\to0$).

**Existence de suites indépendantes.** Sur $([0,1[,\lambda)$ les chiffres binaires $\varepsilon_k$ sont i.i.d. de Bernoulli $\frac12$ ; en répartissant les indices en paquets disjoints on fabrique des $U_j$ uniformes indépendantes, et $X_j=Q_j(U_j)$ avec $Q_j(u)=\inf\{x:F_j(x)\ge u\}$ (qui vérifie $Q_j(u)\le x\iff u\le F_j(x)$) a la loi $\mu_j$.

---

## 2. Concentration et grands nombres

| Inégalité | Énoncé | Preuve |
|---|---|---|
| Markov | $\mathbb P(\lvert X\rvert\ge a)\le\mathbb E\lvert X\rvert/a$ | $a\mathbf 1_{\lvert X\rvert\ge a}\le\lvert X\rvert$ |
| Bienaymé–Tchebychev | $\mathbb P(\lvert X-\mathbb EX\rvert\ge a)\le\operatorname{Var}X/a^2$ | Markov sur $(X-\mathbb EX)^2$ |
| **Hoeffding** | $X_i\in[a_i,b_i]$ indépendantes, $S=\sum X_i$ : $\mathbb P(S-\mathbb ES\ge t)\le\exp\!\big(-\frac{2t^2}{\sum(b_i-a_i)^2}\big)$ | $\psi(u)=\ln\mathbb Ee^{uX}$, $\psi''\le\frac{(b-a)^2}4$, $\psi(0)=\psi'(0)=0$ ; Chernoff avec $u=4t/c$ |
| **Loi forte** (moment d'ordre 4) | $X_i$ i.i.d., $\mathbb EX^4<\infty$ : $\frac1n\sum X_i\to\mathbb EX_1$ p.s. | $\mathbb ES_n^4=n\mathbb EX^4+3n(n-1)(\mathbb EX^2)^2\le Cn^2$ ; $\sum n^{-2}<\infty$ + Borel–Cantelli |

La loi forte reste vraie avec $\mathbb E\lvert X_1\rvert<\infty$ (Kolmogorov, admis).

> [!success]- Hoeffding en détail
> $X$ centrée dans $[a,b]$ : $\psi''(u)$ est la variance de $X$ sous la loi de densité $e^{uX}/\mathbb Ee^{uX}$, au plus $\mathbb E(X-\frac{a+b}2)^2\le\frac{(b-a)^2}4$. Donc $\psi(u)\le\frac{u^2(b-a)^2}8$. Par Markov et indépendance, $c=\sum(b_i-a_i)^2$ : $\mathbb P(S-\mathbb ES\ge t)\le e^{-ut+u^2c/8}$, minimum en $u=4t/c$ : $e^{-2t^2/c}$.

---

## 3. Gaussiennes, Wick, limite centrale

**Vecteur gaussien centré** : loi de $AY$, $Y$ à composantes i.i.d. $\mathcal N(0,1)$ ; covariance $C=AA^{\mathsf T}$.

> [!abstract] Propriétés
> $\mathbb Ee^{t\cdot X}=e^{\frac12t^{\mathsf T}Ct}$ ($t\in\mathbb C^N$ : $\mathbb Ee^{zY}=e^{z^2/2}$ pour $z$ réel puis complexe par holomorphie sous l'intégrale, [[Livre F4 Analyse complexe et fonctions entieres]]). La loi ne dépend que de $C$ ; somme de gaussiennes indépendantes gaussienne, covariances additives ; si $C$ inversible, densité $\propto e^{-\frac12x^{\mathsf T}C^{-1}x}$.

> [!abstract] Wick–Isserlis
> $X$ gaussien centré : $\mathbb E[X_{i_1}\cdots X_{i_m}]=0$ si $m$ impair ; sinon $=\sum_{\text{appariements}}\prod_{\{a,b\}}C_{i_ai_b}$.
> Preuve : dérivée $\partial_{s_1}\cdots\partial_{s_m}$ en $0$ de $\exp(\frac12\sum s_as_bC_{i_ai_b})$ ; seul le terme $\frac1{k!}(\frac12\sum)^k$ ($m=2k$) contribue, et chaque appariement apparaît $k!\,2^k$ fois dans le coefficient de $s_1\cdots s_m$. Cas $m=4$ : $C_{12}C_{34}+C_{13}C_{24}+C_{14}C_{23}$. Cas $X\sim\mathcal N(0,1)$ : $\mathbb EX^{2k}=(2k-1)!!$ (vérifié : $105$ pour $2k=8$).

> [!abstract] TCL (Lindeberg)
> $X_i$ i.i.d. centrées de variance 1 : $S_n/\sqrt n\Rightarrow\mathcal N(0,1)$ (convergence en loi : $\mathbb Ef(\cdot)\to\mathbb Ef(G)$, $f$ continue bornée).
> Preuve : $f$ lisse, dérivées bornées ; on remplace les $X_i$ un à un par des $Y_i\sim\mathcal N(0,1)$ indépendantes ; Taylor à l'ordre 2 avec reste $\le C\min(h^2,\lvert h\rvert^3)$ ; les deux premiers moments coïncident, la somme est $\le C\,\mathbb E\min(X_1^2,\frac{\lvert X_1\rvert^3}{\sqrt n})+C\,\mathbb E\min(Y_1^2,\frac{\lvert Y_1\rvert^3}{\sqrt n})\to0$ (convergence dominée). Passage à $f$ continue bornée par troncature $\chi$ (tension) et régularisation.

---

## 4. Machines et calculabilité

**Machine de Turing** : états $Q$ (initial $q_0$, finals acceptant/rejetant), alphabet fini $\Gamma\supset\{0,1,\sqcup\}$, $\delta:Q'\times\Gamma\to Q\times\Gamma\times\{-1,+1\}$ sur les états non finals. Langage **décidable** : une machine s'arrête sur toute entrée et accepte exactement $L$. Thèse de Church–Turing : principe (non théorème). Machine universelle (admise) simulant $M$ sur $x$ à partir de $(\langle M\rangle,x)$.

> [!abstract] Problème de l'arrêt
> $\mathsf{HALT}=\{(\langle M\rangle,x):M\text{ s'arrête sur }x\}$ est **indécidable**. Si $H$ le décidait, $D$ : sur $\langle M\rangle$, interroger $H$ sur $(M,\langle M\rangle)$, boucler si oui, s'arrêter si non ; alors $D$ s'arrête sur $\langle D\rangle$ ssi elle ne s'y arrête pas.
> Comptage : machines dénombrables, langages non dénombrables : la plupart sont indécidables. Le complémentaire de $\mathsf{HALT}$ est aussi indécidable (inverser la réponse d'un décideur).

---

## 5. Complexité : $\mathsf P$, $\mathsf{NP}$, réductions

- $\mathsf P$ : temps polynomial. $L\in\mathsf{NP}$ : $x\in L\iff\exists y,\lvert y\rvert\le p(\lvert x\rvert),(x,y)\in V$ avec $V\in\mathsf P$ (**certificat**). $\mathsf{EXP}$ : temps $2^{q(n)}$.
- $\mathsf P\subset\mathsf{NP}\subset\mathsf{EXP}$ (essayer les $\le2^{p(n)+1}$ certificats).
- $A\le_pB$ : $f$ calculable en temps polynomial, $x\in A\iff f(x)\in B$. Transitive ; $B\in\mathsf P\Rightarrow A\in\mathsf P$ ; $B$ $\mathsf{NP}$-complet (difficile + dans $\mathsf{NP}$) dans $\mathsf P\Rightarrow\mathsf P=\mathsf{NP}$. Taille de $f(x)$ : au plus $\lvert x\rvert+p(\lvert x\rvert)$ (une étape écrit au plus un symbole).
- $\mathsf{SAT}$ $\mathsf{NP}$-complet (Cook–Levin) : démontré dans [[Livre PNP1 Calculabilite P NP et reductions]].

> [!question]- Piste (ce qu'on ne sait pas)
> $\mathsf P=\mathsf{NP}$ ? La conjecture majoritaire est $\mathsf P\ne\mathsf{NP}$, ce qui n'est pas une démonstration. Les preuves de ce chapitre sont toutes « relativisantes » (diagonalisation, simulation) ; pourquoi cela ne suffit pas est l'objet de [[Livre PNP2 Circuits et barrieres]].

---

## 6. Hasard et circuits

**BPP** : algorithme polynomial à bits aléatoires, correct avec probabilité $\ge\frac23$ sur **chaque** entrée. **Amplification** : majorité de $k$ essais indépendants, erreur $\le e^{-k/18}$ ($X_i$ indicatrice d'erreur, $\mathbb E\le\frac13$ ; erreur $\Rightarrow S-\mathbb ES\ge\frac k6$ ; Hoeffding : $\exp(-2(\frac k6)^2/k)$). Donc $k=18n$ répétitions donnent l'erreur $e^{-n}$.

**Circuit** : suite de $s$ portes (et, ou, non) sur valeurs antérieures. **Shannon** : la proportion des fonctions $\{0,1\}^n\to\{0,1\}$ calculables par un circuit de taille $\le2^n/(10n)$ tend vers $0$ : il y a au plus $(3(n+s)^2)^s(n+s)$ circuits de taille $s$, $\log_2\le s(2+2n)+n\le2^{n-1}$ pour $n$ grand, contre $2^{2^n}$ fonctions, d'où une proportion $\le2^{-2^{n-1}}$ (vérifié numériquement pour $n=10,20,40$).

> [!warning]- Limite de l'argument de Shannon
> La preuve ne nomme **aucune** fonction difficile. Un langage de $\mathsf{NP}$ exigeant des circuits super-polynomiaux entraînerait $\mathsf P\ne\mathsf{NP}$ (tout langage de $\mathsf P$ a des circuits polynomiaux) ; les meilleures minorations explicites restent linéaires en $n$ ([[Livre PNP2 Circuits et barrieres]]).

---

## 7. Exercices corrigés (choix)

> [!example]- Ex. 1. Collectionneur de vignettes : $\mathbb ET_n=nH_n$, $T_n/(n\ln n)\to1$
> $T_n=\sum_{k=0}^{n-1}G_k$, $G_k$ géométrique de paramètre $p_k=\frac{n-k}n$ (indépendantes : la loi de l'attente ne dépend pas des vignettes détenues, dénombrement). $\mathbb ET_n=\sum\frac n{n-k}=nH_n$ ; $\operatorname{Var}G_k\le p_k^{-2}$, donc $\operatorname{Var}T_n\le n^2\sum_{j\ge1}j^{-2}=n^2\zeta(2)$. Tchebychev : $\mathbb P(\lvert T_n-nH_n\rvert>\varepsilon n\ln n)\le\frac{\zeta(2)}{\varepsilon^2\ln^2n}\to0$, et $H_n\sim\ln n$.

> [!example]- Ex. 2. Méthode probabiliste (MAX-SAT) et Schwartz–Zippel
> CNF à $m$ clauses de $k$ variables distinctes : assignation uniforme, chaque clause fausse avec probabilité $2^{-k}$, d'où une assignation satisfaisant $\ge(1-2^{-k})m$ clauses ; désaléatorisation par espérances conditionnelles (clause déjà vraie $\mapsto1$, $u\ge1$ variables libres $\mapsto1-2^{-u}$, sinon $0$ ; choisir la valeur qui ne diminue pas l'espérance). $k=3$, $\le7$ clauses : espérance de clauses fausses $\le\frac78<1$, formule satisfiable. Håstad : garantir $\frac78+\eta$ est $\mathsf{NP}$-difficile (admis, PCP). **Schwartz–Zippel** : $P\ne0$, $\deg P\le\Delta$, $r_i$ uniformes indépendantes dans $S$ : $\mathbb P(P(r)=0)\le\Delta/\lvert S\rvert$ (récurrence sur le nombre de variables : $P=\sum_{j\le k}x_1^jP_j$, $P_k\ne0$, $\deg P_k\le\Delta-k$ ; $\frac{\Delta-k}{\lvert S\rvert}+\frac k{\lvert S\rvert}$). Test d'identité polynomiale $\in$ randomisé ; version déterministe : ouverte.

> [!example]- Ex. 3. Série perturbative divergente : $Z(g)=\mathbb Ee^{-gX^4}$
> $\mathbb EX^{4n}=(4n-1)!!$ (Wick). Taylor avec reste : $\lvert e^{-u}-\sum_{n<N}\frac{(-u)^n}{n!}\rvert\le\frac{u^N}{N!}$ ($u\ge0$), donc $\big\lvert Z(g)-\sum_{n<N}\frac{(-g)^n}{n!}(4n-1)!!\big\rvert\le\frac{g^N}{N!}(4N-1)!!$ (vérifié numériquement pour $g=0{,}05$, $N=1,2,3,5$). Rapport de termes consécutifs : $g\frac{(4n+1)(4n+3)}{n+1}\to\infty$ : la série **diverge pour tout $g>0$** mais est **asymptotique**. Un développement perturbatif ne définit donc pas à lui seul une théorie quantique des champs ([[QFT 03 Ligne continue et champ scalaire]], [[Livre YM2 Axiomes reseau et ecart de masse]]).

> [!example]- Ex. 4. Récurrence de la marche aléatoire simple sur $\mathbb Z^d$ (Pólya)
> $u_n=\mathbb P(S_n=0)=(2\pi)^{-d}\int_{[-\pi,\pi]^d}\phi^n$, $\phi=\frac1d\sum\cos\theta_i$ (fonction caractéristique d'un pas). Premier retour : $u_n=\sum_{k=1}^nf_ku_{n-k}$, donc $\sum u_n\lambda^n=(1-\sum f_n\lambda^n)^{-1}$ et $\sum u_n=\frac1{1-p}$ ($p=$ prob. de retour). Puis $\sum u_n\lambda^n=(2\pi)^{-d}\int\frac{d\theta}{1-\lambda\phi}$ (monotone sur $\{\phi\ge0\}$, dominée sur $\{\phi<0\}$) ; seul zéro de $1-\phi$ : $\theta=0$, $1-\phi\sim\frac{\lvert\theta\rvert^2}{2d}$, intégrable ssi $d\ge3$. **Retour certain $\iff d\le2$.** Même intégrale = variance du champ libre **sans masse**, qui n'existe en volume infini que pour $d\ge3$.

> [!example]- Ex. 5. Champ libre massif sur le tore $(\mathbb Z/L)^d$ (décroissance des corrélations)
> $Q=(2d+m^2)\mathrm{Id}-A$ ($A$ = somme sur les $2d$ voisins, $L\ge3$), mesure $\propto e^{-\frac12\phi^{\mathsf T}Q\phi}$. $\lVert A\rVert\le2d$, donc $Q\ge m^2$ : bien définie, $C=\mathbb E\phi\phi^{\mathsf T}=Q^{-1}$. Neumann : $C=\frac1{2d+m^2}\sum_n(\frac A{2d+m^2})^n$ ; $(A^n)_{xy}\in[0,(2d)^n]$, nul si $n<r=\operatorname{dist}(x,y)$ ; série géométrique depuis $n=r$ :
> $$0\le C_{xy}\le\frac1{m^2}\Big(\frac{2d}{2d+m^2}\Big)^r$$
> (vérifié numériquement, $d=1$, $L=9$, $m=0{,}7$). Wick : $\operatorname{Cov}(\phi_x^2,\phi_y^2)=2C_{xy}^2$. Quand $m\to0$ : $Q$ annule les constantes, mesure non normalisable. Avec pas $a$ ($m\to am$, $r\to\ell/a$) : $(1+\frac{a^2m^2}{2d})^{-\ell/a}\to1$ : la borne **perd toute décroissance** à la limite continue ; on attend un taux $am$ par pas ($e^{-m\ell}$), à obtenir par Fourier ou poids exponentiels. Pour Yang–Mills non abélien, contrôler simultanément volume infini et pas nul est le cœur du problème ouvert ([[Livre YM2 Axiomes reseau et ecart de masse]]).

> [!tip]- Autres exercices (résultats)
> **Singe dactylographe** : les blocs disjoints de longueur $\ell$ sont indépendants de probabilité $q^{-\ell}$, Borel–Cantelli (b). **Bernstein/Weierstrass** : $B_Nf(x)=\mathbb Ef(S/N)$, $\lvert B_Nf-f\rvert\le\varepsilon+\frac{2\lVert f\rVert d}{4N\delta^2}$ ; densité des polynômes sur la boule. **Couples premiers entre eux** : $N^2c_N=\sum_{d\le N}\mu(d)\lfloor N/d\rfloor^2$, $c_N\to\frac1{\zeta(2)}=\frac6{\pi^2}$ (numérique : $N=2000$ donne $0{,}60829$ contre $0{,}60793$). **Mertens** : $\lvert S_N\rvert\le2\sqrt{N\ln N}$ p.s. pour des signes aléatoires (Hoeffding bilatère, $2e^{-t^2/2N}$), mais cela ne prouve **rien** sur $M(N)=\sum\mu(n)$ (suite déterministe) ; RH $\iff M(N)=O(N^{1/2+\eta})$ ; conjecture de Mertens $\lvert M(N)\rvert<\sqrt N$ réfutée (Odlyzko–te Riele, 1985).

> [!example]- Test de validation (réponses courtes)
> Trois variables deux à deux indépendantes mais pas indépendantes : $X,Y$ bits uniformes, $X\oplus Y$. $\mathbb E[X_1X_2X_3X_4]=C_{12}C_{34}+C_{13}C_{24}+C_{14}C_{23}$. $\overline{\mathsf{HALT}}$ indécidable. Erreur $\le e^{-n}$ : $k=18n$ répétitions.

---

## Voir aussi

- Fondations : [[Livre F1 Espaces metriques normes et Lebesgue]], [[Livre F2 Hilbert distributions et Sobolev]], [[Livre F3 Operateurs et theorie spectrale]], [[Livre F4 Analyse complexe et fonctions entieres]], [[Livre F5 Groupes de Lie topologie et varietes]].
- Applications : [[Livre PNP1 Calculabilite P NP et reductions]], [[Livre PNP2 Circuits et barrieres]], [[Livre YM2 Axiomes reseau et ecart de masse]], [[Livre RH3 Matrices aleatoires et corps finis]], [[GHD 08 Matrices aleatoires et Hermite]] (gaussiennes, Wick), [[Maths 09 Physique statistique et dictionnaire]].
- Panorama : [[Livre 00 Etat de l art et structures communes]] ; apprentissage : [[IA 01 Algebre et probabilites]], [[IA 04 Theorie de l apprentissage]].

> [!warning]- Erreurs corrigées dans les sources
> Relecture complète du chapitre 10 (cours, 3 exercices complémentaires, ~12 exercices, test) et vérification numérique (`/home/claude/vchk/f4f5f6/chk.py`) de : $(2k-1)!!$, bornes de la série perturbative, borne de décroissance du champ libre, comptage de Shannon, proportion de couples premiers entre eux, constante d'amplification ($2\cdot\frac1{36}\cdot18=1$). **Aucune erreur mathématique détectée.** Précisions :
> - Hoeffding : énoncé unilatéral ; l'exercice « Mertens » l'utilise à juste titre des deux côtés (facteur 2) — mentionné explicitement ci-dessus.
> - Shannon : la majoration $\log_2(n+s)\le n$ et $s(2+2n)\le0{,}4\cdot2^n$ n'est valable que pour $n$ assez grand (« pour $n$ grand » dans la source) ; vérifié numériquement pour $n=10,20,40$.
> - La preuve du TCL montre la convergence pour $f$ lisse ; le passage aux $f$ continues bornées est esquissé (tension par $\chi$) : c'est correct mais mérite le détail (portmanteau) hors de ce chapitre.
> - « Retour certain ssi $d\le2$ » : la source déduit $\sum u_n=\infty\iff p=1$ ; pour $d=3$, $p\approx0{,}34<1$ (constante de Watson, valeur classique rappelée de mémoire, **non vérifiée** ici).
> - Renvois aux chapitres 30–36 (Wightman, PCP, Cook–Levin) non vérifiés ici.
