---
tags: [theoreme]
---
# Stabilité de $\dot x=Ax$
$\tau=\operatorname{tr}A$, $\delta=\det A$, $\Delta=\tau^2-4\delta$.

> [!success] Théorème
> Asymptotiquement stable ⇔ $\Re\lambda<0$ pour toutes. Stable ⇔ $\Re\lambda\le0$ et les $\Re\lambda=0$ semi-simples.

| conditions | nom | stabilité |
|---|---|---|
| $\delta<0$ | col | instable |
| $\delta>0,\Delta>0$ | nœud | signe de $\tau$ |
| $\Delta<0,\tau\ne0$ | foyer | signe de $\tau$ |
| $\tau=0,\delta>0$ | centre | stable |
| $\Delta=0$, $A=\lambda I\ne0$ | étoile | signe de $\lambda$ |
| $\Delta=0$, $A\ne\lambda I$, $\tau\ne0$ | nœud dégénéré | signe de $\tau$ |
| $\delta=0,\tau\ne0$ | droite de points fixes | stable si $\tau<0$ |
| $\tau=\delta=0$, $A\ne0$ | mouvement uniforme | instable |
| $A=0$ | tout fixe | stable |

![[diagramme_poincare.png]]

## Au-delà du linéaire
- Lyapunov : $V>0$, $\dot V\le0$ ⇒ stable
- Centre linéaire : non conclusif ($\dot r=ar^3$)
- Routh–Hurwitz (degré 3) : $a_1>0,\ a_3>0,\ a_1a_2>a_3$
- Orbite périodique : multiplicateurs de Floquet

Voir [[Point fixe et linéarisation]], [[Pendule amorti]].
