## 1. Définition
$O(n)=\{R:\ R^TR=I\}$, $SO(n)=\{R\in O(n):\det R=1\}$. $\det R=\pm1$ sur $O(n)$ : deux composantes. $\dim SO(n)=n(n-1)/2$.

## 2. Algèbre de Lie
En dérivant $R^TR=I$ en l'identité : $\mathfrak{so}(n)=\{A:A^T=-A\}$ ([[Algèbre de Lie]]).

## 3. Théorème d'Euler
>[!tip]+ Tout $R\in SO(3)$ fixe un axe.
>*Démonstration.* $\det(R-I)=\det(R^T)\det(R-I)=\det(I-R^T)=\det(I-R)=-\det(R-I)$ en dimension impaire, donc $\det(R-I)=0$. $\square$

## 4. Forme normale (admise)
En base orthonormée adaptée, $R\in SO(n)$ est diagonale par blocs de rotations planes, plus un $1$ si $n$ est impair.

[[Matrice de rotation]] · [[Groupe de Lie]] · [[SU(2) et SO(3)]] · [[Groupe ponctuel]]
