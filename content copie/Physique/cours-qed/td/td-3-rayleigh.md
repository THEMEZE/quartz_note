---
title: "TD 3 — Diffusion Rayleigh et couleur du ciel"
tags: [td, rayleigh, ciel]
---
[[td-index|Sommaire des TD]] · Précédent : [[td-2-desintegration-beta]] · Suivant : [[td-4-electron-lie]] · Voir [[07-ciel-bleu]], [[08-coucher-orange]]

Onde plane incidente $\mathrm{Re}\{E_0\hat\tau_0e^{i(\vec k_0\cdot\vec r-\omega t)}\}$ sur une cible petite devant $\lambda$.

## 1–3 · Rayonnement dipolaire

> [!success]- Solution
> **Approximation dipolaire** : taille $a\ll\lambda$ (molécule $\sim0{,}3$ nm contre $500$ nm), donc $e^{-ik\hat r\cdot\vec r'}\simeq1$ dans le potentiel retardé.
>
> **Zone de rayonnement** $r\gg\lambda\gg a$. En jauge de Lorenz, $\int\vec J_\omega=-i\omega\,\vec d_\omega$, d'où
> $$
> \vec A_\omega=-\frac{i\omega\mu_0}{4\pi}\frac{e^{ikr}}{r}\vec d_\omega,\qquad\vec B_\omega=\frac{\mu_0ck^2}{4\pi}\frac{e^{ikr}}{r}\,\hat r\wedge\vec d_\omega,\qquad\vec E_\omega=c\,\vec B_\omega\wedge\hat r .
> $$
> **Poynting** : $\vec S=\vec E\wedge\vec B/\mu_0=(c/\mu_0)\,\vec B^2\,\hat r$. La moyenne d'un carré de $\cos$ vaut $\tfrac12$, d'où
> $$
> \left\langle\frac{dP}{d\Omega}\right\rangle=\frac{r^2c}{2\mu_0}|\vec B_\omega|^2=\frac{ck^4}{32\pi^2\varepsilon_0}\,|\hat r\wedge\vec d_\omega|^2 .
> $$

## 4, 5 · Section efficace

> [!warning] Une coquille de l'énoncé
> $\vec d=\gamma\vec E$ n'est pas homogène si $\gamma$ est un volume. Il faut $\vec d=\varepsilon_0\gamma\,\vec E_{\rm inc}(\vec0,t)$.

> [!success]- Solution
> Avec $\theta$ l'angle entre $\hat r$ et la polarisation $\hat\tau_0$ :
> $$
> \left\langle\frac{dP}{d\Omega}\right\rangle=\frac{\varepsilon_0ck^4\gamma^2E_0^2}{32\pi^2}\sin^2\theta,\qquad\langle S_{\rm inc}\rangle=\tfrac12\varepsilon_0cE_0^2 .
> $$
> $$
> \frac{d\sigma}{d\Omega}=\frac{k^4\gamma^2}{16\pi^2}\sin^2\theta,\qquad\sigma=\frac{k^4\gamma^2}{6\pi}.
> $$
> L'émission est maximale **perpendiculairement** au dipôle, nulle dans son axe : d'où la polarisation du ciel à $90^\circ$ du Soleil. $\sigma\propto\lambda^{-4}$ et
> $$
> \frac{\sigma_{\rm rouge}}{\sigma_{\rm violet}}=\left(\frac{0{,}41}{0{,}65}\right)^4=0{,}158 .
> $$

## 6, 7 · L'atmosphère

> [!success]- Solution 6 : la polarisabilité par l'indice
> $\vec D=\varepsilon_0\vec E+\vec P=\varepsilon_0\varepsilon_r\vec E$ avec $\vec P=N_v\vec d=N_v\varepsilon_0\gamma\vec E$ ($[N_vd]=$ C/m², comme $D$). Donc $\varepsilon_r-1=N_v\gamma$ et, avec $\varepsilon_r=n^2$ et $n-1\ll1$ :
> $$
> \gamma=\frac{n^2-1}{N_v}\simeq\frac{2(n-1)}{N_v}.
> $$
> (Le « $(n-1)/N_v$ » de l'énoncé est une coquille pour $(n^2-1)/N_v$.)

> [!success]- Solution 7 : loi de Beer-Lambert
> La tranche contient $N_vA\,dx$ molécules, chacune retirant $\sigma I$ du faisceau : $dI/dx=-N_v\sigma I$, donc $I=I_0e^{-x/x_0}$ avec
> $$
> x_0=\frac1{N_v\sigma}=\frac{3N_v\lambda^4}{32\pi^3(n-1)^2}.
> $$
> Le nombre d'Avogadro est donc mesurable en regardant le ciel (Perrin). Les molécules diffusent *indépendamment* parce qu'un gaz a des fluctuations de densité ; un cristal parfait ne diffuserait pas.

## 8 · Midi et crépuscule

> [!success]- Solution
> Observateur $C$ au sol, atmosphère homogène d'épaisseur $AC=h=20$ km. Vers l'horizon, Pythagore : $(R_T+h)^2=R_T^2+BC^2$, donc $BC=\sqrt{2R_Th+h^2}\simeq\sqrt{2R_Th}\simeq505$ km.
>
> | couleur | $\lambda$ (µm) | $x_0$ (km) | $I_C/I_A$ | $I_C/I_B$ |
> |---|---|---|---|---|
> | rouge | 0,65 | 188 | 0,90 | $6{,}8\times10^{-2}$ |
> | vert | 0,52 | 77 | 0,77 | $1{,}4\times10^{-3}$ |
> | violet | 0,41 | 30 | 0,51 | $4{,}2\times10^{-8}$ |
>
> À midi le Soleil est à peine jauni. Au couchant le violet est éteint, le rouge survit $5\times10^4$ fois mieux que le vert : **le Soleil rougit**.
>
> *Critique du modèle* : la densité réelle décroît avec une hauteur d'échelle $H\simeq8$ km. La colonne rasante, ramenée à la densité du sol, vaut alors $\simeq\sqrt{\pi R_TH/2}\simeq280$ km, soit environ $35$ fois la colonne verticale $H$ (38 avec la réfraction), contre $505/20=25$ ici. L'orange observé doit aussi à l'ozone et à la réponse de l'œil. Le [[laboratoires|laboratoire]] compare les deux modèles.

