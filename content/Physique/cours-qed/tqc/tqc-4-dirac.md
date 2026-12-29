---
title: "TQC II-c — Le champ de Dirac"
tags: [tqc, dirac, fermions]
---
Retour : [[tqc-index|sommaire TQC]]. Précédent : [[tqc-3-photon]]. Suite : [[tqc-5-matrice-s]]. Voir aussi [[04-dirac-qed]].

$$
\begin{gathered}(i\cancel\partial-m)\psi=0,\\[4pt]\{\gamma^\mu,\gamma^\nu\}=2\eta^{\mu\nu},\\[4pt]\mathcal L=\tfrac i2\big[\bar\psi\gamma^\mu\partial_\mu\psi-(\partial_\mu\bar\psi)\gamma^\mu\psi\big]-m\bar\psi\psi .\end{gathered}
$$

### II-27 · L'équation de Dirac

> [!success]- Démonstration
> On prend $\bar\psi_\alpha$ comme variable : $\dfrac{\partial\mathcal L}{\partial\,\partial_\mu\bar\psi}=-\tfrac i2\gamma^\mu\psi$ et $\dfrac{\partial\mathcal L}{\partial\bar\psi}=\tfrac i2\cancel\partial\psi-m\psi$. Euler–Lagrange :
> $$
> -\tfrac i2\cancel\partial\psi=\tfrac i2\cancel\partial\psi-m\psi\;\Longrightarrow\;(i\cancel\partial-m)\psi=0 .
> $$
> En variant $\psi$ on obtient l'équation adjointe $i(\partial_\mu\bar\psi)\gamma^\mu+m\bar\psi=0$.

### II-28 · Lagrangien simplifié

> [!success]- Démonstration
> $$
> \tfrac i2\big[\bar\psi\cancel\partial\psi-(\partial\bar\psi)\gamma\psi\big]=i\bar\psi\cancel\partial\psi-\tfrac i2\partial_\mu(\bar\psi\gamma^\mu\psi).
> $$
> Une divergence totale ne change pas les équations du mouvement : $\mathcal L\simeq\bar\psi(i\cancel\partial-m)\psi$. Comme ce lagrangien ne contient pas $\partial\bar\psi$, l'équation d'Euler–Lagrange de $\bar\psi$ est simplement $\partial\mathcal L/\partial\bar\psi=0$, soit Dirac.

Sur les solutions $\mathcal L=0$, d'où $T^{\mu\nu}=\frac i2\big[\bar\psi\gamma^\mu\partial^\nu\psi-(\partial^\nu\bar\psi)\gamma^\mu\psi\big]$.

### II-29 · Courant électrique

> [!success]- Démonstration
> Sous $\psi\to e^{iq\theta}\psi$, $\delta\psi=iq\theta\psi$, $\delta\mathcal L=0$. Le courant de Noether $\frac{\partial\mathcal L}{\partial\partial_\mu\psi}\delta\psi/\theta=-q\,\bar\psi\gamma^\mu\psi$ est conservé, donc aussi son opposé
> $$
> J^\mu=q\,\bar\psi\gamma^\mu\psi .
> $$
> Vérification : $\partial J=q[(\partial\bar\psi)\gamma\psi+\bar\psi\cancel\partial\psi]=q(im-im)\bar\psi\psi=0$. Le signe est fixé pour que $J^0=q\,\psi^\dagger\psi$ : une particule porte la charge $q$.

## Seconde quantification

$$
\psi(x)=\int\tilde{dk}\sum_{\alpha=1,2}\big[b_{k\alpha}u(k,\alpha)e^{-ikx}+d^\dagger_{k\alpha}v(k,\alpha)e^{ikx}\big],\quad\tilde{dk}=\frac{m}{E}\frac{d^3k}{(2\pi)^3},
$$

$$
u(k,\alpha)=\frac{\cancel k+m}{\sqrt{2m(m+E)}}\,u(0,\alpha),\qquad v(k,\alpha)=\frac{-\cancel k+m}{\sqrt{2m(m+E)}}\,v(0,\alpha),
$$

avec $u^\dagger u=v^\dagger v=E/m$, $\sum_\alpha u\bar u=\dfrac{\cancel k+m}{2m}$, $\sum_\alpha v\bar v=\dfrac{\cancel k-m}{2m}$.

### II-30 · Énergie-impulsion

> [!success]- Démonstration
> Coefficient de Fourier spatial (avec $\bar k=(E,-\mathbf k)$) :
> $$
> \Psi_{\mathbf k}=\frac mE\sum_\alpha\big[b_{k\alpha}u(k,\alpha)e^{-iEt}+d^\dagger_{\bar k\alpha}v(\bar k,\alpha)e^{iEt}\big].
> $$
> Les termes croisés contiennent $u^\dagger(k)v(\bar k)$, nul (II-32). Avec $v^\dagger v=u^\dagger u=E/m$, Parseval donne pour $\mu=0$
> $$
> P^0=\int\frac{d^3k}{(2\pi)^3}\Big(\frac mE\Big)^2E\,\frac Em\sum_\alpha\big(b^\dagger_kb_k-d_{\bar k}d^\dagger_{\bar k}\big).
> $$
> Pour $\mu=i$, on remplace le facteur $\pm E$ par $k^i$ ; le changement $\mathbf k\to-\mathbf k$ dans le terme en $d$ donne
> $$
> P^\mu=\int\tilde{dk}\,k^\mu\sum_\alpha\big(b^\dagger_{k\alpha}b_{k\alpha}-d_{k\alpha}d^\dagger_{k\alpha}\big).
> $$
> Avec des commutateurs, $-dd^\dagger=-d^\dagger d+\text{cste}$ : l'énergie n'aurait pas de borne inférieure. Avec des **anticommutateurs**,
> $$
> \{b_{k\alpha},b^\dagger_{p\beta}\}=\{d_{k\alpha},d^\dagger_{p\beta}\}=(2\pi)^3\frac Em\,\delta^3(\mathbf k-\mathbf p)\,\delta_{\alpha\beta},
> $$
> l'ordre normal fermionique $:dd^\dagger:\,=-d^\dagger d$ donne $P^\mu=\int\tilde{dk}\,k^\mu\sum(b^\dagger b+d^\dagger d)$, positif.

### II-31 · Anticommutateur à temps égaux

> [!success]- Démonstration
> Seuls $\{b,b^\dagger\}$ et $\{d^\dagger,d\}$ contribuent. Après $\mathbf k\to-\mathbf k$ dans le second terme :
> $$
> \{\psi(\mathbf x,t),\psi^\dagger(\mathbf y,t)\}=\int\frac{d^3k}{(2\pi)^3}\frac mE\,e^{i\mathbf k\cdot(\mathbf x-\mathbf y)}\sum_\alpha\big[uu^\dagger(k)+vv^\dagger(\bar k)\big].
> $$
> Or
> $$
> \frac{(\cancel k+m)\gamma^0}{2m}+\frac{(\cancel{\bar k}-m)\gamma^0}{2m}=\frac{2E\,\gamma^0\gamma^0}{2m}=\frac Em\,\mathbb 1 .
> $$
> Le résultat est $\delta_{\alpha\beta}\,\delta^3(\mathbf x-\mathbf y)$ en indices spinoriels.

### II-32 · Orthogonalité et charge

> [!success]- Démonstration
> Comme $(\cancel{\bar k}+m)^\dagger=\gamma^0(\cancel{\bar k}+m)\gamma^0$ et $\gamma^0(m-\cancel k)=(m-\cancel{\bar k})\gamma^0$ :
> $$
> u^\dagger(\bar k)\,v(k)\propto u_0^\dagger\gamma^0(m+\cancel{\bar k})(m-\cancel{\bar k})\gamma^0v_0=(m^2-\bar k^2)\,u_0^\dagger v_0=0 .
> $$
> De même $v^\dagger(\bar k)u(k)=0$. Alors, comme en II-30 sans facteur $E$ :
> $$
> Q=q\int d^3x:\psi^\dagger\psi:\,=\int\tilde{dk}\sum_\alpha\big(q\,b^\dagger_{k\alpha}b_{k\alpha}-q\,d^\dagger_{k\alpha}d_{k\alpha}\big).
> $$
> Le signe $-$ vient de l'anticommutation. $b^\dagger$ crée un électron (charge $q=-e$), $d^\dagger$ un positron (charge $-q$), de même masse.

## Propagateur de Feynman

$(i\cancel\partial-m)S_F=\delta^4$, $S_F(k)=\dfrac{\cancel k+m}{k^2-m^2+i\varepsilon}$. Il propage les énergies positives vers le futur et les négatives vers le passé :
$$
\begin{gathered}\theta(t_x-t_y)\psi^+(x)=i\int d^3y\,S_F(x-y)\gamma^0\psi^+(y),\\[4pt]\theta(t_y-t_x)\psi^-(x)=-i\int d^3y\,S_F(x-y)\gamma^0\psi^-(y).\end{gathered}
$$

### II-33 · Représentation spectrale

> [!success]- Démonstration
> Comme en II-18, avec le numérateur évalué au pôle retenu :
> $$
> S_F(x)=-i\int\frac{d^3k}{(2\pi)^32E}\big[\theta(t)(\cancel k+m)e^{-ikx}+\theta(-t)(-\cancel k+m)e^{ikx}\big].
> $$
> Or $\dfrac{d^3k}{(2\pi)^32E}=\dfrac{\tilde{dk}}{2m}$. Avec $\Lambda_\pm=(\pm\cancel k+m)/2m$ :
> $$
> S_F(x)=-i\int\tilde{dk}\,\big[\theta(t)\,\Lambda_+e^{-ikx}+\theta(-t)\,\Lambda_-e^{ikx}\big].
> $$

### II-34 · Produit chronologique fermionique

$T\{\psi_\eta(x)\bar\psi_\xi(y)\}=\theta(t_x-t_y)\psi_\eta\bar\psi_\xi-\theta(t_y-t_x)\bar\psi_\xi\psi_\eta$.

> [!success]- Démonstration
> $\langle0|\psi_\eta\bar\psi_\xi|0\rangle=\int\tilde{dk}\sum u_\eta\bar u_\xi\,e^{-ik(x-y)}=\int\tilde{dk}\,(\Lambda_+)_{\eta\xi}e^{-ik(x-y)}$.
> $\langle0|\bar\psi_\xi\psi_\eta|0\rangle=\int\tilde{dk}\sum v_\eta\bar v_\xi\,e^{ik(x-y)}=-\int\tilde{dk}\,(\Lambda_-)_{\eta\xi}e^{ik(x-y)}$.
> Le signe $-$ du $T$-produit compense, et II-33 donne
> $$
> \langle0|T\{\psi_\eta(x)\bar\psi_\xi(y)\}|0\rangle=i\,S_F(x-y)_{\eta\xi}.
> $$
> Un électron va de $y$ vers $x$, ou un positron de $x$ vers $y$.

