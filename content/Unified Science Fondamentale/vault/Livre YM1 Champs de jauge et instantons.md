---
title: "Livre YM1 — Champs de jauge et instantons"
tags: [livre, yang-mills, jauge, instantons, fibres, noether]
---

# Livre YM1 — Champs de jauge et instantons

> [!abstract] En bref
> Partie classique du problème de Yang–Mills (chapitres 28–29 du livre). On démontre : Euler–Lagrange, Noether, covariance de jauge, Bianchi, équations $D_\mu F^{\mu\nu}=0$, énergie, invariance d'échelle en dimension 4, absence de solitons statiques (Derrick), puis le cadre fibré (connexion, courbure, holonomie), la dualité de Hodge en dimension 4, l'inégalité de Bogomolny $S\ge 4\pi^2|k|$ et l'instanton BPST ($S=4\pi^2$, vérifié symboliquement).
> Admis : intégralité de $k$ (Chern–Weil/Uhlenbeck), dimension $8k-3$ des modules, existence globale classique (Eardley–Moncrief, Klainerman–Machedon), coefficient $b_0=\tfrac{11}{3}N$.
> Le problème Clay est **quantique** : suite dans [[Livre YM2 Axiomes reseau et ecart de masse]] ; panorama global dans [[Livre 00 Etat de l art et structures communes]].

Prérequis utiles : [[Maths 08 Groupes et algebres de Lie]], [[Livre F5 Groupes de Lie topologie et varietes]], [[QFT 05 Electromagnetisme et photons]], [[QFT 08 Jauge Higgs et Weinberg-Salam]].

## 1. Principe variationnel et Noether

Métrique $\eta=\mathrm{diag}(1,-1,\dots,-1)$, champ $\varphi:\mathbb R^{1+d}\to\mathbb R^N$, action $S=\int\mathcal L(\varphi,\partial\varphi)\,d^{1+d}x$.

| Énoncé | Formule |
|---|---|
| Euler–Lagrange | $\partial_\mu\dfrac{\partial\mathcal L}{\partial(\partial_\mu\varphi^a)}=\dfrac{\partial\mathcal L}{\partial\varphi^a}$ |
| Noether ($\delta\mathcal L=\partial_\mu K^\mu$ pour toute configuration) | $J^\mu=\dfrac{\partial\mathcal L}{\partial(\partial_\mu\varphi^a)}\delta\varphi^a-K^\mu$, $\partial_\mu J^\mu=0$ sur les solutions |
| Translations | $T^\mu{}_\nu=\dfrac{\partial\mathcal L}{\partial(\partial_\mu\varphi^a)}\partial_\nu\varphi^a-\delta^\mu_\nu\mathcal L$ ; $T^0{}_0=\rho$ (énergie) |
| Champ complexe, $\varphi\mapsto e^{i\alpha}\varphi$ | $J^\mu=i(\varphi\partial^\mu\bar\varphi-\bar\varphi\partial^\mu\varphi)$ |

Schéma de preuve (Noether) : règle de la chaîne, le terme E–L s'annule sur une solution, il reste $\partial_\mu(\partial\mathcal L/\partial(\partial_\mu\varphi)\,\delta\varphi)=\delta\mathcal L=\partial_\mu K^\mu$. La charge $Q=\int J^0$ est constante si $J$ décroît assez vite. Les symétries **locales** (jauge) ne donnent pas de charge de plus mais une **contrainte** (loi de Gauss, §5).

> [!example]- Klein–Gordon : le plus petit « écart de masse » classique
> Pour $\mathcal L=\tfrac12\partial_\mu\varphi\partial^\mu\varphi-\tfrac12 m^2\varphi^2$, les ondes planes vérifient $\omega^2=|k|^2+m^2\ge m^2$. C'est l'analogue classique de l'écart de masse : le coût minimal d'une excitation est $m$. Voir [[QFT 03 Ligne continue et champ scalaire]].
> Vitesses : phase $\omega/k>1$, groupe $k/\omega<1$.

> [!example]- Noether pour Gross–Pitaevskii (exercice)
> $\mathcal L=\tfrac i2(\bar\psi\psi_t-\psi\bar\psi_t)-\tfrac12|\nabla\psi|^2-\tfrac g2|\psi|^4$ donne $i\psi_t=-\tfrac12\Delta\psi+g|\psi|^2\psi$.
> Symétrie de phase : $J=-(\rho,\ \mathrm{Im}\,\bar\psi\nabla\psi)$ avec $\rho=|\psi|^2$, d'où $\partial_t\rho+\nabla\!\cdot\!\vec\jmath=0$. Translation en temps : $e=\tfrac12|\nabla\psi|^2+\tfrac g2|\psi|^4$, flux $-\mathrm{Re}(\psi_t\nabla\bar\psi)$ (vérifié à la main avec l'équation conjuguée). Lien : [[GHD 01 Quantification et champ moyen]].

## 2. Électromagnétisme (cas abélien)

$F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu$, $\mathcal L=-\tfrac14F_{\mu\nu}F^{\mu\nu}$.
- Bianchi : $\partial_{[\mu}F_{\nu\rho]}=0$ ; E–L : $\partial_\mu F^{\mu\nu}=0$ ; invariance sous $A\mapsto A+d\lambda$.
- Jauge de Lorenz : $\Box A^\nu=0$, atteinte en résolvant $\Box\lambda=-\partial_\mu A^\mu$.
- Photon : $\omega^2=|k|^2$, **pas d'écart** ; $d-1$ polarisations physiques ($d+1$ composantes, moins Lorenz, moins jauge résiduelle).
- Tenseur de Maxwell $T^\mu{}_\beta=F^{\mu\alpha}F_{\alpha\beta}+\tfrac14\delta^\mu_\beta F^2$ conservé ; trace $(\tfrac D4-1)F^2$, nulle en $D=4$.

> [!tip]- Onde plane et flux d'énergie
> $A=(0,a\cos\theta,b\cos\theta,0)$, $\theta=\omega(t-z)$ : $\vec E=\omega\sin\theta(a,b,0)$, $\vec B=\omega\sin\theta(-b,a,0)$, donc $E\cdot B=0$, $|E|=|B|$, $\vec E\times\vec B=(a^2+b^2)\omega^2\sin^2\theta\,\hat z$ et $\partial_t\rho+\nabla\!\cdot\vec S=0$ avec $\rho=\tfrac12(E^2+B^2)$.

## 3. Champs de jauge non abéliens

$G\subset U(n)$ compact, $\langle X,Y\rangle=-\mathrm{Tr}(XY)$ (défini positif, ad-invariant ; pour $\mathfrak g$ simple, unique à un scalaire près).

| Objet | Définition |
|---|---|
| Dérivée covariante | $D_\mu=\partial_\mu+A_\mu$, $A_\mu\in\mathfrak g$ |
| Courbure | $F_{\mu\nu}=[D_\mu,D_\nu]=\partial_\mu A_\nu-\partial_\nu A_\mu+[A_\mu,A_\nu]$ |
| Jauge | $A^g=gAg^{-1}-(dg)g^{-1}$, $F^g=gFg^{-1}$, $(A^g)^h=A^{hg}$ |
| Bianchi | $D_\mu F_{\nu\rho}+D_\nu F_{\rho\mu}+D_\rho F_{\mu\nu}=0$ (Jacobi) |
| Action | $S_{YM}=-\tfrac14\int\langle F_{\mu\nu},F^{\mu\nu}\rangle$ |
| **Équation de Yang–Mills** | $D_\mu F^{\mu\nu}=\partial_\mu F^{\mu\nu}+[A_\mu,F^{\mu\nu}]=0$ |

Schéma de preuve (équation) : $F(A+\varepsilon a)=F+\varepsilon(D_\mu a_\nu-D_\nu a_\mu)+O(\varepsilon^2)$, d'où $\tfrac{dS}{d\varepsilon}=-\int\langle F^{\mu\nu},D_\mu a_\nu\rangle=\int\langle D_\mu F^{\mu\nu},a_\nu\rangle$ (intégration par parties, invariance du produit scalaire).
L'équation est **cubique** : le champ s'auto-interagit (le photon, lui, est neutre). Identité de consistance : $D_\nu D_\mu F^{\mu\nu}=\tfrac12[F_{\nu\mu},F^{\mu\nu}]=0$, signature de l'invariance de jauge. Pures jauges $0^g=-(dg)g^{-1}$ : courbure nulle, donc solutions.

> [!success]- Preuve de la covariance de jauge
> $gD_\mu g^{-1}\psi=\partial_\mu\psi+g\partial_\mu(g^{-1})\psi+gA_\mu g^{-1}\psi$ et $g\,\partial_\mu(g^{-1})=-(\partial_\mu g)g^{-1}$ (dériver $gg^{-1}=1$) : c'est $D^g_\mu\psi$. Les commutateurs se transportent : $F^g=[gD_\mu g^{-1},gD_\nu g^{-1}]=gFg^{-1}$. La loi de composition $(A^g)^h=A^{hg}$ (action à gauche) se vérifie en développant $d(hg)(hg)^{-1}=dh\,h^{-1}+h\,dg\,g^{-1}h^{-1}$.

> [!info]- Cas abélien et solutions « colinéaires »
> $G=U(1)$ : $A=ia$, $g=e^{i\lambda}$, $a\mapsto a-d\lambda$, $F=i\,da$, on retrouve Maxwell. Plus généralement $A_\mu=a_\mu T$ ($T\in\mathfrak g$ fixé) résout Yang–Mills si et seulement si $a$ résout Maxwell.

## 4. Linéarisation : l'écart n'est pas perturbatif

À l'ordre $\varepsilon$ autour de $A=0$, chaque composante $a^k$ vérifie Maxwell : fréquences $\omega=|\vec k|$, **aucun écart**. Le couplage entre composantes vient des constantes de structure à l'ordre $\varepsilon^2$. Tout écart éventuel est non perturbatif.

## 5. Jauge temporelle, Gauss, énergie

Pour $A_0=0$ (toujours atteignable : $\partial_tg=gA_0$), $E_i=F_{0i}=\partial_tA_i$ :
$$\partial_tE_i=D_jF_{ji},\qquad D_jE_j=0\ \text{(Gauss)}.$$
Gauss est propagée : $\partial_t(D_jE_j)=D_jD_iF_{ij}=\tfrac12[F_{ji},F_{ij}]=0$. L'énergie $\mathcal H=\tfrac12\int\big(|E_i|^2+\tfrac12|F_{ij}|^2\big)\ge0$ est conservée (supports compacts). $\mathcal H=0$ si et seulement si $A=0^g$ (Frobenius, $F_{ij}=0$) : le vide classique est unique à jauge près.

## 6. Invariance d'échelle et transmutation dimensionnelle

$A_\lambda(x)=\lambda A(\lambda x)$ donne $F_\lambda=\lambda^2F(\lambda x)$ et $S_{YM}[A_\lambda]=\lambda^{4-D}S_{YM}[A]$ : invariance en $D=4$ **seulement**. Pas d'échelle de longueur classique, donc un écart de masse serait un effet quantique.

> [!question]- Heuristique de physique (non démontrée) : liberté asymptotique
> Si $\mu\,\dfrac{dg}{d\mu}=-\dfrac{b_0g^3}{16\pi^2}$ avec $b_0=\tfrac{11}{3}N$ pour $SU(N)$ pur (admis), alors $\mu\,\frac{d}{d\mu}g^{-2}=\frac{b_0}{8\pi^2}$, donc
> $$g^{2}(\mu)=\frac{8\pi^2}{b_0\ln(\mu/\Lambda)},\qquad \Lambda=\mu\,e^{-8\pi^2/(b_0g(\mu)^2)}\ \text{indépendant de }\mu.$$
> $\Lambda\sim e^{-1/g^2}$ est invisible à tout ordre de perturbation. L'écart attendu vaut quelques $\Lambda$. Illustration numérique (sans valeur phénoménologique) : $SU(3)$, $\mu_0=91{,}2$ GeV, $g=1$ donne $\Lambda\approx0{,}070$ GeV ; $g=1{,}1$ donne $0{,}242$ GeV (facteur $\approx3{,}5$ pour $10\,\%$ sur $g$). Vérifié numériquement.

## 7. Pas de soliton statique (Derrick–Pohozaev)

**Scalaire.** $d\ge3$, $V\ge0$, $\Delta\varphi=V'(\varphi)$ d'énergie finie $\Rightarrow\nabla\varphi\equiv0$, $V(\varphi)\equiv0$. Preuve : $T_{ij}=\partial_i\varphi\partial_j\varphi-\delta_{ij}(\tfrac12|\nabla\varphi|^2+V)$, $\partial_iT_{ij}=0$, $\partial_i(x_jT_{ij})=T_{ii}=(1-\tfrac d2)|\nabla\varphi|^2-dV\le0$ ; le flux au bord tend vers $0$ le long d'une suite $R_k\to\infty$ (car $f(R)=\int_{\partial B_R}(\cdots)$ est intégrable), donc $\int T_{ii}=0$ avec deux termes de même signe. En $d=1$ : $T_{11}=\tfrac12\varphi'^2-V\equiv0$ (intégrale première), signes opposés, les kinks existent.

> [!example]- Kinks : $\varphi^4$ et sine-Gordon
> $V=\tfrac\lambda4(\varphi^2-v^2)^2$ : $\varphi=v\tanh(kx)$ avec $k=v\sqrt{\lambda/2}$, énergie $E=\int\varphi'^2=\tfrac{2\sqrt2}{3}\sqrt\lambda\,v^3$.
> $V=1-\cos\varphi$ : $\varphi=4\arctan e^x$, $\varphi'=2\,\mathrm{sech}\,x$, $E=\int4\,\mathrm{sech}^2x\,dx=8$ (vérifié).

> [!warning]- Correction : Derrick pour Yang–Mills statique (exercice 26 du chapitre 28)
> **Source** : « déduire $F\equiv0$ si $d\ge5$ ; pour $d=3$, le résultat de Deser n'est pas obtenu par cet argument ».
> **Correct** : avec $T_{ij}=\langle F_{ik},F_{jk}\rangle-\tfrac14\delta_{ij}|F|^2$, on a $T_{ii}=(1-\tfrac d4)|F|^2$ et le coefficient est non nul pour **tout** $d\ne4$. L'argument donne donc $F\equiv0$ pour toute solution statique d'énergie finie en jauge $A_0=0$ dès que $d\ne4$, y compris $d=3$ (même scaling : $E[A_\lambda]=\lambda^{4-d}E[A]$ doit être stationnaire en $\lambda=1$). Seule $d=4$ est critique (instantons). Ce que Deser/Coleman ajoutent est le traitement de $A_0\ne0$ (champ électrique statique), qui demande un argument supplémentaire, non vérifié ici.

## 8. Fibrés, connexions, holonomie

Fibré hermitien à groupe de structure $G$ : cocycle $g_{\alpha\beta}:U_\alpha\cap U_\beta\to G$, $g_{\alpha\beta}g_{\beta\gamma}=g_{\alpha\gamma}$ ; sections $\psi_\alpha=g_{\alpha\beta}\psi_\beta$. Trivial si et seulement s'il existe une section globale, c'est-à-dire $g_{\alpha\beta}=h_\alpha h_\beta^{-1}$.

- **Connexion** : $A_\alpha=g_{\alpha\beta}A_\beta g_{\alpha\beta}^{-1}-(dg_{\alpha\beta})g_{\alpha\beta}^{-1}$ ; **courbure** $F=dA+A\wedge A=D^2$ ; **Bianchi** $D_AF=dF+[A,F]=0$ (preuve : $dF=dA\wedge A-A\wedge dA$ et $[A,F]=A\wedge F-F\wedge A$).
- **Transport parallèle** $\psi'=-A(\gamma')\psi$, covariance $P'_\gamma=g(\gamma(1))P_\gamma g(\gamma(0))^{-1}$, **boucle de Wilson** $W(\gamma)=\mathrm{Tr}\,P_\gamma$ invariante de jauge (lacet).
- **Petit lacet** (carré de côté $\varepsilon$, $P=P_4P_3P_2P_1$) : $P_\gamma=1-\varepsilon^2F_{12}+O(\varepsilon^3)$. Vérifié numériquement (champ $\mathfrak{su}(2)$ polynomial, résidu$/\varepsilon^3$ constant $\approx1{,}9$–$2{,}0$).

> [!example]- Fibrés sur $S^2$ et $S^4$
> $S^m=D_N\cup D_S$, cocycle unique $g:S^{m-1}\to G$ ; si $g=h_Nh_S^{-1}$ avec $h_{N,S}$ définies sur des disques, $g$ est homotope à une constante.
> - $m=2$, $U(1)$, $g=e^{in\theta}$ : trivial si et seulement si $n=0$ (degré). $n=1$ : fibration de Hopf $S^3\to S^2$.
> - Quantification de Dirac : $A_N=A_S-in\,d\theta$ donne $\int_{S^2}F=-2\pi in$, soit $\tfrac i{2\pi}\int F=n\in\mathbb Z$.
> - $m=4$, $SU(2)\simeq S^3$ : $g$ de degré $k$, classification par $\pi_3(S^3)=\mathbb Z$ (admis) ; $k$ = nombre instanton.
> Voir [[Livre PC1 Varietes de dimension 3 et geometrisation]] pour la topologie des variétés et [[Maths 07 Relativite et geometrie]] pour la courbure.

## 9. Dualité de Hodge en dimension 4

$(\star\omega)_{\mu\nu}=\tfrac12\varepsilon_{\mu\nu\rho\sigma}\omega_{\rho\sigma}$, $\star^2=1$, $\Lambda^2=\Lambda^+\oplus\Lambda^-$ (dimension 3 chacun), $\Lambda^+=\langle dx^{12}+dx^{34},\,dx^{13}-dx^{24},\,dx^{14}+dx^{23}\rangle$.
$\langle\omega,\star\omega\rangle=|\omega^+|^2-|\omega^-|^2$.

**Théorème.** $\star F=\pm F$ (auto/anti-autodualité) implique Yang–Mills. Preuve : $D\star F=\pm DF=0$ par Bianchi, et $(D\star F)_{123}=D_\sigma F_{\sigma4}$ (idem pour les trois autres triplets, au signe près). Une équation du premier ordre implique une du second.

## 10. Bogomolny et instantons

$\mathrm{Tr}(F\wedge F)=\big(|F^-|^2-|F^+|^2\big)d^4x$ (avec $|F|^2=\sum_{\mu<\nu}\langle F_{\mu\nu},F_{\mu\nu}\rangle$). Donc, pour $S=\tfrac12\int|F|^2$ :
$$S\ \ge\ \tfrac12\Big|\int\mathrm{Tr}(F\wedge F)\Big|=4\pi^2|k|,\qquad k=\frac1{8\pi^2}\int\mathrm{Tr}(F\wedge F)\in\mathbb Z\ \text{(admis)}.$$
Égalité si et seulement si $F^+\equiv0$ **ou** $F^-\equiv0$ globalement (voir la correction ci-dessous). Et $\mathrm{Tr}(F\wedge F)=d\,CS(A)$, $CS=\mathrm{Tr}(A\wedge dA+\tfrac23A^3)$ : $k$ est invariant par variation à support compact.

> [!success]- Preuve de $\mathrm{Tr}(F\wedge F)=d\,CS(A)$
> $\mathrm{Tr}(F\wedge F)=\mathrm{Tr}(dA\,dA)+2\mathrm{Tr}(dA\,A\,A)+\mathrm{Tr}A^4$, avec $\mathrm{Tr}A^4=0$ (règle $\mathrm{Tr}(\alpha\beta)=(-1)^{pq}\mathrm{Tr}(\beta\alpha)$). Puis $d\,\mathrm{Tr}(A\,dA)=\mathrm{Tr}(dA\,dA)$ et $d\,\mathrm{Tr}A^3=3\,\mathrm{Tr}(dA\,A\,A)$ (cyclicité). D'où l'égalité.

### Instanton BPST

$\mathbb R^4\simeq\mathbb H$, $\mathbf i,\mathbf j,\mathbf k=-i\sigma_{1,2,3}$, 
$$A=\frac{\mathrm{Im}(\bar x\,dx)}{1+|x|^2}=\frac{\bar x\,dx-d\bar x\,x}{2(1+|x|^2)}.$$
Vérifié avec sympy (script `/home/claude/vchk/ym/bpst.py`) : $A\in\mathfrak{su}(2)$ ; $\star F=-F$ (**anti-autoduale**, pas autoduale) ; $\tfrac12|F|^2=\dfrac{24}{(1+|x|^2)^4}$ ; $\mathrm{Tr}(F\wedge F)=\dfrac{48}{(1+|x|^2)^4}d^4x$ ; $D_\mu F_{\mu\nu}=0$. Avec $\int(1+|x|^2)^{-4}d^4x=\pi^2/6$ :
$$S=4\pi^2,\qquad\int\mathrm{Tr}(F\wedge F)=8\pi^2,\qquad k=1.$$
Renversement d'orientation : instanton autodual, $k=-1$. Asymptotique : $A\to u^{-1}du$ avec $u=x/|x|:S^3\to SU(2)$ de degré 1 (pure jauge à l'infini).

- **Modules** : $A_{\lambda,a}=\lambda A(\lambda(x-a))$ ; pour $k=1$, 5 paramètres (centre, taille $\rho=1/\lambda$) ; Atiyah–Hitchin–Singer (admis) : dimension $8k-3$ sur $S^4$.
- **Normalisation physique** : $T_a=-\tfrac i2\sigma_a$, $\langle T_a,T_b\rangle=\tfrac12\delta_{ab}$ ; $\tfrac14\int F^aF^a=2S$, donc $8\pi^2$ ; poids $e^{-8\pi^2/g^2}=(\Lambda/\mu)^{b_0}$ (heuristique).
- **Effet tunnel** : en jauge temporelle, $CS(g^{-1}dg)=-\tfrac13\mathrm{Tr}(g^{-1}dg)^3$ et $k=\pm(n(g_+)-n(g_-))$ (enroulement $n=\tfrac1{24\pi^2}\int\mathrm{Tr}(g^{-1}dg)^3$) : l'instanton relie des vides topologiquement distincts.
- Il existe des solutions de Yang–Mills non (anti)autoduales (Sibner–Sibner–Uhlenbeck, 1989 ; cité de mémoire, non vérifié ici).

> [!info]- Rotation de Wick (pont vers la mesure euclidienne)
> $t=-i\tau$, $A_\tau=-iA_0$ : $F_{\tau i}=-iF_{0i}$ et $iS_{YM}=-S_E$ avec $S_E=\int\tfrac12\sum|F_{\tau i}|^2+\tfrac14\sum|F_{ij}|^2\ge0$ ($=\tfrac12\int|F|^2$). Le poids $e^{iS}$ devient $e^{-S_E}$ : point de départ de [[Livre YM2 Axiomes reseau et ecart de masse]].

> [!question]- Piste : régularité classique, Yang–Mills vs Navier–Stokes
> L'existence globale classique de Yang–Mills sur $\mathbb R^{1+3}$ (Eardley–Moncrief ; Klainerman–Machedon) est un théorème admis ici ; l'énergie est sous-critique en $d=3$ (critique en $d=4$), alors que l'énergie de Navier–Stokes est sur-critique en $d=3$ (voir [[Livre NS1 Lois de conservation Euler Navier-Stokes]] et [[Livre NS3 Solutions fortes et explosion]]). La difficulté du prix Clay n'est donc pas la régularité classique mais la construction quantique.

## 11. Statut

| Énoncé | Statut |
|---|---|
| E–L, Noether, Maxwell, covariance, Bianchi, équations YM, énergie | démontré |
| Invariance d'échelle ($D=4$), Derrick scalaire (et YM statique $d\ne4$) | démontré |
| Dualité de Hodge, SD $\Rightarrow$ YM, Bogomolny (hors intégralité de $k$) | démontré |
| BPST $S=4\pi^2$, $k=1$ | démontré/vérifié par calcul symbolique |
| Intégralité de $k$, Uhlenbeck, $8k-3$, existence classique, $b_0$ | admis |
| Écart de masse ; existence quantique en $D=4$ | **ouvert** |
| Annonce OpenAI (oct. 2026) sur l'existence | **non vérifié** (source secondaire : page Wikipédia consultée le 4 déc. 2026 par l'auteur du livre ; le livre traite le problème comme ouvert) |

## Voir aussi
- [[Livre YM2 Axiomes reseau et ecart de masse]] : quantification, Wightman/OS, réseau, obstacles.
- [[Livre 00 Etat de l art et structures communes]] : mise en perspective des cinq problèmes.
- [[QFT 08 Jauge Higgs et Weinberg-Salam]], [[Maths 08 Groupes et algebres de Lie]], [[Livre F5 Groupes de Lie topologie et varietes]].

> [!warning]- Erreurs corrigées dans les sources
> 1. **Ch. 28, exercice 26 (Derrick YM statique)** : conclusion « $F\equiv0$ si $d\ge5$ » trop faible et remarque fausse sur $d=3$ ; l'argument donne $F\equiv0$ pour tout $d\ne4$ (détail en §7).
> 2. **Ch. 29, théorème de Bogomolny** : « égalité ssi $F^+=0$ ou $F^-=0$ presque partout » est ambigu. L'égalité $S=\tfrac12|\int\mathrm{Tr}F\wedge F|$ exige à la fois $|\mathrm{Tr}F\wedge F|=|F|^2$ en tout point et un signe constant de l'intégrande : donc $F^+\equiv0$ ou $F^-\equiv0$ **globalement** (une connexion autoduale sur une région et anti-autoduale sur une autre ne réalise pas l'égalité si les deux parties sont non nulles).
> 3. **Ch. 29, exercice 9(c)** : l'argument « un minimiseur est (anti)autodual » ne vaut que dans les classes où la borne est atteinte (vrai pour $k=\pm1$) ; formulation du livre acceptable mais incomplète : la réciproque (non (A)SD $\Rightarrow$ non minimiseur) n'est valable qu'à cette condition.
> 4. **Vérification numérique du petit lacet** : le livre dit « l'erreur se divise par 2 quand $\varepsilon$ est divisé par 2 ». C'est vrai pour l'erreur **relative** $(P-1+\varepsilon^2F)/\varepsilon^2$ ; l'erreur absolue est en $O(\varepsilon^3)$ (divisée par $\approx8$, constaté).
> 5. **Ch. 28, encadré 2026** : date de consultation (4 déc.) postérieure à celle de l'état de l'art du chapitre 01 ; voir [[Livre 00 Etat de l art et structures communes]]. Contenu de l'annonce : non vérifié.
> Tout le reste (formules de covariance, Bianchi, équation YM, jauge temporelle, énergie, RG à une boucle, Hodge, Chern–Simons, BPST, exercices 1–25, compléments) a été relu ou recalculé sans erreur.
