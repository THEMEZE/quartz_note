>[!tip]+ Théorème. Si $f$ est continue et localement lipschitzienne en $y$, il existe une unique solution locale de $\dot y=f(t,y)$, $y(t_0)=y_0$.
>*Démonstration.* Sur un cylindre $[t_0-a,t_0+a]\times\bar B(y_0,r)$ avec $|f|\le M$ et constante $k$, soit $T(y)(t)=y_0+\int_{t_0}^tf(s,y(s))ds$. Pour $h<\min(a,r/M,1/k)$, $T$ stabilise les fonctions continues à valeurs dans la boule et $\|Ty-Tz\|_\infty\le kh\|y-z\|_\infty$ avec $kh<1$. Le point fixe de Banach dans cet espace complet conclut. $\square$
## Contre-exemple
$\dot y=3y^{2/3}$, $y(0)=0$ admet $y=0$ et $y=t^3$ : $f$ n'est pas lipschitzienne en $0$.
## Explosion
$\dot y=y^2$, $y(0)=1$ : $y=1/(1-t)$, définie seulement pour $t<1$.
## Liens
[[Équations différentielles]] · déterminisme en [[Mécanique hamiltonienne]]
