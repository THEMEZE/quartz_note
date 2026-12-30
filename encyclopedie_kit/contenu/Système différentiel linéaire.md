## 1. Variation de la constante
>[!tip]+ $\dot y=Ay+b(t)$, $y(t_0)=y_0$ ($b$ continue) a pour solution
>$$y(t)=e^{(t-t_0)A}y_0+\int_{t_0}^te^{(t-s)A}b(s)\,ds.$$
>*Démonstration.* $\frac d{dt}\big(e^{-tA}y\big)=e^{-tA}(\dot y-Ay)=e^{-tA}b$ ; on intègre ([[Exponentielle de matrice]]). $\square$

## 2. Modes propres
Si $Av=\lambda v$, alors $e^{\lambda t}v$ est solution. $\mathrm{Re}\,\lambda$ règle la croissance, $\mathrm{Im}\,\lambda$ l'oscillation. Un bloc de Jordan ajoute des facteurs polynomiaux en $t$.

## 3. Plan ($2\times2$)
Avec $\tau=\mathrm{tr}A$, $\delta=\det A$ : $\delta<0$ col ; $\delta>0,\tau<0$ stable ; $\delta>0,\tau>0$ instable ; $\tau^2<4\delta$ spirale (centre si $\tau=0$).

[[Stabilité des équilibres]] · [[Oscillateur harmonique]] · [[Vibrations moléculaires]]
