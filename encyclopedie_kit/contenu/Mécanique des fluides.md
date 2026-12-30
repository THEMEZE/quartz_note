## 1. Conservation de la masse
$\partial_t\rho+\nabla\cdot(\rho\vec v)=0$ : la variation dans un volume fixe est l'opposé du flux sortant.

## 2. Navier–Stokes incompressible newtonien
$$\rho(\partial_t\vec v+\vec v\cdot\nabla\vec v)=-\nabla P+\eta\Delta\vec v+\rho\vec g,\quad\nabla\cdot\vec v=0.$$
$\eta=0$ : Euler.

## 3. Nombre de Reynolds
$Re=\rho VL/\eta$ compare inertie et viscosité. Deux écoulements incompressibles de même géométrie, à conditions aux limites (et initiales) semblables et de même $Re$, sont semblables (sans surface libre).

## 4. Poiseuille (tube de rayon $R$, régime laminaire établi)
$G=-dP/dz$. L'équation devient $\frac\eta r(rv')'=-G$ ; $v$ régulière en $0$ et nulle en $R$ :
$$v(r)=\frac{G}{4\eta}(R^2-r^2),\qquad Q=\int_0^Rv\,2\pi r\,dr=\frac{\pi GR^4}{8\eta}.$$

## 5. Statut mathématique
La régularité globale en 3D est un problème du millénaire. **Statut au 30 décembre 2026, évolutif :** OpenAI a annoncé le 8 septembre 2026 une explosion en temps fini avec force extérieure lisse ; le [Clay Institute](https://www.claymath.org/year_type/2026/) a écrit que le problème est apparemment résolu, son évaluation étant en cours. La version **sans** force extérieure, à laquelle on pense d'ordinaire, a fait l'objet d'une annonce ultérieure (Alpöge–Buckmaster, novembre 2026) dont je ne connais pas de validation.

[[Physique des ondes]] · [[Phénomènes de transport]] · [[Lois de conservation en dynamique]]
