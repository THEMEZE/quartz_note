---
title: "Errata de l'exercice « ciel bleu »"
tags: [errata]
---

Vérifications faites sur `exercice_ciel_bleu_QED` (.md et .tex). Calculs reproductibles avec `python/verif.py`.

| Où | Dans l'exercice | Correct |
|---|---|---|
| §0.2, transformation de Göppert-Mayer | $U=e^{+iq\,\mathbf r\cdot\mathbf A/\hbar}$ | $U=e^{-iq\,\mathbf r\cdot\mathbf A/\hbar}$, sinon on obtient $(\mathbf p-2q\mathbf A)^2$ |
| Q5, formule | $\sigma=256\pi^5\alpha'^2/3\lambda^4$ | $\sigma=128\pi^5\alpha'^2/3\lambda^4$ |
| Q5, $\sigma(450)$ ; $\sigma(650)$ | $5{,}2$ ; $1{,}2\times10^{-31}$ m² | $9{,}2$ ; $2{,}1\times10^{-31}$ m² |
| Q8b, Chapman ($H=8$ km) | 38 | 35,4 (38 inclut la réfraction) ; démonstration à refaire |
| Q8b, longueur du trajet | 600 km | environ 280 km depuis le sol jusqu'à $h=H$ |
| Q9 à Q11, $\tau_0(450, 550, 650)$ | 0,39 ; 0,15 ; 0,09 | 0,22 ; 0,097 ; 0,049 (Rayleigh, niveau de la mer) |
| Q11, $m(89^\circ)$ | 57 ($\sec z$) | environ 26 (Terre sphérique) |
| Q13, étape intermédiaire | $1{,}33\times10^{15}$ m⁻² | $1{,}33\times10^{12}$ m⁻² |
| Q13, constante de Cauchy $B$ | $3{,}7\times10^{-15}$ m² | environ $5{,}7\times10^{-15}$ m², d'où $\Delta R\approx16''$ |
| Q14, $I_{520}/I_{450}$ | 600 | environ 40 |
| Q14, observation à l'œil nu | dispersion et extinction suffisent | un mirage grossissant est nécessaire ($16''<60''$) |

Les conclusions qualitatives (loi en $\lambda^{-4}$, rougissement, rôle de l'extinction dans la couleur verte) restent justes.

Voir [[07-ciel-bleu]], [[08-coucher-orange]], [[09-rayon-vert]].
