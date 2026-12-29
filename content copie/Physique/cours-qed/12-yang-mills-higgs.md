---
title: "12. Yang-Mills, Goldstone, Higgs"
tags: [higgs, yang-mills, electrofaible]
---

## 12.1 Yang-Mills
$\psi\to U(x)\psi$, $U=e^{i\theta^aT^a}$, $[T^a,T^b]=if^{abc}T^c$. $D_\mu=\partial_\mu-igA^a_\mu T^a$ est covariante si

$$
A_\mu\to UA_\mu U^{-1}-\frac ig(\partial_\mu U)U^{-1}.
$$

$$
F^a_{\mu\nu}=\partial_\mu A^a_\nu-\partial_\nu A^a_\mu+gf^{abc}A^b_\mu A^c_\nu,\qquad\mathcal L=-\tfrac14F^a_{\mu\nu}F^{a\mu\nu}.
$$

Les bosons de jauge interagissent entre eux. Liberté asymptotique de SU(N) : $\beta(g)=-\frac{g^3}{16\pi^2}\left(\frac{11}{3}N-\frac23n_f\right)$ (admis).

## 12.2 Brisure spontanée et théorème de Goldstone
$V(\phi)=-\mu^2|\phi|^2+\lambda|\phi|^4$ a un cercle de minima $|\phi|=v/\sqrt2$, $v^2=\mu^2/\lambda$.

**Théorème.** Chaque générateur brisé donne un boson de masse nulle (symétrie continue globale).
**Preuve** (niveau classique). Invariance : $V_{,a}(\phi)\,(T\phi)_a=0$ pour tout $\phi$. On dérive en $\phi_b$ puis on évalue au minimum $v$ (où $V_{,a}=0$) :

$$
V_{,ab}(v)\,(Tv)_a=0.
$$

Si $Tv\neq0$, c'est un vecteur propre nul de la matrice de masse. $\blacksquare$

![[mexicain.png]]

## 12.3 Mécanisme de Higgs abélien
Symétrie **locale** : $\mathcal L=|D\phi|^2-V-\frac14F^2$. En jauge unitaire $\phi=(v+h)/\sqrt2$ :

$$
|D\phi|^2=\tfrac12(\partial h)^2+\tfrac12q^2(v+h)^2A_\mu A^\mu,
$$

$$
m_A=qv,\qquad m_h=\sqrt{2\lambda}\,v.
$$

Degrés de liberté : $2+2\to3+1$. Le Goldstone devient la polarisation longitudinale. C'est aussi l'effet Meissner : le photon est « massif » dans un supraconducteur.

## 12.4 Modèle de Weinberg-Salam
$SU(2)_L\times U(1)_Y$, doublet $H$ d'hypercharge $1/2$, $\langle H\rangle=(0,v/\sqrt2)^T$,

$$
D_\mu=\partial_\mu-igW^a_\mu\frac{\sigma^a}2-ig'YB_\mu.
$$

$$
|D\langle H\rangle|^2=\frac{v^2}{8}\left[g^2(W_1^2+W_2^2)+(gW_3-g'B)^2\right].
$$

Avec $\tan\theta_W=g'/g$, $Z=c_WW_3-s_WB$, $A=s_WW_3+c_WB$ :

$$
\boxed{m_W=\frac{gv}2,\quad m_Z=\frac{\sqrt{g^2+g'^2}\,v}2,\quad m_\gamma=0},\qquad e=g\sin\theta_W,\quad Q=T_3+Y.
$$

La combinaison non brisée $T_3+Y$ garantit un photon sans masse.

## 12.5 Masses des fermions
Un terme $m\bar ff$ mélange gauche et droite, interdit par $SU(2)_L$. Le couplage de Yukawa $-y_f\bar L Hf_R+\text{h.c.}$ donne

$$
m_f=\frac{y_fv}{\sqrt2},\qquad g_{hff}=\frac{m_f}{v}.
$$

## 12.6 Nombres
| Grandeur | Valeur |
|---|---|
| $v=(\sqrt2G_F)^{-1/2}$ | 246,22 GeV |
| $m_h$ (PDG) | $125{,}20\pm0{,}11$ GeV |
| $m_W$ (PDG 2026) | $80{,}3625\pm0{,}0077$ GeV |
| $m_Z$ | 91,188 GeV |
| $\lambda=m_h^2/2v^2$ | 0,129 |
| $\sin^2\theta_W=1-m_W^2/m_Z^2$ (sur couche) | 0,223 |

## 12.7 Le Higgs et la lumière
$h$ ne porte pas de charge : $h\to\gamma\gamma$ n'existe qu'en boucle ($W$ et quark top, qui interfèrent destructivement). Il est décrit à basse énergie par $hF_{\mu\nu}F^{\mu\nu}$, et ce canal a contribué à la découverte de 2012. La boucle est le cousin direct de la [[11-boucles|polarisation du vide]].

> [!note]
> Le mécanisme de Higgs donne les masses élémentaires. L'essentiel de la masse du proton, et donc de la voile et de l'air, vient de l'énergie de liaison de la QCD.

[[index|Retour au sommaire]]
