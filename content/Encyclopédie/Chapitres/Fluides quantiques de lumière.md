---
title: "Fluides quantiques de lumière"
type: chapitre
domaine: "Ondes, optique et électromagnétisme"
niveau: 5
niveau_label: "Doctorat"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Optique non linéaire et solitons]]"
  - "[[Dynamique quantique]]"
related: []
sources:
  - "[[Physique/Quantum fluids of light|Quantum fluids of light]]"
paths:
  - "[[Parcours D]]"
tags:
  - encyclopedie
  - chapitre
---

# Fluides quantiques de lumière

> [!abstract] Hydrodynamique de Madelung, polaritons
> **Ondes, optique et électromagnétisme** · niveau 5 (Doctorat) · statut : rédigé (à relire)

## Prérequis

- [[Optique non linéaire et solitons]] (n4)
- [[Dynamique quantique]] (n3)

## Contenu déjà rédigé

- [[Physique/Quantum fluids of light|Quantum fluids of light]]

## 1. Modèle (champ moyen)
$$i\hbar\partial_t\psi=\Big(-\frac{\hbar^2}{2m}\Delta+V+g|\psi|^2\Big)\psi.$$

## 2. Madelung
$\psi=\sqrt n\,e^{i\theta}$, $v=\hbar\nabla\theta/m$ : $\partial_tn+\nabla\cdot(nv)=0$ et
$$m\,\partial_tv=-\nabla\Big(\tfrac12mv^2+V+gn-\frac{\hbar^2}{2m}\frac{\Delta\sqrt n}{\sqrt n}\Big).$$

## 3. Bogoliubov
>[!tip]+ Autour de $n=n_0$ au repos ($V=0$, $g>0$) : $(\hbar\omega)^2=\varepsilon_k(\varepsilon_k+2gn_0)$, $\varepsilon_k=\hbar^2k^2/2m$.
>*Démonstration.* Linéariser : $\partial_t\delta n=-\frac{\hbar n_0}{m}\Delta\theta$ et $\hbar\partial_t\theta=-g\,\delta n+\frac{\hbar^2}{4mn_0}\Delta\delta n$. Poser $\delta n,\theta\propto e^{i(kx-\omega t)}$. $\square$

Aux grandes longueurs d'onde : son de vitesse $c=\sqrt{gn_0/m}$.

## 4. Réalisations
Polaritons en microcavité (pompés et dissipatifs : ajouter ces termes), lumière en milieu Kerr.

[[Optique non linéaire et solitons]] · [[Mécanique des fluides]]

## Pour continuer

- (fin de branche)

## Parcours

- [[Parcours D]] — De la thermodynamique aux gaz quantiques
