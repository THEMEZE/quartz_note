---
title: IA 03 Classification SVM et arbres
tags: [ia, classification, regression-logistique, lda, knn, auc, svm, noyaux, arbres, foret, boosting]
---

# IA 03 — Classification : logistique, génératifs, $k$-NN, SVM, arbres

> [!abstract] En bref
> Quatre familles sur le même fil rouge (chiffres 8×8) : **logistique** (convexe, Newton $=$ IRLS, n'a pas de minimiseur si séparable), **génératifs** (LDA $\Rightarrow$ frontière logistique, erreur de Bayes $\Phi(-\Delta/2)$) et **$k$-NN** (Cover–Hart $\le2R^\star(1-R^\star)$), **SVM à noyau** (dual, KKT, borne LOO $n_{SV}/n$, SMO, représentation), **arbres** (baisse d'impureté $\ge0$, bagging $\rho\sigma^2+\frac{1-\rho}B\sigma^2$, AdaBoost $\prod Z_t$, gradient boosting).
> Formules clés recalculées ; deux corrections (priors de la LDA, plage de $\nu$ du gradient boosting). Prérequis : [[IA 01 Algebre et probabilites]], [[IA 02 Optimisation et regression]]. Suite : [[IA 04 Theorie de l apprentissage]].

## 1. Régression logistique

$y\in\{0,1\}$, $p(y=1|x)=\sigma(\theta^\top x)$, perte $=$ entropie croisée $=-$ log-vraisemblance ([[IA 01 Algebre et probabilites]]) :
$$\mathcal L(\theta)=\frac1n\sum_i\big[\ln(1+e^{z_i})-y_iz_i\big]+\frac\lambda2\|\theta\|^2,\quad z_i=\theta^\top x_i .$$

> [!note] Gradient, hessienne, lissité
> $\nabla\mathcal L=\frac1nX^\top(p-y)+\lambda\theta$, $\nabla^2\mathcal L=\frac1nX^\top SX+\lambda I\succeq\lambda I$ avec $S=\mathrm{diag}(p_i(1-p_i))\preceq\frac14I$. Donc convexe, $\lambda$-fortement convexe, $L$-lisse avec $L=\frac{\lambda_{\max}(X^\top X)}{4n}+\lambda$, **atteint en $\theta=0$**.

Vérifié (aléatoire, $n=60,d=6$) : gradient $3{,}8\cdot10^{-10}$, hessienne $2{,}9\cdot10^{-11}$, $L$ atteint à $10^{-12}$ en $\theta=0$.

> [!note] Newton $=$ IRLS
> $\theta^+=\theta-H^{-1}g=(X^\top SX+n\lambda I)^{-1}X^\top Sz^*$ avec $z^*=X\theta+S^{-1}(y-p)$ : régression ridge **pondérée** recalculée à chaque pas. Preuve : $H\theta-g=\frac1nX^\top S(X\theta+S^{-1}(y-p))$, les termes en $\lambda\theta$ se compensent. Vérifié : écart $2\cdot10^{-15}$ avec le pas de Newton.

Convergence quadratique de Newton près de l'optimum (admise) : $\|\theta_{k+1}-\theta^\star\|\le\frac M{2\mu}\|\theta_k-\theta^\star\|^2$ ; coût $O(d^3)$ par pas. Auteur : gradient de $1{,}3$ à $2{,}4\cdot10^{-17}$ en 8 itérations de Newton, contre $1{,}8\cdot10^{-3}$ après 2000 itérations de gradient.

> [!note] Pas de minimiseur sur données séparables
> Si $\exists w$ : $s_iw^\top x_i>0$ ($s_i=2y_i-1$), alors pour $\lambda=0$, $\mathcal L(tw)\downarrow0$ strictement ($t\to\infty$) sans jamais l'atteindre, et $\mathcal L>0$ : pas de minimiseur. Avec $\lambda>0$ la perte est fortement convexe : minimiseur unique. Si $d\ge n$ les données sont presque sûrement séparables ($\|\theta\|$ explose, ce n'est pas un bogue du solveur). Soudry et al. 2018 (cité) : $\theta_k/\|\theta_k\|\to$ direction de marge maximale.

*Précision* : le théorème de Novikoff ne prouve que « séparable $\Rightarrow$ le perceptron converge » (réciproque triviale : s'il converge, il sépare) ; il n'est pas besoin de l'attribuer en « ssi » à Novikoff.

## 2. Génératifs : LDA, QDA, Bayes naïf

$x|y=c\sim\mathcal N(\mu_c,\Sigma_c)$ : QDA ; $\Sigma_c=\Sigma$ : LDA ; $\Sigma_c$ diagonales : Bayes naïf.

> [!note] LDA $\Rightarrow$ posterior logistique
> $p(y=1|x)=\sigma(w^\top x+b)$, $w=\Sigma^{-1}(\mu_1-\mu_0)$, $b=-\frac12(\mu_1^\top\Sigma^{-1}\mu_1-\mu_0^\top\Sigma^{-1}\mu_0)+\ln\frac{\pi_1}{\pi_0}$ (le terme $x^\top\Sigma^{-1}x$ s'annule dans le rapport). Vérifié : posterior exact (densités) contre $\sigma(w^\top x+b)$ à $3\cdot10^{-16}$ ($\pi_1=0{,}4$, dimension 3). QDA : frontière quadrique, hyperplan ssi $\Sigma_0=\Sigma_1$.

> [!note] Erreur de Bayes de deux gaussiennes
> $\Delta^2=(\mu_1-\mu_0)^\top\Sigma^{-1}(\mu_1-\mu_0)$. **A priori égaux** : erreur $\Phi(-\Delta/2)$. **A priori quelconques** (seuil $t=\ln(\pi_0/\pi_1)/\Delta$ sur la projection normalisée) :
> $$R^\star=\pi_1\Phi\big(t-\tfrac\Delta2\big)+\pi_0\Phi\big(-t-\tfrac\Delta2\big)\ \le\ \Phi(-\Delta/2).$$
> Preuve : $w^\top x\sim\mathcal N(w^\top\mu_c,\Delta^2)$ ; seuil à mi-chemin si $\pi_0=\pi_1$, à distance $\Delta/2$ écarts-types de chaque moyenne.

Vérifié ($\Delta=1{,}1497$ : $\Phi(-\Delta/2)=0{,}28270$) : à $\pi_1=0{,}5$ l'erreur de Bayes vaut $0{,}28270$, à $\pi_1=0{,}4$ elle vaut **$0{,}27093$** ; simulation 3D à $\pi_1=0{,}4$ : $0{,}24442$ contre la formule $0{,}24421$ (et $\Phi(-\Delta/2)=0{,}2539$, trop haut). En 1D $\mathcal N(\pm1,1)$, $\pi_1=0{,}4$ : $0{,}15378$ (seuil $\frac12\ln1{,}5=0{,}2027$).

> [!info]- Génératif contre discriminatif, $k$-NN, données de l'auteur (non recalculées)
> - LDA et logistique convergent vers l'erreur de Bayes ($n$ par classe de 10 à 10 000 : $0{,}300\to0{,}281$) ; sous hypothèse gaussienne LDA est plus efficace à petit $n$.
> - Ng–Jordan (2002, cité : génératif gagne à petit $n$, discriminatif à grand $n$) **non observée** sur les chiffres : softmax $>$ LDA $>$ Bayes naïf à toutes les tailles (2 à 80 images/classe) ; seule la moitié « asymptote plus basse du Bayes naïf » ($\approx0{,}90$ contre $0{,}944$ LDA, $0{,}958$ softmax) est confirmée ; hypothèses d'explication non testées.
> - Convention : scikit-learn estime les covariances avec diviseur $n$ (MLE) ; diviseur $n-1$ change les probabilités (pas les prédictions) de $\approx1\%$.

## 3. $k$ plus proches voisins et malédiction de la dimension

> [!note] Cover–Hart (binaire)
> $\eta(x)=p(y=1|x)$, $R^\star=\mathbb E\min(\eta,1-\eta)$. Asymptotiquement l'erreur du 1-NN est $\mathbb E[2\eta(1-\eta)]$ et $R^\star\le\mathbb E[2\eta(1-\eta)]\le2R^\star(1-R^\star)\le2R^\star$.
> Preuve (convergence du plus proche voisin admise) : l'étiquette du voisin est un tirage indépendant de loi $\mathrm{Bern}(\eta)$ ; $\Pr(y\ne y')=2\eta(1-\eta)=2r(1-r)$ avec $r=\min(\eta,1-\eta)$ ; $\mathbb E[2r(1-r)]=2R^\star-2\mathbb Er^2\le2R^\star-2R^{\star2}$ (Jensen) ; minoration car $2(1-r)\ge1$. Égalité à droite si $\eta$ est constant.

Vérifié ($\mathcal N(\pm1,1)$, $\eta=\sigma(2x)$) : $\mathbb E[2\eta(1-\eta)]=0{,}22480$ par quadrature, borne $2R^\star(1-R^\star)=0{,}26697$, $R^\star=\Phi(-1)=0{,}15866$. $k$-NN avec $k/n\to0$, $k\to\infty$ tend vers $R^\star$ (Stone, admis).
Distances en grande dimension (auteur) : $(D_{\max}-D_{\min})/D_{\min}$ vaut $107{,}6$ ($d=2$) $\to0{,}117$ ($d=1000$). Pourtant 3-NN atteint $0{,}9889$ sur les chiffres : ils vivent près d'un sous-espace de dimension $\approx21$ ([[IA 01 Algebre et probabilites]]).

## 4. Mesurer : AUC, scores propres

> [!note] L'AUC est une probabilité
> $\mathrm{AUC}=\Pr(s^+>s^-)+\frac12\Pr(s^+=s^-)$ ($s^\pm$ indépendants) ; invariante par toute transformation strictement croissante du score, pas la précision à seuil fixe. Scores $\mathcal N(\Delta,1)$ contre $\mathcal N(0,1)$ : $\mathrm{AUC}=\Phi(\Delta/\sqrt2)$ ($0{,}7602$ pour $\Delta=1$ : recalculé).

Perte **propre** : $\mathbb E_y\ell(p,y)$ minimale en $p=\eta$. Brier : $\mathbb E(y-p)^2=(p-\eta)^2+\eta(1-\eta)$ ; entropie croisée : $H(\eta)+\mathrm{KL}(\eta\|p)$. L'erreur absolue $\eta(1-p)+(1-\eta)p$ est affine en $p$ : non propre. Décomposition de Brier (calibré à valeurs $\bar p_g$) : $\sum_gw_g\bar p_g(1-\bar p_g)$ ; en général fiabilité $-$ résolution $+$ incertitude, incertitude $=\bar y(1-\bar y)$.
Logistique avec constante non pénalisée à l'optimum : $\frac1n\sum(p_i-y_i)=0$ (probabilité moyenne $=$ fréquence), d'où sa bonne calibration ; le Bayes naïf classe bien (AUC $0{,}943$) mais calibre mal (Brier $0{,}141$ contre $0{,}036$, chiffres de l'auteur).
Comparaisons de classifieurs sur 450 images : **test exact de McNemar** apparié (plus puissant que des intervalles de Wilson qui se recouvrent) ; exemples recalculés : $(b,c)=(1,11)\Rightarrow p=0{,}00635$ ; $(12,1)\Rightarrow0{,}00342$ ; $(8,0)\Rightarrow0{,}0078$ ; $(0,2)\Rightarrow0{,}5$ ; $(61,3)\Rightarrow4{,}7\cdot10^{-15}$.

## 5. SVM et noyaux

$f(x)=w^\top x+b$, $y_i\in\{\pm1\}$. Distance à l'hyperplan $|w^\top x+b|/\|w\|$ ; avec $\min_iy_if(x_i)=1$ la marge totale est $2/\|w\|$. Marge souple (équivalente à la perte charnière $\ell_2$-régularisée) :
$$\min_{w,b,\xi}\ \tfrac12\|w\|^2+C\sum\xi_i\quad\text{s.c.}\quad y_i(w^\top x_i+b)\ge1-\xi_i,\ \xi_i\ge0 .$$

> [!note] Dual et KKT
> $$\max_\alpha\ \sum\alpha_i-\tfrac12\sum_{ij}\alpha_i\alpha_jy_iy_jk(x_i,x_j)\quad\text{s.c.}\quad\sum\alpha_iy_i=0,\ 0\le\alpha_i\le C .$$
> Dualité forte, $w=\sum\alpha_iy_ix_i$, et avec $m_i=y_if(x_i)$ : $\alpha_i=0\Rightarrow m_i\ge1$ ; $0<\alpha_i<C\Rightarrow m_i=1$ ; $\alpha_i=C\Rightarrow m_i\le1$.

> [!success]- Preuve du dual
> $\mathcal L=\frac12\|w\|^2+C\sum\xi_i-\sum\alpha_i[y_i(w^\top x_i+b)-1+\xi_i]-\sum\mu_i\xi_i$ ; $\partial_w:w=\sum\alpha_iy_ix_i$ ; $\partial_b:\sum\alpha_iy_i=0$ ; $\partial_{\xi_i}:\alpha_i+\mu_i=C$. En reportant, $\xi$ et $b$ disparaissent. KKT : $\alpha_i<C\Rightarrow\mu_i>0\Rightarrow\xi_i=0$ ; si de plus $\alpha_i>0$, $m_i=1$ ; $\alpha_i=C$ autorise $\xi_i>0$ donc $m_i=1-\xi_i\le1$.

> [!note] Borne leave-one-out
> $\mathrm{err}_{LOO}\le n_{SV}/n$ : retirer un point d'$\alpha_i=0$ laisse $\alpha$ optimal pour le problème réduit (KKT des autres points inchangés), donc le classifieur est le même et classe $x_i$ correctement ($m_i\ge1$).

Vérifié (deux nuages gaussiens, $n=120$, $C=1$, noyau linéaire, solveur SMO de la source) : écart de dualité $1{,}9\cdot10^{-7}$ (tolérance du solveur $10^{-6}$), $\sum\alpha_iy_i=0$ exactement, marges : $\alpha=0\Rightarrow m\ge1{,}0064$, points libres $|m-1|\le2{,}8\cdot10^{-7}$, $\alpha=C\Rightarrow m\le0{,}914$ ; $w,b$ égaux à `SVC` à $10^{-7}$ ; 120 réajustements : erreur LOO $0{,}0917\le n_{SV}/n=0{,}217$ et **aucune erreur sur un point non vecteur support**. SVM un-contre-un (rbf et linéaire) : prédictions identiques à `SVC`, même nombre de vecteurs supports.

> [!info]- SMO (Platt, sélection de LIBSVM)
> Optimise deux $\alpha$ à la fois (formule fermée, écrêtage dans $[0,C]$) ; second point maximisant $b_{ij}^2/a_{ij}$ avec $a_{ij}=K_{ii}+K_{jj}-2K_{ij}=\|\varphi(x_i)-\varphi(x_j)\|^2$, **indépendant des étiquettes**. Le piège de l'auteur : deux erreurs de signe ($-2y_iy_jK_{ij}$ au lieu de $-2K_{ij}$ ; $+2K_{ij}$ au lieu de $-2K_{ij}$ pour $y_i\ne y_j$) étaient masquées par un noyau RBF (valeurs $>0$) et ne se voyaient qu'avec un noyau linéaire sur classes qui se recouvrent (écart de dualité 381). Leçon : un test qui n'a jamais échoué ne prouve rien ; réintroduire le bogue pour vérifier que le test le détecte. Le code final suit bien $a_{ij}=K_{ii}+K_{jj}-2K_{ij}$.

**Noyaux.** $k$ symétrique à Gram $\succeq0$ $\Leftrightarrow$ $k(x,z)=\langle\varphi(x),\varphi(z)\rangle$ (Moore–Aronszajn, admis). Sommes, produits (Schur, admis), $e^{k}$ de noyaux sont des noyaux ; $e^{-\gamma\|x-z\|^2}=e^{-\gamma\|x\|^2}e^{-\gamma\|z\|^2}e^{2\gamma x^\top z}$ (série à coefficients positifs). Vérifié : $(1+x^\top z)^2=\langle\varphi(x),\varphi(z)\rangle$ avec $\varphi(x)=(1,\sqrt2x_1,\sqrt2x_2,x_1^2,x_2^2,\sqrt2x_1x_2)$ (écart nul) ; dimension 10 pour $x\in\mathbb R^3$ ; Gram gaussienne de 40 points distincts : $\lambda_{\min}=1{,}6\cdot10^{-5}>0$ (donc rang plein : $\varphi$ envoie des points distincts sur des vecteurs indépendants, tout étiquetage est séparable dans l'espace de caractéristiques ; seule la régularisation empêche la mémorisation). Cadre fonctionnel : espaces de Hilbert à noyau reproduisant, voir [[Livre F2 Hilbert distributions et Sobolev]].

> [!note] Représentation et ridge à noyau
> Minimiseur de $\sum\ell(y_i,f(x_i))+\Omega(\|f\|_{\mathcal H})$ ($\Omega$ strictement croissante) : $f=\sum\alpha_ik(x_i,\cdot)$ (décomposer $f=f_\parallel+f_\perp$ ; $f(x_i)=f_\parallel(x_i)$ par reproduction, $\|f\|\ge\|f_\parallel\|$). Ridge à noyau : $\alpha=(K+\lambda I)^{-1}y$, **exactement** la ridge dans l'espace des caractéristiques (vérifié : $\theta=\Phi^\top\alpha$ à $2\cdot10^{-14}$), et lisseur linéaire $K(K+\lambda I)^{-1}$ donc LOO fermé ([[IA 02 Optimisation et regression]]). Avec noyau linéaire : $X^\top(XX^\top+\lambda I)^{-1}=(X^\top X+\lambda I)^{-1}X^\top$.

$\gamma$ règle la portée (grand $\gamma$ : $K\to I$, le classifieur tend vers la constante $\mathrm{sign}(b)$ sur un point nouveau), $C$ la dureté. Chiffres (auteur) : SVM gaussienne $(\gamma,C)=(0{,}3;3)$, test $0{,}9889$ (5 erreurs), 51 % de vecteurs supports ; ridge à noyau $0{,}9933$ ; **frontières non linéaires : 93 % (ridge linéaire) $\to$ 99 % avec le même système linéaire**. Écart avec la softmax $0{,}9644$ significatif ($p=0{,}0034$) mais SVM, QDA ($0{,}9867$) et 3-NN indiscernables.

## 6. Arbres, forêts, boosting

**CART.** Baisse d'impureté $\Delta=W\,I(\text{parent})-W_GI(G)-W_DI(D)$ ; Gini $I=1-\sum p_k^2=\Pr(X\ne X')$.

> [!note] Une coupure ne peut pas augmenter l'impureté ; seuls les milieux comptent
> $I$ concave $\Rightarrow\Delta\ge0$ (parent $=$ combinaison convexe des fils, Jensen). Pour une variable fixée, $\Delta$ ne dépend du seuil que par la partition induite : essayer les milieux de valeurs consécutives distinctes ($\le n-1$ candidats).

Gini contre erreur de classement, nœud $(400,400)$, coupures $\{(300,100),(100,300)\}$ et $\{(200,400),(200,0)\}$ : baisse d'erreur $200$ dans les deux cas ; baisse de Gini $100$ contre $133{,}3$ (recalculé). Arbre complet sur les chiffres : $100\%$ train, $\approx84\%$ test (faible biais, forte variance). Trouver l'arbre optimal est NP-difficile (cité).

> [!note] Variance du bagging
> $f_b$ de variance $\sigma^2$, corrélation $\rho$ : $\mathrm{Var}\big(\frac1B\sum f_b\big)=\rho\sigma^2+\frac{1-\rho}B\sigma^2$ ; biais inchangé ; plancher $\rho\sigma^2$. Forêt aléatoire : $m$ variables tirées par nœud $\Rightarrow$ $\rho$ plus petit. Exemple $\sigma^2=1,\rho=\frac12$ : $B=1,10,100,1000\to1{,}000;0{,}550;0{,}505;0{,}5005$ (recalculé).

OOB : $\Pr(\text{absent d'un bootstrap})=(1-\frac1n)^n\to e^{-1}$ ($0{,}3487$ pour $n=10$, $0{,}3660$ pour $100$, $0{,}3677$ pour $1347$ : recalculé) ; l'erreur OOB estime la généralisation sans jeu de test (légèrement pessimiste : chaque exemple n'est prédit que par $\approx B/e$ arbres). Auteur : forêt de 200 arbres $0{,}9711$ (13 erreurs, OOB $0{,}9740$) ; SVM gaussienne meilleure ($p=0{,}0078$) : les coupures par axes de pixels conviennent mal aux images ; plateau $m\in[4,16]$ ($\sqrt d=8$), effondrement à $m=1$, baisse à $m=64$ (bagging pur).

> [!note] AdaBoost
> $\alpha_t=\frac12\ln\frac{1-\varepsilon_t}{\varepsilon_t}$ ($\varepsilon_t<\frac12$ pour $\alpha_t>0$) minimise $Z_t(\alpha)=(1-\varepsilon_t)e^{-\alpha}+\varepsilon_te^\alpha$, de valeur $2\sqrt{\varepsilon_t(1-\varepsilon_t)}=\sqrt{1-4\gamma_t^2}$, $\gamma_t=\frac12-\varepsilon_t$. Erreur d'apprentissage $\le\prod Z_t\le e^{-2\sum\gamma_t^2}$ (car $D_{T+1}(i)=\frac{e^{-y_iF(x_i)}}{n\prod Z_t}$ et $\mathbb 1[yF\le0]\le e^{-yF}$). C'est une descente de coordonnées sur $\sum e^{-y_iF(x_i)}$. Avec $\gamma_t\ge0{,}1$ : zéro erreur dès $T>\frac{\ln n}{2\gamma^2}$, soit $361$ tours pour $n=1347$ (recalculé $360{,}3$).

Vérifié : $Z_t=2\sqrt{\varepsilon(1-\varepsilon)}=\sqrt{1-4\gamma^2}=0{,}8$ pour $\varepsilon=0{,}2$.

> [!note] Gradient boosting (perte quadratique)
> $h$ arbre de régression ajusté au résidu $r=y-F$ : $h$ est la projection orthogonale de $r$ sur les fonctions constantes par feuille, donc $\langle r,h\rangle=\|h\|^2$ et
> $$\|r-\nu h\|^2=\|r\|^2-\nu(2-\nu)\|h\|^2 .$$
> La perte décroît **strictement** pour $\nu\in\,]0,2[$ (si $h\ne0$), est **inchangée** en $\nu=2$, **augmente** pour $\nu>2$ ; baisse maximale en $\nu=1$.

Vérifié (résidu aléatoire, 4 feuilles) : formule exacte à $10^{-14}$ pour $\nu=0{,}5;1;2;2{,}5$, avec $\|r-2h\|^2=\|r\|^2$ exactement. Logistique : gradient négatif $y-p$, valeur de feuille par pas de Newton $\sum g/\sum p(1-p)$. Sur petites données (diabète, auteur) un modèle linéaire bat le boosting (MSE test $3077$ contre $3557$ à $\nu=0{,}1$) : petit taux d'apprentissage et arrêt précoce indispensables.

> [!example]- Exercices — pistes
> - Logistique : $\mathbb E[2\eta(1-\eta)]$ pour $\eta\equiv\eta_0<\frac12$ : $R^\star=\eta_0$, borne de Cover–Hart atteinte.
> - AUC invariante par $g$ croissante ; exemple de l'auteur : AUC $0{,}7653$ des deux côtés, précision à seuil $0{,}5$ de $0{,}690$ à $0{,}633$ après $s\mapsto e^{3s}$.
> - SVM : $\frac12\|w\|^2$ strictement convexe $\Rightarrow$ $w$ unique ; $b$ unique si un vecteur support dans chaque classe (marge souple sans point libre : intervalle, le code prend le milieu). $k_1-k_2$ non noyau : $k_2=2k_1$.
> - Importance des variables par impureté : Spearman $0{,}956$ avec l'information mutuelle (auteur) ; biais connu en faveur des variables à nombreuses modalités (cité).

## Voir aussi

- [[IA 01 Algebre et probabilites]] (Bayes, KL, MLE), [[IA 02 Optimisation et regression]] (Newton, ridge, LOO), [[IA 04 Theorie de l apprentissage]] (VC, Rademacher, mémorisation du bruit par $k$-NN/SVM/arbre)
- [[Livre F2 Hilbert distributions et Sobolev]] (RKHS), [[Livre PNP1 Calculabilite P NP et reductions]] (NP-difficulté de l'arbre optimal), [[Maths 01 Algebre lineaire et Hilbert]]

> [!warning]- Erreurs corrigées dans les sources
> 1. **Chapitre 5, LDA : a priori et erreur de Bayes.** La source écrit « (3 dimensions, covariance aléatoire, $\pi_1=0{,}4$) … l'erreur de Bayes théorique $\Phi(-\Delta/2)$ vaut $0{,}28270$ ». Or $\Phi(-\Delta/2)$ n'est l'erreur de Bayes que pour des a priori **égaux** ; pour $\pi_1=0{,}4$ elle vaut $0{,}27093$ (formule $\pi_1\Phi(t-\Delta/2)+\pi_0\Phi(-t-\Delta/2)$, vérifiée par simulation). Dans le code source, $\pi_1=0{,}4$ ne sert qu'au test du posterior ; l'expérience d'erreur utilise des classes équilibrées ($0{,}5$), ce que le texte ne précise pas. Version correcte : posterior testé à $\pi_1=0{,}4$ ; erreurs (Bayes, LDA, logistique) mesurées à $\pi=0{,}5$, où $0{,}28270$ est exact.
> 2. **Chapitre 7, gradient boosting : plage de $\nu$.** « La perte décroît pour tout $\nu\in\,]0,2]$ (strictement si $h\ne0$) » est faux en $\nu=2$ : la variation vaut $-\nu(2-\nu)\|h\|^2=0$. Correct : décroissance stricte pour $\nu\in\,]0,2[$, stationnarité en $\nu=2$ (vérifié numériquement), hausse au-delà. L'exercice TD7.6 (« peut augmenter si $\nu>2$ ») est correct.
> 3. **Perceptron** : Novikoff ne donne que « séparable $\Rightarrow$ convergence » (la source écrit « si et seulement si »).
> 4. **AdaBoost** : la source n'énonce pas la condition $\varepsilon_t\in\,]0,\frac12[$ nécessaire pour $\alpha_t>0$ et pour $Z_t<1$ ; ajoutée.
> 5. **Bornes de lissité du softmax** : voir [[IA 02 Optimisation et regression]] (constante $\frac12$ serrée seulement pour 2 classes).
> 6. Lacunes de la source : le « minimum $-1{,}8\cdot10^{-15}$ » de baisse d'impureté est un résidu d'arrondi, pas une violation (l'auteur le dit) ; la comparaison forêt/SVM, les tableaux $m$, Ng–Jordan, diabète sont des chiffres de l'auteur **non recalculés** ici.
