Équilibre : $f(y^*)=0$, $A=Df(y^*)$.
>[!tip]+ Si toutes les valeurs propres de $A$ ont $\mathrm{Re}\,\lambda<0$, $y^*$ est asymptotiquement stable ; s'il en existe une avec $\mathrm{Re}\,\lambda>0$, il est instable. (Admis.) Avec $\mathrm{Re}\,\lambda=0$, on ne conclut pas.
## Lyapunov
Si $V$ a un minimum strict en $y^*$ et $\dot V=\nabla V\cdot f\le0$, alors $y^*$ est stable (un petit sous-niveau de $V$ est positivement invariant).
>[!example]- Pendule amorti
>$\ddot\theta+\gamma\dot\theta+\omega_0^2\sin\theta=0$, $E=\tfrac12\dot\theta^2+\omega_0^2(1-\cos\theta)$, $\dot E=-\gamma\dot\theta^2\le0$.
## Liens
[[Rotation en mécanique classique]] · [[Descente de gradient]] ($V=L$)
