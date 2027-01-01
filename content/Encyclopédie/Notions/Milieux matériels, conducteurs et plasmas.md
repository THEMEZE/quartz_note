---
title: "Milieux matériels, conducteurs et plasmas"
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

# Milieux matériels, conducteurs et plasmas

> [!abstract] Drude, effet de peau, plasma, ionosphère
> **Agrégation de physique** · niveau 3 (Master 1) · statut : rédigé (à relire)

## Prérequis

- [[Électromagnétisme]] (n3)
- [[Physique des ondes]] (n2)

**Concours :** composition de physique, leçons « Ondes électromagnétiques dans les milieux conducteurs / diélectriques ». Convention $e^{-i\omega t}$ (comme [[Optique électromagnétique]]).

## 1. Cours : modèle de Drude
Électrons de densité $n$ : $m\dot{\vec v}=-e\vec E-m\vec v/\tau$. En régime harmonique,
$$\sigma(\omega)=\frac{\sigma_0}{1-i\omega\tau},\qquad\sigma_0=\frac{ne^2\tau}m.$$
Pour $\omega\ll1/\tau$ (radio, micro-ondes), $\sigma\simeq\sigma_0$ réel : loi d'Ohm. Cuivre : $\tau\sim2\times10^{-14}$ s.

**Équation de propagation.** Avec $\vec j=\sigma\vec E$ : $k^2=\dfrac{\omega^2}{c^2}\Big(1+\dfrac{i\sigma}{\varepsilon_0\omega}\Big)$.
- **Bon conducteur** ($\sigma_0\gg\varepsilon_0\omega$) : $k=\dfrac{1+i}\delta$, $\delta=\sqrt{\dfrac2{\mu_0\sigma_0\omega}}$ (**épaisseur de peau**). Le champ décroît en $e^{-z/\delta}$.
- **Plasma sans collision** ($\tau\to\infty$) : $\varepsilon_r(\omega)=1-\dfrac{\omega_p^2}{\omega^2}$, $\omega_p^2=\dfrac{ne^2}{\varepsilon_0m}$, et $\omega^2=\omega_p^2+c^2k^2$. Si $\omega<\omega_p$, $k$ est imaginaire pur : onde évanescente, réflexion totale. Si $\omega>\omega_p$, propagation avec $v_\varphi v_g=c^2$.
**Diélectrique** : $\vec P=\varepsilon_0\chi\vec E$, relation de Clausius–Mossotti $\dfrac{\varepsilon_r-1}{\varepsilon_r+2}=\dfrac{N\alpha}{3\varepsilon_0}$.

## 2. Exercices
>[!question]+ **Ex. 1 — ★ classique : épaisseur de peau**
>Cuivre, $\sigma_0=5{,}96\times10^7$ S/m. Calculer $\delta$ à 50 Hz et à 1 MHz.

>[!success]- Solution
>$\delta=\sqrt{2/(\mu_0\sigma_0\omega)}$. À 50 Hz : $9{,}2$ mm. À 1 MHz : $\delta\propto f^{-1/2}$ donne $65$ µm. Conséquence : une ligne à haute fréquence ne conduit qu'en surface, et la résistance linéique augmente en $\sqrt f$.

>[!question]+ **Ex. 2 — ★★ astucieux : l'ionosphère comme miroir**
>Une onde de 5 MHz émise vers le zénith est réfléchie. Quelle densité électronique minimale en est responsable ? Pourquoi les ondes FM (100 MHz) traversent-elles ?

>[!success]- Solution
>Réflexion pour $\omega<\omega_p$, donc $n\ge\dfrac{\varepsilon_0m(2\pi f)^2}{e^2}=3{,}1\times10^{11}$ m$^{-3}$. À 100 MHz, il faudrait $n\approx1{,}2\times10^{14}$ m$^{-3}$, au-dessus du maximum de la couche F (environ $10^{12}$) : l'onde traverse. En incidence oblique, la fréquence maximale réfléchie augmente en $1/\cos i$.

>[!question]+ **Ex. 3 — ★★★ problème : réflectivité d'un métal (Hagen–Rubens)**
>Pour $\omega\ll1/\tau$, déterminer l'indice complexe $n=n'+i\kappa$ d'un métal puis son coefficient de réflexion en incidence normale. Application : cuivre à 10 GHz.

>[!success]- Solution
>$\varepsilon_r=1+\dfrac{i\sigma_0}{\varepsilon_0\omega}\simeq\dfrac{i\sigma_0}{\varepsilon_0\omega}$, donc $n=n'+i\kappa$ avec $n'=\kappa=K=\sqrt{\sigma_0/2\varepsilon_0\omega}\gg1$. Alors
>$$R=\frac{(n'-1)^2+\kappa^2}{(n'+1)^2+\kappa^2}=\frac{2K^2-2K+1}{2K^2+2K+1}\simeq1-\frac2K=1-\sqrt{\frac{8\varepsilon_0\omega}{\sigma_0}}.$$
>À 10 GHz : $K\approx7{,}3\times10^3$, $1-R\approx2{,}7\times10^{-4}$. Un bon conducteur réfléchit presque tout, et l'absorption (donc l'échauffement) est liée à $\delta$.

>[!question]+ **Ex. 4 — ★★★ docteur : conducteur ou diélectrique ?**
>Montrer que le comportement d'un milieu de conductivité $\sigma$ dépend du rapport $\sigma/\varepsilon_0\omega$. Évaluer pour l'eau de mer ($\sigma=4$ S/m, $\varepsilon_r=80$) à 1 kHz, 100 MHz, 100 GHz. Pourquoi les sous-marins communiquent-ils en ELF ?

>[!success]- Solution
>Le terme dominant du courant total $\vec j+\varepsilon_0\varepsilon_r\partial_t\vec E$ est celui de conduction si $\sigma\gg\varepsilon_0\varepsilon_r\omega$. Rapport $\sigma/(\varepsilon_0\varepsilon_r\omega)$ : $9\times10^5$ à 1 kHz (bon conducteur), environ $9$ à 100 MHz (intermédiaire), $9\times10^{-3}$ à 100 GHz (diélectrique à pertes). Aux basses fréquences, $\delta$ est la plus grande : à 1 kHz, $\delta=\sqrt{2/\mu_0\sigma\omega}\approx8$ m ; à 100 MHz, $\approx2{,}5$ cm. Seules les ondes très basses fréquences pénètrent assez.

## 3. Pièges et attendus
- Dire dans quel régime on est avant de simplifier $k^2$.
- Une onde évanescente (plasma, $\omega<\omega_p$) ne dissipe rien : elle est réfléchie.

[[Optique électromagnétique]] · [[Électromagnétisme]] · [[Oscillateur harmonique]] · [[Phénomènes de transport]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours N]] — Physique pour l'agrégation
