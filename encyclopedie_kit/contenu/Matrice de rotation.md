Convention **active** : $R$ tourne les vecteurs, base fixe, sens direct autour de $n$ unitaire.

## 1. Rodrigues
>[!tip]+ $R(n,\theta)=e^{\theta K}=I+\sin\theta\,K+(1-\cos\theta)K^2$, avec $K=[n]_\times$.
>*Démonstration.* $K^2=nn^T-I$, donc $K^3=-K$. La série se regroupe en $I+(\theta-\theta^3/3!+\dots)K+(\theta^2/2!-\theta^4/4!+\dots)K^2$. $\square$

## 2. Extraire axe et angle
$\mathrm{tr}R=1+2\cos\theta$ et, si $\sin\theta\ne0$, $K=(R-R^T)/(2\sin\theta)$. En $\theta=\pi$, $R=2nn^T-I$ donne $n$ au signe près.

## 3. Composition
Non commutative en 3D : en général $R_x(\alpha)R_z(\beta)\ne R_z(\beta)R_x(\alpha)$. Au second ordre (le premier non nul), $R_x(\alpha)R_z(\beta)-R_z(\beta)R_x(\alpha)\simeq\alpha\beta\,[K_x,K_z]$.

![[rotation.gif]]

[[Labo — Rotations]] · [[Quaternions et rotations]] · [[Rotation en mécanique classique]] · [[Exponentielle de matrice]]
