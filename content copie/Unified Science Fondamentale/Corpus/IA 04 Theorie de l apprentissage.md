---
title: IA 04 Theorie de l apprentissage
tags: [ia, theorie-de-l-apprentissage, vc, cover, rademacher, double-descente, no-free-lunch]
---

# IA 04 — Théorie de l'apprentissage statistique

> [!abstract] En bref
> Pourquoi un modèle appris sur $n$ exemples généralise : **borne uniforme** pour une classe finie (Hoeffding + union), **dimension VC** et théorème de **Cover** (comptage exact des dichotomies), **complexité de Rademacher** (classes à norme bornée), puis les limites : mémorisation du bruit, **pas de repas gratuit**, **double descente** (risque exact des moindres carrés de norme minimale).
> Tout est recalculé (Cover, Sauer, Vapnik, borne finie, risque de norme minimale par simulation, $p^\star$). Prérequis : [[IA 01 Algebre et probabilites]] (Hoeffding), [[IA 02 Optimisation et regression]] (ridge), [[IA 03 Classification SVM et arbres]] (modèles testés).

## 1. Risque, ERM, écart uniforme

$R(h)=\Pr(h(x)\ne y)$, $\hat R(h)=\frac1n\sum\mathbb 1[h(x_i)\ne y_i]$, ERM : $\hat h\in\arg\min_{\mathcal H}\hat R$. Excès de risque $=$ estimation $+$ approximation :
$$R(\hat h)-R^\star=\underbrace{R(\hat h)-R(h^\star_{\mathcal H})}_{\text{estimation}}+\underbrace{R(h^\star_{\mathcal H})-R^\star}_{\text{approximation}} .$$

> [!note] ERM et écart uniforme
> $R(\hat h)-R(h^\star_{\mathcal H})\le2\sup_{h\in\mathcal H}|\hat R(h)-R(h)|$.
> Preuve : décomposer en trois crochets ; celui du milieu $\hat R(\hat h)-\hat R(h^\star)\le0$ ; les deux autres $\le\sup|\hat R-R|$.

## 2. Classe finie

> [!note] Borne uniforme
> $|\mathcal H|<\infty$ : avec probabilité $\ge1-\delta$, **simultanément** pour tout $h$ : $|\hat R(h)-R(h)|\le\sqrt{\dfrac{\ln(2|\mathcal H|/\delta)}{2n}}$.
> Preuve : Hoeffding pour chaque $h$ ([[IA 01 Algebre et probabilites]]), union sur $|\mathcal H|$ hypothèses, $2|\mathcal H|e^{-2nt^2}=\delta$.

Recalculé pour $|\mathcal H|=512$, $\delta=0{,}05$ : $n=25,50,100,200,500\to0{,}4456;\ 0{,}3151;\ 0{,}2228;\ 0{,}1575;\ 0{,}0996$. Pour $\sup\le0{,}05$ : $n\ge\ln(20480)/0{,}005=1985{,}4$, soit **1986** ; diviser l'écart par 2 coûte $4\times$ plus d'exemples ($1/\sqrt n$).
Auteur (non recalculé) : sur 512 stumps de chiffres, la borne n'est jamais violée ; le quantile 95 % de $\sup|\hat R-R|$ est $1{,}3$ à $1{,}4$ fois sous la borne (serrée), mais la borne sur l'**excès de risque** ($2\times$) est $\approx45$ fois trop pessimiste ($0{,}0141$ mesuré contre $0{,}63$ à $n=50$). Le meilleur stump vaut le classifieur constant « jamais 8 » ($0{,}0968$) : erreur d'approximation énorme.

> [!question]- Piste de l'auteur : le prix de la sélection
> Avec des étiquettes de pur bruit, le meilleur $\hat R$ parmi 512 hypothèses vaut $0{,}2388$ à $n=25$ (alors que tous les $R(h)\approx0{,}5$) : minimum de nombreux tirages. Ordre de grandeur $0{,}5-\sqrt{\ln m/(2n)}$ ($0{,}147$ à $n=25$, recalculé), qui reste sous le résultat mesuré. À lire comme une échelle en $\sqrt{\ln m/n}$ et non comme une borne rigoureuse (avec $\delta=1$ implicite). Même fuite que la sélection de pixels de [[IA 01 Algebre et probabilites]] : ce qui est choisi sur l'échantillon doit être évalué ailleurs.

## 3. Classes infinies : VC et Cover

Fonction de croissance $\Pi_{\mathcal H}(n)=\max_{x_{1..n}}|\{(h(x_1),\dots,h(x_n))\}|$ ; la classe **pulvérise** $n$ points si $\Pi=2^n$ ; dimension VC $=$ plus grand $n$ pulvérisable.

> [!note] Cover (1965)
> $n$ points en position générale de $\mathbb R^D$ : nombre de dichotomies par hyperplans **homogènes** $C(n,D)=2\sum_{i=0}^{D-1}\binom{n-1}i$ ; hyperplans affines de $\mathbb R^d$ : $D=d+1$. Récurrence $C(n+1,D)=C(n,D)+C(n,D-1)$. Pour $D=3$ : $C(n,3)=n^2-n+2$ ; demi-plans du plan : VC $=3$. Pour $n=2D$ : fraction séparable $=\frac12$ **exactement**.

> [!success]- Preuves
> *Récurrence.* Une dichotomie des $n$ premiers points se prolonge de deux façons en $x_{n+1}$ si elle est réalisable par un hyperplan passant par $x_{n+1}$ (qu'on incline des deux côtés), d'une seule sinon ; celles du premier type correspondent aux dichotomies de la projection en dimension $D-1$ : $C(n,D-1)$.
> *Fraction $\frac12$.* $\sum_{i<D}\binom{2D-1}i$ est la moitié de $2^{2D-1}$ par symétrie $\binom{2D-1}i=\binom{2D-1}{2D-1-i}$, d'où $C(2D,D)=2^{2D-1}=\frac12\cdot2^{2D}$.
> *Droite* ($D=2$) : étiquetages $(-\dots-+\dots+)$ ($n+1$ coupures) et leurs opposés, « tout $\pm$ » comptés deux fois : $2(n+1)-2=2n=C(n,2)$. *Plan* : 3 points non alignés, $2$ constants $+\ 3\times2=6$ « un point contre deux » $=8=C(3,3)$.

Vérifié : $C(n,3)=2,4,8,14,22,32,44,58$ pour $n=1..8$ $=n^2-n+2$ ; $C(2D,D)/2^{2D}=0{,}5$ pour $D=3,10,30,62$. Sauer–Shelah $\Pi(n)\le\sum_{i\le d}\binom ni$ (admis) : $93$ pour $d=3,n=8$ (recalculé), contre $58$ réels : valide, non serrée.
**Transition sur les chiffres** ($D=62$) : fraction de Cover (recalculée) $1{,}000$ ($n\le D$) ; $0{,}910$ ($n=110$) ; $0{,}500$ ($n=124$) ; $0{,}087$ ($n=140$) ; $0{,}0021$ ($n=160$). Auteur (non recalculé) : sur de vraies images (étiquettes aléatoires, séparabilité par programmation linéaire) l'effondrement est **plus précoce** ($0{,}40$ à $n=110$, $0{,}10$ à $n=124$) : images pas en position générale ; hypothèse $D_{\mathrm{eff}}\approx52$ non testée.

**Borne de Vapnik** (citée) : $R\le\hat R+\sqrt{\frac{d(\ln(2n/d)+1)+\ln(4/\delta)}n}$. Pour $d=62$, $n=1347$, $\delta=0{,}05$ : $0{,}4721$ (recalculé) contre un écart réel de $0{,}035$ ($0{,}9992-0{,}9644$, auteur) : **13,5 fois trop large** — valide mais vide. (Le $d=62$ est la VC des séparateurs affines binaires ; la softmax à 10 classes n'a pas exactement cette VC : la comparaison est un ordre de grandeur.)

## 4. Complexité de Rademacher

$\widehat{\mathfrak R}_S(\mathcal F)=\mathbb E_\sigma\sup_{f}\frac1n\sum\sigma_if(x_i)$ (signes uniformes). Avec probabilité $1-\delta$, pour $f\in[0,1]$ : $\sup_f(\mathbb Ef-\frac1n\sum f(x_i))\le2\mathfrak R_n(\mathcal F)+\sqrt{\ln(1/\delta)/(2n)}$ (symétrisation + McDiarmid, admis).

> [!note] Classe linéaire à norme bornée
> $\mathcal F=\{x\mapsto w^\top x:\|w\|\le B\}$ : $\widehat{\mathfrak R}_S=\frac Bn\,\mathbb E\|\sum_i\sigma_ix_i\|\le\frac Bn\sqrt{\sum_i\|x_i\|^2}\le\frac{BR}{\sqrt n}$.
> Preuve : $\sup_{\|w\|\le B}w^\top v=B\|v\|$ (Cauchy–Schwarz, égalité **exacte** en $w=Bv/\|v\|$) ; Jensen pour la majoration, $\mathbb E\sigma_i\sigma_j=\delta_{ij}$.

La capacité est contrôlée par la **norme** : la ridge ([[IA 02 Optimisation et regression]]) réduit $B$. Auteur : de $\lambda=10^{-6}$ à $100$, $\|W\|_F$ passe de $18{,}6$ à $1{,}13$ et l'écart train–test décroît de $0{,}0199$ à $0{,}0125$ ; le test passe par un maximum ($0{,}9378$ à $\lambda=10$). Rapport estimation/borne $\approx0{,}92$, $\sqrt n\times$ estimation $\approx3{,}5$ constant (auteur ; mécanisme $1/\sqrt n$ confirmé par la preuve).

## 5. Quand la capacité ne suffit pas

> [!note] Pas de repas gratuit (version finie)
> $\mathcal X$ fini de taille $N$, $f$ uniforme parmi les $2^N$ étiquetages : tout algorithme entraîné sur $m<N$ points a une erreur espérée **exactement $\frac12$** hors échantillon (les étiquettes non vues sont indépendantes de l'échantillon et uniformes). Un biais inductif (lissité, parcimonie, invariances) est nécessaire.

Auteur ($N=200$, 50 vus) : $0{,}5007\pm0{,}0009$. **Test de randomisation** (Zhang et al. 2017, cité) sur 450 images : 1-NN, arbre complet, SVM gaussienne ($C=1000$), forêt ajustent des étiquettes **aléatoires** à $100\%$ (Rademacher $\approx1$ pour une classe $\pm1$ qui pulvérise l'échantillon) mais 1-NN et SVM généralisent à $0{,}982$ en vraies étiquettes ; la ridge linéaire ($D=62<n=450$) plafonne à $0{,}669$ sur le bruit (Cover). Une borne uniforme sur la **classe entière** n'explique donc pas la généralisation : il faut l'algorithme et la structure des données. Question ouverte.

## 6. Double descente

> [!note] Moindres carrés de norme minimale (design gaussien)
> $y=X\theta+\varepsilon$, lignes de $X$ $\sim\mathcal N(0,I_p)$, $\varepsilon\sim\mathcal N(0,\sigma^2I_n)$, $\|\theta\|^2=\tau^2$, $\hat\theta=X^+y$. Le risque excédentaire $\mathbb E\|\hat\theta-\theta\|^2$ (identité $\Leftrightarrow$ erreur de prédiction **moins le bruit $\sigma^2$**) vaut
> $$\sigma^2\frac p{n-p-1}\ (p<n-1),\qquad \tau^2\Big(1-\frac np\Big)+\sigma^2\frac n{p-n-1}\ (p>n+1),$$
> et son espérance est **infinie** pour $p\in\{n-1,n,n+1\}$.

> [!success]- Preuve
> $p<n-1$ : $\hat\theta-\theta=(X^\top X)^{-1}X^\top\varepsilon$, $\mathbb E\|\cdot\|^2=\sigma^2\mathbb E\operatorname{tr}(X^\top X)^{-1}=\sigma^2\frac p{n-p-1}$ (Wishart inverse, admis ; cf. [[GHD 08 Matrices aleatoires et Hermite]] et [[Livre RH3 Matrices aleatoires et corps finis]] pour les lois de matrices aléatoires). $p>n+1$ : $X^+X$ projecteur sur l'espace des lignes (dim $n$) ; biais $=$ composante de $\theta$ dans $\ker X$ (dim $p-n$), de carré moyen $\tau^2\frac{p-n}p$ par invariance par rotation ; variance $\sigma^2\mathbb E\operatorname{tr}(XX^\top)^{-1}=\sigma^2\frac n{p-n-1}$ ; $\varepsilon\perp X$ donc les deux s'additionnent.

Vérifié par simulation ($n=40$, $\sigma^2=0{,}25$, $\tau=1$, 600 tirages ; moyenne simulée / médiane / théorie) :

| $p$ | moyenne | médiane | théorie |
|---|---|---|---|
| 10 | 0,084 | 0,076 | 0,086 |
| 30 | 0,842 | 0,732 | 0,833 |
| 38 | 8,03 | 3,85 | 9,50 |
| 50 | 1,287 | 1,159 | 1,311 |
| 60 | 0,847 | 0,807 | 0,860 |
| 200 | 0,861 | 0,863 | 0,863 |

Près du pic la moyenne est instable (variance $\propto1/\sigma_{\min}^2$, queue lourde) : **rapporter médiane et maximum** ; à $p=38$ l'écart moyenne/théorie ($15\%$) est un artefact de queue, pas une réfutation.
**Optimum $p^\star$** : $r(p)=\tau^2(1-\frac np)+\sigma^2\frac n{p-n-1}$, $r'=0\iff\frac{p-n-1}p=\frac\sigma\tau$, donc $p^\star=\frac{n+1}{1-\sigma/\tau}$ si $\sigma<\tau$ (minimum, $r\to\tau^2$ ensuite) ; si $\sigma\ge\tau$, $r$ décroît strictement vers $\tau^2$. Pour $n=40,\sigma=0{,}5,\tau=1$ : $p^\star=82$, $r(82)=0{,}7561$ (recalculé). Dans ce modèle isotrope le risque **remonte** vers $\tau^2$ au-delà de $p^\star$ : le sur-paramétrage n'aide pas indéfiniment.

> [!info]- Double descente sur les chiffres (auteur, non recalculé)
> Caractéristiques ReLU aléatoires $\phi(x)=\max(0,Wx)$, $n=300$, sortie apprise par moindres carrés un-parmi-dix. Norme minimale : MSE médiane $0{,}041$ ($p=100$) $\to1{,}48$ ($p=300$, précision test $0{,}520$) $\to0{,}0163$ ($p=4000$, précision $0{,}947$), mieux que la zone classique ; ridge à $\lambda$ choisi par LOO : **aucun pic**, MSE médiane strictement décroissante ($0{,}072\to0{,}016$), précision $0{,}949$. Le pic est l'effet d'une interpolation **sans** régularisation au pire endroit ; à $p$ très grand, norme minimale $\approx$ ridge (régularisation implicite). Réserves de l'auteur : rang numérique de $\Phi$ inférieur à $p$ (ReLU nulles sur les images), design non gaussien isotrope.

## 7. Bilan

La théorie donne : lois d'échelle fiables ($1/\sqrt n$, $\ln|\mathcal H|$), vocabulaire (capacité, norme, biais inductif), résultats exacts en cas simples (Cover, double descente). Elle ne donne pas de bornes numériquement utiles pour les modèles réels (Vapnik $13{,}5\times$ trop large) ni d'explication complète de la généralisation avec mémorisation du bruit. En pratique : jeu de test ou validation croisée ([[IA 02 Optimisation et regression]]).

> [!example]- Exercices (TD8) — pistes
> 1. $n\ge1986$ (ci-dessus). 2. $C(2D,D)/2^{2D}=\frac12$ (vérifié $D=3,10,30,62$). 4. NFL : la prédiction sur un point non vu est fausse avec probabilité exactement $\frac12$. 5. À $n=40$ : $p=40$, norme minimale médiane $14{,}4$ (moyenne $3158$) ; ridge $\lambda=p\sigma^2/\tau^2$ : médiane $0{,}374$ (auteur). 6. Égalité exacte de Rademacher linéaire par Cauchy–Schwarz. 8. $p^\star=\frac{n+1}{1-\sigma/\tau}=82$ (vérifié).

## Voir aussi

- [[IA 01 Algebre et probabilites]], [[IA 02 Optimisation et regression]], [[IA 03 Classification SVM et arbres]]
- [[Livre F6 Probabilites et calcul]] (concentration, symétrisation), [[Livre PNP1 Calculabilite P NP et reductions]] (limites algorithmiques), [[Maths 01 Algebre lineaire et Hilbert]] (pseudo-inverse, projecteurs)

> [!warning]- Erreurs corrigées dans les sources
> Aucune erreur de calcul détectée : tous les énoncés exacts (borne finie, Cover, $C(2D,D)/2^{2D}$, Sauer, Vapnik, risque de norme minimale, $p^\star$) sont confirmés. Précisions :
> 1. **« Risque $=$ erreur de prédiction »** (double descente) : c'est l'erreur de prédiction **excédentaire** (hors bruit $\sigma^2$ de la nouvelle observation) ; l'erreur totale est $\sigma^2+$ ce risque.
> 2. **Espérance infinie** : elle l'est pour $p\in\{n-1,n,n+1\}$ (dénominateurs nuls des deux formules), pas seulement « au voisinage de $p=n$ » ; les formules valent pour $p<n-1$ et $p>n+1$.
> 3. **Borne de Vapnik / softmax** : $d=62$ est la VC des séparateurs binaires affines ; appliquée à la softmax à 10 classes c'est un ordre de grandeur (rapport $13{,}5$, que la source arrondit à 14).
> 4. **Prix de la sélection** : $0{,}5-\sqrt{\ln m/(2n)}$ n'est pas une borne rigoureuse (union avec $\delta=1$) ; la source le présente avec raison comme un ordre de grandeur.
> 5. **Rademacher $\approx1$ de la mémorisation** : vaut pour une classe $\{\pm1\}$ qui pulvérise l'échantillon ($\frac12$ si les valeurs sont dans $\{0,1\}$).
> Non recalculé : tableaux des chiffres (stumps, Rademacher empirique, ridge, randomisation, ReLU aléatoires), transition de séparabilité sur vraies images.
