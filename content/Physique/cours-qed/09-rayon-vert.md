---
title: "9. Le rayon vert"
tags: [refraction, rayon-vert, mirage]
---

## 9.1 L'indice vient de la diffusion vers l'avant
Une lame mince de molécules, éclairée par $E_0e^{ikz}$, rayonne des ondelettes dont la somme cohérente (intégrale de Fresnel) vaut $i\frac{k}{2\varepsilon_0}N\alpha E_0\,dz$. L'onde totale est $E_0e^{ikz}(1+ik(n-1)dz)$ :

$$
n-1=\frac{N\alpha(\omega)}{2\varepsilon_0}.
$$

Avec $\alpha(\omega)\simeq\alpha(0)(1+\omega^2/\omega_0^2)$ on obtient **Cauchy**, $n-1=A(1+B/\lambda^2)$. Pour l'air : $A\simeq2{,}88\times10^{-4}$, $B\simeq5{,}67\times10^{-15}$ m². Le code utilise la formule d'Edlén, plus précise.

## 9.2 Invariant de Bouguer
Principe de Fermat : $\delta\int n(r)\sqrt{1+r^2\theta'^2}\,dr=0$. Le lagrangien ne dépend pas de $\theta$ (symétrie de rotation, donc Noether) :

$$
\boxed{n(r)\,r\sin\zeta=\text{cste}}
$$

où $\zeta$ est l'angle avec la verticale locale.

## 9.3 Réfraction totale
De l'invariant, on tire la déviation

$$
\mathcal R=-\int_{n_0}^{1}\tan\zeta\,\frac{dn}{n}.
$$

À l'horizon, pour $n-1=\delta e^{-h/H}$ et $\delta\ll H/R$ :

$$
\mathcal R\simeq\delta\sqrt{\frac{\pi R}{2H}}.
$$

Avec $H=8{,}4$ km cette formule donne $33'$, proche des $34'$ usuels. L'accord doit beaucoup au choix d'atmosphère : le gradient de température près du sol change sensiblement le résultat réel. Au premier ordre, $\mathcal R\propto n-1$, donc

$$
\Delta\mathcal R=\mathcal R\,\frac{n(520)-n(650)}{n(550)-1}\simeq16''.
$$

L'approximation linéaire sous-estime la dispersion à l'horizon, où $\mathcal R$ croît plus vite que $\delta$ (rayon presque piégé, $R/R_c=-R\,dn/dr$ non négligeable).

## 9.4 Pourquoi le vert
Au coucher, le disque rouge disparaît le premier, puis le jaune, puis le vert, puis le bleu.

1. **Dispersion** : favorise le bleu comme dernière image.
2. **Extinction** : à $m=38$, $I_{520}/I_{450}\approx40$ par Rayleigh seul. Le bleu est très affaibli.
3. **Ozone** : retire du jaune-orangé et renforce le contraste du vert.

Avec un air exceptionnellement pur (en altitude), le **rayon bleu** existe.

## 9.5 Pourquoi il faut un mirage
> [!warning] La dispersion seule ne suffit pas à l'œil nu
> $16''$ est inférieur au pouvoir séparateur de l'œil, environ $60''$. Le liseré vert existe (visible aux jumelles ou au télescope, **jamais en regardant le Soleil haut**), mais le « flash » vu à l'œil nu demande un **mirage** qui grossit verticalement le liseré.

Couche à gradient thermique fort (mirage inférieur sur mer chaude, ou inversion). La courbure d'un rayon presque horizontal vaut $\kappa=-dn/dh$ ; avec $n-1\propto P/T$ :

$$
\kappa=\frac{n-1}{T}\left(\frac{Mg}{R_{\rm gaz}}+\frac{dT}{dh}\right).
$$

Pour $dT/dh\simeq+0{,}13$ K/m (forte inversion), $\kappa\simeq1/R_T$ : le rayon suit la courbure de la Terre (piégeage).

## 9.6 Durée
Vitesse de descente : $\dot h=15{,}04''\,\mathrm s^{-1}\times\cos\varphi\,|\sin A|$, où $\varphi$ est la latitude et $A$ l'azimut. À l'équateur à l'équinoxe, $\Delta t=16''/\dot h\simeq1$ s ; à $45^\circ$, environ $1{,}5$ s. Près des pôles, il peut durer très longtemps.

![[rayon_vert.gif]]

> [!danger] Sécurité
> Ne jamais fixer le Soleil, ni au travers d'un instrument optique, tant qu'il n'a pas presque entièrement disparu.

**Suite** : [[10-voile-solaire]] · **Labo** : [[laboratoires]]
