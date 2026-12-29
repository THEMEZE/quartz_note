---
title: "5. Matrice S, Wick, Feynman, Klein-Nishina"
tags: [qed, feynman, compton]
---

## 5.1 Représentation d'interaction et série de Dyson
$H=H_0+V$. En représentation d'interaction, $i\partial_tU_I=V_I(t)U_I$. L'itération de $U=1-i\int V U$ donne, chaque intégrale ordonnée sur $n$ temps valant $1/n!$ de l'intégrale sur le cube :

$$
S=T\exp\left[-i\int d^4x\,\mathcal H_I(x)\right],\qquad\mathcal H_I=-e\,\bar\psi\cancel{A}\psi.
$$

## 5.2 Théorème de Wick

$$
\begin{gathered}
T(\phi_1\dots\phi_n)=\,:\!\phi_1\dots\phi_n\!:+\text{toutes les contractions},\\
\text{contraction}=\langle0|T\phi_i\phi_j|0\rangle.
\end{gathered}
$$

**Preuve** (récurrence). Vrai pour $n=2$. On suppose les temps ordonnés avec $\phi_1$ le plus tardif et l'on écrit $\phi_1=\phi_1^++\phi_1^-$. On a $T(\phi_1\dots\phi_n)=\phi_1\,T(\phi_2\dots\phi_n)$. $\phi_1^-$ (création) est déjà ordonné. Il faut faire passer $\phi_1^+$ à droite : chaque commutation avec $\phi_j$ produit $[\phi_1^+,\phi_j^-]$, qui est la contraction de $\phi_1$ avec $\phi_j$. $\blacksquare$
Pour les fermions, chaque permutation ajoute un signe $-$.

## 5.3 Règles de Feynman de la QED
| Élément | Facteur |
|---|---|
| vertex | $ie\gamma^\mu$ |
| électron interne | $i(\cancel{p}+m)/(p^2-m^2+i\epsilon)$ |
| photon interne (Feynman) | $-i\eta_{\mu\nu}/(k^2+i\epsilon)$ |
| électron entrant, sortant | $u(p)$, $\bar u(p')$ |
| photon entrant, sortant | $\varepsilon_\mu$, $\varepsilon^*_\mu$ |
| boucle | $\int d^4k/(2\pi)^4$, et $-1$ si fermionique |

Section efficace $2\to2$ :

$$
d\sigma=\frac{|\mathcal M|^2}{4\sqrt{(p\cdot k)^2-m^2M^2}}\,d\Pi_2,
$$

où $M$ est la seconde masse (nulle pour un photon).

## 5.4 Diffusion Compton
Deux diagrammes (voie $s$, voie $u$) :

![[feynman_compton.svg]]

$$
\begin{aligned}i\mathcal M={}&-ie^2\,\bar u(p')\\&\times\left[\cancel{\varepsilon'}^*\frac{\cancel{p}+\cancel{k}+m}{2p\cdot k}\cancel{\varepsilon}+\cancel{\varepsilon}\frac{\cancel{p}-\cancel{k'}+m}{-2p\cdot k'}\cancel{\varepsilon'}^*\right]u(p).\end{aligned}
$$

**Identité de Ward** : en remplaçant $\varepsilon\to k$ et avec $(\cancel{p}-m)u(p)=0$, les deux termes valent $+1$ et $-1$ fois $\bar u'\cancel{\varepsilon'}^*u$ : $k^\mu\mathcal M_\mu=0$.

Dans le repère de l'électron au repos, avec $\varepsilon^0=0$ : $p\cdot\varepsilon=0$, d'où $(\cancel{p}+m)\cancel{\varepsilon} u(p)=0$. L'amplitude se réduit à

$$
\mathcal M\propto\bar u'\left[\frac{\cancel{\varepsilon'}^*\cancel{k}\cancel{\varepsilon}}{2p\cdot k}+\frac{\cancel{\varepsilon}\cancel{k'}\cancel{\varepsilon'}^*}{2p\cdot k'}\right]u.
$$

La conservation $p'=p+k-k'$, mise au carré, donne la **formule de Compton** :

$$
\omega'=\frac{\omega}{1+\frac{\omega}{m}(1-\cos\theta)}.
$$

La somme sur les spins, $\frac12\sum|\bar u'Gu|^2=\frac12\mathrm{Tr}[(\cancel{p'}+m)G(\cancel{p}+m)\bar G]$, se réduit par les traces de $\gamma$ à la **formule de Klein-Nishina**, pour des polarisations linéaires :

$$
\frac{d\sigma}{d\Omega}=\frac{\alpha^2}{4m^2}\left(\frac{\omega'}{\omega}\right)^2\left[\frac{\omega'}{\omega}+\frac{\omega}{\omega'}-2+4(\boldsymbol\varepsilon\cdot\boldsymbol\varepsilon')^2\right].
$$

La moyenne sur les polarisations donne

$$
\frac{d\sigma}{d\Omega}=\frac{\alpha^2}{2m^2}\left(\frac{\omega'}{\omega}\right)^2\left[\frac{\omega'}{\omega}+\frac{\omega}{\omega'}-\sin^2\theta\right].
$$

> [!check] Contrôle numérique
> `python/verif.py` calcule les traces $4\times4$ sans simplification et retrouve la formule fermée à la précision machine.

**Limite de Thomson** $\omega\ll m$ :

$$
\sigma_T=\frac{8\pi}{3}r_e^2,\qquad r_e=\frac{\alpha}{m}\simeq2{,}818\ \text{fm},\qquad\sigma_T=6{,}65\times10^{-29}\ \text{m}^2.
$$

Indépendante de $\omega$ pour un électron **libre**. L'électron **lié** donne $\omega^4$ : c'est le ciel bleu.

**Suite** : [[06-matiere-lumiere]]
