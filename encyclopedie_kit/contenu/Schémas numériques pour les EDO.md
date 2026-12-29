| Schéma | Pas | Ordre global |
|---|---|---|
| Euler explicite | $y_{n+1}=y_n+hf(y_n)$ | 1 |
| RK4 | quatre évaluations de $f$ | 4 |
| Störmer–Verlet ($\ddot q=a(q)$) | $v_{n+\frac12}=v_n+\frac h2a_n$, $q_{n+1}=q_n+hv_{n+\frac12}$, $v_{n+1}=v_{n+\frac12}+\frac h2a_{n+1}$ | 2 |
>[!tip]+ Euler explicite multiplie l'énergie de l'oscillateur $\dot q=p,\ \dot p=-q$ par $1+h^2$ à chaque pas.
>*Démonstration.* $(q+hp)^2+(p-hq)^2=(1+h^2)(q^2+p^2)$. $\square$

Verlet est **symplectique** : l'énergie oscille sans dériver sur les temps longs (pour $h\omega<2$), voir [[Théorème de Liouville]].
## Liens
[[Python — Atlas scientifique]] · [[Labo — Équations différentielles]]
