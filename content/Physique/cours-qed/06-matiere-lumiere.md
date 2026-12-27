---
title: "6. Matière et lumière à basse énergie"
tags: [qed, kramers-heisenberg, jauge]
---

SI. L'atome est non relativiste, le champ quantifié.

## 6.1 Couplage minimal

$$
H=\sum_i\frac{[\mathbf p_i+e\mathbf A(\mathbf r_i)]^2}{2m}+V+H_{\rm ray}.
$$

Approximation dipolaire ($\lambda\gg a_0$) : $\mathbf A(\mathbf r_i)\simeq\mathbf A(0)$.

## 6.2 Transformation de Power-Zienau-Woolley
$\mathbf d=-e\sum_i\mathbf r_i$ et

$$
U=\exp\left[-\frac i\hbar\,\mathbf d\cdot\mathbf A(0)\right]=\exp\left[+\frac{ie}\hbar\sum_i\mathbf r_i\cdot\mathbf A\right].
$$

Comme $U\mathbf p_iU^\dagger=\mathbf p_i-e\mathbf A$, on a $U(\mathbf p_i+e\mathbf A)U^\dagger=\mathbf p_i$.

- **Champ classique extérieur** : $H'=UHU^\dagger+i\hbar(\partial_tU)U^\dagger$ et le second terme vaut $\mathbf d\cdot\partial_t\mathbf A=-\mathbf d\cdot\mathbf E$.
- **Champ quantifié** : $U$ ne dépend pas de $t$, mais ne commute pas avec $H_{\rm ray}$ ; la translation de $\mathbf E_\perp$ redonne $-\mathbf d\cdot\mathbf D/\varepsilon_0$, plus un terme d'auto-énergie dipolaire.

$$
\boxed{H_{\rm int}=-\mathbf d\cdot\mathbf E}
$$

## 6.3 Diffusion au second ordre
La matrice $T$ est $T=V+V\frac1{E_i-H_0+i0}V+\dots$. Pour $|g;\mathbf k\boldsymbol\varepsilon\rangle\to|g;\mathbf k'\boldsymbol\varepsilon'\rangle$, deux chemins : absorber puis émettre (dénominateur $E_g+\hbar\omega-E_n$), ou émettre puis absorber ($E_g-E_n-\hbar\omega$). Le facteur de champ est $i\sqrt{\hbar\omega/2\varepsilon_0V}$ par vertex. La règle d'or et la densité d'états $V\omega^2d\Omega/(2\pi c)^3\hbar$ donnent la formule de **Kramers-Heisenberg** :

![[niveaux.svg]]

$$
\boxed{\frac{d\sigma}{d\Omega}=\frac{\omega^4}{(4\pi\varepsilon_0)^2c^4}\,\big|\varepsilon'^*_i\,\alpha_{ij}(\omega)\,\varepsilon_j\big|^2}
$$

$$
\alpha_{ij}(\omega)=\frac1\hbar\sum_n\left[\frac{\langle g|d_i|n\rangle\langle n|d_j|g\rangle}{\omega_{ng}-\omega-i\gamma_n/2}+\frac{\langle g|d_j|n\rangle\langle n|d_i|g\rangle}{\omega_{ng}+\omega+i\gamma_n/2}\right].
$$

La largeur $\gamma_n$ vient de la resommation de l'auto-énergie de l'état $n$ ; loin des résonances elle est négligeable.

## 6.4 Règle de somme de Thomas-Reiche-Kuhn
$[x,[H,x]]=\hbar^2Z/m$ avec $x=\sum x_i$. En prenant la moyenne dans $|g\rangle$ :

$$
\sum_nf_n=Z,\qquad f_n=\frac{2m\,\omega_{ng}}{\hbar}|\langle n|x|g\rangle|^2.
$$

Pour un atome isotrope,

$$
\alpha(\omega)=\frac{e^2}{m}\sum_n\frac{f_n}{\omega_{ng}^2-\omega^2}.
$$

C'est **exactement** la somme d'oscillateurs de Lorentz, pondérés par $f_n$.

## 6.5 Trois régimes
| Régime | $\alpha(\omega)$ | $\sigma$ |
|---|---|---|
| $\omega\ll\omega_0$ | $\alpha(0)[1+\omega^2/\omega_0^2]$ | $\propto\omega^4$ (Rayleigh) |
| $\omega\approx\omega_0$ | pôle | résonance |
| $\omega\gg\omega_0$ | $-Ze^2/m\omega^2$ | $Z^2\sigma_T$, cohérent si $\lambda\gg$ taille |

En jauge $p\cdot A$, le terme $e^2A^2/2m$ donne seul Thomson ; à basse fréquence il est **annulé** par la partie constante des termes en $p\cdot A$ (grâce à TRK), laissant $\omega^2$ dans l'amplitude. L'ignorer donne une loi fausse.

## 6.6 Théorème optique
Unitarité $S^\dagger S=1$ avec $S=1+iT$ : $2\,\mathrm{Im}\,T=T^\dagger T$. Pour la lumière :

$$
\sigma_{\rm tot}(\omega)=\frac{\omega}{\varepsilon_0c}\,\mathrm{Im}\,\alpha(\omega).
$$

En incluant la réaction de rayonnement, $\mathrm{Im}\,\alpha=\omega^3|\alpha|^2/6\pi\varepsilon_0c^3$, et l'on retrouve $\sigma=\omega^4|\alpha|^2/6\pi\varepsilon_0^2c^4$.

**Suite** : [[07-ciel-bleu]]
