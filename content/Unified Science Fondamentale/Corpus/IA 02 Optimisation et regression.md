---
title: IA 02 Optimisation et regression
tags: [ia, optimisation, descente-de-gradient, momentum, adam, regression, ridge, lasso, biais-variance, loo]
---

# IA 02 — Optimisation et régression

> [!abstract] En bref
> **Optimisation** : lemme de descente, vitesses de la descente de gradient (convexe lisse $O(1/k)$, fortement convexe linéaire $(1-\mu/L)^k$), analyse exacte de la quadratique (pas optimal $2/(\mu+L)$, divergence $\eta>2/L$), balle lourde $\kappa\to\sqrt\kappa$, plancher du SGD, Adam.
> **Régression** : MCO, Gauss–Markov, le ridge bat MCO (biais pour variance, dérivée en $0$ strictement négative), seuillage doux du lasso + ISTA/FISTA, décomposition biais–variance, LOO en forme fermée.
> Formules clés recalculées numériquement (gradients, hessiennes, vitesses, LOO, GM, ridge). Prérequis : [[IA 01 Algebre et probabilites]]. Suite : [[IA 03 Classification SVM et arbres]].

## 1. Le problème et les hypothèses

Risque empirique régularisé $\mathcal L(\theta)=\frac1n\sum_i\ell(f_\theta(x_i),y_i)+\frac\lambda2\|\theta\|^2$. Descente : $\theta_{k+1}=\theta_k-\eta\nabla\mathcal L(\theta_k)$.

- $f$ **convexe** : $f(y)\ge f(x)+\nabla f(x)^\top(y-x)$ ; **$\mu$-fortement convexe** : $+\frac\mu2\|y-x\|^2$ ; **$L$-lisse** : $\nabla f$ $L$-lipschitzienne. Si $f\in C^2$ : $\mu I\preceq\nabla^2f\preceq LI$. Conditionnement $\kappa=L/\mu$.

> [!note] Lemme de descente
> $f$ $L$-lisse : $f(y)\le f(x)+\nabla f(x)^\top(y-x)+\frac L2\|y-x\|^2$. Pour $x^+=x-\eta\nabla f(x)$, $\eta\le1/L$ : $f(x^+)\le f(x)-\frac\eta2\|\nabla f(x)\|^2$, et $f(x)-f^\star\ge\frac1{2L}\|\nabla f(x)\|^2$.
> Preuve : $f(y)-f(x)-\nabla f(x)^\top(y-x)=\int_0^1(\nabla f(x+t(y-x))-\nabla f(x))^\top(y-x)\,dt\le\frac L2\|y-x\|^2$ ; on pose $y=x^+$, puis $-\eta+\frac{L\eta^2}2\le-\frac\eta2$.

## 2. Vitesses de la descente de gradient

| Hypothèses | Pas | Résultat |
|---|---|---|
| convexe, $L$-lisse | $\eta\le1/L$ | $f(x_k)-f^\star\le\dfrac{\|x_0-x^\star\|^2}{2\eta k}$ |
| + $\mu$-fortement convexe | $\eta=1/L$ | $\|x_k-x^\star\|^2\le(1-\mu/L)^k\|x_0-x^\star\|^2$ |
| quadratique $\frac12x^\top Hx$ | $\eta$ | $x_k=(I-\eta H)^kx_0$, $\rho(\eta)=\max_i|1-\eta\lambda_i|$ |
| id. | $\eta^\star=\frac2{\mu+L}$ | $\rho=\frac{\kappa-1}{\kappa+1}$ ; converge ssi $\eta<2/L$ |

Complexité : $O(L/\varepsilon)$ (convexe) ; $O(\kappa\ln\frac1\varepsilon)$ (fortement convexe). **$\kappa$ gouverne la difficulté** — même $\kappa$ que dans [[IA 01 Algebre et probabilites]] (conditionnement des moindres carrés).

> [!success]- Preuves
> *Cas convexe.* Avec $g_i=\nabla f(x_i)$ : $f(x_{i+1})-f^\star\le g_i^\top(x_i-x^\star)-\frac\eta2\|g_i\|^2=\frac1{2\eta}\big(\|x_i-x^\star\|^2-\|x_{i+1}-x^\star\|^2\big)$ (lemme + convexité). Somme télescopique sur $i<k$, puis $f(x_i)$ décroissante : $k(f(x_k)-f^\star)\le\frac{\|x_0-x^\star\|^2}{2\eta}$.
> *Cas fortement convexe.* $\|x_{i+1}-x^\star\|^2=\|x_i-x^\star\|^2-2\eta g_i^\top(x_i-x^\star)+\eta^2\|g_i\|^2$. Forte convexité : $g_i^\top(x_i-x^\star)\ge f(x_i)-f^\star+\frac\mu2\|x_i-x^\star\|^2$ ; lemme : $f(x_i)-f^\star\ge\frac1{2L}\|g_i\|^2$. Avec $\eta=1/L$ les termes en $\|g_i\|^2$ s'annulent : facteur $1-\mu/L$.
> *Quadratique.* $|1-\eta L|>1\iff\eta>2/L$ ; $\rho$ est minimal à l'intersection $1-\eta\mu=\eta L-1$.

> [!info]- Vérifications numériques (quadratique $\kappa=100$, 50 valeurs propres dans $[1,100]$)
> | pas | $\max|1-\eta\lambda|$ | $\|x_{400}\|$ |
> |---|---|---|
> | $1/L$ | 0,9900 | $3{,}4\cdot10^{-3}$ |
> | $2/(\mu+L)$ | 0,9802 | $3{,}8\cdot10^{-4}$ |
> | $1{,}95/L$ | 0,9805 | $7{,}2\cdot10^{-5}$ |
> | $2{,}05/L$ | **1,0500** | $3{,}4\cdot10^{8}$ (diverge) |
>
> (les $\|x_{400}\|$ dépendent du $x_0$ tiré ; les rayons spectraux sont ceux de la source.) Borne fortement convexe respectée aux 400 itérations. Le pas « optimal » l'est pour le pire $x_0$ : sur un $x_0$ donné, $1{,}95/L$ peut faire mieux.
> Itérations pour $10^{-6}$ : $\ln10^6/(-\ln\frac{99}{101})=691$. Cas convexe non fortement convexe ($A\in\mathbb R^{30\times80}$, $f=\frac12\|Ax-b\|^2$) : $f(x_k)$ reste très en dessous de $L\|x_0-x^\star\|^2/(2k)$ ($f(x_{100})=2{,}7\cdot10^{-9}$ contre une borne $0{,}71$ sur ma réalisation).

## 3. Momentum

> [!note] Balle lourde sur une quadratique
> $x_{k+1}=x_k-\eta\nabla f(x_k)+\beta(x_k-x_{k-1})$, $\eta=\frac4{(\sqrt L+\sqrt\mu)^2}$, $\beta=\big(\frac{\sqrt\kappa-1}{\sqrt\kappa+1}\big)^2$ : vitesse $\frac{\sqrt\kappa-1}{\sqrt\kappa+1}$ par itération (à un facteur polynomial près aux bords du spectre).
> Preuve : sur le vecteur propre $\lambda$, $z^2-(1+\beta-\eta\lambda)z+\beta=0$ ; discriminant $\le0\iff(1-\sqrt\beta)^2\le\eta\lambda\le(1+\sqrt\beta)^2$, qui est exactement $\eta\mu=(1-\sqrt\beta)^2$, $\eta L=(1+\sqrt\beta)^2$ ; racines complexes de module $\sqrt\beta$.

Vérifié : rayon spectral de l'itération sur tout le spectre $=0{,}81818=\frac9{11}$ ($\kappa=100$). Itérations pour atteindre $10^{-8}\|x_0\|$ (recalculées, prédiction asymptotique entre parenthèses) :

| méthode | vitesse | prédit | mesuré |
|---|---|---|---|
| GD, $2/(\mu+L)$ | 0,9802 | 921 | 831 |
| balle lourde | 0,8182 | 92 | 110 |
| Nesterov ($\eta=1/L$, $\beta=\frac{\sqrt\kappa-1}{\sqrt\kappa+1}$) | 0,9000 | 175 | 168 |

($\kappa=10^4$, gain $10^{-8}$ : $\approx92\,100$ itérations contre $921$ : rapport $\sqrt\kappa=100$.) Nesterov atteint $O(1/k^2)$ en convexe lisse, optimal (Nemirovski–Yudin, admis). *Mise en garde de la littérature, non reproduite* : la balle lourde peut diverger sur des fortement convexes non quadratiques (Lessard–Recht–Packard 2016) ; la preuve ci-dessus utilise que $H$ est constante.

## 4. SGD, RMSProp, Adam

- **SGD** : $g_B=\frac1b\sum_{i\in B}\nabla\ell_i$ sans biais, variance $\sigma^2/b$. Pour $\mathcal L$ $\mu$-fortement convexe, $\eta\le1/L$ (qualitatif, admis) : $\mathbb E\|\theta_k-\theta^\star\|^2\le(1-\eta\mu)^k\|\theta_0-\theta^\star\|^2+O(\eta\sigma^2/(\mu b))$ : **plancher de bruit** $\propto\eta/b$ ; un pas décroissant le supprime.
- **Adam** : $m_k=\beta_1m_{k-1}+(1-\beta_1)g_k$, $v_k=\beta_2v_{k-1}+(1-\beta_2)g_k^2$, pas $\eta\frac{m_k/(1-\beta_1^k)}{\sqrt{v_k/(1-\beta_2^k)}+\varepsilon}$. Au premier pas $\hat m=g$, $\hat v=g^2$, donc pas $=\eta g/(|g|+\varepsilon)\approx\eta\,\mathrm{sign}(g)$ ; vérifié sur le code de la source (gradient $(10,-10^{-3},10^5)\to$ pas $\approx\eta(1,-1,1)$). Adam est invariant par changement d'échelle coordonnée par coordonnée, à $\varepsilon$ près.
- Non convergence possible d'Adam sur des convexes (Reddi–Kale–Kumar 2018) : résultat cité, non reproduit.

> [!info]- Plancher du SGD et Rosenbrock (chiffres de l'auteur, non recalculés)
> Moindres carrés $n=2000$, $d=10$ : plancher $\mathcal L-\mathcal L^\star$ : $1{,}43\cdot10^{-1}$ ($\eta=0{,}1,b=1$), $3{,}55\cdot10^{-2}$ ($0{,}05,1$), $1{,}43\cdot10^{-2}$ ($0{,}025,1$), $2{,}7\cdot10^{-3}$ ($0{,}05,10$), $3{,}0\cdot10^{-4}$ ($0{,}05,100$). Tendance conforme ; les rapports (4,0 puis 2,5 au lieu de 2 ; 13 au lieu de 10) s'écartent de l'équivalent $\eta/b$ valable pour $\eta\to0$ (limite de stabilité $\eta<2/(d+2)$ à $b=1$, *non vérifiée*).
> Rosenbrock $(1-x)^2+100(y-x^2)^2$ : hessienne $\begin{pmatrix}2+1200x^2-400y&-400x\\-400x&200\end{pmatrix}$ (vérifiée par différences finies, écart $6\cdot10^{-6}$), $\lambda_{\max}=1506{,}4$ en $(-1{,}2;1)$ et $1001{,}6$ en $(1,1)$ (recalculés) ; la limite utile est $2/\lambda_{\max}(1,1)=2{,}0\cdot10^{-3}$, pas celle du départ.

## 5. Régression softmax et courbure locale

> [!note] Gradient et lissité (softmax)
> $\partial(-\ln\mathrm{softmax}(z)_y)/\partial z_k=p_k-\mathbb 1[k=y]$, d'où $\nabla_W\mathcal L=\frac1nX^\top(P-Y)+\lambda W$. Hessienne en logits $\mathrm{diag}(p)-pp^\top$, de forme quadratique $\mathrm{Var}_p(v)\le\frac{(\max v-\min v)^2}4\le\frac12\|v\|^2$. Donc $\mathcal L$ est $\lambda$-fortement convexe et $L$-lisse avec $L\le\frac12\lambda_{\max}(X^\top X)/n+\lambda$.

Vérifié (6 variables, 4 classes, $n=60$) : gradient analytique contre numérique à $1{,}2\cdot10^{-9}$ ; plus grande valeur propre de la hessienne en $W$ : $0{,}248$ au maximum sur 20 points aléatoires, $0{,}369$ en $W=0$, toujours sous la borne $0{,}727$. **Perte logistique binaire** : $\nabla\mathcal L=\frac1nX^\top(p-y)+\lambda\theta$, $\nabla^2\mathcal L=\frac1nX^\top SX+\lambda I$, $S=\mathrm{diag}(p_i(1-p_i))\preceq\frac14I$ : $L=\frac{\lambda_{\max}(X^\top X)}{4n}+\lambda$, **atteint en $\theta=0$** (vérifié : $0{,}36870$ des deux côtés ; gradient à $3{,}8\cdot10^{-10}$, hessienne à $2{,}9\cdot10^{-11}$).

> [!question]- Piste de l'auteur : pourquoi le meilleur pas dépasse largement $1/L$
> Sur les chiffres ($10$ classes) : $L\le5{,}738$ (pas sûr $0{,}174$, limite $2/L=0{,}35$), mais le meilleur pas de la descente simple est $\eta=10$ (57 fois $1/L$, 72 itérations pour $\mathcal L-\mathcal L^\star\le0{,}05$). Raison : $L$ est pire-cas ; la courbure **locale** $\lambda_{\max}(\nabla^2\mathcal L)$ vaut $1{,}215$ en $W_0$ et $0{,}183$ au minimum (31 fois moins), d'où un pas stable local $2/0{,}183=10{,}9$. Motive Adam/RMSProp et les plannings de pas. (Chiffres de l'auteur, non recalculés.)
> Précision de test de la softmax à 600 itérations : GD $0{,}936$, momentum/Nesterov $0{,}956$, Adam $0{,}962$, minimum exact $0{,}964$ : l'optimiseur décide de la qualité à budget fixé.

## 6. Moindres carrés, Gauss–Markov

$y=X\theta+\varepsilon$, $\mathbb E\varepsilon=0$, $\mathrm{Cov}\,\varepsilon=\sigma^2I$, $X$ de rang $p$. $\hat\theta=(X^\top X)^{-1}X^\top y$ (projection, [[IA 01 Algebre et probabilites]]).

- **(i)** $\mathbb E\hat\theta=\theta$, $\mathrm{Cov}\,\hat\theta=\sigma^2(X^\top X)^{-1}$ ; **(ii)** $\mathbb E[\mathrm{RSS}]=(n-p)\sigma^2$ car $\mathrm{RSS}=\varepsilon^\top(I-P)\varepsilon$ et $\operatorname{tr}(I-P)=n-p$ (vérifié : moyenne $20{,}01$ pour $n-p=20$).
- Gaussien : $\mathrm{RSS}/\sigma^2\sim\chi^2_{n-p}$ indépendante de $\hat\theta$ (admis) $\Rightarrow$ intervalles de Student.

> [!note] Gauss–Markov
> $\tilde\theta=Cy$ avec $CX=I$ : $\mathrm{Cov}\,\tilde\theta-\mathrm{Cov}\,\hat\theta=\sigma^2DD^\top\succeq0$, où $D=C-(X^\top X)^{-1}X^\top$.
> Preuve : $DX=0$ ; $CC^\top=(X^\top X)^{-1}+DD^\top+\underbrace{(X^\top X)^{-1}X^\top D^\top}_{=((DX)(X^\top X)^{-1})^\top=0}+\ (\text{son transposé})$.

Vérifié avec $C=(X^\top WX)^{-1}X^\top W$, $W$ aléatoire : $CX=I$ à $2\cdot10^{-15}$, $CC^\top-(X^\top X)^{-1}=DD^\top$ à $3\cdot10^{-15}$, plus petite valeur propre $>0$.
Le théorème ne parle que des **sans-biais** : un estimateur biaisé peut faire mieux.

## 7. Ridge

$\hat\theta_\lambda=\arg\min\|y-X\theta\|^2+\lambda\|\theta\|^2=(X^\top X+\lambda I)^{-1}X^\top y=V\mathrm{diag}\big(\frac{s_i}{s_i^2+\lambda}\big)U^\top y$ ; rétrécissement $\frac{s_i^2}{s_i^2+\lambda}$. C'est le MAP gaussien, $\lambda=\sigma^2/\tau^2$.

> [!note] Erreur quadratique du ridge
> Avec $\alpha=V^\top\theta$ :
> $$\mathbb E\|\hat\theta_\lambda-\theta\|^2=\underbrace{\sigma^2\sum_i\frac{s_i^2}{(s_i^2+\lambda)^2}}_{\text{variance}}+\underbrace{\lambda^2\sum_i\frac{\alpha_i^2}{(s_i^2+\lambda)^2}}_{\text{biais}^2},\qquad \frac{d}{d\lambda}\Big|_{0}=-2\sigma^2\sum_is_i^{-4}<0 .$$
> Donc il existe $\lambda>0$ pour lequel le ridge bat MCO.

Vérifié : la formule égale le calcul matriciel exact à $10^{-15}$ ; dérivée en $0$ : $-17{,}5905$ (différence finie) contre $-17{,}5905$ (formule) alors que l'ancienne formule fautive de la source donnerait $-10{,}36$. Sur ce design mal conditionné, MCO : $5{,}18$, ridge optimal : $0{,}61$.
Degrés de liberté : $\mathrm{df}(\lambda)=\sum\frac{s_i^2}{s_i^2+\lambda}$ ; chiffres (65 colonnes) : $\mathrm{df}(0)=62$ (rang), $\mathrm{df}(3{,}16)=45{,}58$ (recalculé $45{,}58$), $\mathrm{df}(1000)=5{,}31$ (recalculé).

## 8. Lasso, seuillage doux, ISTA/FISTA

Lasso : $\min\frac1{2n}\|y-X\theta\|^2+\lambda\|\theta\|_1$.

> [!note] Seuillage doux
> $\arg\min_\theta\frac12(\theta-z)^2+\lambda|\theta|=S_\lambda(z)=\mathrm{sign}(z)\max(|z|-\lambda,0)$ (sous-différentielle : trois cas). Si $X^\top X/n=I$ : $\hat\theta^{\ell_1}=S_\lambda(\hat\theta_{\mathrm{MCO}})$ ; le ridge divise par $1+\lambda/n$ (rétrécissement proportionnel), le lasso translate et annule. $\lambda_{\max}=\max_j|x_j^\top y|/n$ est le plus petit $\lambda$ donnant $\hat\theta=0$.

Vérifié : ISTA $=S_\lambda(\hat\theta_{\mathrm{MCO}})$ exactement sur design orthonormal ; $\lambda=1{,}001\lambda_{\max}$ $\Rightarrow$ 0 coefficient non nul, $0{,}99\lambda_{\max}$ $\Rightarrow$ 1 ; exemple $\hat\theta=0{,}3$, $\lambda=0{,}5$ : ridge $0{,}2$, lasso $0$ (minimisation numérique : $3\cdot10^{-11}$).
ISTA : $\theta^+=S_{\lambda/L}(\theta-\frac1L\nabla f)$, $L=\lambda_{\max}(X^\top X)/n$ ; bornes de Beck–Teboulle (admises, *non recalculées ici*, l'auteur annonce 0 violation) : ISTA $\frac{L\|\theta_0-\theta^\star\|^2}{2k}$, FISTA $\frac{2L\|\theta_0-\theta^\star\|^2}{(k+1)^2}$.

## 9. Biais–variance et LOO

> [!note] Décomposition
> $y=f(x)+\varepsilon$, $\varepsilon$ indépendant de $\hat f$ : $\mathbb E(y-\hat f(x))^2=\sigma^2+(\mathbb E\hat f(x)-f(x))^2+\mathrm{Var}\hat f(x)$.

Design fixe et lisseur linéaire $\hat f=Hy$ : variance moyenne sur les points d'apprentissage $=\sigma^2\operatorname{tr}H/n$ (exemple degré $d$ : $\sigma^2(d+1)/n$, soit $0{,}018$ pour $d=5$, $n=30$, $\sigma=0{,}3$ : vérifié). Régression polynomiale de $\sin2\pi x$ (base de Legendre) : les biais des degrés $2m-1$ et $2m$ sont égaux (fonction impaire en $t=2x-1$) — vérifié ; degré optimal 3.

> [!note] LOO en forme fermée
> $\hat y=Hy$, $H=X(X^\top X+\lambda I)^{-1}X^\top$ : $y_i-\hat y_i^{(-i)}=\dfrac{y_i-\hat y_i}{1-H_{ii}}$.
> Preuve : poser $y^*$ égal à $y$ sauf $y^*_i=x_i^\top\hat\theta^{(-i)}$ ; $\hat\theta^{(-i)}$ minimise aussi le critère complet sur $y^*$, donc $\hat y_i^{(-i)}=(Hy^*)_i=\hat y_i-H_{ii}y_i+H_{ii}\hat y_i^{(-i)}$.

Vérifié : accord avec $n$ réajustements à $6\cdot10^{-15}$ ($n=30$, $\lambda=0{,}5$). Une SVD donne le LOO de toute une grille de $\lambda$. S'applique aussi à la ridge à noyau ($H=K(K+\lambda I)^{-1}$), voir [[IA 03 Classification SVM et arbres]].

> [!info]- Résultats expérimentaux de l'auteur (non recalculés)
> - Diabète (442 patients, 30 découpages 70/30) : MSE de test MCO 3050, ridge 3057, lasso 3049, moyenne 6000 ($R^2\approx0{,}49$ pour les trois). Test ridge contre MCO : $t=+1{,}68$ avec l'erreur-type naïve, $+0{,}45$ avec la correction de Nadeau–Bengio (facteur $\frac1J+\frac{n_{\mathrm{test}}}{n_{\mathrm{train}}}$ au lieu de $\frac1J$).
> - Chiffres, ridge multi-sorties sur cibles un-parmi-dix : 0,929 ($\lambda=3{,}16$ par LOO ; recalculé $0{,}9289$), 0,931 pour $\lambda\to0$ (recalculé $0{,}9311$), contre le centroïde $0{,}884$ et la softmax $0{,}964$.
> - Design aléatoire à fort degré : erreur moyenne dominée par des queues lourdes (degré 10 : moyenne $2{,}2\cdot10^6$, médiane $3{,}7$) : toujours regarder médiane et maximum.

> [!example]- Exercices (TD3, TD4) — pistes
> - TD3.3 : $\nabla^2f=\frac1n\sum\sigma(m_i)(1-\sigma(m_i))x_ix_i^\top\preceq\frac14\frac1nX^\top X$ (vérifié).
> - TD3.5 : invariance d'Adam par échelle : $\hat m$ et $\sqrt{\hat v}$ sont multipliés par $c$.
> - TD3.8 : la preuve de la balle lourde diagonalise $H$ une fois pour toutes ; non quadratique, $H(x_k)$ varie et les modes se couplent.
> - TD4.4 : en $\theta=0$, $0\in-\frac1nx_j^\top y+\lambda\partial|\theta_j|$ ssi $|x_j^\top y|/n\le\lambda$.
> - TD4.7 : Sherman–Morrison $(A-x_ix_i^\top)^{-1}=A^{-1}+\frac{A^{-1}x_ix_i^\top A^{-1}}{1-h}$, $h=H_{ii}$.
> - TD4.8 : $K$-fold entraîne sur $\frac{K-1}Kn$ exemples (pessimiste) ; LOO : modèles presque identiques, erreurs très corrélées, variance plus grande.

## Voir aussi

- [[IA 01 Algebre et probabilites]] (projection, SVD, MAP $\Leftrightarrow$ ridge)
- [[IA 03 Classification SVM et arbres]] (logistique par Newton, ridge à noyau)
- [[IA 04 Theorie de l apprentissage]] (double descente : norme minimale vs ridge)
- [[Maths 01 Algebre lineaire et Hilbert]], [[Calcul 01 Flottants et Python scientifique]] (conditionnement), [[Calcul 02 Equation de la chaleur et schemas]] (stabilité d'un schéma $=$ condition $\eta<2/L$ du gradient explicite)

> [!warning]- Erreurs corrigées dans les sources
> 1. **Divergence à $\eta=2/L$** (prop. « pas optimal »). La source dit « la descente diverge ssi $\eta>2/L$ ». Correct : elle **converge ssi $\eta<2/L$** (pour tout $x_0$) ; à $\eta=2/L$ la composante de plus grande courbure vérifie $|1-\eta L|=1$ : elle oscille sans converger ni diverger ; pour $\eta>2/L$ elle diverge dès que $x_0$ a une composante sur la direction $L$.
> 2. **Constante $\frac12$ de lissité du softmax.** $\lambda_{\max}(\mathrm{diag}(p)-pp^\top)\le\frac12$ n'est atteinte qu'à 2 classes ; pour $K$ classes en $p=\frac1K$ on a $\frac1K$ (vérifié $K=4$ : hessienne en $W=0$ de plus grande valeur propre $0{,}369=\frac14\lambda_{\max}(X^\top X)/n+\lambda$, soit environ la moitié de la borne $0{,}727$). La borne est valide, mais plus lâche que pour la logistique binaire ($\frac14$, **atteinte** en $\theta=0$) — elle ne doit pas être présentée comme serrée.
> 3. **Gauss–Markov** : la ligne des termes croisés est illisible dans la source (« $(DX)^\top{}^{\!\!}\ldots=0$ »). Version correcte : $(X^\top X)^{-1}X^\top D^\top=\big(DX(X^\top X)^{-1}\big)^\top=0$ puisque $DX=0$.
> 4. **Dérivée du ridge en $\lambda=0$** : la source documente (cadre « piège ») qu'une première version avec $\sum s_i^{-2}$ était fausse ; la bonne formule $-2\sigma^2\sum s_i^{-4}$ est confirmée ici (voir §7).
> 5. **Balle lourde** : « converge à la vitesse $\frac{\sqrt\kappa-1}{\sqrt\kappa+1}$ » vaut à un facteur polynomial près (racine double aux bords $\lambda=\mu,L$) et **uniquement pour les quadratiques** ; la formule des paramètres de Polyak ne se généralise pas.
> 6. **LOO** : la formule suppose que l'ajustement et le LOO utilisent la *même* matrice $H$ ; si le biais n'est pas pénalisé, $H$ doit être la matrice chapeau du problème réellement résolu (la source ajoute la colonne de biais à $X$, donc il est pénalisé : formule exacte telle quelle, vérifiée sans biais).
> 7. Ridge sur design orthonormal : « $\hat\theta_{\mathrm{MCO}}/(1+\lambda')$ » — le $\lambda'$ vaut $\lambda/n$ si $X^\top X=nI$ avec le critère $\|y-X\theta\|^2+\lambda\|\theta\|^2$ (non précisé dans la source).
> Non vérifié ici : bornes ISTA/FISTA, plancher du SGD, résultats sur diabète et chiffres (chiffres de l'auteur).
