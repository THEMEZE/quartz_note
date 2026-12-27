---
title: IA 01 Algebre et probabilites
tags: [ia, algebre-lineaire, svd, probabilites, hoeffding, entropie, kl, mle]
---

# IA 01 — Algèbre linéaire et probabilités pour l'apprentissage

> [!abstract] En bref
> Fondations du cours d'IA (fil rouge : les 1797 chiffres 8×8 de scikit-learn, $X\in\mathbb R^{n\times 64}$).
> **Algèbre** : projection orthogonale = moindres carrés, théorème spectral, SVD, théorème d'Eckart–Young–Mirsky (EYM), conditionnement.
> **Probabilités** : conditionnement gaussien, inégalité de Hoeffding (garantie à $n$ fini), $\mathrm{KL}\ge0$ (Gibbs), MLE $=$ minimisation d'un KL, optimalité du classifieur de Bayes.
> Tout est vérifié numériquement (scripts dans `vchk/ia`) ; aucune erreur mathématique grave dans ces deux chapitres, quelques précisions en fin de note.
> Suite : [[IA 02 Optimisation et regression]].

Rappels de fond : [[Maths 01 Algebre lineaire et Hilbert]], [[Maths 02 Operateurs et theorie spectrale]] (théorème spectral en dimension infinie), [[Livre F6 Probabilites et calcul]].

## 1. Données, normes, premier classifieur

- Image $\to x\in\mathbb R^{64}$ (pixels dans $[0,1]$) ; jeu de données $\to X\in\mathbb R^{n\times 64}$, une ligne par exemple.
- $\langle x,z\rangle=x^\top z$, $\|x\|=\sqrt{\langle x,x\rangle}$, cosinus $\cos(x,z)=\frac{\langle x,z\rangle}{\|x\|\|z\|}\in[-1,1]$ (Cauchy–Schwarz).
- **Centroïde le plus proche** : $\mu_c=\frac1{n_c}\sum_{y_i=c}x_i$, $\hat y=\arg\min_c\|x-\mu_c\|$. Précision test **0,884** (450 images, découpage stratifié 25 %, graine 0 : *reproduit*). C'est la référence minimale du cours.

## 2. Projection orthogonale

> [!note] Théorème (projection)
> $A\in\mathbb R^{m\times k}$ de rang $k$, $P=A(A^\top A)^{-1}A^\top$. Alors $P^2=P=P^\top$, $b-Pb\perp \mathrm{Im}A$, et $Pb=\arg\min_{s\in \mathrm{Im}A}\|b-s\|$. Les équations normales $A^\top Ax=A^\top b$ donnent $x^\star=\arg\min\|Ax-b\|^2$.

Schéma : $A^\top A$ injective car $x^\top A^\top Ax=\|Ax\|^2$ ; orthogonalité par calcul direct ; optimalité par Pythagore $\|b-s\|^2=\|b-Pb\|^2+\|Pb-s\|^2$.
Conséquence : $\operatorname{tr}P=\operatorname{rg}A$ (valeurs propres $\in\{0,1\}$) — vérifié ($\operatorname{tr}P=5{,}000$ pour $A\in\mathbb R^{8\times5}$, $\|P^2-P\|\sim10^{-16}$). Cela donne $\mathbb E[\mathrm{RSS}]=(n-p)\sigma^2$ dans [[IA 02 Optimisation et regression]].

## 3. Spectral, Rayleigh, SVD

| Résultat | Énoncé | Idée de preuve |
|---|---|---|
| Spectral | $S=S^\top$ : $S=Q\Lambda Q^\top$, $Q$ orthogonale, $\lambda_1=\max_{\|x\|=1}x^\top Sx$ | maximum sur la sphère (compacte) $\Rightarrow$ $Sq_1=\lambda_1q_1$ ; $q_1^\perp$ stable ; récurrence |
| Puissance | $\tan\theta_k\le|\lambda_2/\lambda_1|^k\tan\theta_0$ | $S^kv_0=\sum c_i\lambda_i^kq_i$ |
| SVD | $A=\sum_{i\le r}\sigma_iu_iv_i^\top$, $\sigma_i=\sqrt{\lambda_i(A^\top A)}$, $u_i=Av_i/\sigma_i$ | spectral sur $A^\top A\succeq0$ |
| Normes | $\|A\|_F^2=\sum\sigma_i^2$, $\|A\|_2=\sigma_1$ | $\operatorname{tr}(A^\top A)$ ; Rayleigh |
| **EYM** | $\operatorname{rg}B\le k\Rightarrow \|A-B\|_2\ge\sigma_{k+1}$, $\|A-B\|_F^2\ge\sum_{i>k}\sigma_i^2$, atteint par $A_k=\sum_{i\le k}\sigma_iu_iv_i^\top$ | voir encadré |
| Conditionnement | $\kappa(A)=\sigma_1/\sigma_{\min}$, $\kappa(A^\top A)=\kappa(A)^2$ | $\sigma_i(A^\top A)=\sigma_i^2$ |

> [!success]- Preuve d'EYM (norme spectrale puis Frobenius)
> **Norme spectrale.** $\dim\ker B\ge n-k$ et $\dim\mathrm{Vect}(v_1,\dots,v_{k+1})=k+1$ : la somme des dimensions dépasse $n$, donc il existe $x\in\ker B$ unitaire dans $\mathrm{Vect}(v_1..v_{k+1})$. Alors
> $$\|(A-B)x\|^2=\|Ax\|^2=\sum_{i\le k+1}\sigma_i^2\alpha_i^2\ge\sigma_{k+1}^2,\qquad \sum\alpha_i^2=1 .$$
>
> **Frobenius.** Inégalité de Weyl pour les valeurs singulières, $\sigma_{i+j-1}(M+N)\le\sigma_i(M)+\sigma_j(N)$ (admise). Avec $M=A-B$, $N=B$, $j=k+1$ ($\sigma_{k+1}(B)=0$) : $\sigma_{k+i}(A)\le\sigma_i(A-B)$ ; on élève au carré et on somme.
>
> **Unicité.** $A_k$ est l'unique minimiseur ssi $\sigma_k>\sigma_{k+1}$ (si égalité, on peut tourner dans le sous-espace propre) — *énoncé classique, non testé numériquement*.
>
> **PCA** : pour un projecteur orthogonal $P$ de rang $k$, $\sum_i\|x_i-Px_i\|^2=\|X-XP\|_F^2\ge\sum_{i>k}\sigma_i^2$ (EYM), atteint pour $P=V_kV_k^\top$. Les composantes principales sont donc les $k$ premiers vecteurs singuliers de la matrice centrée.

> [!info]- Vérifications numériques (algèbre)
> - EYM, matrice aléatoire $30\times12$ : $\|A-A_k\|_2-\sigma_{k+1}=4\cdot10^{-15}$ ; $\|A-A_k\|_F^2-\sum_{i>k}\sigma_i^2\sim10^{-14}$ ; 3000 projecteurs aléatoires de rang $k$ restent au-dessus (15,7 contre 12,5 pour $k=3$).
> - Chiffres centrés ($1797\times64$) : $\|X_c-X_{c,10}\|_F=46{,}9867$ (formule EYM). Énergie $\sum\sigma_i^2$ : **90 % à $k=21$, 95 % à $k=29$, 99 % à $k=41$** ; $k=10$ : 73,8 % ; $k=40$ : 98,8 %.
> - $\kappa(A^\top A)=\kappa(A)^2$ à $4\cdot10^{-15}$ près ; SVD de $\begin{pmatrix}1&1\\1&1\end{pmatrix}$ : $(2,0)$, rang 1 exact.
> - Rang de la matrice des images avec colonne de biais : **62** sur 65 (3 pixels toujours éteints).

> [!warning]- Piège : équations normales et conditionnement
> Résoudre $A^\top Ax=A^\top b$ élève $\kappa$ au carré : si $\kappa(A)=10^8$, $\kappa(A^\top A)=10^{16}\approx1/u$ et il ne reste aucun chiffre juste. Préférer QR ou SVD ($x^\star=V\Sigma^{-1}U^\top b$, pseudo-inverse $A^+$). Voir [[Calcul 01 Flottants et Python scientifique]].

### Gradients à connaître et vérification par différences finies

$$\nabla_x(x^\top Ax)=(A+A^\top)x,\qquad \nabla_x\|Ax-b\|^2=2A^\top(Ax-b).$$

Réflexe : comparer à $\frac{f(x+\varepsilon e_i)-f(x-\varepsilon e_i)}{2\varepsilon}$ (erreur $O(\varepsilon^2)+O(u/\varepsilon)$, optimum $\varepsilon\approx10^{-6}$). Écarts relatifs mesurés : $6{,}9\cdot10^{-11}$ et $1{,}5\cdot10^{-10}$. Cet outil (`num_grad`) valide tous les gradients de la suite, voir [[IA 02 Optimisation et regression]].

### Mini-projet : débruiter par projection

Bruit $\eta\sim\mathcal N(0,\sigma^2I)$ indépendant, $\hat x=\mu+P_k(\tilde x-\mu)$, $P_k$ projecteur de rang $k$ **fixé** (appris sur l'apprentissage). Alors, conditionnellement à $x$,
$$\mathbb E\|\hat x-x\|^2=k\sigma^2+\|(I-P_k)(x-\mu)\|^2$$
(Pythagore, $\mathbb E\|P_k\eta\|^2=\sigma^2\operatorname{tr}P_k$) : *bruit conservé* + *signal perdu*, premier visage du compromis biais–variance. Vérifié par simulation ($15{,}4324$ mesuré, $15{,}4329$ prédit, 200 000 tirages).
Sur les chiffres (test, $V_k$ appris sur l'apprentissage) : $\sigma=0{,}3$ → $k^\star=14$ (théorie et mesure, erreur $2{,}10$) ; $\sigma=0{,}5$ → $k^\star=5$ (erreur $3{,}41$ mesurée, $3{,}40$ prédite) : **plus de bruit ⇒ moins de composantes**.

> [!question]- Piste de l'auteur : débruiter ne fait pas mieux classer
> Le centroïde garde 0,807 avant et après débruitage ($k=15$), alors que l'erreur quadratique est divisée par 2,7. Raison : pour un bruit isotrope, $\mathbb E\|\tilde x-\mu_c\|^2=\|x-\mu_c\|^2+64\sigma^2$ — décalage identique pour toutes les classes, donc l'argmin n'est pas modifié *en moyenne* ; la perte 0,884 → 0,807 vient de la variance seule. Reconstruire ≠ classer.

> [!example]- Exercices (TD1) — pistes
> 1. $P^2=P\Rightarrow\lambda\in\{0,1\}$, $\operatorname{tr}P=\dim\mathrm{Im}P=\operatorname{rg}A$ (vérifié).
> 2. $\lambda_{\min}\|x\|^2\le x^\top Sx\le\lambda_{\max}\|x\|^2$ en base propre ; $\|A\|_2^2=\lambda_{\max}(A^\top A)$.
> 3. $A^\top A=\begin{pmatrix}2&2\\2&2\end{pmatrix}$, valeurs propres $4,0$, $A=2u_1v_1^\top$ avec $u_1=v_1=(1,1)/\sqrt2$.
> 5. 29 composantes pour 95 % (vérifié).
> 6. $\sigma=0{,}5$ : $k^\star$ diminue (5), prédit par $k\sigma^2+$signal perdu (vérifié).

## 4. Probabilités : outils

- $\mathbb E$ linéaire ; $\operatorname{Var}\sum X_i=\sum\operatorname{Var}X_i$ si indépendantes ; $\Sigma=\mathbb E[(X-\mu)(X-\mu)^\top]\succeq0$ car $a^\top\Sigma a=\operatorname{Var}(a^\top X)$.
- **Bayes** : $p(y|x)\propto p(x|y)p(y)$.
- LGN et TCL (admis). Test : somme normalisée de 30 uniformes, 100 000 répétitions, Kolmogorov–Smirnov $\sim3\cdot10^{-3}$ (valeur non reproduite ici).

> [!note] Conditionnement gaussien
> $x=(x_1,x_2)\sim\mathcal N(\mu,\Sigma)$ : $x_1|x_2\sim\mathcal N\big(\mu_1+\Sigma_{12}\Sigma_{22}^{-1}(x_2-\mu_2),\ \Sigma_{11}-\Sigma_{12}\Sigma_{22}^{-1}\Sigma_{21}\big)$.
> Preuve : précision $\Lambda=\Sigma^{-1}$, compléter le carré (moyenne $\mu_1-\Lambda_{11}^{-1}\Lambda_{12}(x_2-\mu_2)$, covariance $\Lambda_{11}^{-1}$), puis inversion par blocs (complément de Schur). Vérifié : $\log p(x_1,x_2)-\log p(x_2)$ égale la log-densité conditionnelle à $7\cdot10^{-15}$ (dimension 5). Lien : matrices de Wishart dans [[GHD 08 Matrices aleatoires et Hermite]].

## 5. Hoeffding : concentration à $n$ fini

> [!note] Lemme et théorème
> **Lemme.** $X\in[a,b]$, $\mathbb EX=0$ $\Rightarrow$ $\mathbb Ee^{sX}\le e^{s^2(b-a)^2/8}$.
> **Théorème.** $X_i\in[a_i,b_i]$ indépendantes, $S=\sum X_i$, $t>0$ :
> $$\Pr(S-\mathbb ES\ge t)\le\exp\Big(-\frac{2t^2}{\sum_i(b_i-a_i)^2}\Big).$$
> Pour $X_i\in[0,1]$ : $\Pr(|\bar X_n-\mu|\ge t)\le2e^{-2nt^2}$.

> [!success]- Preuve
> *Lemme.* Convexité : $e^{sx}\le\frac{b-x}{b-a}e^{sa}+\frac{x-a}{b-a}e^{sb}$ ; espérance (avec $\mathbb EX=0$) : $\mathbb Ee^{sX}\le e^{\varphi(u)}$, $u=s(b-a)$, $p=\frac{-a}{b-a}$, $\varphi(u)=-pu+\ln(1-p+pe^u)$. On a $\varphi(0)=\varphi'(0)=0$ et $\varphi''=q(1-q)\le\frac14$ avec $q=\frac{pe^u}{1-p+pe^u}$ ; Taylor–Lagrange : $\varphi(u)\le u^2/8$.
> *Théorème.* Chernoff : $\Pr(S-\mathbb ES\ge t)\le e^{-st}\prod\mathbb Ee^{s(X_i-\mathbb EX_i)}\le\exp(-st+\frac{s^2}8\sum(b_i-a_i)^2)$, minimum en $s=4t/\sum(b_i-a_i)^2$. Pour la moyenne : $t\to nt$ et côté symétrique.

> [!info]- Vérification : Bernoulli(0,3)
> Fréquences exactes (loi binomiale, tolérance $10^{-12}$ des deux côtés) et borne $2e^{-2nt^2}$, recalculées :
>
> | $n$ | $t$ | exact | Hoeffding |
> |---|---|---|---|
> | 50 | 0,05 | 0,4407 | 1,5576 (vide) |
> | 50 | 0,10 | 0,1637 | 0,7358 |
> | 200 | 0,10 | 0,00257 | 0,0366 |
> | 200 | 0,15 | $6{,}1\cdot10^{-6}$ | $2{,}5\cdot10^{-4}$ |
>
> La borne tient toujours mais peut être 14 fois trop grande. Piège flottant relevé par l'auteur : $|50/200-0{,}3|=0{,}04999999999999999<0{,}05$ en flottant ; un test d'égalité de flottants exclut à tort deux masses ($0{,}0375$ au total) et donne 0,105 au lieu de 0,142. Voir [[Calcul 01 Flottants et Python scientifique]].

**Conséquence pratique.** Pour un classifieur fixé a priori, avec probabilité $\ge1-\delta$ : $|\hat e-e|\le\sqrt{\ln(2/\delta)/(2n)}$.
$n=450$, $\delta=0{,}05$ : $\pm6{,}4$ points (vérifié : $0{,}0640$) ; approximation normale pour 88,4 % : $\pm3{,}0$ (vérifié $0{,}0296$, sans garantie à $n$ fini). Pour $\pm1$ point à 95 % : $n=\ln(40)/(2\cdot10^{-4})=18\,444$ (Hoeffding), $3\,458$ (normal, score 0,9). **On ne compare pas deux modèles à 1 point d'écart sur 450 images.** Suite théorique : [[IA 04 Theorie de l apprentissage]] (borne uniforme sur une classe finie).

## 6. Entropie, KL, maximum de vraisemblance

$H(p)=-\sum p\ln p$, $H(p,q)=-\sum p\ln q$, $\mathrm{KL}(p\|q)=\sum p\ln\frac pq$.

> [!note] Gibbs et conséquences
> $\mathrm{KL}(p\|q)\ge0$, égalité ssi $p=q$ (Jensen sur $\ln$ strictement concave, sur $\operatorname{supp}p$ : $-\mathrm{KL}\le\ln\sum_{\operatorname{supp}p}q\le0$).
> (i) $H(p,q)=H(p)+\mathrm{KL}(p\|q)$ ; (ii) $H(p)\le\ln K$, égalité ssi $p$ uniforme ; (iii) $I(X;Y)=\mathrm{KL}(p_{XY}\|p_Xp_Y)\ge0$.
> **MLE** : $\frac1n\sum\ln p_\theta(x_i)=-H(\hat p,p_\theta)=-H(\hat p)-\mathrm{KL}(\hat p\|p_\theta)$ : maximiser la vraisemblance = minimiser $\mathrm{KL}(\hat p\|p_\theta)$. D'où : *l'entropie croisée est la perte de la classification* (voir [[IA 03 Classification SVM et arbres]]).

- KL non symétrique : $p=(\frac12,\frac14,\frac14)$, $q$ uniforme : $\mathrm{KL}(p\|q)=0{,}0589\ne\mathrm{KL}(q\|p)=0{,}0566$ (recalculé : $0{,}05889$ et $0{,}05663$).
- Gaussienne : $\hat\mu=\bar x$, $\hat\sigma^2=\frac1n\sum(x_i-\bar x)^2$, avec $\mathbb E\hat\sigma^2=\frac{n-1}n\sigma^2$ (vérifié $n=5$ : $0{,}7988$ pour $0{,}8$). Estimateur sans biais : diviseur $n-1$.
- MAP : a priori $\mathcal N(0,\tau^2I)$ sur $\theta$ (modèle $y=\theta^\top x+\varepsilon$, $\varepsilon\sim\mathcal N(0,\sigma^2)$) $\Rightarrow$ ridge de paramètre $\lambda=\sigma^2/\tau^2$ ; a priori de Laplace $\Rightarrow$ lasso. Suite : [[IA 02 Optimisation et regression]].
- KL gaussien (pour les VAE) : $\mathrm{KL}(\mathcal N(\mu_1,\sigma_1^2)\|\mathcal N(\mu_2,\sigma_2^2))=\ln\frac{\sigma_2}{\sigma_1}+\frac{\sigma_1^2+(\mu_1-\mu_2)^2}{2\sigma_2^2}-\frac12$ (calcul direct dans la preuve du TD ; *non retesté numériquement*).
- Lien physique : entropie de Shannon/Gibbs dans [[Maths 09 Physique statistique et dictionnaire]].

## 7. Classifieur de Bayes

> [!note] Optimalité
> $f^\star(x)=\arg\max_cp(c|x)$ minimise $R(f)=\Pr(f(x)\ne y)$ et $R(f^\star)=1-\mathbb E_x[\max_cp(c|x)]$ (minimisation point par point en $x$). L'erreur de Bayes est un plancher irréductible.

Exemple $\mathcal N(\pm1,1)$ à a priori égaux : seuil $0$, erreur $\Phi(-1)=0{,}15866$. Avec a priori $(0{,}8;0{,}2)$ : seuil $\frac12\ln4=0{,}693$, erreur de Bayes **0,11207** (recalculé), contre $0{,}15866$ si on ignore l'a priori (seuil $0$). Avec $(0{,}6;0{,}4)$ : seuil $\frac12\ln1{,}5=0{,}2027$, erreur $0{,}15378$ (recalculé).

> [!info]- Information mutuelle pixel/chiffre et fuite de données
> $H(\text{chiffre})=2{,}3025$ nats (max $\ln10=2{,}3026$), $I_{\max}=0{,}4634$ nats (recalculé $0{,}46335$, soit 20 %), **3 pixels d'information nulle** (recalculé). Avec les 12 pixels de plus forte information mutuelle (calculée sur l'apprentissage *seulement*), le centroïde atteint 0,853 (96,5 % de 0,884) contre 0,643 pour 12 pixels aléatoires (chiffres de l'auteur, non recalculés).
> **Fuite (data leakage)** : toute étape qui dépend des étiquettes (sélection, normalisation, hyperparamètres) doit être faite sans jamais toucher au test, sinon le score est optimiste.

> [!example]- Exercices (TD2) — pistes
> 1. Égalité Gibbs : $q/p$ constant sur $\operatorname{supp}p$ et $\sum_{\operatorname{supp}p}q=1\Rightarrow q=p$ ; $\mathrm{KL}(p\|u)=\ln K-H(p)$.
> 2. $(n-1)s^2/\sigma^2\sim\chi^2_{n-1}\Rightarrow\operatorname{Var}s^2=2\sigma^4/(n-1)$.
> 4. MLE exponentielle $\hat\lambda=1/\bar x$ ; Poisson $\hat\lambda=\bar x$.
> 6. $I(X;Y)=H(X)-H(X|Y)\le H(X)$ car $H(X|Y)\ge0$.

## Voir aussi

- [[IA 02 Optimisation et regression]] (moindres carrés, ridge, descente de gradient)
- [[IA 03 Classification SVM et arbres]] (Bayes, LDA, entropie croisée)
- [[IA 04 Theorie de l apprentissage]] (Hoeffding $\Rightarrow$ bornes uniformes)
- [[Maths 01 Algebre lineaire et Hilbert]], [[Maths 02 Operateurs et theorie spectrale]], [[Livre F6 Probabilites et calcul]], [[Maths 09 Physique statistique et dictionnaire]]

> [!warning]- Erreurs corrigées dans les sources
> Aucune erreur mathématique détectée dans les chapitres 1 et 2 : tous les énoncés recalculés (EYM, SVD, projection, $\kappa^2$, Gibbs, Hoeffding, Bayes, KL, biais de la variance, conditionnement gaussien) sont exacts. Précisions apportées :
> 1. **Débruitage** : la formule $\mathbb E\|\hat x-x\|^2=k\sigma^2+\|(I-P_k)(x-\mu)\|^2$ suppose $P_k$ **fixé** (indépendant de $\eta$) et l'espérance sur $\eta$ seul (conditionnelle à $x$). La source ne le dit pas explicitement.
> 2. **TD1 n°6** : le corrigé dit « $k^\star$ prédit 14, mesuré 12 » pour $\sigma=0{,}3$, le chapitre dit 15 ; je retrouve 14 (prédit et mesuré, graine 0). L'optimum est plat (variation $<1$ %) donc $k^\star\in\{12,\dots,15\}$ dépend du tirage de bruit : aucune contradiction réelle, mais ne pas retenir « 15 » comme valeur canonique.
> 3. **Hoeffding, moyenne** : « on applique le résultat à $S$ avec $t\to nt$ » est correct ; le facteur 2 vient du côté symétrique (borne à deux côtés).
> 4. Non vérifié numériquement : unicité d'EYM ssi $\sigma_k>\sigma_{k+1}$, inégalité de Weyl (admise), KL gaussien, KS du TCL.
