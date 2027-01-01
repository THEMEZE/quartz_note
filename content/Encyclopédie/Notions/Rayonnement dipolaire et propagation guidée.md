---
title: "Rayonnement dipolaire et propagation guidée"
type: notion
domaine: "Agrégation de physique"
niveau: 3
niveau_label: "Master 1"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Électromagnétisme]]"
  - "[[Physique des ondes]]"
related: []
sources: []
paths:
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - notion
---

# Rayonnement dipolaire et propagation guidée

> [!abstract] Larmor, guides d'ondes, cavités, lignes, diffusion
> **Agrégation de physique** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Électromagnétisme]] (n3)
- [[Physique des ondes]] (n2)

**Concours :** composition de physique (rayonnement), problème, leçons « Rayonnement dipolaire électrique », « Propagation guidée des ondes ». Programme : rayonnement, propagation guidée, modes d'une cavité.

## 1. Cours : rayonnement du dipôle oscillant
Dipôle $\vec p(t)=p_0\cos\omega t\,\vec e_z$ de taille $a\ll\lambda\ll r$. Champ rayonné (zone lointaine) :
$$\vec E=\frac{\mu_0\sin\theta}{4\pi r}\,\ddot p\Big(t-\frac rc\Big)\vec e_\theta,\qquad\vec B=\frac{\vec e_r\times\vec E}c.$$
Il décroît en $1/r$ ; le champ est transverse, polarisé selon $\vec e_\theta$, **nul sur l'axe du dipôle**. Le flux d'énergie moyen est
$$\langle\vec S\rangle=\frac{\mu_0p_0^2\omega^4\sin^2\theta}{32\pi^2c\,r^2}\vec e_r,\qquad\langle P\rangle=\frac{\mu_0p_0^2\omega^4}{12\pi c}\ \ (\text{formule de Larmor : }P=\tfrac{\mu_0\ddot p^2}{6\pi c}).$$
Le facteur $\omega^4$ explique la diffusion de Rayleigh.

## 2. Cours : propagation guidée
**Guide rectangulaire** $a\times b$ ($a>b$), parois conductrices parfaites. Mode $(m,n)$ : $k_c^2=(m\pi/a)^2+(n\pi/b)^2$ et
$$k_z^2=\frac{\omega^2}{c^2}-k_c^2,\qquad\omega_c=ck_c.$$
Pour $\omega>\omega_c$, onde propagative avec $v_\varphi=\dfrac c{\sqrt{1-\omega_c^2/\omega^2}}>c$ et $v_g=c\sqrt{1-\omega_c^2/\omega^2}$, donc $v_\varphi v_g=c^2$ : le signal avance à $v_g<c$. Pour $\omega<\omega_c$, onde évanescente. Mode fondamental TE$_{10}$ : $f_c=c/2a$.
**Cavité** $a\times b\times d$ : $\omega_{lmn}=c\pi\sqrt{(l/a)^2+(m/b)^2+(n/d)^2}$.
**Ligne à deux conducteurs** (TEM) : $v=1/\sqrt{\Lambda C}$, impédance $Z_c=\sqrt{\Lambda/C}$, réflexion $\Gamma=\dfrac{Z_L-Z_c}{Z_L+Z_c}$.

## 3. Exercices
>[!question]+ **Ex. 1 — ★ classique : guide WR-90**
>$a=22{,}86$ mm. Donner $f_c$ du mode TE$_{10}$, puis $v_g$ et $\lambda_g$ à 10 GHz.

>[!success]- Solution
>$f_c=c/2a=6{,}557$ GHz. À 10 GHz : $\sqrt{1-(f_c/f)^2}=0{,}755$, donc $v_g=0{,}755\,c$ et $\lambda_g=\lambda_0/0{,}755=30\text{ mm}/0{,}755=39{,}7$ mm, plus long que dans le vide.

>[!question]+ **Ex. 2 — ★★ astucieux : le ciel bleu, et polarisé**
>(a) Rapport des intensités diffusées à 450 nm et 700 nm. (b) Pourquoi le ciel est-il polarisé à 90° du Soleil ?

>[!success]- Solution
>(a) $P\propto\omega^4\propto\lambda^{-4}$ : $(700/450)^4\approx5{,}9$. (b) Les électrons oscillent dans le plan transverse à l'onde solaire, parallèlement à son champ $\vec E_0$. Observé à 90°, on ne reçoit que la composante du dipôle perpendiculaire à la ligne de visée ; la composante alignée avec cette ligne ne rayonne pas (nul sur l'axe) : la lumière est polarisée rectilignement, perpendiculairement au plan Soleil–observateur–point visé.

>[!question]+ **Ex. 3 — ★★★ problème : l'atome classique s'effondre**
>Électron en orbite circulaire de rayon $r$ autour d'un proton, supposé rayonner selon Larmor. Établir $r(t)$ et la durée de chute depuis $r_0=0{,}53$ Å.

>[!success]- Solution
>$a=\dfrac{e^2}{4\pi\varepsilon_0mr^2}$, $P=\dfrac{e^2a^2}{6\pi\varepsilon_0c^3}$, $E=-\dfrac{e^2}{8\pi\varepsilon_0r}$. Alors $\dfrac{dE}{dt}=\dfrac{e^2}{8\pi\varepsilon_0r^2}\dot r=-P$ donne $r^2\dot r=-K$, $K=\dfrac{e^4}{12\pi^2\varepsilon_0^2m^2c^3}$, d'où $r^3=r_0^3-3Kt$ et
>$$t_{chute}=\frac{4\pi^2\varepsilon_0^2m^2c^3r_0^3}{e^4}\approx1{,}6\times10^{-11}\ \text{s}.$$
>Cet échec de la physique classique impose le modèle quantique. Validité : on suppose $v\ll c$ et une perte lente par tour.

>[!question]+ **Ex. 4 — ★★★ docteur : section efficace de Thomson**
>Une onde plane d'intensité $I$ éclaire un électron libre. Calculer la puissance diffusée et la section efficace.

>[!success]- Solution
>$\ddot{\vec p}=-e^2\vec E_0\cos\omega t/m$, donc $p_0\omega^2=e^2E_0/m$. $\langle P\rangle=\dfrac{\mu_0e^4E_0^2}{12\pi m^2c}$ et $I=\tfrac12\varepsilon_0cE_0^2$, d'où
>$$\sigma_T=\frac{\langle P\rangle}I=\frac{8\pi}3r_e^2\approx6{,}65\times10^{-29}\ \text{m}^2,\quad r_e=\frac{e^2}{4\pi\varepsilon_0mc^2}.$$
>Indépendante de $\omega$ : le régime de Rayleigh ($\omega^4$) a besoin d'un électron lié, avec $\omega\ll\omega_0$.

## 4. Pièges et attendus
- Préciser les hypothèses : $a\ll\lambda\ll r$ (zone lointaine, approximation dipolaire).
- Ne pas confondre $v_\varphi$ (supraluminique, sans information) et $v_g$ (celle du signal).

[[Électromagnétisme]] · [[Physique des ondes]] · [[Oscillateurs]] · [[Optique électromagnétique]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours N]] — Physique pour l'agrégation
