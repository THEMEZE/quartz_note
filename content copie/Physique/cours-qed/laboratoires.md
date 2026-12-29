---
title: "Laboratoires, animations et code"
tags: [labo, python, tikz]
---

## Ciel et coucher de Soleil
<iframe src="../static/labs/lab-ciel.html" width="100%" height="640" style="border:0" title="Laboratoire du ciel"></iframe>

## Rayon vert
<iframe src="../static/labs/lab-rayon-vert.html" width="100%" height="660" style="border:0" title="Laboratoire du rayon vert"></iframe>

## Voile solaire
<iframe src="../static/labs/lab-voile.html" width="100%" height="600" style="border:0" title="Laboratoire de la voile"></iframe>

## Corde et potentiel de Higgs
<iframe src="../static/labs/lab-corde-higgs.html" width="100%" height="640" style="border:0" title="Laboratoire corde et Higgs"></iframe>

## Laboratoires des TD

### Charge en mouvement uniforme
Voir [[td-1-relativite]].

<iframe src="../static/labs/lab-charge.html" width="100%" height="640" style="border:0" title="Charge en mouvement uniforme"></iframe>

### Électron lié
Voir [[td-4-electron-lie]].

<iframe src="../static/labs/lab-diffuseur.html" width="100%" height="580" style="border:0" title="Électron lié"></iframe>

### Effet Casimir
Voir [[td-8-corde-casimir]].

<iframe src="../static/labs/lab-casimir.html" width="100%" height="640" style="border:0" title="Effet Casimir"></iframe>

### Diffusion et force sur une barrière
Voir [[td-6-tenseur]].

<iframe src="../static/labs/lab-diffusion1d.html" width="100%" height="660" style="border:0" title="Diffusion et force sur une barrière"></iframe>

## Animations
![[modes_corde.gif]]
![[anim_dipole.gif]]
![[anim_voile.gif]]
![[rayon_vert.gif]]
![[voile.gif]]

## Code
| Fichier | Rôle |
|---|---|
| `python/physique.py` | indice, section efficace, masse d'air, colorimétrie |
| `python/verif.py` | contrôles numériques, dont Klein-Nishina par traces |
| `python/figures.py` | figures PNG et animations GIF |
| `python/build_labs.py` | génère les laboratoires HTML |
| `python/verif_td.py` | contrôles numériques des TD |
| `python/build_labs_td.py` | génère les quatre laboratoires des TD |
| `tikz/*.tex`, `tikz/compiler.sh` | schémas SVG et animations TikZ |

Dépendances : `numpy`, `scipy`, `matplotlib`, `pillow` ; LaTeX, `pdftocairo`, `pdftoppm`, ImageMagick.

## Exercices
1. Corde : retrouver $E_{\rm Casimir}$ avec une coupure brutale lissée au lieu de l'exponentielle.
2. Démontrer $\partial_\mu T^{\mu\nu}=0$ pour le champ de Klein-Gordon.
3. Compton : vérifier $k'^\mu\mathcal M_\mu=0$.
4. Calculer $\tau$ à 2 877 m d'altitude et la nouvelle couleur du couchant.
5. Voile : trouver l'inclinaison qui maximise $\dot a$, puis le temps Terre-Mars en spirale pour $\beta=0{,}05$.
6. Higgs : retrouver $m_W$ et $m_Z$ en diagonalisant la matrice de masse $4\times4$.
