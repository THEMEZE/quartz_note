---
title: GHD 10 Cumulants
tags: [GHD, cumulants, GGE, fonction-de-partition, derivee-fonctionnelle, correlateurs]
---

# GHD 10 — Cumulants de charges, corrélateurs de densité, GHD d'Euler

> [!abstract] En bref
> - Pour un GGE $\hat\varrho[w]=e^{-\hat Q[w]}/Z[w]$ avec charges **commutantes**, les charges sont des variables aléatoires classiques : moments bruts $=(-1)^qZ^{-1}\prod D_{g_i}Z$ et **cumulants** $=(-1)^q\prod D_{g_i}\ln Z$.
> - Moments *centrés* $\ne$ cumulants dès l'ordre 4 (égalité seulement pour $q=2,3$) ; le point délicat de la thèse.
> - Ces cumulants sont les corrélateurs de densité (avec termes de contact) ; à $L\to\infty$, TBA : $\frac1L\langle\!\langle Q_f,Q_g\rangle\!\rangle\to\int\rho(1-\nu)f^{\rm dr}g^{\rm dr}$.
> - Avec deux hypothèses standard (Yang–Yang, potentiel de flux) on **déduit** les équations d'Euler de la GHD : $\partial_t\nu+v^{\rm eff}\partial_x\nu=0$ ([[GHD 06 Hydrodynamique generalisee]]).

Statuts : **D** démontré, **E** classique, **H** hypothèse. Notations : $\nu=n$ (taux de remplissage), $T$ noyau symétrique, $f^{\rm dr}=(1-T\nu)^{-1}f$ ([[GHD 04 TBA GGE et susceptibilites]]). Source principale : fichier *cumulants\_GHD* (version déjà « réécrite » de l'article d'origine ; ses cinq corrections sont reprises en fin de note).

## 1. Cadre

**Configurations.** Base orthonormée $\{|n\rangle\}$ ($\Omega$ dénombrable, volume fini), configuration $(u^n_1,\dots,u^n_{N_n})\in U^{N_n}$, mesure empirique $\rho_n=\sum_a\delta_{u^n_a}$.

> [!note] Hypothèse (diagonalité de $\hat\rho$)
> $\hat\rho(u)|n\rangle=\rho_n(u)|n\rangle$ ; donc $\hat Q[g]=\int g\hat\rho$ est diagonale, $Q_n[g]=\sum_ag(u^n_a)$, linéaire en $g$, toutes les $\hat Q[g]$ commutent, $\hat Q[c\mathbf 1]=c\hat N$.
> - $u=x$ : $\hat\rho=\psi^\dagger\psi$ (base de positions). $u=\theta$ : diagonal dans la base de Bethe (rapidités conservées, intégrabilité).
> - $u=(x,\theta)$ : $\hat x,\hat p$ ne commutent pas ; l'hypothèse n'est vraie qu'au niveau hydrodynamique (cellule fluide). Voir §5.

GGE : $Z[w]=\sum_ne^{-Q_n[w]}$, $p_n=e^{-Q_n[w]}/Z$ : $\langle\cdot\rangle_w$ est une espérance **classique** et les $X_g=\hat Q[g]$ des variables aléatoires.

**Hypothèse d'intégrabilité exponentielle.** $\mathcal G_w=\{g:\exists t_0>0,\ \sum_ne^{-Q_n[w]+t_0|Q_n[g]|}<\infty\}$ est un espace vectoriel ($e^{t(|a|+|b|)}\le\frac12(e^{2t|a|}+e^{2t|b|})$) ; on suppose $Z[w]<\infty$ et $\mathbf 1\in\mathcal G_w$ si $N$ fluctue. Conséquences : tous les moments finis ; $t\mapsto Z[w+tg]$ holomorphe (bande $|\mathrm{Re}\,t|<t_0$) donc dérivable terme à terme ; $\ln Z$ analytique ; Fubini.

> [!info]- Pourquoi « exponentielle » et pas « moments finis »
> $w=\beta\theta^2/2$, $g=\theta^4$ : tous les moments de $\hat Q[g]$ sont finis, mais $Z[w+tg]\ni\int e^{-\beta\theta^2/2-t\theta^4}d\theta=+\infty$ pour $t<0$ (déjà à une particule). La dérivée bilatérale $D_gZ$ n'existe pas : on ne peut pas perturber un GGE par une charge qui domine le poids assurant la normalisabilité. L'hypothèse est suffisante, non nécessaire. Points ouverts : $\mathbf 1\in\mathcal G_w$ pour LL non démontré ; **uniformité en $L$** de $t_0$ nécessaire pour passer à la limite thermodynamique (condition réelle).

## 2. Dérivée fonctionnelle, moments, cumulants

$D_\lambda F[w]=\frac d{d\epsilon}F[w+\epsilon\lambda]|_0$. **Lemme (D)** : si $\Psi(s_1,s_2)=F[w+s_1\lambda+s_2\eta]$ est $C^1$, $D_{a\lambda+b\eta}F=aD_\lambda F+bD_\eta F$ ; si $\Phi(t)=F[w+\sum t_i\lambda_i]$ est $C^q$, $D_{\lambda_1}\cdots D_{\lambda_q}F=\partial_{t_1}\cdots\partial_{t_q}\Phi(0)$, symétrique (Schwarz). *Contre-exemple* sans $C^1$ : $\Psi=\frac{s_1^2s_2}{s_1^2+s_2^2}$ a toutes ses dérivées directionnelles mais $D_{a\lambda+b\eta}F=\frac{a^2b}{a^2+b^2}$ non linéaire.

**Théorème (moments, D).** $D_{g_1}\cdots D_{g_q}Z=(-1)^qZ\,\langle\hat Q[g_1]\cdots\hat Q[g_q]\rangle_w$.
*Preuve* : chaque terme $e^{-Q_n[w]-\sum t_iQ_n[g_i]}$ est entier, série normalement convergente (par $e^{t\sum|a_i|}\le\frac1q\sum e^{qt|a_i|}$), Weierstrass.

**Théorème (cumulants, D).**
$$\boxed{\langle\!\langle\hat Q[g_1],\dots,\hat Q[g_q]\rangle\!\rangle_w=(-1)^q\,D_{g_1}\cdots D_{g_q}\ln Z[w]}\qquad(q\ge1).$$
*Preuve* : $\ln Z[w+\sum t_ig_i]-\ln Z[w]=\ln\langle e^{-\sum t_iX_i}\rangle=K_X(-t)$.

Cumulants conjoints : $\kappa(X_1..X_q)=\partial_{s_1}\cdots\partial_{s_q}\ln\mathbb E e^{s\cdot X}|_0$ ; $\kappa(X)=\mathbb EX$, $\kappa(X,Y)=\mathrm{Cov}$ ; formule de Leonov–Shiryaev $\mathbb E[X_1\cdots X_q]=\sum_{\pi}\prod_{B\in\pi}\kappa(X_B)$ (somme sur les partitions).

**Proposition (moments centrés vs cumulants, D).** Avec $\delta X=X-\mathbb EX$ : $\kappa(\delta X_1..\delta X_q)=\kappa(X_1..X_q)$ ($q\ge2$), $\kappa(\delta X)=0$, et
$$\mathbb E[\delta X_1\cdots\delta X_q]=\sum_{\pi\ \text{sans singleton}}\prod_{B\in\pi}\kappa(X_B).$$
Donc moment centré $=$ cumulant **ssi $q\in\{2,3\}$** ; par exemple
$$\mathbb E[\delta X_1\delta X_2\delta X_3\delta X_4]=\kappa_{1234}+\kappa_{12}\kappa_{34}+\kappa_{13}\kappa_{24}+\kappa_{14}\kappa_{23}.$$
Pour $q=1$ le cumulant vaut $\mathbb EX\ne0$ alors que le moment centré est $0$. Formule exacte pour tout $q$ :
$$\Big\langle\prod_{i=1}^q\delta\hat Q[g_i]\Big\rangle=\frac1Z\prod_{i=1}^q\big(-D_{g_i}-c_i\big)Z,\qquad c_i=\langle\hat Q[g_i]\rangle .$$

*Vérification (N, ici)* : loi discrète aléatoire à 50 atomes : $\mu_4-3\mu_2^2=-1{,}14432$ et $\kappa_4$ par ajustement de la fonction génératrice $=-1{,}14410$ ; $\mu_3=\kappa_3$ ; $\mu_4\ne\kappa_4$ (diff. $3\mu_2^2$).

> [!tip]- Cumulants et susceptibilités (corollaire)
> $F_g[w]=\langle\hat Q[g]\rangle=-D_g\ln Z$ ; alors $D_fF_g=-\langle\!\langle\hat Q[f],\hat Q[g]\rangle\!\rangle=-\mathrm{Cov}$ (théorème fluctuation–réponse, **exact en taille finie** sur la même mesure). Direction constante : $D_{\mathbf 1}\ln Z=-\langle\hat N\rangle$, $D_{\mathbf 1}F_g=-\mathrm{Cov}(\hat N,\hat Q[g])$, nul à $N$ fixé ($Z[w+\epsilon]=e^{-\epsilon N}Z[w]$).

## 3. Corrélateurs de densité, termes de contact

**Théorème (D).** $M_q=\sum_np_n\rho_n^{\otimes q}$ (« $\langle\hat\rho(u_1)\cdots\hat\rho(u_q)\rangle$ ») est une mesure positive et
$$\Big\langle\prod\hat Q[g_i]\Big\rangle=\int\prod g_i\,dM_q,\qquad\langle\!\langle\hat Q[g_1],..\rangle\!\rangle=\int\prod g_i\,d\kappa_q,$$
$\kappa_q$ s'obtenant de Leonov–Shiryaev en remplaçant produits par mesures produits. Au sens des noyaux, $\frac1Z\frac{\delta^qZ}{\delta w(u_1)\cdots}=(-1)^qM_q$ et $\frac{\delta^q\ln Z}{\delta w(u_1)\cdots}=(-1)^q\kappa_q$.

**Terme de contact.** $M_2=\delta(u-u')\langle\hat\rho(u)\rangle+\rho^{(2)}(u,u')$ (diagonale $a=b$, $\rho^{(2)}=\langle\sum_{a\ne b}\delta\delta\rangle$) : produit tensoriel de mesures, aucune ambiguïté. Pour $g=\delta(x-x')f(\theta)$, $\hat Q[g]=\hat q_f(x')$ densité locale de charge, à tester contre $h(x')$.

**Dérivée locale.** $\delta_{u'}\notin\mathcal G_w$ ($Q_n[\delta_{u'}]$ n'est pas un nombre) : $\frac{\delta F}{\delta w(u')}$ se définit comme **noyau** de la forme linéaire continue (pour la norme sup, car $|Q_n[\lambda]|\le\|\lambda\|_\infty N_n$) $\lambda\mapsto D_\lambda F=\int\lambda(u')\frac{\delta F}{\delta w(u')}du'$ ; $\frac{\delta Z}{\delta w(u')}=-Z\langle\hat\rho(u')\rangle$.

## 4. Fluctuations de $\hat Q[g]$ et conventions de soustraction

$c_g=\langle\hat Q[g]\rangle$ (un nombre). (a) $\hat Q[c_g\mathbf 1]=c_g\hat N$, donc $\langle\hat Q[c_g]\rangle=c_g\langle\hat N\rangle\ne c_g$ sauf $\langle\hat N\rangle=1$. (b) Avec $\varphi_g=g-\frac{c_g}{\langle\hat N\rangle}$ (signe **moins**) : $\langle\hat Q[\varphi_g]\rangle=0$ et $\hat Q[\varphi_g]-\delta\hat Q[g]=-\frac{c_g}{\langle\hat N\rangle}\delta\hat N$ : $\hat Q[\varphi_g]=\delta\hat Q[g]$ ssi $\mathrm{Var}\,N=0$ (canonique) ou $c_g=0$. (c) $N$ fixé : $\delta\hat Q[g]=\hat Q[g-c_g/N]$. (d) Pour $q\ge2$ les cumulants ignorent la soustraction : on peut mettre $\hat Q[g_i]$ à la place de $\delta\hat Q[g_i]$, à $N$ variable.

**Construction recommandée.** (1) moments bruts ; (2) soustraire la moyenne par $\delta\hat Q=\hat Q-c\mathbb 1$ (option générale) ; (3) cumulants d'ordre $q\ge2$ directement ; moments centrés par partitions sans singleton ; (4) direction $\delta_{u'}$ comme noyau ; (5) corrélateurs de densité avec $\delta\hat\rho=\hat\rho-\langle\hat\rho\rangle\mathbb 1$.

## 5. Cas de la thèse : $\hat\rho(x,\theta,t)$ résolu spatialement

Base de Bethe $|\ell\rangle$, états propres de $H,P$ et des $\hat Q[g]$, $g=g(\theta)$ ; $\hat\rho(x,\theta,t)=e^{i(Ht-Px)}\hat\rho(0,\theta,0)e^{-i(Ht-Px)}$, $\int_0^Ldx\,\hat\rho(x,\theta,t)=\hat\rho(\theta)$ (diagonal).

**Lemme (éléments de matrice, D).** $\langle\ell|\hat\rho(x,\theta,t)|\ell'\rangle=e^{i(E_\ell-E_{\ell'})t-i(P_\ell-P_{\ell'})x}\langle\ell|\hat\rho(0,\theta,0)|\ell'\rangle$. (i) diagonaux : $\rho_\ell(\theta)/L$, indépendants de $(x,t)$ ; (ii) règle de sélection : nul si $\ell\ne\ell'$ et $P_\ell=P_{\ell'}$ ; (iii) $\hat\rho(x,\theta,t)$ **n'est pas diagonal** (sinon corrélateurs constants en $x,t$, contredit la décroissance spatiale).

**Théorème (dérivées mixtes, D).** Pour $f_i=f_i(\theta)$ et $\mathcal O$ opérateur quelconque : $\langle\mathcal O\rangle_w=\sum_\ell p_\ell\mathcal O_{\ell\ell}$ et $D_{f_1}\cdots D_{f_k}\langle\mathcal O\rangle=(-1)^k\kappa(\hat Q[f_1],\dots,\hat Q[f_k];\mathcal O_{\cdot\cdot})$.

**Règle de somme.** $-D_f\langle\hat q_g\rangle=\int dx\,S_{fg}(x,t)$, $S_{fg}(x,t)=\langle\hat q_f(x,t)\hat q_g(0,0)\rangle^c$, $=C(f,g)$ pour tout $t$.

> [!warning] Ce qui ne passe plus aux opérateurs locaux
> Si deux directions dépendent de $x$ (ou $w$ dépend de $x$), $[\hat Q[g],\hat Q[w]]\ne0$ : l'ordre 1 reste exact ($D_gZ=-\mathrm{Tr}(\hat Q[g]e^{-\hat Q[w]})$, cyclicité) mais à l'ordre 2 Duhamel donne un corrélateur de **Kubo–Mori**
> $$D_{g_1}D_{g_2}Z=\sum_{\ell,\ell'}\langle\ell|B_1|\ell'\rangle\langle\ell'|B_2|\ell\rangle\frac{e^{-a_{\ell'}}-e^{-a_\ell}}{a_\ell-a_{\ell'}},\quad a_\ell=Q_\ell[w],$$
> différent de $\langle B_1B_2\rangle$ ; les termes $\ell=\ell'$ redonnent le classique. Il n'y a plus de mesure $M_q$ de $(x,\theta)$ pour $q\ge2$ : seule subsiste la règle de somme, i.e. $S_{fg}(x,0)\simeq C(f,g)\delta(x)$ à l'échelle d'Euler.

**Fonction de structure d'Euler (sous l'hypothèse de fluctuations d'Euler + LDA).**
$$S_{fg}(x,t)=\int d\theta\,\delta\big(x-v^{\rm eff}(\theta)t\big)\,\rho(\theta)\big(1-\nu(\theta)\big)f^{\rm dr}(\theta)g^{\rm dr}(\theta).$$
*Preuve* : $\delta q_g=\int\rho_sg^{\rm dr}\delta\nu$ ; $\langle\delta\nu(x,0,\theta)\delta\nu(0,0,\theta')\rangle=\delta(x)\delta(\theta-\theta')\nu(1-\nu)/\rho_s$ ; $\delta\nu(x,t,\theta)=\delta\nu(x-v^{\rm eff}t,0,\theta)$ ; $\rho_s\nu=\rho$.

## 6. Limite thermodynamique : TBA et covariances

**Hypothèse de Yang–Yang (H).** (i) cumulants par unité de longueur convergents ($q=1$ par Griffiths/convexité, $q\ge2$ supposé) ; (ii) $F[w]=\sup_\rho\{S_{YY}-W\}$, $\rho_s=\frac{p'}{2\pi}+T\rho$ ; (iii) $1-T\nu$ inversible.

**TBA (D).** $\varepsilon=w-T\ln(1+e^{-\varepsilon})$, $F[w]=\int\frac{d\theta}{2\pi}p'\ln(1+e^{-\varepsilon})$. *Valeur* : $S_{YY}=\int\rho\varepsilon+\int\rho_s\ln(1+e^{-\varepsilon})$ et $\varepsilon-w=-T\ln(1+e^{-\varepsilon})$, d'où $S_{YY}-W=\int\ln(1+e^{-\varepsilon})(\rho_s-T\rho)$.

**Théorème (D).** (i) $D_g\varepsilon=g^{\rm dr}$ ; (ii) $\frac1L\langle\hat Q[g]\rangle\to\int g\rho$, $\rho=\nu(p')^{\rm dr}/2\pi$ ; (iii) $D_f\rho=-(1-\nu T)^{-1}[\nu(1-\nu)\rho_sf^{\rm dr}]$ ; (iv)
$$\boxed{\lim_{L\to\infty}\frac1L\langle\!\langle\hat Q[f],\hat Q[g]\rangle\!\rangle=C(f,g)=\int\rho(\theta)(1-\nu(\theta))\,f^{\rm dr}g^{\rm dr}\,d\theta.}$$
(Identique à la formule de [[GHD 05 Fluctuations]] car $\rho(1-\nu)=\rho_s\nu(1-\nu)$.) Test Monte-Carlo : comparer $\langle Q_fQ_g\rangle-\langle Q_f\rangle\langle Q_g\rangle$ à $-D_f\langle Q_g\rangle$ — **jamais** $\langle Q_fQ_g\rangle$ seul ([[GHD 11 Validation numerique et errata]]).

## 7. GHD d'Euler (déduction)

**Hypothèse (flux, H).** (i) $\partial_t\hat q_g+\partial_x\hat\jmath_g=0$ ; (ii) $\langle\hat\jmath_g\rangle=-D_g\mathfrak f[w]$, $\mathfrak f=\int\frac{d\theta}{2\pi}E'\ln(1+e^{-\varepsilon})$ (BCDF, CDY 2016) ; (iii) LDA.

Alors (même preuve que (ii),(iii) du théorème avec $p'\to E'$) $\langle\hat\jmath_g\rangle=\int gj$, $j=\rho v^{\rm eff}$, $v^{\rm eff}=\frac{(E')^{\rm dr}}{(p')^{\rm dr}}$, $D_fj=-(1-\nu T)^{-1}[(1-\nu)jf^{\rm dr}]$.

**Théorème (D).** $\partial_t\rho+\partial_x(v^{\rm eff}\rho)=0\iff\partial_t\nu+v^{\rm eff}\partial_x\nu=0\iff\partial_t\varepsilon+v^{\rm eff}\partial_x\varepsilon=0$.
*Preuve* : chaîne $\partial_t\rho=D_{\partial_tw}\rho$, $\partial_xj=D_{\partial_xw}j$ donne $\partial_t\rho+\partial_xj=-(1-\nu T)^{-1}\big[(1-\nu)\rho\big((\partial_tw)^{\rm dr}+v^{\rm eff}(\partial_xw)^{\rm dr}\big)\big]$ ; $(1-\nu T)^{-1}$ injectif, $(1-\nu)\rho>0$ ; or $\partial\varepsilon=(\partial w)^{\rm dr}$ ; enfin $\partial\nu=-\nu(1-\nu)\partial\varepsilon$.

Pour LL : $p=\theta$, $E=\theta^2/2$, $\varphi=\frac{2c}{c^2+\theta^2}>0$, $v^{\rm eff}=\theta^{\rm dr}/1^{\rm dr}$.

> [!example]- Lien avec le Monte-Carlo (GGE de rapidités)
> Si le GGE est échantillonné par Metropolis sur les nombres quantiques de Bethe ([[GHD 11 Validation numerique et errata]]), les cumulants d'énergie $\kappa_m[E]=(-1)^mL\partial_\beta^m(\ln Z/L)$ s'obtiennent de $F[w]$ ci-dessus ; à $N$ fixé il faut le potentiel de Legendre $\Phi(\beta_2;n)$ (projection canonique).

## Voir aussi
- [[GHD 04 TBA GGE et susceptibilites]] (TBA), [[GHD 05 Fluctuations]] (hessienne : cumulant d'ordre 2 résolu en $\theta$), [[GHD 06 Hydrodynamique generalisee]], [[GHD 07 Transport et Onsager]] ($C$, $B$, règle de somme).
- [[GHD 03 Integrabilite Lax et QISM]] (charges conservées), [[GHD 11 Validation numerique et errata]].
- [[Maths 09 Physique statistique et dictionnaire]] (fonction de partition, cumulants), [[Livre F6 Probabilites et calcul]].

> [!warning]- Erreurs corrigées dans les sources
> Les cinq corrections de la version originale (reprises ici, preuves revérifiées) :
> 1. **Signe** : $\varphi_g=g-\langle\hat Q[g]\rangle/\langle\hat N\rangle$, et non $g+\dots$.
> 2. **$\hat Q[\varphi]=\delta\hat Q[g]$** n'est vrai que si $\hat N$ est un nombre (ou $c_g=0$) ; sinon l'écart est $-c_g\delta\hat N/\langle\hat N\rangle$.
> 3. **Moments centrés vs cumulants** : $(-1)^q\prod D_{g_i}\ln Z$ est le *cumulant* ; il égale le moment centré seulement pour $q=2,3$ (pour $q=1$ il vaut $\langle\hat Q\rangle$, pas $0$) ; le membre $(-1)^qZ^{-1}\prod D_{g_i}Z$ est un moment *brut*.
> 4. **Test Monte-Carlo** : la relation correcte est $-D_f\langle\hat Q[g]\rangle=\langle\hat Q[f]\hat Q[g]\rangle-\langle\hat Q[f]\rangle\langle\hat Q[g]\rangle$ (covariance), pas $\langle\hat Q[f]\hat Q[g]\rangle$.
> 5. **Dérivée locale** : $\delta_{u'}\notin\mathcal G_w$ ; $\delta/\delta w(u')$ est un noyau distributionnel ; les corrélateurs contiennent un terme de contact.
> Précisions ajoutées ici : la formule de Duhamel/Kubo–Mori (second ordre non commutatif) est correcte (revérifiée) ; l'**uniformité en $L$** de l'hypothèse exponentielle et $\mathbf 1\in\mathcal G_w$ pour LL restent non démontrées ; la limite $\frac1L\langle\!\langle\cdot\rangle\!\rangle\to(-1)^qD\cdots F$ pour $q\ge2$ est supposée, non démontrée.
