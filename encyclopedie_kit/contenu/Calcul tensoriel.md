## 1. Dérivée covariante
$\nabla_\mu V^\nu=\partial_\mu V^\nu+\Gamma^\nu_{\mu\lambda}V^\lambda$, $\nabla_\mu\omega_\nu=\partial_\mu\omega_\nu-\Gamma^\lambda_{\mu\nu}\omega_\lambda$ : le signe est imposé par $\nabla(\omega_\nu V^\nu)=\partial(\omega_\nu V^\nu)$.

Pour Levi-Civita, $\nabla g=0$ et $\Gamma$ symétrique ([[Connexion]]).

## 2. Divergence
>[!tip]+ $\nabla_\mu V^\mu=\dfrac1{\sqrt{|g|}}\partial_\mu\big(\sqrt{|g|}\,V^\mu\big)$.
>*Démonstration.* $\Gamma^\mu_{\mu\lambda}=\tfrac12g^{\mu\nu}\partial_\lambda g_{\mu\nu}=\partial_\lambda\ln\sqrt{|g|}$ (dérivée d'un déterminant). $\square$

D'où le laplacien :
$$\Delta f=\frac1{\sqrt{|g|}}\partial_\mu\big(\sqrt{|g|}\,g^{\mu\nu}\partial_\nu f\big).$$

>[!example]- Sphériques
>$\sqrt g=r^2\sin\theta$ :
>$$\Delta f=\frac1{r^2}\partial_r(r^2\partial_rf)+\frac1{r^2\sin\theta}\partial_\theta(\sin\theta\,\partial_\theta f)+\frac1{r^2\sin^2\theta}\partial_\phi^2f.$$

[[Métrique]] · [[Tenseur]]
