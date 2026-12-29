---
tags: [systeme]
---
# Bille rebondissante
Plateau $A\cos\Omega t$, restitution $\mu$, $\Gamma=A\Omega^2/g$.

## Loi de choc
$$v^+-\dot s=-\mu(v^--\dot s)$$

## Collage
Contact : $\Gamma\cos\theta\le1$. Décollage : $\theta_r=2\pi-\arccos(1/\Gamma)$.

## Orbites de période $\rho T$
$\sin\theta^*=-\rho\Gamma_c/\Gamma$, $\Gamma_c=\pi\frac{1-\mu}{1+\mu}$.

$$DF=\begin{pmatrix}1&1+\mu\\-\frac{K}{1+\mu}&\mu^2-K\end{pmatrix},\ K=(1+\mu)^2\Gamma\cos\theta^*,\ \det=\mu^2$$

> [!success] Théorème
> Stable ⇔ $\rho\Gamma_c<\Gamma<\sqrt{\rho^2\Gamma_c^2+\big(\tfrac{2(1+\mu^2)}{(1+\mu)^2}\big)^2}$ (branche $\cos\theta^*>0$).

> [!success] Théorème
> Deux épisodes de collage ⇒ mouvement périodique (l'état au décollage est toujours le même).

## Valeurs ($\mu=0{,}53$, 30 Hz)
| | Γ | A (mm) |
|---|---|---|
| naissance | 0,965 | 0,272 |
| T→2T | 1,4591 | 0,4107 |
| 2T→4T | 1,5977 | 0,4497 |
| 4T→8T | 1,6263 | 0,4577 |
| chaos étudié | 1,66 | 0,467 |
| collage, 6T | 2,5937 | 0,73 |

![[bille_periode_T.gif]]
![[bille_periode_2T.gif]]
![[bille_chaos.gif]]
![[bif_global.png]]
![[attracteur.png]]
