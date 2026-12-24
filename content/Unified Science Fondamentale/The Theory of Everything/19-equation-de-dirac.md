---
title: "L'équation de Dirac : construction, démonstrations, prédictions"
tags: [Science, Dirac, spineurs]
---

# L’équation de Dirac

> [!abstract] Plan
> 1. Construction · 2. Matrices $\gamma$ · 3. Covariance · 4. Action et courants · 5. Spin · 6. Ondes planes · 7. Couplage électromagnétique et $g=2$ · 8. Structure fine · 9. Atome d’hydrogène exact · 10. Antimatière · 11. Klein et Zitterbewegung · 12. Chiralité · 13. Champ quantique · 14. Diffusion · 15. Bilan des prédictions

> [!info]- Conventions
> $\hbar=c=1$, $\eta=\mathrm{diag}(-,+,+,+)$, $p\cdot x=-Et+\mathbf p\cdot\mathbf x$, $\not p=\gamma^\mu p_\mu$. Indices latins $i=1,2,3$. Charge de la particule : $q$ (électron : $q=-e$).

---

# 1. Construction

On cherche une équation du **premier ordre en temps**, $i\partial_t\psi=H\psi$, linéaire en $\mathbf p=-i\nabla$, compatible avec $E^2=\mathbf p^2+m^2$ :
$$H=\alpha^ip_i+\beta m,\qquad\alpha^i,\beta\ \text{matrices hermitiennes constantes}.$$

> [!success] Conditions algébriques
> $H^2=\mathbf p^2+m^2$ pour tout $\mathbf p$ $\iff$
> $$\{\alpha^i,\alpha^j\}=2\delta^{ij},\qquad\{\alpha^i,\beta\}=0,\qquad\beta^2=1.$$

> [!info]- Preuve
> $H^2=\tfrac12\{\alpha^i,\alpha^j\}p_ip_j+m\{\alpha^i,\beta\}p_i+\beta^2m^2$. On identifie les coefficients de ce polynôme en $(p_i,m)$. $\qquad\blacksquare$

> [!success] La dimension minimale est $4$
> > [!info]- Preuve
> > $\mathrm{tr}\,\alpha^i=\mathrm{tr}(\alpha^i\beta^2)=\mathrm{tr}(\beta\alpha^i\beta)=-\mathrm{tr}(\alpha^i\beta^2)$, donc $\mathrm{tr}\,\alpha^i=0$. Les valeurs propres valent $\pm1$, en nombre égal : $N$ est pair. Pour $N=2$, les matrices de Pauli donnent trois matrices anticommutantes, et aucune quatrième non nulle. Donc $N\ge4$, et $N=4$ se réalise ci-dessous. $\qquad\blacksquare$

Posons $\gamma^0=-i\beta$ et $\gamma^i=-i\beta\alpha^i$. En multipliant $i\partial_t\psi=H\psi$ par $\beta$ :
$$\boxed{(\gamma^\mu\partial_\mu+m)\,\psi=0},\qquad\{\gamma^\mu,\gamma^\nu\}=2\eta^{\mu\nu}.$$

> [!success] « Racine carrée » de Klein–Gordon
> $(\not\partial-m)(\not\partial+m)=\gamma^\mu\gamma^\nu\partial_\mu\partial_\nu-m^2=\Box-m^2$, car $\partial_\mu\partial_\nu$ est symétrique.

---

# 2. Les matrices $\gamma$

**Représentation de Dirac**, avec $\sigma^i$ les matrices de Pauli ($\sigma^i\sigma^j=\delta^{ij}+i\epsilon^{ijk}\sigma^k$) :
$$\beta=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad\alpha^i=\begin{pmatrix}0&\sigma^i\\\sigma^i&0\end{pmatrix},\quad\gamma^0=-i\beta,\quad\gamma^i=\begin{pmatrix}0&-i\sigma^i\\i\sigma^i&0\end{pmatrix}.$$

$\gamma^0$ est antihermitienne, les $\gamma^i$ hermitiennes : $\gamma^{\mu\dagger}=\gamma^0\gamma^\mu\gamma^0$.

> [!success] Base de l’algèbre de Clifford
> Les $16$ matrices $\Gamma_A\in\{1,\ \gamma^\mu,\ \gamma^{\mu\nu},\ \gamma^{\mu\nu\rho},\ \gamma^{0123}\}$ forment une base de $M_4(\mathbb C)$.

> [!info]- Preuve
> Pour $\Gamma_A\neq1$, il existe un $\gamma^\lambda$ qui anticommute avec $\Gamma_A$, donc $\mathrm{tr}\,\Gamma_A=-\mathrm{tr}(\gamma^\lambda\Gamma_A(\gamma^\lambda)^{-1})=0$. Comme $\Gamma_A\Gamma_B\propto\Gamma_C$ avec $\Gamma_C=1$ seulement si $A=B$, on a $\mathrm{tr}(\Gamma_A^{-1}\Gamma_B)=4\delta_{AB}$. Ce sont $16$ éléments libres en dimension $16$. $\qquad\blacksquare$

> [!success] Théorème de Pauli
> Toutes les représentations de dimension $4$ des relations de Clifford sont équivalentes.

> [!info]- Preuve par les groupes finis
> $G=\{\pm\Gamma_A\}$ est d’ordre $32$. Ses classes sont $\{1\}$, $\{-1\}$ et les $15$ paires $\{\pm\Gamma_A\}$ : $17$ classes, donc $17$ irréductibles. Le quotient $G/\{\pm1\}\simeq\mathbb Z_2^4$ en fournit $16$ de dimension $1$. La dernière vérifie $16\cdot1+d^2=32$ : $d=4$. C’est la seule où $-1$ agit par $-1$. $\qquad\blacksquare$

> [!success] Traces
> $\mathrm{tr}(\text{nombre impair de }\gamma)=0$, $\;\mathrm{tr}(\gamma^\mu\gamma^\nu)=4\eta^{\mu\nu}$,
> $$\mathrm{tr}(\gamma^\mu\gamma^\nu\gamma^\rho\gamma^\sigma)=4(\eta^{\mu\nu}\eta^{\rho\sigma}-\eta^{\mu\rho}\eta^{\nu\sigma}+\eta^{\mu\sigma}\eta^{\nu\rho}).$$

> [!info]- Preuves
> Impair : insérer $\gamma_5^2=1$ (§12) et le faire circuler. Deux : $\mathrm{tr}\,\gamma^\mu\gamma^\nu=\tfrac12\mathrm{tr}\{\gamma^\mu,\gamma^\nu\}$. Quatre : faire traverser $\gamma^\mu$ vers la droite par anticommutations, puis utiliser la cyclicité.

---

# 3. Covariance de Lorentz

Soit $\Lambda=e^\omega$, $\omega_{\mu\nu}=-\omega_{\nu\mu}$, et
$$S(\Lambda)=\exp\Big(\tfrac14\omega_{\mu\nu}\gamma^{\mu\nu}\Big).$$

> [!success] Théorème
> $S^{-1}\gamma^\mu S=\Lambda^\mu{}_\nu\gamma^\nu$. Donc si $\psi$ est solution, $\psi'(x')=S\psi(x)$, $x'=\Lambda x$, l’est aussi.

> [!info]- Preuve
> $[\tfrac12\gamma_{ab},\gamma_c]=\gamma_a\eta_{bc}-\gamma_b\eta_{ac}$, d’où, avec $X=\tfrac14\omega_{ab}\gamma^{ab}$ : $[X,\gamma^\mu]=-\omega^\mu{}_\nu\gamma^\nu$. Ainsi $S^{-1}\gamma^\mu S=e^{-\mathrm{ad}_X}\gamma^\mu=(e^{\omega})^\mu{}_\nu\gamma^\nu$.
> Puis $\partial'_\mu=(\Lambda^{-1})^\nu{}_\mu\partial_\nu$ et $(\gamma^\mu\partial'_\mu+m)S\psi=S(S^{-1}\gamma^\mu S\,\partial'_\mu+m)\psi=S(\gamma^\nu\partial_\nu+m)\psi=0$. $\qquad\blacksquare$

> [!example]- Rotation et boost
> Rotation d’angle $\theta$ autour de $z$ : $S=\cos\frac\theta2+\sin\frac\theta2\,\gamma^{12}$, à l’orientation près. Alors $S(2\pi)=-1$. Un boost donne un $S$ hermitien **non unitaire** : la représentation de dimension finie de Lorentz n’est pas unitaire.

---

# 4. Adjoint, action, courant

$\bar\psi=\psi^\dagger\beta=i\psi^\dagger\gamma^0$. De $\gamma^{\mu\dagger}=\gamma^0\gamma^\mu\gamma^0$ on tire $S^\dagger\beta=\beta S^{-1}$, donc $\bar\psi\psi$ est un scalaire et $\bar\psi\gamma^\mu\psi$ un vecteur.

$$\mathcal S=-\int d^4x\;\bar\psi(\gamma^\mu\partial_\mu+m)\psi.$$

La variation en $\bar\psi$ donne Dirac ; celle en $\psi$ donne $\partial_\mu\bar\psi\gamma^\mu-m\bar\psi=0$.

> [!success] Courant conservé, densité positive
> $$j^\mu=i\bar\psi\gamma^\mu\psi,\qquad j^0=\psi^\dagger\psi\ge0,\qquad\mathbf j=\psi^\dagger\boldsymbol\alpha\psi,\qquad\partial_\mu j^\mu=0.$$

> [!info]- Preuve
> $\partial_\mu(\bar\psi\gamma^\mu\psi)=(\partial_\mu\bar\psi\gamma^\mu)\psi+\bar\psi\gamma^\mu\partial_\mu\psi=m\bar\psi\psi-m\bar\psi\psi=0$. C’est le courant de [[13-noether]] pour $U(1)$. $\qquad\blacksquare$

---

# 5. Le spin $\frac12$ est prédit

$\mathbf L=\mathbf x\times\mathbf p$, $\;\Sigma^i=\begin{pmatrix}\sigma^i&0\\0&\sigma^i\end{pmatrix}$.

> [!success] $\mathbf L$ seul n’est pas conservé ; $\mathbf J=\mathbf L+\frac12\boldsymbol\Sigma$ l’est

> [!info]- Preuve
> $[H,L^i]=\alpha^k\epsilon^{ijl}[p_k,x_j]p_l=-i(\boldsymbol\alpha\times\mathbf p)^i$.
> $[\alpha^k,\Sigma^i]=2i\epsilon^{kil}\alpha^l$, donc $[H,\tfrac12\Sigma^i]=+i(\boldsymbol\alpha\times\mathbf p)^i$. La somme est nulle. $\qquad\blacksquare$

$(\tfrac12\boldsymbol\Sigma)^2=\tfrac34=s(s+1)$ avec $s=\tfrac12$. L’**hélicité** $h=\boldsymbol\Sigma\cdot\hat{\mathbf p}/2$ commute avec $H$ libre.

---

# 6. Ondes planes

Posons $E_p=+\sqrt{\mathbf p^2+m^2}$, et $\psi=u\,e^{ip\cdot x}$ ou $v\,e^{-ip\cdot x}$ :
$$(i\not p+m)\,u=0,\qquad(-i\not p+m)\,v=0.$$
$$u_s(\mathbf p)=\sqrt{E_p+m}\begin{pmatrix}\chi_s\\\frac{\boldsymbol\sigma\cdot\mathbf p}{E_p+m}\chi_s\end{pmatrix},\qquad v_s(\mathbf p)=\sqrt{E_p+m}\begin{pmatrix}\frac{\boldsymbol\sigma\cdot\mathbf p}{E_p+m}\eta_s\\\eta_s\end{pmatrix}.$$

> [!info]- Vérification
> Pour $u$ : la seconde ligne de $Hu=Eu$ donne $\chi_{\text{bas}}=\frac{\boldsymbol\sigma\cdot\mathbf p}{E+m}\chi$ ; la première redonne $(\boldsymbol\sigma\cdot\mathbf p)^2=\mathbf p^2=E^2-m^2$. Deux spins et deux signes de fréquence : $4$ solutions, une base.

> [!success] Normalisations et sommes de spin
> $$u_s^\dagger u_r=2E_p\delta_{sr},\quad\bar u_su_r=2m\delta_{sr},\quad\bar v_sv_r=-2m\delta_{sr},$$
> $$\sum_su_s\bar u_s=m-i\not p,\qquad\sum_sv_s\bar v_s=-(m+i\not p),\qquad\sum_su_su_s^\dagger=E_p+\boldsymbol\alpha\cdot\mathbf p+\beta m.$$

---

# 7. Couplage électromagnétique : $g=2$

Couplage minimal $\partial_\mu\to D_\mu=\partial_\mu-iqA_\mu$, $A_\mu=(-\Phi,\mathbf A)$ :
$$(\gamma^\mu D_\mu+m)\psi=0\iff i\partial_t\psi=\big[\boldsymbol\alpha\cdot\boldsymbol\pi+\beta m+q\Phi\big]\psi,\quad\boldsymbol\pi=\mathbf p-q\mathbf A.$$

Il est invariant sous $\psi\to e^{iq\lambda}\psi$, $A\to A+d\lambda$.

> [!success] Limite non relativiste : équation de Pauli
> $$i\partial_t\varphi=\Big[\frac{\boldsymbol\pi^2}{2m}-\frac q{2m}\boldsymbol\sigma\cdot\mathbf B+q\Phi\Big]\varphi,$$
> soit un moment magnétique $\boldsymbol\mu=g\frac q{2m}\mathbf S$ avec $\boxed{g=2}$.

> [!info]- Démonstration
> Poser $\psi=e^{-imt}(\varphi,\chi)$ :
> $$i\partial_t\varphi=\boldsymbol\sigma\cdot\boldsymbol\pi\,\chi+q\Phi\varphi,\qquad(i\partial_t+2m-q\Phi)\chi=\boldsymbol\sigma\cdot\boldsymbol\pi\,\varphi.$$
> À l’ordre dominant $\chi\simeq\frac{\boldsymbol\sigma\cdot\boldsymbol\pi}{2m}\varphi$. Ensuite
> $$(\boldsymbol\sigma\cdot\boldsymbol\pi)^2=\boldsymbol\pi^2+\tfrac i2\epsilon^{ijk}\sigma^k[\pi_i,\pi_j],\qquad[\pi_i,\pi_j]=iq\,\epsilon_{ijl}B_l,$$
> d’où $(\boldsymbol\sigma\cdot\boldsymbol\pi)^2=\boldsymbol\pi^2-q\,\boldsymbol\sigma\cdot\mathbf B$. $\qquad\blacksquare$

---

# 8. Structure fine (Foldy–Wouthuysen)

Écrire $H=\beta m+\mathcal E+\mathcal O$, avec $\mathcal E=V$ pair et $\mathcal O=\boldsymbol\alpha\cdot\mathbf p$ impair. La transformation unitaire $e^{iS}$, $S=-i\beta\mathcal O/2m$, supprime $\mathcal O$ à l’ordre dominant. En itérant (potentiel statique) :
$$H'=\beta\Big(m+\frac{\mathcal O^2}{2m}-\frac{\mathcal O^4}{8m^3}\Big)+\mathcal E-\frac1{8m^2}[\mathcal O,[\mathcal O,\mathcal E]]+\dots$$

> [!success] Résultat pour un potentiel central
> $$H'_+=m+\frac{\mathbf p^2}{2m}+V-\underbrace{\frac{\mathbf p^4}{8m^3}}_{\text{cinétique}}+\underbrace{\frac1{2m^2}\frac{V'(r)}r\,\mathbf L\cdot\mathbf S}_{\text{spin–orbite}}+\underbrace{\frac{\nabla^2V}{8m^2}}_{\text{Darwin}}.$$

> [!info]- Calcul du double commutateur
> $[\mathcal O,V]=-i\boldsymbol\alpha\cdot\nabla V$ et $\alpha^i\alpha^j=\delta^{ij}+i\epsilon^{ijk}\Sigma^k$ donnent
> $$[\mathcal O,[\mathcal O,V]]=-\nabla^2V-2\,\boldsymbol\Sigma\cdot(\nabla V\times\mathbf p).$$
> Avec $\nabla V\times\mathbf p=\frac{V'}r\mathbf L$ et $\boldsymbol\Sigma=2\mathbf S$ sur les grandes composantes, on obtient les deux derniers termes, **précession de Thomas comprise**.

---

# 9. Atome d’hydrogène : solution exacte

$V=-\nu/r$, $\nu=Z\alpha_{em}<1$. L’opérateur $K=\beta(\boldsymbol\Sigma\cdot\mathbf L+1)$ commute avec $H$ et $\mathbf J$, de valeurs propres $\kappa=\pm(j+\tfrac12)$. On pose
$$\psi=\frac1r\begin{pmatrix}g(r)\,\Omega_{\kappa m_j}\\if(r)\,\Omega_{-\kappa m_j}\end{pmatrix}.$$

> [!info]- Équations radiales
> Avec $\sigma\cdot p=(\sigma\cdot\hat r)\big(-i\partial_r+i\frac{\sigma\cdot L}r\big)$, $\sigma\cdot L\,\Omega_\kappa=-(\kappa+1)\Omega_\kappa$, $\sigma\cdot\hat r\,\Omega_\kappa=-\Omega_{-\kappa}$ :
> $$g'+\frac\kappa rg=\Big(m+E+\frac\nu r\Big)f,\qquad f'-\frac\kappa rf=\Big(m-E-\frac\nu r\Big)g.$$

> [!info]- Résolution complète
> Soient $\lambda=\sqrt{m^2-E^2}$, $\gamma=\sqrt{\kappa^2-\nu^2}$, $\rho=2\lambda r$, $\tau=\nu E/\lambda$, et
> $$g=\sqrt{m+E}\,e^{-\rho/2}(U+W),\qquad f=\sqrt{m-E}\,e^{-\rho/2}(U-W).$$
> On obtient
> $$\rho U'=(\rho-\tau)U-\Big(\kappa+\frac{\nu m}\lambda\Big)W,\qquad\rho W'=\tau W-\Big(\kappa-\frac{\nu m}\lambda\Big)U.$$
> Avec $U=\sum a_k\rho^{\gamma+k}$, $W=\sum b_k\rho^{\gamma+k}$ (racine $+\gamma$ : intégrabilité à l’origine) et $N=\tau-\gamma$ :
> $$b_k=\frac{\kappa-\nu m/\lambda}{N-k}a_k,\qquad a_k=\frac{k-N}{k(k+2\gamma)}a_{k-1}.$$
> Si la série ne s’arrête pas, $U\sim e^{\rho}$ et la solution diverge. Donc $N=0,1,2,\dots$, soit $\nu E/\lambda=N+\gamma$. $\qquad\blacksquare$
> Pour $N=0$, seul $\kappa<0$ donne une solution non nulle et normalisable.

$$\boxed{E_{nj}=m\left[1+\frac{\nu^2}{\big(n-j-\frac12+\sqrt{(j+\frac12)^2-\nu^2}\big)^2}\right]^{-1/2}},\qquad n=N+|\kappa|.$$

> [!success] Développement
> $$E_{nj}=m\Big[1-\frac{\nu^2}{2n^2}-\frac{\nu^4}{2n^3}\Big(\frac1{j+1/2}-\frac3{4n}\Big)+O(\nu^6)\Big].$$
> Bohr ($13{,}6$ eV), puis structure fine. L’écart $2p_{3/2}-2p_{1/2}$ vaut environ $10{,}9$ GHz.

> [!warning] Ce que Dirac ne prédit pas
> $2s_{1/2}$ et $2p_{1/2}$ sont dégénérés ici. L’écart mesuré (**Lamb**, environ $1058$ MHz) vient de l’électrodynamique quantique. Noyau supposé ponctuel et infiniment lourd.

---

# 10. Antimatière

$$\psi^c:=\gamma^2\psi^*.$$

> [!success] Si $\psi$ a la charge $q$, alors $\psi^c$ a la charge $-q$ et la même masse

> [!info]- Preuve
> Dans la représentation de Dirac, $\gamma^2\gamma^{\mu*}\gamma^2=\gamma^\mu$. Conjuguer $[\gamma^\mu(\partial_\mu-iqA_\mu)+m]\psi=0$ puis multiplier par $\gamma^2$ :
> $$[\gamma^\mu(\partial_\mu+iqA_\mu)+m]\psi^c=0.\qquad\blacksquare$$

Dirac prédit ainsi l’**antiélectron** (1931) ; Anderson observe le positron en 1932.

---

# 11. Effets surprenants

## Paradoxe de Klein

Marche $V_0$, incidence d’énergie $E$, $p^2=E^2-m^2$, $q^2=(E-V_0)^2-m^2$. La continuité de $\psi$ donne
$$\varkappa=\frac qp\,\frac{E+m}{E-V_0+m},\qquad R=\Big(\frac{1-\varkappa}{1+\varkappa}\Big)^2,\qquad T=\frac{4\varkappa}{(1+\varkappa)^2}.$$

> [!warning]- Le cas $V_0>E+m$
> L’onde transmise doit avoir une vitesse de groupe positive, donc $q<0$. Alors $\varkappa>0$ et $T\neq0$, même quand $V_0\to\infty$. La lecture cohérente est la création de paires, en théorie des champs. L’analogue pour $m=0$ s’observe dans le graphène.

## Zitterbewegung

En représentation de Heisenberg, $\dot{\mathbf x}=\boldsymbol\alpha$ et, puisque $\{H,\alpha^i\}=2p^i$,
$$\boldsymbol\alpha(t)=\mathbf pH^{-1}+\big(\boldsymbol\alpha(0)-\mathbf pH^{-1}\big)e^{-2iHt}.$$
Oscillation de pulsation $\sim2m$, par interférence des fréquences positives et négatives.

---

# 12. Chiralité, Weyl, Majorana

$$\gamma_5=i\gamma^0\gamma^1\gamma^2\gamma^3,\quad\gamma_5^2=1,\quad\{\gamma_5,\gamma^\mu\}=0,\quad P_{L,R}=\frac{1\mp\gamma_5}2.$$

Dirac s’écrit $\not\partial\psi_L+m\psi_R=0$, $\not\partial\psi_R+m\psi_L=0$ : **la masse couple les chiralités**. Pour $m=0$ elles se découplent (équations de Weyl) et chiralité $=$ hélicité pour les particules. **Majorana** : $\psi=\psi^c$, fermion neutre égal à son antiparticule. La nature du neutrino (Dirac ou Majorana) n’est pas tranchée.

---

# 13. Le champ quantique

$$\psi(x)=\sum_s\int\frac{d^3p}{(2\pi)^3\,2E_p}\Big[b_{ps}u_s(p)e^{ip\cdot x}+d^\dagger_{ps}v_s(p)e^{-ip\cdot x}\Big],$$
$$H=\sum_s\int\frac{d^3p}{(2\pi)^3\,2E_p}\,E_p\big(b^\dagger_{ps}b_{ps}-d_{ps}d^\dagger_{ps}\big).$$

> [!success] Spin–statistique
> Avec des commutateurs, $H$ n’est pas borné inférieurement. Avec des **anticommutateurs** $\{b,b^\dagger\}=\{d,d^\dagger\}=(2\pi)^32E_p\,\delta^3\delta_{sr}$ :
> $$H=\sum_s\int\frac{d^3p}{(2\pi)^32E_p}E_p\,(b^\dagger b+d^\dagger d)+\text{constante}.$$
> Et $(b^\dagger)^2=0$ : **principe de Pauli**.

---

# 14. Diffusion : la formule de Mott

Électron sur un noyau fixe, ordre de Born.

> [!info]- Démonstration
> L’amplitude est $\propto u_{s'}^\dagger(p')u_s(p)\,\tilde V(\mathbf q)$, $\tilde V=-4\pi Z\alpha/\mathbf q^2$, $|\mathbf q|=2p\sin\frac\theta2$. Moyenne sur $s$, somme sur $s'$ :
> $$\tfrac12\mathrm{tr}\big[(E+\boldsymbol\alpha\cdot\mathbf p'+\beta m)(E+\boldsymbol\alpha\cdot\mathbf p+\beta m)\big]=2(E^2+\mathbf p\cdot\mathbf p'+m^2)=4E^2\Big(1-v^2\sin^2\frac\theta2\Big).$$
> Avec $d\sigma/d\Omega=|\mathcal M|^2/16\pi^2$, $\mathcal M=u'^\dagger u\,\tilde V$ :

$$\boxed{\frac{d\sigma}{d\Omega}=\frac{(Z\alpha)^2}{4p^2v^2\sin^4(\theta/2)}\Big(1-v^2\sin^2\frac\theta2\Big)}$$

Quand $v\to0$ : Rutherford. Le facteur supplémentaire est une signature du spin $\frac12$.

> [!info]- Compton sur électron (Klein–Nishina, 1929)
> $$\frac{d\sigma}{d\Omega}=\frac{\alpha^2}{2m^2}\Big(\frac{\omega'}\omega\Big)^2\Big(\frac{\omega'}\omega+\frac\omega{\omega'}-\sin^2\theta\Big),\qquad\omega'=\frac{\omega}{1+\frac\omega m(1-\cos\theta)}.$$
> Formule citée ; elle se démontre avec les traces du §2.

---

# 15. Bilan

| prédiction | statut |
|---|---|
| spin $\frac12$ | §5, conforme |
| $g=2$ | §7 ; l’écart $(g-2)/2\approx\alpha/2\pi$ vient de la QED |
| structure fine, Darwin, Thomas | §8–9, conforme |
| positron | §10, observé en 1932 |
| Mott, Klein–Nishina | §14, conformes à l’ordre dominant |
| décalage de Lamb | **non prédit** |
| proton $g\approx5{,}59$ | **non prédit** : particule composée |
| électrons du graphène | Dirac sans masse effectif, voir [[18-fluides-de-lumiere]] |

Voir aussi [[14-poincare-spins]] et [[12-theorie-champs]].
