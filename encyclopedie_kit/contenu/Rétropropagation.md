$a_0=x$, $z_l=W_la_{l-1}+b_l$, $a_l=\varphi(z_l)$, $l=1..N$ ; perte $\ell(a_N)$, et $\delta_l=\partial\ell/\partial z_l$.

## 1. Les quatre équations
$$\delta_N=\nabla_a\ell\odot\varphi'(z_N),\quad\delta_l=(W_{l+1}^\top\delta_{l+1})\odot\varphi'(z_l),\quad\frac{\partial\ell}{\partial W_l}=\delta_la_{l-1}^\top,\quad\frac{\partial\ell}{\partial b_l}=\delta_l.$$
>[!tip]+ *Démonstration.* $z_{l+1,j}=\sum_iW_{l+1,ji}\varphi(z_{l,i})+b_{l+1,j}$. La règle de la chaîne donne $\delta_{l,i}=\sum_j\delta_{l+1,j}W_{l+1,ji}\varphi'(z_{l,i})$. De même, $\partial z_{l,i}/\partial W_{l,ij}=a_{l-1,j}$. $\square$

## 2. Coût
Une passe avant et une passe arrière, de même ordre : le gradient de **tous** les paramètres coûte quelques évaluations. Des différences finies coûteraient une évaluation par paramètre. Contrepartie : il faut mémoriser les $a_l$.

## 3. Point de vue adjoint
Posons $\mathcal L=\ell(a_N)-\sum_l\lambda_l^\top\big(a_l-\varphi(W_la_{l-1}+b_l)\big)$. Annuler $\partial\mathcal L/\partial a_l$ donne une récurrence rétrograde sur les $\lambda_l$, avec $\delta_l=\lambda_l\odot\varphi'(z_l)$. C'est la méthode de l'état adjoint du contrôle optimal.

## 4. Gradients évanescents
$\|\delta_l\|\le\max|\varphi'|\,\|W_{l+1}\|\,\|\delta_{l+1}\|$. Pour la sigmoïde, $\max|\varphi'|=1/4$ : avec des poids de norme modérée, le gradient décroît géométriquement avec la profondeur. Remèdes : ReLU, connexions résiduelles, normalisation, bonne initialisation.

[[Python — Atlas scientifique]] · suite : [[Réseaux de neurones]]
