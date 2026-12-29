## 1. Principe
Pour $\mathcal N[u]=0$ sur $\Omega$, $u=g$ au bord, on minimise
$$\mathcal J(\theta)=\frac1{N_r}\sum_i|\mathcal N[u_\theta](x_i)|^2+\frac\lambda{N_b}\sum_j|u_\theta(y_j)-g(y_j)|^2.$$
Les dérivées en $x$ sont exactes (différentiation automatique, voir [[Rétropropagation]]).

## 2. Une perte faible implique-t-elle une erreur faible ?
Il faut une estimation de **stabilité**. Exemple : $-u''=f$ sur $]0,1[$.
>[!tip]+ Si $e=u_\theta-u$, $r=-u_\theta''-f$, alors $\|e\|_\infty\le\max(|e(0)|,|e(1)|)+\tfrac18\|r\|_\infty$.
>*Démonstration.* $-e''=r$, donc $e(x)=(1-x)e(0)+xe(1)+\int_0^1G(x,y)r(y)\,dy$, où $G\ge0$ est la fonction de Green et $\int_0^1G(x,y)\,dy=x(1-x)/2\le1/8$. $\square$

La borne porte sur le maximum du résidu : la perte, évaluée en quelques points, ne le contrôle pas sans hypothèse sur l'échantillonnage.

## 3. Exemple testé
$-u''=\pi^2\sin\pi x$, $u(0)=u(1)=0$, solution $\sin\pi x$. Un réseau $\tanh$ à une couche de 8 neurones atteint une erreur maximale inférieure à $10^{-3}$ (programme `variation_ia.py`, moindres carrés).

## 4. Quand préférer un solveur classique
Pour un problème direct en petite dimension, [[Schémas numériques pour les EDO|les schémas classiques]] sont plus rapides et mieux maîtrisés. Les PINN sont surtout utiles pour les problèmes inverses et l'assimilation de données.
