---
title: "11. Boucles et renormalisation"
tags: [qed, renormalisation, g-2]
---

## 11.1 Outils
**Paramètres de Feynman** : $\dfrac1{AB}=\displaystyle\int_0^1\frac{dx}{[xA+(1-x)B]^2}$.

**Régularisation dimensionnelle** (rotation de Wick, $d=4-2\epsilon$) :

$$
\int\frac{d^dk_E}{(2\pi)^d}\frac1{(k_E^2+\Delta)^n}=\frac{\Gamma(n-d/2)}{(4\pi)^{d/2}\Gamma(n)}\Delta^{d/2-n}.
$$

## 11.2 Polarisation du vide
L'identité de Ward impose $\Pi^{\mu\nu}(q)=(q^2\eta^{\mu\nu}-q^\mu q^\nu)\,\Pi(q^2)$. La trace de la boucle électronique, après paramètre de Feynman et $\Delta=m^2-x(1-x)q^2$, donne

$$
\Pi(q^2)=-\frac{2\alpha}{\pi}\int_0^1dx\,x(1-x)\left[\frac1\epsilon-\gamma_E+\ln\frac{4\pi\mu^2}{\Delta}\right].
$$

La resommation donne le propagateur $\propto1/q^2[1-\Pi(q^2)]$. On fixe la charge à $q^2=0$ : $\hat\Pi=\Pi(q^2)-\Pi(0)$, **finie** :

$$
\hat\Pi(q^2)=\frac{2\alpha}{\pi}\int_0^1dx\,x(1-x)\ln\frac{m^2-x(1-x)q^2}{m^2}.
$$

**Charge courante.** Pour $-q^2=Q^2\gg m^2$ :

$$
\boxed{\alpha(Q^2)=\frac{\alpha}{1-\frac{\alpha}{3\pi}\ln\frac{Q^2}{e^{5/3}m^2}}}
$$

La charge croît à courte distance (écrantage). Fonction bêta : $\beta(e)=e^3/12\pi^2$.

**Uehling.** Pour $|q^2|\ll m^2$, $\int x^2(1-x)^2=1/30$ donne $\hat\Pi\simeq-\frac{\alpha}{15\pi}\frac{q^2}{m^2}$, d'où

$$
V(r)=-\frac{\alpha}{r}-\frac{4\alpha^2}{15m^2}\delta^3(\mathbf r),
$$

une part du déplacement de Lamb ($-27$ MHz pour $2S_{1/2}$).

**Partie imaginaire** : $\mathrm{Im}\,\hat\Pi\ne0$ pour $q^2>4m^2$, seuil de création $e^+e^-$ (théorème optique, comme au [[06-matiere-lumiere|chapitre 6]]).

## 11.3 Auto-énergie et vertex
$\Sigma(p)$ renormalise la masse et le champ ; la masse physique est le pôle : $\cancel{p}-m_0-\Sigma=0$. Le vertex se décompose en

$$
\Gamma^\mu=\gamma^\mu F_1(q^2)+\frac{i\sigma^{\mu\nu}q_\nu}{2m}F_2(q^2).
$$

Ward-Takahashi donne $Z_1=Z_2$ : la charge est universelle.

## 11.4 Moment magnétique anomal (Schwinger)
La boucle à un photon, projetée sur la structure $\sigma^{\mu\nu}q_\nu$ (identité de Gordon), est finie. Avec $\Delta=(1-z)^2m^2-xyq^2$ :

$$
F_2(q^2)=\frac\alpha{2\pi}\int_0^1dx\,dy\,dz\,\delta(x+y+z-1)\frac{2m^2z(1-z)}{\Delta}.
$$

En $q^2=0$, l'intégration sur $x,y$ donne un facteur $(1-z)$ :

$$
F_2(0)=\frac\alpha{2\pi}\int_0^1dz\,\frac{2z}{1}=\boxed{\frac{\alpha}{2\pi}\simeq0{,}001\,161}
$$

donc $g=2(1+F_2(0))$.

## 11.5 Lumière par lumière : Euler-Heisenberg
En intégrant l'électron, pour des champs lents et $\hbar=c=1$ :

$$
\mathcal L_{\rm eff}=\frac{E^2-B^2}2+\frac{2\alpha^2}{45m^4}\left[(E^2-B^2)^2+7(\mathbf E\cdot\mathbf B)^2\right].
$$

(Résultat admis.) Le vide est un milieu non linéaire, lien direct avec l'optique non linéaire. Champ critique : $E_c=m^2c^3/e\hbar\simeq1{,}3\times10^{18}$ V/m.

## 11.6 Renormalisabilité
Degré superficiel de divergence en QED : $D=4-\frac32N_e-N_\gamma$. Seul un nombre fini de fonctions divergent, absorbables dans $m$, $e$ et les normalisations des champs. La preuve à tous les ordres (BPHZ) est admise.

**Suite** : [[12-yang-mills-higgs]]
