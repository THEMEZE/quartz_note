---
title: QFT 08 Jauge Higgs et Weinberg-Salam
tags: [qft, jauge, yang-mills, goldstone, higgs, weinberg-salam, su2, su3]
---

# QFT 08 — Jauge, Higgs, Weinberg–Salam (avec rappels de groupes)

> [!abstract] En bref
> - Rappels : $SU(2)\to SO(3)$ (revêtement double), représentations $D^j$, Clebsch–Gordan, tableaux de Young / $SU(3)$, casimirs.
> - Yang–Mills : $D_\mu=\partial_\mu+igA_\mu$, $F=\frac1{ig}[D,D]$, auto-interaction des bosons de jauge.
> - Goldstone (classique) : un générateur brisé ⇒ un mode de masse nulle ; **Higgs** : en jauge de Higgs le Goldstone est « mangé », $m_A=qv$.
> - Weinberg–Salam $SU(2)_L\times U(1)_Y$ : $m_W=\frac12gv$, $m_Z=m_W/\cos\theta_W$, photon sans masse, $\rho=1$ ; $m_h=\sqrt{2\lambda}v$.
> - Tout vérifié par les scripts de la source + un recalcul indépendant.

# Partie A — Groupes de symétrie (rappels)

Les symétries internes agissent par représentations unitaires ([[QFT 03 Ligne continue et champ scalaire]], Noether). Théorie complète : [[Maths 08 Groupes et algebres de Lie]].

**$SU(2)\to SO(3)$.** $\rho(U)$ défini par $\vec x'\!\cdot\!\vec\sigma=U(\vec x\!\cdot\!\vec\sigma)U^\dagger$ est un morphisme surjectif $SU(2)\to SO(3)$ de noyau $\{\pm\mathbf 1\}$ ; $U=e^{-i\frac\theta2\hat n\cdot\vec\sigma}\mapsto$ rotation d'angle $\theta$ autour de $\hat n$. $SU(2)\simeq S^3$ simplement connexe ⇒ revêtement universel à 2 feuillets.

> [!success]- Preuve
> $\vec x\cdot\vec\sigma$ = hermitiennes de trace nulle, $\det=-|\vec x|^2$ conservé ⇒ $\rho(U)\in O(3)$, et $SU(2)$ connexe ⇒ $SO(3)$. Noyau : $U$ commute avec tous les $\sigma^i$ ⇒ $U=\lambda\mathbf 1$, $\lambda=\pm1$. Surjectivité : $e^{-i\frac\theta2\sigma_3}\sigma_1e^{i\frac\theta2\sigma_3}=\cos\theta\,\sigma_1+\sin\theta\,\sigma_2$ (vérifié) ; 3 axes engendrent $SO(3)$.

**Représentations de $\mathfrak{su}(2)$.** $[J_i,J_j]=i\epsilon_{ijk}J_k$ ; irréductibles de dimension finie : $D^j$, $j\in\frac12\mathbb N$, $\dim=2j+1$, $J_3|j,m\rangle=m|j,m\rangle$, $J_\pm|j,m\rangle=\sqrt{j(j+1)-m(m\pm1)}\,|j,m\pm1\rangle$, $\vec J^2=j(j+1)$ ; seules les $j$ entières passent à $SO(3)$.

**Clebsch–Gordan.** $D^{j_1}\otimes D^{j_2}=\bigoplus_{J=|j_1-j_2|}^{j_1+j_2}D^J$ sans multiplicité. Ex. : $\frac12\otimes\frac12=0\oplus1$ ; $1\otimes1=0\oplus1\oplus2$.

> [!success]- Preuve (caractères)
> $\chi_j(\theta)=\sum_{m=-j}^je^{-im\theta}$ ; pour $j_1\ge j_2$, $M\ge0$ : $N(M)=\#\{m_1+m_2=M\}$ vaut $2j_2+1$ si $M\le j_1-j_2$, $j_1+j_2-M+1$ ensuite. $N(M)-N(M+1)=1$ ssi $j_1-j_2\le M\le j_1+j_2$, sinon $0$ : c'est la multiplicité de $D^M$ (plus hauts poids). Égalité des caractères + complète réductibilité (groupe compact) ⇒ isomorphisme.

**Young et $SU(N)$.** Contenu $c(i,j)=j-i$, équerre $h(i,j)$ ; $\dim S_\lambda=\prod_{(i,j)\in\lambda}\frac{N+c(i,j)}{h(i,j)}$ (preuve : Schur–Weyl / Weyl, non redonnée ; vérifiée numériquement pour $N=2,3,4$). Pour $N=3$ :

| $\lambda$ | $(1)$ | $(2)$ | $(1,1)$ | $(3)$ | $(2,1)$ | $(1,1,1)$ |
|---|---|---|---|---|---|---|
| dim | $\mathbf 3$ | $\mathbf 6$ | $\bar{\mathbf 3}$ | $\mathbf{10}$ | $\mathbf 8$ | $\mathbf 1$ |

$\mathbf 3\otimes\bar{\mathbf 3}=\mathbf 1\oplus\mathbf 8$, $\mathbf 3\otimes\mathbf 3=\bar{\mathbf 3}\oplus\mathbf 6$, $\mathbf 3^{\otimes3}=\mathbf 1\oplus\mathbf 8\oplus\mathbf 8\oplus\mathbf{10}$ ($27=1+8+8+10$).

**$SU(3)$.** $T^a=\lambda^a/2$ (Gell-Mann), $[T^a,T^b]=if^{abc}T^c$, $f^{123}=1$, $f^{147}=-f^{156}=f^{246}=f^{257}=f^{345}=-f^{367}=\frac12$, $f^{458}=f^{678}=\frac{\sqrt3}2$ ; rang 2 ; $f^{acd}f^{bcd}=3\delta^{ab}$. Casimir $C_2(\lambda)=\frac12\big(nN-\frac{n^2}N+\sum\lambda_i^2-\sum\lambda_j'^2\big)$ : $C_2(\mathbf 3)=\frac43$, $C_2(\mathbf 8)=3$, $C_2(\mathbf 6)=\frac{10}3$, $C_2(\mathbf{10})=6$ (vérifiés). Saveur : $u,d,s\in\mathbf 3$, mésons $\mathbf 1\oplus\mathbf 8$, baryons $\mathbf 1\oplus\mathbf 8\oplus\mathbf 8\oplus\mathbf{10}$ (saveur seule) ; la couleur est un $SU(3)$ **exact de jauge** ([[Livre YM1 Champs de jauge et instantons]]). Isospin : $\pi^\pm,\pi^0$ forment un $I=1$ ; $\phi=\frac1{\sqrt2}(\phi_1+i\phi_2)$ décrit $\pi^\pm$ via $U(1)\subset SU(2)$.

# Partie B — Théories de jauge

## B.1 Yang–Mills

Générateurs hermitiens $T^a$, $[T^a,T^b]=if^{abc}T^c$, $\psi\to U(x)\psi$, $U=e^{i\alpha^a(x)T^a}$. Cas $U(1)$ : $D_\mu=\partial_\mu+iqA_\mu$, $\psi\to e^{-iq\Lambda}\psi$, $A\to A+\partial\Lambda$ ([[QFT 05 Electromagnetisme et photons]]).

> [!info] Théorème (Yang–Mills)
> $A_\mu=A_\mu^aT^a$, $D_\mu=\partial_\mu+igA_\mu$. Avec $A'_\mu=UA_\mu U^{-1}+\frac ig(\partial_\mu U)U^{-1}$, $D'_\mu\psi'=UD_\mu\psi$. Le tenseur
> $$F_{\mu\nu}=\tfrac1{ig}[D_\mu,D_\nu]=\partial_\mu A_\nu-\partial_\nu A_\mu+ig[A_\mu,A_\nu],\quad F^a_{\mu\nu}=\partial_\mu A^a_\nu-\partial_\nu A^a_\mu-gf^{abc}A^b_\mu A^c_\nu$$
> vérifie $F'=UFU^{-1}$ ; $\mathcal L=-\frac14F^a_{\mu\nu}F^{a\mu\nu}+\bar\psi(i\slashed D-m)\psi$ est invariant. Couplage $-gA^a_\mu\bar\psi\gamma^\mu T^a\psi$. Termes cubique/quartique en $A$ : auto-interaction sans analogue en QED.

> [!success]- Preuve
> $(\partial_\mu+igA'_\mu)U\psi=U\partial_\mu\psi+(\partial_\mu U)\psi+igUA_\mu\psi-(\partial_\mu U)\psi=UD_\mu\psi$. Donc $[D'_\mu,D'_\nu]U=U[D_\mu,D_\nu]$. Développement : $[D_\mu,D_\nu]=ig(\partial_\mu A_\nu-\partial_\nu A_\mu)-g^2[A_\mu,A_\nu]$ et $[T^b,T^c]=if^{bca}T^a$ ⇒ composantes (signe $-gf$ cohérent avec $D=\partial+igA$ ; avec $D=\partial-igA$ on trouverait $+gf$).

> [!tip]- Pas de terme de masse
> $\frac12m^2A^a_\mu A^{a\mu}$ n'est pas invariant sous $A\to A+\partial\alpha$ : jauge ⇒ masse nulle. La brisure spontanée contourne cela.

## B.2 Brisure spontanée, Goldstone

$\vec\varphi\in\mathbb R^n$, $V$ invariant sous $G$ ($\varphi\mapsto e^{i\alpha T}\varphi$, $iT$ réelle antisymétrique). Le vide $\varphi_0$ a pour stabilisateur $H\subset G$.

> [!info] Théorème (Goldstone, classique)
> $m^2_{ij}=\partial_i\partial_jV(\varphi_0)$. Si $T^a\varphi_0\neq0$, alors $T^a\varphi_0$ est vecteur propre de $m^2$ de valeur propre $0$ ; il y a au moins $\dim G-\dim H$ modes de masse nulle.

> [!success]- Preuve
> $\partial_iV(\varphi)(iT\varphi)_i=0$ ∀$\varphi$ ; dériver en $\varphi_j$ : $\partial_i\partial_jV(iT\varphi)_i+\partial_iV(iT)_{ij}=0$ ; en $\varphi_0$ ($\partial V=0$) : $m^2(iT\varphi_0)=0$. Indépendance des $T^a\varphi_0$ hors de l'algèbre de $H$.

Quantique : théorème de Goldstone–Nambu–Salam–Weinberg (hypothèses de causalité/positivité, cité de mémoire). Pour $U(1)$ le Goldstone est la phase $\theta$ de $\varphi=\frac1{\sqrt2}(v+h)e^{i\theta/v}$ ; c'est le **phonon de Bogoliubov** d'un condensat ([[QFT 09 Ponts phonons Bogoliubov et Lieb-Liniger]]).

**Chapeau mexicain.** $\phi\in\mathbb C$, $V=\mu^2|\phi|^2+\lambda|\phi|^4$, $\mu^2<0$ : minimum $|\phi|=v/\sqrt2$, $v^2=-\mu^2/\lambda$. Avec $\phi=\frac1{\sqrt2}(v+h)e^{i\theta/v}$ : $V=\lambda v^2h^2+\lambda vh^3+\frac\lambda4h^4$, $m_h^2=2\lambda v^2=-2\mu^2$, $\theta$ sans masse (Hessien numérique : valeurs propres $0$ et $2\lambda v^2$ à $10^{-6}$ relatif).

## B.3 Mécanisme de Higgs (abélien)

$\mathcal L=-\frac14F^2+|D_\mu\phi|^2-V(\phi)$, $D_\mu=\partial_\mu+iqA_\mu$. En jauge unitaire ($\theta=0$ via $\phi\to e^{-i\theta/v}\phi$, $A\to A+\frac1{qv}\partial\theta$) :
$$\mathcal L=-\tfrac14F^2+\tfrac12q^2v^2A^2+\tfrac12(\partial h)^2-\tfrac12m_h^2h^2+q^2vhA^2+\tfrac12q^2h^2A^2-\lambda vh^3-\tfrac\lambda4h^4,$$
**$m_A=qv$**, le Goldstone disparaît. Degrés de liberté : $2+2=4\to3+1=4$.

> [!success]- Preuve
> $\phi=\frac1{\sqrt2}(v+h)$ : $D_\mu\phi=\frac1{\sqrt2}[\partial_\mu h+iqA_\mu(v+h)]$, $|D\phi|^2=\frac12(\partial h)^2+\frac12q^2A^2(v+h)^2$ ; le terme $\frac12q^2v^2A^2$ est un terme de Proca. Potentiel : $\lambda v^2h^2+\lambda vh^3+\frac\lambda4h^4$.

La renormalisabilité est conservée car la masse vient de la brisure spontanée ('t Hooft–Veltman, cité de mémoire).

## B.4 Weinberg–Salam $SU(2)_L\times U(1)_Y$

Doublet $\varphi=(\varphi^+,\varphi^0)^\top$, $Y=\frac12$, $D_\mu=\partial_\mu-ig\frac{\sigma^a}2W^a_\mu-ig'YB_\mu$, $V=\mu^2\varphi^\dagger\varphi+\lambda(\varphi^\dagger\varphi)^2$, vide $\frac1{\sqrt2}(0,v)^\top$, $Q=T_3+Y$ préservée. (Convention de signe opposée au $D=\partial+iqA$ ci-dessus : le terme en $A$ est $+eQA$, i.e. $e=-q$ au sens de B.3.)

> [!info] Théorème (spectre)
> $W^\pm=\frac1{\sqrt2}(W^1\mp iW^2)$ : $m_W=\frac12gv$. $Z=\cos\theta_WW^3-\sin\theta_WB$ : $m_Z=\frac12\sqrt{g^2+g'^2}v=m_W/\cos\theta_W$, $\tan\theta_W=g'/g$. $A=\sin\theta_WW^3+\cos\theta_WB$ : sans masse, $e=g\sin\theta_W=g'\cos\theta_W$. $\rho=\frac{m_W^2}{m_Z^2\cos^2\theta_W}=1$. $m_h=\sqrt{2\lambda}\,v$. Degrés de liberté : $3\times2+2+4=12\to3\times3+2+1=12$.

> [!success]- Preuve
> $(gW^a\sigma^a+g'B)\binom01=\binom{g(W^1-iW^2)}{-gW^3+g'B}$, d'où
> $$|D_\mu\varphi_0|^2=\frac{v^2}8\Big[g^2((W^1)^2+(W^2)^2)+(gW^3-g'B)^2\Big]=\frac{g^2v^2}4W^+W^-+\frac{(g^2+g'^2)v^2}8Z^2.$$
> Comparaison avec $m_W^2W^+W^-+\frac12m_Z^2Z^2$. Couplage : $W^3=\cos\theta_WZ+\sin\theta_WA$, $B=-\sin\theta_WZ+\cos\theta_WA$ ⇒ terme en $A$ : $(g\sin\theta_WT_3+g'\cos\theta_WY)A=eQA$.
> Matrice de masse de $(W^3,B)$ : $\frac{v^2}4\begin{pmatrix}g^2&-gg'\\-gg'&g'^2\end{pmatrix}$, valeurs propres $0$ et $\frac{(g^2+g'^2)v^2}4$ ; vecteur propre nul $\propto(g',g)$.

Numérique (indicatif, mesures de mémoire, non vérifiées) : $g\simeq0{,}65$, $v\simeq246$ GeV ⇒ $m_W\simeq80$ GeV (recalcul : $79{,}95$) ; $\sin^2\theta_W\simeq0{,}23$ ⇒ $m_Z\simeq91$ GeV (recalcul : $91{,}1$ ; le script de la source avec $g'=0{,}35$ donne $90{,}8$) ; $m_h\simeq125$ GeV. Fermions (Yukawa, CKM) : non traité dans la source (Salati IV incomplet).

> [!question]- Piste
> Version non abélienne rigoureuse : champs de jauge sur réseau, instantons, écart de masse — [[Livre YM1 Champs de jauge et instantons]], [[Livre YM2 Axiomes reseau et ecart de masse]]. Fermions couplés : [[QFT 06 Champ de Dirac]]. Matrice $S$ électrofaible : [[QFT 07 Matrice S et diffusion]].

## Voir aussi
[[Maths 08 Groupes et algebres de Lie]] · [[QFT 05 Electromagnetisme et photons]] · [[QFT 06 Champ de Dirac]] · [[QFT 09 Ponts phonons Bogoliubov et Lieb-Liniger]] · [[Livre YM1 Champs de jauge et instantons]] · [[QFT 01 Mecanique analytique et relativiste]]

> [!warning]- Erreurs corrigées dans les sources
> - Aucune erreur mathématique dans les chapitres groupes/jauge : tout a été recalculé (hook-content, casimirs, $f^{abc}$, Higgs abélien, masses WS).
> - **`val/chk_ws.py`** : l'étiquette « attendu $g'/g=0{,}538$ » est incorrecte : le vecteur sans masse affiché est $(1;\,1{,}857)=(1;\,g/g')$, proportionnel à $(g',g)$ comme le dit le texte. Le texte est juste, l'étiquette du script non.
> - Précision : $e=-q$ entre les conventions $D=\partial+iqA$ (B.1, B.3) et $D=\partial-igW\dots$ (B.4), non signalé par la source.
> - Erratum source n°8 (section WS « presque vide ») : complétée ici par la dérivation des masses. Valeurs numériques expérimentales de mémoire.
> - Formule des équerres : non démontrée (vérifiée numériquement seulement).
