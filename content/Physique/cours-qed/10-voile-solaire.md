---
title: "10. La voile à photons"
tags: [voile-solaire, pression-de-radiation, relativite]
---

## 10.1 Pression de radiation, version champ
$\partial_\mu\Theta^{\mu\nu}=-F^{\nu\lambda}J_\lambda$ ([[03-champ-electromagnetique|chapitre 3]]) : l'impulsion perdue par le champ est la force de Lorentz sur la voile. En intégrant sur une surface, avec réflectivité $\mathsf R$, en incidence normale :

$$
P=\frac{I}{c}(1+\mathsf R)\quad(\text{transmission nulle}).
$$

## 10.2 Version photon
![[anim_voile.gif]]

Chaque photon porte $p=\hbar\omega/c$. Flux $I/\hbar\omega$. Absorbé : transfert $p$. Réfléchi : $2p$. Sous incidence $\theta$, réflexion spéculaire parfaite :

$$
\mathbf F=\frac{2IA}{c}\cos^2\theta\,\hat{\mathbf n}.
$$

La force est **normale** à la voile : en l'inclinant on peut freiner sur l'orbite et descendre vers le Soleil.

À 1 ua, $I=1361$ W/m² : $P_{\rm abs}=4{,}54$ µPa, $P_{\rm miroir}=9{,}08$ µPa.

## 10.3 Nombre de légèreté
Lumière et gravité décroissent en $1/r^2$ :

$$
\beta=\frac{F_{\rm ray}}{F_{\rm grav}}=\frac{L_\odot}{2\pi cGM_\odot\,\sigma}=\frac{\sigma^*}{\sigma},\qquad\sigma^*\simeq1{,}53\ \text{g/m}^2,
$$

$\sigma=m/A$, voile parfaite face au Soleil. Le Soleil « pèse » alors $GM(1-\beta)$. Une voile lâchée depuis une orbite circulaire avec $\beta>1/2$ s'échappe.

**Preuve.** $E=\frac{v^2}{2}-\frac{GM(1-\beta)}{r}$ avec $v^2=GM/r$ donne $E=\frac{GM}{r}(\beta-\frac12)>0$. $\blacksquare$

**Spirale.** Pour $\beta\ll1$, voile inclinée à $\theta$, composante tangentielle $\beta\frac{GM}{r^2}\cos^2\theta\sin\theta$, maximale pour $\tan\theta=1/\sqrt2$, soit $\theta=35{,}26^\circ$. Par Gauss, $\dot a=2a_t\sqrt{a^3/GM}$.

## 10.4 Voile relativiste poussée par laser
Vitesse $\beta_v=v/c$. Dans le repère de la voile, $I'=I\frac{1-\beta_v}{1+\beta_v}$ (effet Doppler sur l'énergie et sur le flux). Pour un miroir parfait, la force longitudinale est invariante :

$$
\boxed{\frac{d(\gamma m v)}{dt}=\frac{2P}{c}\,\frac{1-\beta_v}{1+\beta_v}}
$$

**Solution.** On a $d(\gamma\beta_v)=\gamma^3d\beta_v$, et l'intégration donne

$$
\frac{2P\,t}{mc^2}=\int_0^{\beta_v}\frac{(1+b)\,db}{(1-b)(1-b^2)^{3/2}}.
$$

Rendement instantané : $\eta_{\rm eff}=2\beta_v/(1+\beta_v)$, faible au départ, tendant vers 1.

Ordre de grandeur de type Starshot : 100 GW sur 1 g de voile, objectif $0{,}2c$, atteint en environ 2 minutes (modèle idéal ci-dessus). Limites : absorption (échauffement), diffraction du faisceau, stabilité.

## 10.5 Recul et QED
Un photon réfléchi est un photon **diffusé** : c'est la diffusion [[05-wick-feynman|Compton]] ou [[06-matiere-lumiere|élastique]] cohérente sur $\sim10^{23}$ électrons. Le décalage $\Delta\lambda=\frac{h}{Mc}(1-\cos\theta)$ avec $M$ la masse de **toute la voile** au repos est négligeable ; pour la voile en mouvement, c'est le Doppler qui transfère l'énergie.

> [!note] Impulsion dans un milieu
> Le débat Abraham ($p=\hbar\omega/nc$) contre Minkowski ($p=n\hbar\omega/c$) porte sur le partage entre champ et matière ; l'impulsion totale est la même dans les deux descriptions.

## 10.6 Missions
IKAROS (JAXA, 2010), LightSail 2 (Planetary Society, 2019), ACS3 (NASA, lancée en avril 2024, voile de 80 m², arrêtée en mars 2026 selon la presse spécialisée).

![[voile.gif]]

**Suite** : [[11-boucles]] · **Labo** : [[laboratoires]]
