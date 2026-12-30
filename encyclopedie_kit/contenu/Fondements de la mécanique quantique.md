## 1. Faits que la physique classique n'explique pas
| Fait | Relation |
|---|---|
| Corps noir (Planck) | $E=h\nu$ |
| Effet photoélectrique | $E_{c,\max}=h\nu-W$ |
| Diffraction des électrons | $\lambda=h/p$ |
| Raies atomiques | $h\nu=E_i-E_f$ |
| Stern–Gerlach | deux taches : spin $\tfrac12$ |

## 2. Superposition
Aux fentes d'Young, on additionne des **amplitudes** : $|\psi_1+\psi_2|^2=|\psi_1|^2+|\psi_2|^2+2\,\mathrm{Re}(\overline{\psi_1}\psi_2)$. Le dernier terme donne les franges.

## 3. Schrödinger et Born
L'onde $e^{i(px-Et)/\hbar}$ avec $E=p^2/2m+V$ suggère (heuristique, pas une démonstration)
$$i\hbar\,\partial_t\psi=-\frac{\hbar^2}{2m}\Delta\psi+V\psi.$$
$|\psi|^2$ est une densité de probabilité.
>[!tip]+ La probabilité totale se conserve ($V$ réel).
>*Démonstration.* L'équation et sa conjuguée donnent $\partial_t|\psi|^2+\nabla\cdot\vec j=0$, avec $\vec j=\dfrac{\hbar}{m}\mathrm{Im}(\overline\psi\nabla\psi)$. On intègre, en supposant le flux nul à l'infini. $\square$

## 4. Puits infini de largeur $L$
$\psi''=-k^2\psi$, $\psi(0)=\psi(L)=0$ imposent $kL=n\pi$, $n\ge1$ :
$$\psi_n=\sqrt{\tfrac2L}\sin\frac{n\pi x}L,\qquad E_n=\frac{n^2\pi^2\hbar^2}{2mL^2}.$$
La quantification vient des conditions aux limites ([[Séries de Fourier]]).

Suite : [[Espace de Hilbert]] · [[Physique des ondes]]
