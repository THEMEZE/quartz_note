## 1. Définition
$e^{A}=\sum_{k\ge0}A^k/k!$, normalement convergente car $\|A^k\|\le\|A\|^k$.

## 2. Équation différentielle
>[!tip]+ $x(t)=e^{tA}x_0$ est l'unique solution de $\dot x=Ax$, $x(0)=x_0$.
>*Démonstration.* On dérive la série terme à terme. Si $y$ est une solution, $(e^{-tA}y)'=e^{-tA}(-Ay+Ay)=0$. $\square$

## 3. Propriétés
- Si $AB=BA$ alors $e^{A+B}=e^Ae^B$ (faux en général).
- $(e^A)^{-1}=e^{-A}$.
- $\det e^A=e^{\mathrm{tr}A}$ : trigonaliser sur $\mathbb C$, les valeurs diagonales de $e^A$ sont les $e^{\lambda_i}$.

Si $A$ est antisymétrique réelle, $e^A\in SO(n)$ ; si $H=H^\dagger$, $e^{-iH}$ est unitaire ([[Groupe de Lie]]).

## 4. Calcul pratique
$A=PDP^{-1}\Rightarrow e^A=Pe^DP^{-1}$. En général, $A=D+N$ (Dunford, $DN=ND$) : $e^A=e^D\sum_{k<n}N^k/k!$.
>[!example]- Rotation plane
>$J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, $J^2=-I$, donc $e^{\theta J}=\cos\theta\,I+\sin\theta\,J$.

## 5. Où elle apparaît
[[Système différentiel linéaire]] · [[Matrice de rotation]] · évolution $e^{-itH/\hbar}$ ([[Rotation en mécanique quantique]]).
