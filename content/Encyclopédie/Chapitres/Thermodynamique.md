---
title: "Thermodynamique"
type: chapitre
domaine: "Thermodynamique et physique statistique"
niveau: 1
niveau_label: "Fondations (L1)"
status: rédigé (à relire)
generated: true
prerequisites:
  - "[[Analyse]]"
related:
  - "[[Entropie]]"
sources:
  - "[[Aggregation Physique-Chimie/LP/L.P. 11 - T0 - Gaz réels, gaz parfait|L.P. 11 - T0 - Gaz réels, gaz parfait]]"
  - "[[Aggregation Physique-Chimie/LP/L.P. 12 - T1 - Premier principe de la thermodynamique|L.P. 12 - T1 - Premier principe de la thermodynamique]]"
  - "[[Aggregation Physique-Chimie/LP/L.P. 13 - T0 - Évolution et condition d’équilibre d’un système thermodynamique fermé|L.P. 13 - T0 - Évolution et condition d’équilibre d’un ]]"
  - "[[Aggregation Physique-Chimie/LP/L.P. 14 -T0 - Machines thermiques réelles|L.P. 14 -T0 - Machines thermiques réelles]]"
paths:
  - "[[Parcours A]]"
  - "[[Parcours D]]"
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - chapitre
---

# Thermodynamique

> [!abstract] Variables d'état, principes, gaz réels, machines
> **Thermodynamique et physique statistique** · niveau 1 (Fondations (L1)) · statut : rédigé (à relire)

## Prérequis

- [[Analyse]] (n1)

## Contenu déjà rédigé

- [[Aggregation Physique-Chimie/LP/L.P. 11 - T0 - Gaz réels, gaz parfait|L.P. 11 - T0 - Gaz réels, gaz parfait]]
- [[Aggregation Physique-Chimie/LP/L.P. 12 - T1 - Premier principe de la thermodynamique|L.P. 12 - T1 - Premier principe de la thermodynamique]]
- [[Aggregation Physique-Chimie/LP/L.P. 13 - T0 - Évolution et condition d’équilibre d’un système thermodynamique fermé|L.P. 13 - T0 - Évolution et condition d’équilibre d’un ]]
- [[Aggregation Physique-Chimie/LP/L.P. 14 -T0 - Machines thermiques réelles|L.P. 14 -T0 - Machines thermiques réelles]]

Système simple, variables $(U,V,N)$. Convention : $W$ et $Q$ **reçus**.

## 1. Principes
$\Delta U=W+Q$. Second principe : il existe une fonction d'état $S$, additive, avec $dS\ge\delta Q/T_{ext}$ (égalité si réversible). D'où, pour un système fermé en transformation réversible, $dU=T\,dS-P\,dV$ ; pour $N$ variable, on pose $\mu=(\partial U/\partial N)_{S,V}$, soit
$$dU=T\,dS-P\,dV+\mu\,dN.$$

## 2. Carnot
>[!tip]+ Aucun moteur entre deux sources $T_c>T_f$ ne dépasse $\eta=1-T_f/T_c$.
>*Démonstration.* Sur un cycle, $\Delta U=0$ donne $-W=Q_c+Q_f$, et $\Delta S=0$ donne $Q_c/T_c+Q_f/T_f\le0$. Avec $Q_c>0$ : $\eta=1+Q_f/Q_c\le1-T_f/T_c$. $\square$

## 3. Potentiels
| Potentiel | Variables | Différentielle |
|---|---|---|
| $F=U-TS$ | $T,V,N$ | $-SdT-PdV+\mu dN$ |
| $H=U+PV$ | $S,P,N$ | $TdS+VdP+\mu dN$ |
| $G=F+PV$ | $T,P,N$ | $-SdT+VdP+\mu dN$ |
Ce sont des [[Transformée de Legendre|transformées de Legendre]]. La symétrie des dérivées secondes donne les relations de Maxwell, par exemple $(\partial S/\partial V)_T=(\partial P/\partial T)_V$.

## 4. Euler et Gibbs–Duhem
$U$ étant homogène de degré 1 : $U=TS-PV+\mu N$, donc $SdT-VdP+Nd\mu=0$.

## 5. Stabilité
$S$ concave en $(U,V,N)$ implique $C_V\ge0$ et $-(\partial P/\partial V)_T\ge0$.

## 6. Exemple : gaz parfait
$PV=nRT$, $U=nC_{v}T$ : une adiabatique réversible vérifie $PV^\gamma=$ cte, avec $\gamma=1+R/C_v$.

Suite : [[Entropie]]

## Pour continuer

- [[Entropie]]
- [[Calorimétrie et principes de la thermodynamique]]
- [[Gaz réels, machines et bilans thermiques]]
- [[Thermodynamique chimique et équilibres]]

## Notions liées

- [[Entropie]]

## Parcours

- [[Parcours A]] — Physique générale
- [[Parcours D]] — De la thermodynamique aux gaz quantiques
- [[Parcours N]] — Physique pour l'agrégation
