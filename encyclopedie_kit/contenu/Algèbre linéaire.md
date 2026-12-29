## 1. Cadre
Espace vectoriel $E$ sur $\mathbb K$, dual $E^*$, base $(e_i)$, base duale $e^i(e_j)=\delta^i_j$.

## 2. Théorème du rang
>[!tip]+ $\dim E=\dim\ker u+\mathrm{rg}\,u$ (dimension finie).
>*Démonstration.* Compléter une base de $\ker u$ ; les images des vecteurs ajoutés forment une base de $\mathrm{Im}\,u$. $\square$

## 3. Changement de base
$e'_j=P^i{}_je_i$ : les composantes varient en $v'=P^{-1}v$, les formes en $\omega'=\omega P$, les endomorphismes en $A'=P^{-1}AP$ ([[Tenseur]]).

## 4. Diagonalisation
>[!tip]+ Des vecteurs propres de valeurs propres distinctes sont libres.
>*Démonstration.* Prendre une relation $\sum c_iv_i=0$ de longueur minimale, appliquer $A-\lambda_1I$ : on obtient une relation plus courte. $\square$

Donc $n$ valeurs propres distinctes en dimension $n$ suffisent. Contre-exemple général : $\begin{pmatrix}0&1\\0&0\end{pmatrix}$ n'est pas diagonalisable. Le cas hermitien est traité dans [[Espace de Hilbert]].

## 5. Décomposition en valeurs singulières
>[!tip]+ Toute matrice $A\in M_{m,n}(\mathbb C)$ s'écrit $U\Sigma V^\dagger$, $U,V$ unitaires, $\Sigma$ diagonale positive.
>*Démonstration.* Diagonaliser $A^\dagger A\ge0$ : base $(v_i)$, valeurs $\sigma_i^2$. Les $u_i=Av_i/\sigma_i$ ($\sigma_i>0$) sont orthonormés ; on complète. $\square$

## 6. Moindres carrés
$\min\|Ax-b\|$ : $Ax$ est la projection de $b$ sur $\mathrm{Im}A$, donc $A^\dagger Ax=A^\dagger b$. Solution unique ssi $\ker A=0$.

Suite : [[Exponentielle de matrice]] · [[Probabilités]]
