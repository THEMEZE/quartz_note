---
title: "Aide-mémoire de physique pour l'agrégation"
type: chapitre
domaine: "Agrégation de physique"
niveau: 1
niveau_label: "Fondations (L1)"
status: rédigé (à relire)
generated: true
prerequisites: []
related:
  - "[[Aide-mémoire de chimie pour l'agrégation]]"
sources: []
paths:
  - "[[Parcours N]]"
tags:
  - encyclopedie
  - chapitre
---

# Aide-mémoire de physique pour l'agrégation

> [!abstract] Formules à connaître, reliées aux fiches
> **Agrégation de physique** · niveau 1 (Fondations (L1)) · statut : rédigé (à relire)

## Prérequis

- aucun

**Origine :** reprend et complète vos fiches compactes P1 à P7 (fichier `Agregation_PhysiqueChimie_Fiches.tex`), avec un lien vers la fiche de l'atlas qui démontre chaque point. Format « rappel avant l'oral » : formule, condition de validité, renvoi.

## Thermodynamique et statistique ([[Thermodynamique]], [[Gaz réels, machines et bilans thermiques]])
- $\mathrm dU=\delta W+\delta Q$ ; $\mathrm dS=\delta S_e+\delta S_c$ ($\delta S_c\ge0$) ; $H=U+PV$, $F=U-TS$, $G=H-TS$ ; à $T,P$ imposés $G$ décroît. Relations de Maxwell, Gibbs–Duhem.
- Gaz parfait : $C_P-C_V=nR$, adiabatique réversible $PV^\gamma=$ cte. Van der Waals $(P+a/v^2)(v-b)=RT$, $T_c=8a/27Rb$.
- Machines : $\eta\le1-T_f/T_c$ ; frigo $T_f/(T_c-T_f)$ ; PAC $T_c/(T_c-T_f)$ ; Curzon–Ahlborn $1-\sqrt{T_f/T_c}$.
- Clapeyron $\mathrm dP/\mathrm dT=L/T\Delta v$. Canonique : $p_i=e^{-\beta E_i}/Z$, $F=-k_BT\ln Z$, $\langle E\rangle=-\partial_\beta\ln Z$, équipartition ([[Ensembles statistiques]]).
- Corps noir : $u_\nu=\frac{8\pi h\nu^3}{c^3}\frac1{e^{h\nu/k_BT}-1}$, $\sigma T^4$, $\lambda_mT=2{,}898$ mm·K. Bose/Fermi ([[Statistique quantique]]) ; $E_F=\frac{\hbar^2}{2m}(3\pi^2n)^{2/3}$ ; $C_V\propto T^3$ (Debye), $3R$ (Dulong–Petit) : [[Phonons et capacités thermiques]].
- Diffusion : $\vec j=-\lambda\nabla T$, $\rho c\,\partial_tT=\lambda\Delta T$, $\tau\sim L^2/D$ ([[Équation de la chaleur]]) ; $R_{th}=e/\lambda S$.

## Mécanique ([[Mécanique du point]], [[Mécanique lagrangienne]])
- Force centrale : $\vec L$ conservé, aires, $E_{p,\rm eff}=L^2/2mr^2+E_p$ ; Kepler $T^2/a^3=4\pi^2/GM$, $E=-GMm/2a$ ([[Problème de Kepler]]).
- Non galiléen : $\vec F_{ie}=-m\vec a_e$, $\vec F_{ic}=-2m\vec\Omega\wedge\vec v_r$ ([[Référentiels et forces d'inertie]]).
- Solide : $J\dot\omega=\Gamma$, Huygens $J=J_G+md^2$, roulement sans glissement ([[Mécanique du solide]]).
- Lagrange $\frac{\mathrm d}{\mathrm dt}\frac{\partial L}{\partial\dot q}=\frac{\partial L}{\partial q}$ ; Hamilton ; Noether ([[Théorème de Noether]]).
- Oscillateur amorti $\ddot x+\frac{\omega_0}Q\dot x+\omega_0^2x=0$, pseudo-périodique si $Q>\tfrac12$ ([[Oscillateurs]]). Petits mouvements : $E_p''>0$ stable ([[Stabilité des équilibres]]).

## Électromagnétisme ([[Électromagnétisme]])
- Maxwell ; $c=1/\sqrt{\mu_0\varepsilon_0}$ ; $E=-\nabla V-\partial_t\vec A$ ; énergie $u=\tfrac12\varepsilon_0E^2+B^2/2\mu_0$ ; Poynting $\vec\Pi=\vec E\wedge\vec B/\mu_0$.
- Passage : $\vec E_t$, $B_n$ continus ; $\Delta E_n=\sigma/\varepsilon_0$ ; $\Delta\vec B_t=\mu_0\vec j_s\wedge\vec n$.
- OPPH $k=\omega/c$, $Z_0=377\ \Omega$, Fresnel normal $r=(n_1-n_2)/(n_1+n_2)$.
- Milieux : peau $\delta=\sqrt{2/\mu_0\gamma\omega}$, plasma $\omega_p^2=ne^2/m\varepsilon_0$ ([[Milieux matériels, conducteurs et plasmas]]).
- Rayonnement dipolaire $P=\mu_0\ddot p^2/6\pi c\propto\omega^4$, ligne $Z_c=\sqrt{L/C}$, guides ([[Rayonnement dipolaire et propagation guidée]]).

## Optique et ondes ([[Optique ondulatoire]], [[Optique de Fourier et cohérence]])
- Snell, Fermat, lentille $\frac1{\overline{OA'}}-\frac1{\overline{OA}}=\frac1{f'}$. Interférences $I=I_1+I_2+2\sqrt{I_1I_2}\cos\Delta\varphi$, Young $i=\lambda D/a$, $L_c\approx\lambda^2/\Delta\lambda$. Michelson $\delta=2e\cos i$ ; Fabry–Perot (Airy, finesse) ; réseau $\sin\theta_p-\sin\theta_i=p\lambda/a$, $R=pN$.
- Fraunhofer : TF de la transmittance ; fente $\mathrm{sinc}^2$ ; Airy $1{,}22\lambda/D$. Polarisation : Malus, Brewster $\tan i_B=n_2/n_1$.
- Ondes : $v_\varphi=\omega/k$, $v_g=\mathrm d\omega/\mathrm dk$ ([[Physique des ondes]]) ; acoustique $Z=\rho c$, $L=10\log I/I_0$.

## Fluides ([[Fluides, viscosité et capillarité]])
- Navier–Stokes, Bernoulli (parfait, stationnaire, incompressible, le long d'une ligne de courant), $\mathrm{Re}=\rho UL/\eta$, Poiseuille $Q=\pi R^4\Delta P/8\eta L$, Stokes $6\pi\eta Rv$, $\delta\sim L/\sqrt{\mathrm{Re}}$ ; Laplace $2\gamma/R$, Jurin.

## Électronique, signal, incertitudes ([[Électrocinétique et systèmes bouclés]], [[Analyse de Fourier]], [[Dosages, incertitudes et métrologie]])
- $Z_C=1/jC\omega$ ; RLC $\omega_0=1/\sqrt{LC}$ ; ALI idéal (linéaire si rétroaction sur $V_-$), inverseur $-R_2/R_1$, non-inverseur $1+R_2/R_1$ ; filtre du 2e ordre ; Barkhausen (Wien).
- Shannon $f_e>2f_{\max}$, repliement, pas $q=V_{pp}/2^N$, FFT $\Delta f=1/T_{\rm acq}$ ([[Transformée de Fourier discrète et FFT]]). Bruit : Johnson $4k_BTR\Delta f$.
- Type A $s/\sqrt N$, type B $a/\sqrt3$ ou $r/\sqrt{12}$, $E_n<2$.

## Quantique, relativité, solide ([[Fondements de la mécanique quantique]])
- $i\hbar\partial_t\psi=\hat H\psi$ ; $[\hat x,\hat p]=i\hbar$ ; puits infini, tunnel $T\sim e^{-2\kappa a}$ ([[Potentiels carrés, effet tunnel et WKB]]), oscillateur ([[Oscillateur harmonique]]).
- Hydrogène : $E_n=-13{,}6/n^2$ eV, $a_0=0{,}529$ Å ([[Atome d'hydrogène, structure fine et effet Zeeman]]). Perturbations, Fermi $\Gamma=\frac{2\pi}\hbar|\langle f|W|i\rangle|^2\rho$, Rabi ([[Systèmes à deux niveaux et résonance]]).
- Relativité : $E^2=p^2c^2+m^2c^4$, Compton $\Delta\lambda=\frac h{mc}(1-\cos\theta)$ ([[Mécanique relativiste]]).
- Solide : Drude $\sigma=ne^2\tau/m$, bandes, jonction PN ([[Électrons dans les solides]]) ; noyaux ([[Noyaux et particules]]).

Liens : [[Agrégation de physique, épreuves et méthode]] · [[Aide-mémoire de chimie pour l'agrégation]]

## Pour continuer

- (fin de branche)

## Notions liées

- [[Aide-mémoire de chimie pour l'agrégation]]

## Parcours

- [[Parcours N]] — Physique pour l'agrégation
