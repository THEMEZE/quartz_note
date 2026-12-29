---
title: "Corde de Melde : Pourquoi chercher des solution en $g(t)f(x)$ ?"
draft: false
---
Pour des petite pertubations, l'amplitude des perturbation de la  corde de **Merde** suis l'**équation de D'allembert**
$$
(c^{-2}\partial_t^2 - \partial_x^2)y = 0 \quad \mathrm{ou \,\, encore} \quad  \square y = 0 \quad \mathrm{avec} \quad \square \doteq \partial_\mu \partial^\mu 
$$
Pourquoi en cours de physique on nous dit si $y(t,0) = y(t,L)=0$, alors on cherche des solutions de la forme $y(t,x)=g(t)f(x)$ ? En quoi cette approche n'est pas complète ? En quoi ça pose problème dans une comprhension complète ?

Mou quand je voie $\square \doteq \partial_\mu \partial^\mu$ j'ai envie par commencer par dir que le commutateur $[\square , \partial_\mu]=0$ et même pour tous polynome P et Q , $[P[\partial],Q[\partial]]=0$, mais après çà .... On cherche le noyau $\mathrm{Ker}\, \square$ ... De la commutation on peut juste dédure que $\partial_\mu (\mathrm{Ker}\, \square) \subseteq \mathrm{Ker}\, \square$  soit que le noyau $\mathrm{Ker}\, \square$ est stable par $\partial_\mu$ . Et puis que chaque espace propre de $\partial_\mu$ est stable par $\square$. Mauvaise piste 

**Tel quel, l'énoncé est faux** : $[\square,\partial_\mu]=0$ n'implique pas que les solutions sont séparées. Par exemple, $u=(x-ct)^3$ vérifie $\square u=0$ mais ne s'écrit pas $g(t)f(x)$.

Ce qu'on peut démontrer, c'est que **toute solution est une somme de fonctions séparées**, sans rien supposer sur sa forme. Il faut pour cela plus que la commutation : une base de vecteurs propres.

### 1. La preuve pour la corde fixée
$$\partial_t^2u=c^2\partial_x^2u,\qquad u(t,0)=u(t,L)=0,\qquad u\in \mathcal{C}^2$$
**La base.** L'opérateur $B=-\partial_x^2$, avec ces conditions aux limites, est symétrique et son inverse est compact.


>[!info]- Où travailler ?
>
>On travaille dans l'espace de **Hilbert** : $$\mathcal{H}=\mathcal{L}^2(]0,L[),\quad \text{muni du produit scalaire }\quad  \langle f,g\rangle =\int_0^L\overline{f(x)}g(x)\,dx.$$
>
>Pour une corde fixée: l'espace des solution est dans le domaine : $$D(-\partial_x^2)\doteq \mathcal{H}^2(]0,L[) \cap \mathcal{H}^1_0(]0,L[)$$ 
> - avec $$\mathcal{H}^k(]0,L[) \doteq \{ f \in \mathcal{L}^2(]0,L[) \, \vert \, f' , f'' , \cdots , f^{(k)}\in \mathcal{L}^2(]0,L[) \},$$  l'espace de **Sobolev** ,
> - et $$\mathcal{H}^1_0(]0,L[) \equiv \overline{\mathcal C^\infty_c(]0,L[)}^{\mathcal{H}^1(]0,L[)} = \{ f \in \mathcal{H}^1(]0,L[)  \, \vert \,  f(0)=f(L)=0\},$$ l'adérence des fonctions infiniement dérivable à support compacte dans $]0,L[$ , pour la norme de $\mathcal{H}^1(]0,L[)$ 
> 
>Donc  on retiendra que les fonctions solutions sont $f$ telle que :
>1- $f$ possède deux dérivés faibles dans $\mathcal L^2$
>2- $f$ et $f'$ ont les régularités de **Sobolev** correspondantes
>3- $f(0) = f(L)= 0$, au sens des traces.


>[!tip]- Propriétés
>
>- Soit $f,g \in D(-\partial_x^2)$, alors $\displaystyle \langle f , - \partial_x^2 g \rangle = - \int_0^L \overline{f} g'' = - \underbrace{[\overline{f} g' ]_0^L}_{0} + \int_0^L \overline{f}' g' = \underbrace{[\overline{f}' g]_0^L}_0 +  \langle - \partial_x^2 f ,  g \rangle$ , plus proprement $$\langle f , - \partial_x^2 g \rangle =  \langle \partial_x f , \partial_x g \rangle = \langle -\partial_x^2 f ,  g \rangle,$$ donc $-\partial_x^2$ est bien **symétrique** / **auto-adjoint**.
>- Soit $f \in D(-\partial_x^2)$ alors $$\langle f , - \partial_x^2 f \rangle = \langle \partial_x f ,  \partial_x f \rangle = \Vert \partial_x f \Vert^2 \geq 0,$$ donc  $\displaystyle D(-\partial_x^2) \ni f \mapsto \langle f , -\partial_x^2 f \rangle \in \mathbb{R}$ est **positive**.  Or $\displaystyle \langle f , - \partial_x^2 f \rangle = \Vert \partial_x f \Vert = 0 \Rightarrow f'=0 \Rightarrow f = cont$ or $f(0)=f(L)=0$ donc $f=0$. Ainsi $\displaystyle D(-\partial_x^2) \ni  f \mapsto \langle f , -\partial_x^2 f \rangle \in \mathbb{R}$ est **définie**. Donc $\displaystyle D(-\partial_x^2) \ni f \mapsto \langle f , -\partial_x^2 f \rangle \in \mathbb{R}$ est **définie positive**.  Ceci garenti nottament que l'inverse $(-\partial_x^2)^{-1}$ existe.
>- Un opérateur linéaire $T:\mathcal H\rightarrow\mathcal H$ est dit compact si : $${ \text{Toute suite bornée }(f_n) \text{ possède une sous-suite }(f_{n_k}) \text{ telle que }Tf_{n_k} \text{ converge.} }$$
>	- **Attention** : un opérateur compact n'est pas simplement un opérateur qui envoie les fonctions sur des fonctions régulières. Il possède une propriété de concentration : l'image de toute boule bornée est relativement compacte. En dimension finie, tous les opérateurs linéaires sont compacts. En dimension infinie, ce n'est plus vrai. 
>	- **Calculons $\boldsymbol{(-\partial_x^2)^{-1}}$** : $-\partial_x^2 f = g \Rightarrow \partial_x f = - \int_0^x g(s) ds + C \Rightarrow f = - \int_0^x (x-s)g(s) ds +Cx +D$ . $f(0)=0 \Rightarrow D =0$; $f(L)=0\Rightarrow C = \frac{1}L \int_0^L (L-s)g(s) ds$.
>		- Finalement (**expression**) $$\left ((-\partial_x^2)^{-1}g \right )(x)= \int_0^L G(x,s) g(s) ds \quad \mathrm{avec} \quad G(x,s) = \left \{\begin{array}{rcl} \displaystyle \frac{x(L-s)}{L} & si& x \leq s \\ \displaystyle \frac{s(L-x)}{L} & si& x \geq s\end{array}\right. .$$  Cette fonction $G$ est appelé le noyau de **Green** de l'oppérateur. 
>		-  Or, le noyau $G$ est continu sur le carré compact $[0,L]\times[0,L]$. Donc $G\in \mathcal L^2(]0,L[\times]0,L[)$. Un opérateur intégral dont le noyau appartient à $\mathcal L^2$ est un opérateur de **Hilbert-Schmidt**, donc un opérateur compact. Ainsi $${(-\partial_x^2)^{-1}\text{ est compact}.}$$ C'est une démonstration particulièrement élégante.
>		- **Intuition physique :** résoudre $-f''=g$ avec des extrémités fixées revient à intégrer deux fois la fonction $g$. Cette opération régularise la fonction : les oscillations très rapides de $g$ sont fortement atténuées dans $f$. Il existe aussi une démonstration par le théorème de **Rellich-Kondrachov** : $$(-\partial_x^2)^{-1} \colon \mathcal L^2(]0,L[)\longrightarrow \mathcal H^2(]0,L[)$$ est continu, et l'injection : $$\mathcal H^2(]0,L[)\hookrightarrow \mathcal L^2(]0,L[)$$est compacte.


Le **théorème spectral** donne alors une **base hilbertienne** de $\mathcal L^2(]0,L[)$ :

>[!info]- Pourquoi la compacité donne-t-elle une base de fonctions propres ?
>
>C'est ici qu'intervient le **théorème spectral**. Puisque $\partial_x^2$ est **auto-adjoint**, **positif** et **possède un inverse compact**, on peut appliquer le théorème spectral aux opérateurs compacts auto-adjoints en considérant : $(\partial_x^2)^{-1}$ un opérateur  : **compact** , **auto-adjoint**, **positif** et **injectif**.
>
>Le théorème spectral garantit l'existence d'une **base hilbertienne** de vecteurs propres de $(\partial_x^2)^{-1}$. Autrement dit, il existe une famille orthonormée complète : $(e_n)_{n\geq1}$ et des valeurs propres $\mu_n>0$ telles que : $$(\partial_x^2)^{-1}e_n=\mu_ne_n. $$ 
>
>En appliquant $\partial_x^2$ : $$ \partial_x^2 e_n=k_n e_n \quad \mathrm{avec} \quad k_n=\frac1{\mu_n}.$$ 
>
>Ce sont précisément les fonctions propres de notre opérateur différentiel. 
>
>Résolvons :
>$$ -e_n''=k_ne_n \quad \mathrm{avec} \quad  e_n(0)=e_n(L)=0.$$ 
>
>On retrouve :$$ k_n=\left(\frac{n\pi}{L}\right)^2 \quad \mathrm{et\, si}\quad  \Vert e_n \Vert =1 \quad \mathrm{alors} \quad  e_n(x)=\sqrt{\frac2L} \sin\left(\frac{n\pi x}{L}\right). $$

>[!info]- Résumé : toute la chaîne logique
>
>Étape 1 — Définition de l'opérateur 
>$$
>\partial_x^2
>$$
>avec conditions de **Dirichlet**.
>
>Étape 2 — Intégration par parties 
>$$
>\langle f,\partial_x^2 g\rangle=\langle \partial_x^2 f,g\rangle
>$$ 
>Donc $B$ est **symétrique**, et même **auto-adjoint**.
>
>Étape 3 — Construction de l'**inverse** 
>$$
>((\partial_x^2)^{-1}g)(x)=\int_0^LG(x,s)g(s)\,ds.
>$$ 
>Son noyau est continu et de carré intégrable.
>
>Étape 4 — Compacité 
>$$
>(\partial_x^2)^{-1}\text{ est Hilbert-Schmidt}
>$$ 
>Donc $(\partial_x^2)^{-1}$ est **compact**.
>
>Étape 5 — **Théorème spectral** 
>$$
>\mathcal L^2(]0,L[)=\overline{\operatorname{Vect}(e_1,e_2,\ldots)}.
>$$
>

>[!info]- Le lien avec la mécanique quantique
>
>Il y a une analogie très importante avec la mécanique quantique.
>
>L'opérateur :
>$$ 
>\frac{d^2}{dx^2}
>$$ 
>est, à un facteur constant près, l'opérateur **énergie cinétique** :
>$$
>\widehat H=-\frac{\hbar^2}{2m}\frac{d^2}{dx^2}.
>$$ 
>
>Pour une particule dans une boîte quantique infinie de longueur $L$, les conditions aux limites sont exactement les mêmes :
>$$ 
>\psi(0)=\psi(L)=0.
>$$
>
>Les états propres sont donc :
>$$ 
>\psi_n(x)=\sqrt{\frac2L}\sin\left(\frac{n\pi x}{L}\right).
>$$
>Et les énergies :
>$$ 
>E_n=\frac{\hbar^2\pi^2n^2}{2mL^2}.
>$$ 
>
>C'est le même problème spectral que celui des modes propres de la corde de Melde ! La différence physique : pour la corde, les valeurs propres déterminent les fréquences propres de vibration ; pour la particule quantique, elles déterminent les niveaux d'énergie.
>
>Une distinction à garder absolument en tête pour l'agrégation :
>	- Propriété	Ce qu'elle garantit
>	- Symétrie	Valeurs propres réelles (pour les vecteurs propres).
>	- Auto-adjonction	Théorie spectrale complète pour les opérateurs auto-adjoints.
>	- Compacité de l'inverse	Spectre discret, valeurs propres de multiplicité finie, seule accumulation possible à $+\infty$ pour $\frac{d^2}{dx^2}$.
>	- Positivité	Valeurs propres strictement positives ici.
>
>La combinaison de ces propriétés explique mathématiquement pourquoi une corde de longueur finie et fixée possède une suite discrète de modes propres qui constitue une base complète de ses déformations admissibles.

Les fonctions propres forment une **base hilbertienne**.

$$e_n(x)=\sqrt{2/L}\,\sin(k_nx),\qquad k_n=n\pi/L$$
Donc, à chaque instant $t$, **n'importe quelle** solution s'écrit
$$u(t,x)=\sum_{n\ge1}q_n(t)\,e_n(x),\qquad q_n(t)=\int_0^L u(t,x)\,e_n(x)\,dx$$
Ce n'est pas une hypothèse : ce sont les coordonnées de $u$ dans une base.
**L'équation de $q_n$.** On dérive sous l'intégrale, puis on intègre deux fois par parties :
$$q_n''=c^2\int_0^L\partial_x^2u\;e_n=c^2\big[\partial_xu\,e_n-u\,e_n'\big]_0^L+c^2\int_0^Lu\,e_n''$$
Le crochet est nul car $u$ et $e_n$ s'annulent aux bords. Comme $e_n''=-k_n^2e_n$ :
$$q_n''+\omega_n^2q_n=0,\qquad \omega_n=ck_n\qquad\blacksquare$$
**Où est la commutation ?** Soit $P_nu=\langle u,e_n\rangle e_n$. Le calcul ci-dessus montre que $P_n$ commute avec $A=\partial_t^2+c^2B$. Donc $Au=0 \iff A(P_nu)=0$ pour tout $n$.

Ce sont les **conditions aux limites** qui fixent la base. D'ailleurs $\partial_x$ commute formellement avec $\square$, mais il transforme un sinus en cosinus, qui ne vérifie plus $u(0)=0$. Le bon opérateur est $\partial_x^2$.

**Les conditions initiales** ne changent pas la base, elles fixent les coefficients :

>[!info]- 
>
>Sa solution générale pour 
>$$
>q_n''+\omega_n^2q_n=0,\qquad \omega_n=ck_n \geq 0 
>$$
>est :
>$$
>\forall n \in \mathbb N \colon q_n \in \mathrm{Vect}\{ t \mapsto \cos(\omega_n t) ; t \mapsto \sin(\omega_n t) \} \quad \mathrm{soit} \quad  q_n(t)=A_n\cos(\omega_nt)+B_n\sin(\omega_nt) \quad \mathrm{avec} \quad A_n , B_n \in \mathbb C.
>$$
>
>Il reste à déterminer $A_n$ et $B_n$.
>
>**Première condition initiale :** À $t=0$ : $u(0,x)=\sum_nq_n(0)e_n(x)=u_0(x).$ En projetant sur $e_n$, grâce à l'orthonormalité : $q_n(0)=\langle u_0,e_n\rangle.$ Donc : $A_n=\langle u_0,e_n\rangle.$
>
>**Deuxième condition initiale :** On dérive la série temporellement : $\partial_tu(t,x)=\sum_nq_n'(t)e_n(x).$ À \(t=0\) : $u_1(x)=\sum_nq_n'(0)e_n(x).$ En projetant sur $e_n$ : $q_n'(0)=\langle u_1,e_n\rangle.$ Or : $q_n'(t)=-A_n\omega_n\sin(\omega_nt) +B_n\omega_n\cos(\omega_nt).$ Donc : $q_n'(0)=B_n\omega_n.$ Finalement : $B_n=\frac{\langle u_1,e_n\rangle}{\omega_n}.$
>
>On retrouve bien :
>$$
>q_n(t)= \underbrace{\langle u_0,e_n\rangle}_{\text{projection de la position initiale}} \cos(\omega_nt) + \underbrace{\frac{\langle u_1,e_n\rangle}{\omega_n}}_{\text{projection de la vitesse initiale}} \sin(\omega_nt).
>$$
>
>**Exemple concret : on écarte la corde suivant une parabole et on la lâche**
>Prenons : $u_0(x)=h\frac{4x(L-x)}{L^2}$ et : $u_1(x)=0.$ La corde est initialement déformée en parabole, puis lâchée sans vitesse. On calcule : $a_n=\sqrt{\frac{2}{L}} \int_0^L h\frac{4x(L-x)}{L^2} \sin\left(\frac{n\pi x}{L}\right)dx.$ Après calcul : 
>
>$$ 
>a_n= \begin{cases} \displaystyle\frac{8\sqrt{2L}h}{n^3\pi^3} \left(1-(-1)^n\right), & n\geq1. \end{cases}. 
>$$ 
>Ainsi, les modes pairs ne sont pas excités, tandis que les modes impairs le sont. La solution est :
>
>$$ 
>u(t,x)=\sum_{n=1}^{+\infty} a_n\cos\left(\frac{n\pi c}{L}t\right) \sqrt{\frac{2}{L}} \sin\left(\frac{n\pi x}{L}\right). 
>$$

$$q_n(t)=\langle u_0,e_n\rangle\cos\omega_nt+\frac{\langle u_1,e_n\rangle}{\omega_n}\sin\omega_nt$$

### 2. La corde de Melde forcée



Dans l'expérience, un vibreur agite une extrémité : $u(t,0)=a\cos\Omega_0 t$ et $u(t,L)=0$. On se ramène à des bords fixes en posant
$$v=u-a\cos(\Omega_0 t)\,(1-x/L)$$

>[!info]- Pourquoi poser** $v=u-a\cos(\Omega_0 t)(1-x/L)$ ?**
>
>C'est une astuce mathématique essentielle : **on veut transformer des conditions aux limites non homogènes en conditions aux limites homogènes.**
>En effet, en notant $u_x \equiv \partial_x u$ et $u_t \equiv \partial_t u$, notre problème est : 
>$$
>u_{tt}+2\gamma u_t-c^2u_{xx}=0,\quad \mathrm{avec} \quad  u(t,0)=a\cos(\Omega_0 t) \quad \mathrm{et} \quad  u(t,L)=0.
>$$ 
>Or, pour utiliser la base des sinus : 
>$$ 
>e_n(x)=\sqrt{\frac2L}\sin\left(\frac{n\pi x}{L}\right),
>$$ 
>il faut que la fonction développée s'annule aux deux extrémités. On construit donc une fonction auxiliaire :
>$$ 
>w(t,x)=a\cos(\Omega t)\left(1-\frac{x}{L}\right).
>$$ 
>Elle vérifie exactement les conditions aux limites imposées :
>$$ 
>w(t,0)=a\cos(\Omega_0 t) \, (= u(t,0)), \qquad w(t,L)=0 \, (= u(t,L)).
>$$ 
>On définit alors :
>$$ 
>v(t,x)=u(t,x)-w(t,x), \quad \mathrm{vérifiant} \quad v(t,0)=u(t,0)-w(t,0)=0, \quad \mathrm{et} \quad v(t,L)=u(t,L)-w(t,L)=0.
>$$ 
>C'est précisément ce qu'on voulait !
>
>**Pourquoi choisir une fonction affine en $x$ ?**
>Parce que c'est le choix le plus simple : une droite reliant les deux déplacements imposés aux extrémités.
>On aurait pu choisir une autre fonction $w$, à condition qu'elle respecte les mêmes conditions aux limites. Le choix n'est pas unique.


En ajoutant un amortissement $\gamma>0$, puis en projetant comme ci-dessus :
$$q_n''+2\gamma q_n'+\omega_n^2q_n=F_n(t)$$ $$F_n(t)=a\,\frac{\sqrt{2L}}{n\pi}\left(\Omega_0^2\cos\Omega_0 t+2\gamma\Omega_0\sin\Omega_0 t\right)$$
Une EDP forcée devient une suite d'oscillateurs forcés indépendants. (Si le vibreur est parallèle à la corde, c'est la tension qui oscille : l'excitation est alors paramétrique, et ce calcul ne s'applique pas.)

>[!info]- Ajout ammortissement
>
>Il faut distinguer deux choses dans cet exercice :
>1. L'amortissement : il représente les pertes d'énergie de la corde (frottements avec l'air, dissipation interne, etc.).
>2. Le forçage : il représente l'action extérieure du vibreur qui impose une oscillation à l'extrémité de la corde.
>L'équation obtenue est celle d'un oscillateur harmonique amorti et forcé. Mais nous allons surtout comprendre comment on passe de l'EDP à cette équation, car c'est là que se trouve le calcul intéressant.
>1. Pourquoi ajouter un amortissement ?
>Pour une corde idéale, on écrit :$$\partial_t^2u-c^2\partial_x^2u=0.$$ Cette équation suppose que la corde ne perd aucune énergie. Dans une expérience réelle, il existe des phénomènes dissipatifs. On modélise souvent leur effet par un terme proportionnel à la vitesse :
>$$
>\partial_t^2u+2\gamma\partial_tu -c^2\partial_x^2u=0.
>$$ 
>Ici :
>- $\gamma>0$ est le coefficient d'amortissement, en $\mathrm{s}^{-1}$ ;
>- $2\gamma\partial_tu$ représente la dissipation ;
>- le facteur 2 est une convention qui permet d'obtenir directement l'équation usuelle de l'oscillateur amorti.
>
> **Pourquoi ce terme ?** Regardons l'équation mécanique d'un oscillateur :
> $$ 
> m\ddot q+\alpha\dot q+kq=0.
> $$ 
> En divisant par $m$  et en posant  $2\gamma=\frac{\alpha}{m},\,\omega_0^2=\frac{k}{m}.$ On retrouve :
> $$
> \ddot q+2\gamma\dot q+\omega_0^2q=0.
> $$ 
> C'est exactement le modèle que l'on applique à chaque mode de vibration de la corde.
>
>L'amortissement n'est pas indispensable mathématiquement : on peut parfaitement étudier une corde forcée sans lui. Il est introduit pour rendre le modèle plus réaliste et notamment décrire les résonances avec une amplitude stationnaire finie.

>[!info]- D'où vient l'équation vérifiée par $v$ ?
>
>On part de : $u=v+w.$ L'équation initiale est : $u_{tt}+2\gamma u_t-c^2u_{xx}=0.$ En remplaçant $u$ :$v_{tt}+w_{tt} +2\gamma(v_t+w_t) -c^2(v_{xx}+w_{xx})=0.$ On regroupe les termes : 
>$$
>v_{tt}+2\gamma v_t-c^2v_{xx} =-w_{tt}-2\gamma w_t+c^2w_{xx}.
>$$ 
>Calculons les dérivées de $w$. On avait : $w(t,x)=a\cos(\Omega_0 t)\left(1-\frac{x}{L}\right)$: 
>$$ 
>w_t=-a\Omega\sin(\Omega t)\left(1-\frac{x}{L}\right), \quad w_{tt}=-a\Omega^2\cos(\Omega t)\left(1-\frac{x}{L}\right), \quad w_{xx}=0.
>$$ 
>On injecte :
>$$
>-w_{tt}-2\gamma w_t+c^2w_{xx} = a\Omega^2\cos(\Omega_0 t) \left(1-\frac{x}{L}\right) + 2a\gamma\Omega_0\sin(\Omega_0 t) \left(1-\frac{x}{L}\right).
>$$ 
>Finalement :
>$$
>v_{tt}+2\gamma v_t-c^2v_{xx}=a\left(\Omega^2\cos(\Omega t)+2\gamma\Omega\sin(\Omega t)\right)\left(1-\frac{x}{L}\right).
>$$
>C'est notre nouvelle EDP.Remarque importante : le terme en sinus temporel provient précisément de l'amortissement. Si $\gamma=0$, il disparaît.
>
>**Comment obtenir l'équation de chaque mode ?** C'est maintenant qu'on utilise le **théorème spectral**. Puisque $v$ s'annule aux deux extrémités, on peut écrire :
>$$ 
>v(t,x)=\sum_{n=1}^{+\infty}q_n(t)e_n(x), \quad \mathrm{avec} \quad e_n(x)=\sqrt{\frac2L}\sin(k_nx),\qquad k_n=\frac{n\pi}{L}, \quad \mathrm{et} \quad \omega_n=ck_n.
>$$
>On dérive :
>$$
>v_{tt}=\sum_nq_n''(t)e_n(x),\quad v_t=\sum_nq_n'(t)e_n(x),\quad v_{xx}=-\sum_nk_n^2q_n(t)e_n(x).
>$$ 
>On injecte dans l'EDP :
>$$ 
>\sum_n \left(q_n''+2\gamma q_n'+c^2k_n^2q_n\right)e_n(x)= a\left(\Omega^2\cos\Omega t +2\gamma\Omega\sin\Omega t\right) \left(1-\frac{x}{L}\right).
>$$ 
>Or $c^2k_n^2=\omega_n^2$. Pour isoler chaque mode, on projette les deux membres sur $e_n$, c'est-à-dire qu'on multiplie par $e_n(x)$ et qu'on intègre entre 0 et $L$. Grâce à l'orthonormalité :
>$$
>\int_0^L e_n(x)e_m(x)\,dx=\delta_{nm},
>$$
>le membre de gauche devient simplement :
>$$
>q_n''+2\gamma q_n'+\omega_n^2q_n.
>$$ 
>Le membre de droite devient :
>$$ 
>a\left(\Omega^2\cos\Omega t+ 2\gamma\Omega\sin\Omega t\right) \int_0^L\left(1-\frac{x}{L}\right)e_n(x)\,dx.
>$$ 
>Il ne reste qu'une intégrale spatiale à calculer.
>
>**Calcul détaillé de $F_n(t)$**
>On pose :
>$$
>I_n\equiv\int_0^L\left(1-\frac{x}{L}\right)\sqrt{\frac2L}\sin\left(k_n x\right)dx.\quad\mathrm{avec}\quad k_n\equiv\frac{n\pi}{L}.
>$$ 
>On sort la constante et  on sépare l'intégrale :
>$$
>I_n=\sqrt{\frac2L} \left[ \int_0^L\sin(k_nx)\,dx -\frac1L\int_0^Lx\sin(k_nx)\,dx \right].
>$$ 
>Première intégrale :
>$$
>\int_0^L\sin(k_nx)\,dx =\frac{1-\cos(k_nL)}{k_n}.
>$$ 
>Deuxième intégrale, par intégration par parties :
>$$
>\int_0^Lx\sin(k_nx)\,dx =\left[-\frac{x\cos(k_nx)}{k_n}\right]_0^L +\frac1{k_n}\underbrace{\int_0^L\cos(k_nx)\,dx}_{\left [ \frac{\sin(k_nx)}{k_n} \right ]_0^L }=-\frac{L\cos(k_nL)}{k_n} +\frac{\sin(k_nL)}{k_n^2}
>$$ 
>Or  $k_nL=n\pi,$ donc : 
>$$
>\cos(k_nL)=(-1)^n,\qquad \sin(k_nL)=0.
>$$ 
>Ainsi : 
>$$
>I_n =\sqrt{\frac2L} \left [\frac{1-(-1)^n}{k_n} +\frac{(-1)^n}{k_n} \right]=\sqrt{\frac2L}\frac1{k_n}.
>$$ 
>Or  encore ici $k_nL=n\pi,$ et finalement :
>$$
>I_n=\frac{\sqrt{2L}}{n\pi}.
>$$  
>Donc  chaque mode ($n\geq 1$) vérifie : 
>$$
>\forall n\geq1 \colon \qquad q_n''+2\gamma q_n'+\omega_n^2q_n=F_n(t) \quad \mathrm{avec} \quad F_n(t)= a\frac{\sqrt{2L}}{n\pi} \left( \Omega^2\cos(\Omega t) +2\gamma\Omega\sin(\Omega t) \right).
>$$
>
>**Interprétation physique : pourquoi des oscillateurs indépendants ?** On a finalement transformé une EDP en une infinité d'équations :
>$$ 
>\forall n\geq1,\qquad  q_n''+2\gamma q_n'+\omega_n^2q_n=F_n(t).
>$$
>Chaque $q_n(t)$ représente l'amplitude du mode propre $n$. Le vibreur impose une excitation de pulsation $\Omega$, tandis que chaque mode possède sa pulsation propre : $\omega_n=\frac{n\pi c}{L}.$ Il y a donc une possibilité de résonance lorsque :$\Omega\simeq\omega_n.$L'amortissement limite l'amplitude de cette résonance.


**On passe par la forme complexe**

L'extrémité $u(t,0)=a\cos\Omega_0 t$ suit une sinusoïde. "Pour trouver $q_n$ , le plus **simple** est de passer par le monde **complexe**". 

La complexification permet de diagonaliser certaines opérations linéaires qui, dans le monde réel, apparaissent sous forme de couplages.

**C'est précisément la raison pour laquelle on utilise les exponentielles complexes pour résoudre les équations différentielles linéaires à coefficients constants.** On ne change pas le problème physique : on choisit simplement un espace mathématique dans lequel les opérateurs sont plus faciles à manipuler.

C'est-à-dire l'équation différentielle:
$$
q_n''+2\gamma q_n'+\omega_n^2q_n=F_n(t) \quad \text{devient} \quad \ddot{\underline{q}}_n+2\gamma \dot{\underline{q}}_n+\omega_n^2\underline{q}_n=\underline{F}_n(t)\, , 
$$
avec :
$$
\underline{q}_n(t) = \underline{q}_{n,\Omega_0} e^{i \Omega_0 t }\, , \quad \underline{F}_n(t) = \underbrace{\overbrace{a \frac{\sqrt{2L}}{n\pi}}^{F_n^{0}}(\Omega_0^2 - 2 i \gamma \Omega_0 )}_{\underline{F}_{n,\Omega_0}} \, e^{i \Omega_0 t }\, , \quad \text{en retenat que } \quad q_n = \Re(\underline{q}_n)\, , \quad F_n = \Re(\underline{F}_n)
$$
or $\underline{q}_{n,\Omega_0}$ est indépendante du temps, donc $\dot{\underline{q}}_n = i \Omega_0 \underline{q}_n$ et $\ddot{\underline{q}}_n = - \Omega_0^2 \underline{q}_n$ et en passant par les complexe l'équation différentielle dévient une équation algèbrique :
$$
(-\Omega_0^2 + 2i \gamma\Omega_0 +\omega_n^2)\, \underline{q}_n = \underline{F}_n(t)\, , \quad \text{ou encore} \quad \underline{q}_n(t) = \underline{H}_{n,\Omega_0} \underline{F}_n(t) \quad \text{ou encore} \quad \underline{q}_{n,\Omega_0} = \underline{H}_{n,\Omega_0} \underline{F}_{n,\Omega_0} \quad \text{avec} \quad \underline{H}_{n,\Omega_0} = \frac{1}{\omega_n^2 + 2 i \gamma \Omega_0 - \Omega_0^2} = \frac{1/\omega_n^2}{1 +  i \frac{2 \gamma}{\omega_n} \frac{\Omega_0}{\omega_n} -  \left ( \frac{\Omega_0}{\omega_n} \right )^2 },
$$

>[!info]+ Mais pourquoi c'est plus simple de passer par monde complexe ?
>
> Pour répondre à cette question on on vas faire la **transformée de Fourier** de l'équation diférentielle. Mais avant cela on définie la **transformée de Fourier** :
> 
> Le passage au monde complexe n'est pas un changement de problème physique, mais un changement de représentation mathématique. Il permet notamment de transformer les opérations de dérivation, de translation et de dilatation en opérations algébriques particulièrement simples. La transformée de Fourier exploite précisément cette propriété.
>
>>[!info]- Définition (Transformation de Fourier $\mathcal F_{\alpha , \sigma }$)
>>
>>Soit $\sigma > 0$ et $\alpha \in \mathbb{C}^\ast$ et $\beta$ tel que $\sigma = 2 \pi \alpha \beta$. Alors 
>>
>>$$ \forall f \in \mathcal L^1(\mathbb R) \colon \quad \mathcal F[f](x) = \tilde{f}(x) = \alpha \int_{\mathbb R} f(s) e^{-i \sigma x s} ds \quad \text{et} \quad \mathcal F^{-1}[f](x)  = \beta \int_{\mathbb R} f(s) e^{+i \sigma x s} ds$$
>>
>
> Avant de regarder l'aplication de $\mathcal F_{\alpha , \sigma }$ à des fonctions usuelles, puisque que dans le monde réelle les fonctions usuelle mais transformée ( tanslation , symetrie etc ), on regarde ce que fait la transformée de fourier aplisque a une transformation.
>
>>[!info]- Quelque $\mathcal F_{\alpha , \sigma } T$ usuelles 
>> Soit $a \in \mathbb R$ et $\lambda \in \mathbb{R}^\ast$ alors :
>> $$
>>\alpha \int f(s - a)e^{-i \sigma x s}\, ds = \alpha \int f(u) e^{-i \sigma x u}  e^{-i \sigma x a } \, du, \quad \text{donc} \quad  \mathcal F [ x \mapsto f(x -a)](x)  =  e^{-i\sigma a x } \tilde{f} (x).
>>$$
>>$$
>>\alpha \int f(s)e^{i \sigma s a}e^{-i \sigma x s}\, ds = \alpha \int f(s) e^{-i \sigma (x-a) s}  \, ds, \quad \text{donc} \quad  \mathcal F [ x \mapsto e^{i \sigma x a}f(x)](x)  =   \tilde{f} (x-a).
>>$$
>>$$
>>\alpha \int f(s/\lambda )e^{-i \sigma x s}\, ds = \alpha \operatorname{sgn}(\lambda) \lambda \int f(u) e^{-i \sigma \lambda x u}  \, du, \quad \text{donc} \quad  \mathcal F [ x \mapsto f(x/\lambda)](x)  =   \vert \lambda \vert\tilde{f} (\lambda x).
>>$$
>>Attention au changement de borne si $\lambda <0$, en particulier pour $\lambda = 1$
>>$$
>>\mathcal F [ x \mapsto f(-x)](x)  =   \tilde{f} (- x).
>>$$
>>On définie le complexe conjugais $\overline{f}$, alors 
>>$$
>>\overline{\alpha} \alpha \int \overline{f}(s)e^{-i \sigma x s}\, ds = \alpha \overline{ \alpha \int f(s) e^{-i \sigma (-x) s}  \, ds}, \quad \text{donc} \quad \overline{\alpha} \mathcal  F [ \overline{f}](x)  =  \alpha \overline{\tilde{f}} (-x).
>>$$
>>
>> $$ 
>> \begin{array}{rclcrclcrcl} \mathcal F [ x \mapsto f(x -a)](x) & = & e^{-i\sigma a x } \tilde{f} (x) & & \mathcal F [ x \mapsto e^{i \sigma a x}f(x)](x) & = &  \tilde{f} (x-a) \\ \mathcal F [ x \mapsto f(x/\lambda)](x) & = & \vert \lambda \vert  \tilde{f} (\lambda x) & & \mathcal F [ \overline{f}](x) & = &  \frac{\alpha}{\overline{\alpha}} \overline{\tilde{f}}(-x)  & & \mathcal F [x \mapsto f(-x)](x) & = &  \tilde{f}(-x)  \end{array}.
>> $$
>> 
>> On définie les application $(\tau_a f)(x) = f ( x - a )$ , $(m_a f)(x) = e^{i \sigma a x } f(x)$ , $(\operatorname{D}_\lambda f )(x) = f(x/\lambda)$ et $(\Pi f)(x) = f(-x)$ :
>> $$ 
>> \mathcal F \tau_a = m_{-a} \mathcal F, \quad \mathcal F m_a = \tau_{a} \mathcal F, \quad   \mathcal F \operatorname{D}_\lambda = \vert \lambda \vert \operatorname{D}_{1/\lambda}\mathcal F,  \quad  \mathcal F \Pi = \Pi  \mathcal F, \quad \overline{\alpha} \mathcal F \left [ \overline{f} \right ]  =  \alpha \Pi \overline{\mathcal F} [f]. 
>> $$
>> $$
>> \alpha \beta \int f(s)e^{+i \sigma x s}\, ds = \beta \alpha \int f(-u)e^{
>> -i \sigma x s}\, ds, \quad \text{donc} \quad \alpha \mathcal  F^{-1} [ f](x)  =  \beta  \mathcal  F [ x \mapsto f(-x)](x) = \beta  \mathcal  F [ f](-x)
>>$$    
>>Avec l'opérateur $\Pi$ on peut définir  les opérateur partie symétrie $\mathcal S$ et antisymétrie  $\mathcal A$ tel que :
>>$$ 2 \mathcal S = \operatorname{id} + \Pi, \quad 2 \mathcal A = \operatorname{id} - \Pi,$$
>>ces opérateur commutent avec $\mathcal F$ , $\mathcal F^{-1}$ , ... 
>>$$
>>\mathcal F (\operatorname{id} \pm  \Pi) = (\operatorname{id} \pm  \Pi) \mathcal F , \quad \text{donc}\quad \mathcal F \mathcal S = \mathcal S \mathcal F , \quad \text{et }\quad \mathcal F \mathcal A = \mathcal A \mathcal F, 
>>$$
>>donc si $f$ est paire ( respectivement impaire ) alors $\mathcal F[f]$ est paire (respectivement impaire).
>>
>> L'opérateur complex-conjugais $\overline{f}$ est définie tel que les opérateur partie réelle $\Re$ et imaginaire $\Im$ sont :
>> $$ 2 \Re = \operatorname{id} + \overline{\operatorname{id}}, \quad 2 \Im = \operatorname{id} - \overline{\operatorname{id}},$$
>> Donc
>> $$ \overline{\alpha} \mathcal{F} [ f \pm \overline{f}] = \overline{\alpha} \mathcal{F} [ f ] \pm \overline{\alpha} \mathcal{F} [ \overline f ] = \overline{\alpha} \mathcal{F} [ f ] \pm \alpha \Pi \overline{\mathcal{F}} [ f ] \quad \text{donc} \quad 2 \overline{\alpha} \mathcal F \Re = \overline{\alpha} \mathcal F + \alpha \Pi \overline{F} \quad \text{et} \quad  2 \overline{\alpha} \mathcal F \Im = \overline{\alpha} \mathcal F - \alpha \Pi \overline{F}$$
>> On retient :
>> $$ 
>> \alpha \mathcal F^{-1} = \beta \mathcal F \Pi  = \beta \Pi \mathcal F , \quad 2 \overline{\alpha} \mathcal F \Re = \overline{\alpha}  \mathcal F + \alpha \Pi  \overline{\mathcal F} , \quad 2i \overline{\alpha} \mathcal F \Im = \overline{\alpha}  \mathcal F - \alpha \Pi \overline{\mathcal F}  . 
>> $$
>> Restons sur les opérateur partie réelle $\Re$ et partie imaginaire $\Im$. 
>> $$ \overline{\alpha} \Pi  \mathcal F [f \pm \overline{f}] =  \overline{\alpha} \mathcal F [\Pi (f \pm \overline{f})] = \overline{\alpha} \mathcal F [\Pi f] \pm \overline{\alpha} \mathcal F [\Pi \overline f] = \alpha \overline{\mathcal F}[\overline f ] \pm \alpha \overline{\mathcal F}[f ] = \pm \alpha \overline{\mathcal F} [f \pm \overline{f}]$$
>> Soient
>> $$  \overline{\alpha} \Pi \mathcal F  \Re =\overline{\alpha} \mathcal F \Pi \Re =\alpha \overline{ \mathcal F } \Re \quad \text{et} \quad \overline{\alpha} \Pi \mathcal F  \Im = \overline{\alpha} \mathcal F \Pi \Im = - \alpha \overline{ \mathcal F } \Im, $$
>> donc si $\alpha \in \mathbb R$  (et donc $\beta = \sigma/(2\pi \alpha) \in \mathbb R$) alors : $g = \mathcal F[ \Re (f)]$ est **hermitenne** ($g(-x) = \overline{g}(x)$) et $g = \mathcal F[ \Im (f)]$ est **anti-hermitenne** ($g(-x) = -\overline{g}(x)$)
>> 
>> Et la commutation avec $\mathcal F$ ?  En utilisant la ligne juste au dessus ou plus généralement $\alpha \overline{\mathcal F} = \overline \alpha \Pi \mathcal F [\overline{\operatorname{id}}]$ :
>> $$ \alpha ( \mathcal F \pm \overline{\mathcal F } ) = \alpha ( \mathcal F \Re + i \mathcal F \Im ) \pm \alpha ( \overline{\mathcal F} \Re + i \overline{\mathcal F}\Im ) = \alpha ( \mathcal F \Re + i \mathcal F \Im ) \pm \overline \alpha ( \Pi \mathcal F \Re - i \Pi \mathcal F\Im ) = ( \alpha \pm \overline{\alpha} \Pi ) \mathcal F \Re +i ( \alpha \mp \overline{\alpha} \Pi ) \mathcal F \Im.$$
>> On peut démontrer que 
>> $$\beta \overline{\mathcal{F}}^{-1} = \frac{\beta}{\overline \alpha} \overbrace{\overline \alpha \overline{\mathcal{F}}^{-1}}^{\overline{\beta \Pi \mathcal F }} = \frac{\beta}{\overline \alpha} \overline \beta \Pi \overline{\mathcal{F}} = \frac{\beta}{\overline \alpha} \frac{\overline  \beta}{\alpha} \overbrace{\alpha \Pi \mathcal F^{-1}}^{\overline \alpha \mathcal F [\overline{\operatorname{id}}]} =\frac{\beta}{\overline \alpha} \frac{\overline  \beta}{\alpha} \overline \alpha \mathcal F [\overline{\operatorname{id}}] = \frac{\beta}{\overline \alpha} \frac{\overline  \beta}{\alpha} \frac{\overline \beta}{\alpha}  \Pi \overbrace{\beta \Pi \mathcal F [\overline{\operatorname{id}}]}^{\alpha \mathcal F^{-1}[\overline{\operatorname{id}}]} = \frac{\overline  \beta}{\alpha} \Pi \alpha \mathcal F^{-1}[\overline{\operatorname{id}}] = \overline \beta \Pi \mathcal F^{-1}[\overline{\operatorname{id}}]$$
>> Ici on retient 
>> $$
>> \begin{array}{rclcrcl}
>> \alpha ( \mathcal F \pm \overline{\mathcal F } ) &=& ( \alpha \pm \overline{\alpha} \Pi ) \mathcal F \Re +i ( \alpha \mp \overline{\alpha} \Pi ) \mathcal F \Im. && \beta ( \mathcal F \pm \overline{\mathcal F } ) &=& (\alpha \Pi \pm \overline \alpha ) \mathcal F^{-1} \Re +i (\alpha \Pi \mp \overline \alpha ) \mathcal F^{-1} \Im \\
>> \alpha ( \mathcal F^{-1} \pm \overline{\mathcal F }^{-1} ) &=& ( \beta  \Pi  \pm \overline \beta ) \mathcal F \Re + i (\beta  \Pi \pm \overline \beta  ) \mathcal F \Im, && \beta ( \mathcal F^{-1} \pm \overline{\mathcal F }^{-1} ) &=& ( \beta   \pm \overline \beta  \Pi ) \mathcal F^{-1} \Re + i (\beta   \pm \overline \beta  \Pi   ) \mathcal F^{-1} \Im,
>> \end{array}
>> $$
>> $$
>> \begin{array}{c|c} \text{Transformée directe}&\text{Transformée inverse}\\[3pt] \hline \alpha(\mathcal F\pm\overline{\mathcal F}) & \alpha(\mathcal F^{-1}\pm\overline{\mathcal F^{-1}}) \\[5pt] (\alpha I\pm\overline\alpha\Pi)\mathcal F\Re +i(\alpha I\mp\overline\alpha\Pi)\mathcal F\Im & (\beta\Pi\pm\overline\beta I)\mathcal F\Re +i(\beta\Pi\pm\overline\beta I)\mathcal F\Im \\[12pt] \beta(\mathcal F\pm\overline{\mathcal F}) & \beta(\mathcal F^{-1}\pm\overline{\mathcal F^{-1}}) \\[5pt] (\alpha\Pi\pm\overline\alpha I)\mathcal F^{-1}\Re +i(\alpha\Pi\mp\overline\alpha I)\mathcal F^{-1}\Im & (\beta I\pm\overline\beta\Pi)\mathcal F^{-1}\Re +i(\beta I\pm\overline\beta\Pi)\mathcal F^{-1}\Im \end{array}
>> $$
>> Puisque 
>> On retiendra si $f$ est paire ... et si $f$ inpare 
>
>
> En particulier le car de l'opérateur dérivation et multiplication :
>
>>[!info]- Théorème Dualité (dérivation-mutiplication)
>>
>> Soit $q\in \mathbb N$ :
>>i) Si $f \in \mathcal{C}^{q-1}(\mathbb R)$ , $f^{q-1}$ est absolument continue et $f, f^{(1)}, \cdots , f^{(q)} \in \mathcal L^{1}$ alors 
>>$$
>>\mathcal F \left [ f^{(q)}\right ] (x) = ( i \sigma x )^q \tilde{f}(x).
>>$$
>>ii) Si $x \in x^{j} f(x) \in \mathcal L^1$ pour $0\leq j \leq q$ alors 
>>$$
>>\tilde f \in \mathcal C^q \quad \text{et} \quad\partial^q \tilde f = \mathcal F [ x \mapsto (-i \sigma x )^q f(x)]
>>$$
>
>Maintenant on peut voir les transformée usuelles 
>>[!info]- (Transformées usuelles)
>>$$ 
>>\mathcal F \delta = \alpha \mathbf{1}, \quad \mathcal{F} \mathbf{1} = \beta^{-1} \delta , \quad \mathcal F [x \mapsto e^{i \sigma a x}](x)= \beta^{-1}\delta(x - a), \quad \mathcal{F}\left [x \mapsto e^{-a \vert x \vert } \right ](x)=\frac{2\alpha a}{a^2 + \sigma^2 x^2} , \quad \mathcal F [\operatorname{sgn}](x) = - \frac{2i \alpha }{\sigma} \operatorname{PV} \frac{1}x 
>>$$
>> En particulier $\int e^{-iyx}dx = 2 \pi \delta(y)$ et $\delta(ax) = \delta(x)/\vert a \vert$.
>> Bon on aimerais la transformée de fourier de $\exp(ix)$, on va l'écrire comme :
>> $$ 
>> x \mapsto \exp(ix) = \operatorname{D}_{\sigma a} m_a \mathbf{1}(x) \quad \text{et} \quad \mathcal F [\operatorname{D}_{\sigma a} m_a \mathbf{1}] = \vert \sigma a \vert \operatorname{D}_{1/(\sigma a)} \mathcal F[m_a\mathbf 1] = \vert \sigma a \vert \operatorname{D}_{1/(\sigma a)} \tau_a\mathcal F[\mathbf 1] = \frac{\vert \sigma a \vert }{\beta} \operatorname{D}_{1/(\sigma a)} \tau_a \delta = \frac{\vert \sigma a \vert }{\beta} \operatorname{D}_{1/(\sigma a)}\delta_0(\cdot-a)  
>> $$
>> En utilisant la propriété de **Dirac** :
>>$$ 
>>\operatorname{D}_{\lambda}\delta_a =\vert \lambda \vert \delta_{a \lambda }, \quad \operatorname{D}_{1/(\sigma a)}\delta_a = \frac{1}{\vert \sigma a \vert} \delta_{1/\sigma} \quad \text{Il vient :} \quad \mathcal F[ x \mapsto \exp(ix)] =\beta^{-1}\delta_{1/\sigma}.
>>$$
>>Malgrés la litérature personnelement je préfaire garder mes opérateurs 
>>$$ 
>>\operatorname{D}_{1/(\sigma a)}\tau_a \delta = \frac{1}{\vert \sigma a \vert} \tau_{1/\sigma} \delta. \quad \text{Il vient :} \quad \mathcal F[ x \mapsto \exp(ix)] =\beta^{-1} \tau_{1/\sigma} \delta.
>>$$
>>Pour il voir plus claire on peut aussi écrire 
>>$$
>>\operatorname{D}_{\sigma a} m_a \mathbf{1} = \operatorname{D}_{-i}\exp,
>>$$
>>pour écrire que 
>>$$ 
>>\Pi \operatorname{D}_{-i}\exp \, \colon \, x \mapsto \exp(-ix),  \quad \text{et} \quad \mathcal F[ x \mapsto \exp(-ix)] =\beta^{-1} \tau_{-1/\sigma}\delta, \quad \text{avec} \quad \tau_{-1/\sigma} = \Pi \tau_{1/\sigma}
>>$$
>>Pour les cosinus et sinus on utilise la formule d'**Euler**:
>>$$
>>\cos \, + i \sin \, \colon \,  x \mapsto \exp(ix) \quad \text{et} \quad \cos \, - i \sin \, \colon \,  x \mapsto \exp(-ix),
>>$$
>> En somment ou en souttraillant :
>>$$
>>2 \beta \mathcal F[\cos]= (\tau_{1/\sigma}+\tau_{-1/\sigma})\delta \quad \text{et} \quad 2 i \beta \mathcal F[\sin]= (\tau_{1/\sigma}-\tau_{-1/\sigma})\delta.
>>$$
>> 
>>On peut aller plus loin avec 
>>$$
>>2 \overline{\alpha} \beta \mathcal F [\Re ( x \mapsto \exp(ix))] = \overline{\alpha} \beta \mathcal F [ x \mapsto \exp(ix)] + \alpha \beta  \Pi \underline{\mathcal F}[ x \mapsto \exp(ix)] = \overline{\alpha} \beta \beta^{-1} \tau_{1/\sigma} \delta + \alpha \beta \Pi \overline{ \beta^{1} \tau_{1/\sigma} \delta} = \overline{\alpha}\left (\tau_{1/\sigma} + \overline{\alpha}\frac{ \alpha \beta }{\overline{\alpha}\overline{\beta}}\tau_{-1/\sigma} \right ) \delta
>>$$
>>Or $\overline{\alpha}\overline{\beta} = \overline{\alpha\beta} = \alpha\beta$ car $2 \pi \alpha \beta = \gamma \in \mathbb R$ donc 
>>$$
>>2  \beta \mathcal F [\Re ( x \mapsto \exp(ix))] = (\tau_{\Omega_0/\sigma}+\tau_{-\Omega_0/\sigma})\delta, \quad \text{et de même} \quad 2 i \beta  \mathcal F[\Im ( x \mapsto \exp(ix))]= (\tau_{\Omega_0/\sigma}-\tau_{-\Omega_0/\sigma})\delta.
>>$$
>>En utilisant que pout $\lambda \in \mathbb{R}^\ast$, $\mathcal F \operatorname{D}_\lambda = \vert \lambda \vert \operatorname{D}_{1/\lambda}\mathcal F$, soit pour $\Omega_0 > 0$ :
>> $$
>> \operatorname D_{\Omega_0}\tau_a\delta = \Omega_0\tau_{\Omega_0a}\delta \qquad(\Omega_0>0).
>> $$
>>$$
>>2 \beta   \mathcal F[\operatorname{D}_{1/\Omega_0}\cos]= \Omega_0^{-1} \operatorname{D}_{\Omega_0} (\tau_{1/\sigma}+\tau_{-1/\sigma})\delta = (\tau_{\Omega_0/\sigma}+\tau_{-\Omega_0/\sigma})\delta \quad \text{et} \quad 2 i \beta  \mathcal F[\operatorname{D}_{1/\Omega_0}\sin]= \Omega_0^{-1} \operatorname{D}_{\Omega_0} (\tau_{1/\sigma}-\tau_{-1/\sigma})\delta = (\tau_{\Omega_0/\sigma}-\tau_{-\Omega_0/\sigma})\delta.
>>$$
>
>Donc 
>$$
>\beta \mathcal F [ \underline{F}_n] = \underline{F}_{n, \Omega_0} \tau_{\Omega_0/\sigma} \delta \quad \text{et} \quad 2 \beta \mathcal F [ \Re  \underline{F}_n] = \left ( \underline{F}_{n, \Omega_0} \tau_{\Omega_0/\sigma} + \overline{\underline{F}}_{n, \Omega_0} \tau_{-\Omega_0/\sigma} \right ) \delta.
>$$
>Soit 
>$$
>2 \beta \mathcal F [ F_n](x) = F_n^0 \Omega_0 \left \{  ( \Omega_0 - 2 i \gamma ) \delta \left ( x - \frac{\Omega_0}\sigma  \right ) + ( \Omega_0 + 2 i \gamma ) \delta \left ( x + \frac{\Omega_0}\sigma  \right )\right \}.
>$$
>
>
>
>>[!info]- **Pourquoi est-il plus simple de passer par le monde complexe ?**
>>Prenons simplement l'opérateur dérivation.
>>Dans le monde réel :
>>$$
>>\begin{cases} \displaystyle\frac{\mathrm d}{\mathrm dx}\cos x=-\sin x,\\[2mm] \displaystyle\frac{\mathrm d}{\mathrm dx}\sin x=\cos x. \end{cases}
>>$$
>>La dérivation couple donc les deux fonctions. On peut représenter cette opération matriciellement :
>>$$
>>\frac{\mathrm d}{\mathrm dx} \begin{pmatrix} \cos x\\ \sin x \end{pmatrix} = \begin{pmatrix} 0&-1\\ 1&0 \end{pmatrix} \begin{pmatrix} \cos x\\ \sin x \end{pmatrix}.
>>$$
>>Dans le monde complexe, avec **Euler** :
>>$$
>>e^{ix}=\cos x+i\sin x.
>>$$
>>La dérivation devient :
>>$$
>>\frac{\mathrm d}{\mathrm dx}e^{ix} =ie^{ix}.
>>$$
>>La fonction exponentielle complexe est donc une fonction propre de l'opérateur dérivation, associée à la valeur propre $i$.
>>C'est exactement le même phénomène pour la transformée de Fourier :
>>$$
>>\mathcal F[f^{(q)}](\xi) = (i\sigma\xi)^q\widetilde f(\xi).
>>$$
>>L'opérateur dérivation, qui est un opérateur différentiel, devient une simple multiplication par une puissance de $i\sigma\xi$.
>>
>>**L'idée fondamentale**
>>
>>|**Monde réel**|**Monde complexe**|
>>|:---:|:---:|
>>|$\cos,\sin$|$e^{ix}$|
>>|Les opérations couplent les fonctions.|Les opérations deviennent algébriques.|
>
>Et donc 
>$$q_n''+2\gamma q_n'+\omega_n^2q_n=F_n(t) \quad \text{devient} \quad 2 \beta ( - \sigma^2 x^2 + 2 i \gamma \sigma x + \omega_n^2 ) \tilde q_n (x) = 2 \beta \tilde F_n(x) = F_n^0 \, \Omega_0 \left \{  ( \Omega_0 - 2 i \gamma ) \delta \left ( x - \frac{\Omega_0}\sigma  \right ) + ( \Omega_0 + 2 i \gamma ) \delta \left ( x + \frac{\Omega_0}\sigma  \right )\right \}.$$
>Donc 
>$$ \tilde q_n (x) = H_{n}(x) \tilde F_n(x)  \quad \text{avec} \quad H_{n}(x) = H(\sigma x/ \omega_n ) \quad \text{et} \quad \tilde F_n(x) = F_n^0 \, \frac{\Omega_0}{2 \beta} \left \{  ( \Omega_0 - 2 i \gamma ) \delta \left ( x - \frac{\Omega_0}\sigma  \right ) + ( \Omega_0 + 2 i \gamma ) \delta \left ( x + \frac{\Omega_0}\sigma  \right )\right \} \quad \text{avec} \quad  H(x) = \frac{1/\omega_n^2}{1 + 2 i \frac{\gamma}{\omega_n} x - x^2}.$$
>
>
>>[!info]- Propriété (Échange produit/convolution)
>>Pour $f,g\in \mathcal L^1$ :
>>$$\alpha \mathcal F [ f \star g ] = \mathcal F [ f ] \cdot \mathcal F [ g ]$$
>>Pour $f,g\in \mathcal S$ ( ou $f,g\in \mathcal L^2$ avec $\mathcal F [ f ], \mathcal F [ g ]\in \mathcal L^1$ ) :
>>$$\mathcal F [f \cdot g ] = \beta  \mathcal F [ f ] \star \mathcal F [ g ]$$
>>Symétriquement 
>>$$
>>\beta \mathcal F^{-1} [f \star g ] = \mathcal F^{-1}[f]\cdot \mathcal F^{-1}[g],\quad \text{et} \quad \mathcal F^{-1} [ f \cdot g ] = \alpha \mathcal F^{-1} [ f ] \star F^{-1} [ g ]
>>$$
>
>Donc 
>$$q_n = \mathcal F^{-1}[\tilde q_n]  = \mathcal F^{-1}[H_{n}\cdot \tilde F_n] = \alpha F^{-1}[H_{n}] \star F^{-1}[\tilde F_{n}].$$
>Or ici on à $F^{-1}[\tilde F_{n}] = F_n$ mais il faut calculer $F^{-1}[H_{n}]$ et puis convoluer les deux. ce qui peux etre compliquer. On va plutôt calculer directement  $\mathcal F^{-1}[H_{n}\cdot \tilde F_n]$ :
>$$
>\begin{array}{rcl}
>q_n(x) &=& \displaystyle \beta \int F_n^0 \frac{\Omega_0}{2 \beta} \frac{\left \{ ( \Omega_0 - 2 i \gamma ) \delta \left ( s - \frac{\Omega_0}\sigma  \right ) + ( \Omega_0 + 2 i \gamma ) \delta \left ( s + \frac{\Omega_0}\sigma  \right ) \right \}}{\omega_n^2 + 2 i \gamma \sigma s  - \sigma^2 s^2 } e^{+ i \sigma x s } \, ds \\
>& = & \displaystyle F_n^0 \frac{\Omega_0}{2} \left \{ \frac{( \Omega_0 - 2 i \gamma ) e^{-i \Omega_0 x }}{ \omega_n^2 + 2 i \gamma \Omega_0 - \Omega_0^2} + \frac{( \Omega_0 + 2 i \gamma ) e^{+i \Omega_0 x }}{ \omega_n^2 - 2 i \gamma \Omega_0 - \Omega_0^2}\right \}
>\end{array}.
>$$
>On remarque que l'on peut écrire le segond membre comme $z+\overline{z}$ soit comme $2\Re(z)$, soit :
>$$q_n = \Re ( H_n(\Omega_0) \, \underline{F}_n), \quad \text{avec } \quad H_{n}(x) = H(\sigma x/ \omega_n ) \quad \text{et} \quad \underline{F}_n(x) = \underbrace{\overbrace{a \frac{\sqrt{2L}}{n\pi}}^{F_n^{0}}(\Omega_0^2 - 2 i \gamma \Omega_0 )}_{\underline{F}_{n,\Omega_0}} \, e^{i \Omega_0 x}  \quad \text{avec} \quad  H(x) = \frac{1/\omega_n^2}{1 + 2 i \frac{\gamma}{\omega_n} x - x^2}.$$
>
>
>> [!info]- L'operateur $\mathcal L_n$
>> Soit 
>> $$ \mathcal L_n = \frac{d^2}{{dt}^2} + 2n\gamma \frac{d}{{dt}} + \omega_n^2, $$
>> Un operateur à coeercient réelle et  linéaire  sur $\mathcal D^2 (  \mathbb R ,  \mathbb C  )$ , c'est-à-dire pour $\underline{f},\underline{g} \in \mathcal D^2 (  \mathbb R ,  \mathbb C  )$$ et $\underline{a} , \underline{b} \in \mathbb C$ :
>> $$ \mathcal L_n( \underline{a} \underline{f} + \underline{b}\underline{g}) = \underline{a}\mathcal L_n(\underline{f}) + \underline{b}\mathcal L_n(\underline{g})$$
>> Soit $\underline{q}_n, \underline{F}_n \in \mathcal D^2 (  \mathbb R ,  \mathbb C  )$ tel que 
>> $$\mathcal L_n(\underline{q}_n) = \underline{F}_n, $$
>> Or $\mathcal L_n$ est à coéfficient réelle donc $[\mathcal L_n,\Re]=0$ et $[\mathcal L_n,\Im]=0$
>> $$\mathcal L_n(\Re \underline{q}_n) = \Re (\mathcal L_n( \underline{q}_n) ) = \Re (\underline{F}_n), \quad \mathcal L_n(\Im \underline{q}_n) = \Im (\mathcal L_n( \underline{q}_n) ) = \Im (\underline{F}_n).$$
>> On note $\tilde{\mathcal H}_n$ tel que 
>> $$ \tilde{\mathcal H}_n[f](x) = \frac{1}{-(\sigma x)^2 + 2 i \gamma \sigma x + \omega_n^2} f(x).$$
>> Alors 
>> $$ \mathcal F \mathcal L_n = \tilde{\mathcal H}_n^{-1} \mathcal F $$
>> Donc 
>> $$ \mathcal F^{-1} \tilde{\mathcal H}_n \mathcal F \mathcal L_n = \operatorname{id}, \quad \text{donc} \quad \mathcal L_n^{-1} = \mathcal F^{-1} \tilde{\mathcal H}_n \mathcal F$$
>> $\mathcal L_n$ est à coéfficient réelle donc 
>> $$ \mathcal L_n C = C \mathcal L_n$$
>> Donc 
>> $$ 2 \mathcal L_n \Re = \mathcal L_n + \mathcal L_n C = \mathcal L_n + C \mathcal L_n  = 2 \Re \mathcal L_n, \quad \text{et} \quad 2 \mathcal L_n \Im = \mathcal L_n - \mathcal L_n C = \mathcal L_n - C \mathcal L_n  = 2 \Im \mathcal L_n$$
>> De plus prenont $g$ tel que $g = L_n[f]$ alors 
>> $$ L_n[C f] = C L_n[f]  = C g \quad \text{et} \quad  L_n^{-1}[C g] = C f $$
>> or $f = L_n^{-1}[g]$ donc 
>> $$ L_n^{-1}C = C L_n^{-1}$$
>> ceci est possible car $\tilde{\mathcal H}_n$ est hermitien.
>> Donc 
>> $$ \Re L_n = L_n \Re , \quad \Im L_n = L_n \Im , \quad \Re L_n^{-1} = L_n^{-1} \Re , \quad \Im L_n^{-1} = L_n^{-1} \Im $$
>> Interpretation : l'opérateur différentielle et son inverse agissent indépendament sur les parties réelles et imaginaire. Ils ne semélangent pas ces deux composantes dans le domaine temporel, même si leur répresentation fréquancielle posède un partie imaginaire non nulle.
>> 
>>On cherche les fonction propres de $L_n$:
>>$$L_n f = \lambda f $$
>>soit 
>>$$ f'' + 2 \gamma f' + (\omega_n^2 - \lambda) f = 0$$
>>avec l'équation caractéristique 
>>$$ r^2 + 2 \gamma r + (\omega_n^2 - \lambda ) = 0$$
>>et le discriminant 
>>$$ \Delta = 4 \gamma^2 - 4 ( \omega_n^2 - \lambda) = 4\gamma^2 \left (  1 - \frac{\omega_n^2}{ \gamma^2} + \frac{lambda}{\gamma^2} \right ) $$
>>Sin on cheche $f$ réelle :
>>Si $\Delta > 0$. alors 
>>$$ r_\pm = - \gamma \left ( 1 \mp \sqrt{ 1 - \frac{\omega_n^2}{ \gamma^2} + \frac{lambda}{\gamma^2} } \right ) , \quad h(t) = C_- e^{r_- t } + C_+ e^{r_+ t } , \quad C_\pm \in \mathbb R $$
>>Si $\Delta = 0$ soit $\lambda= \gamma^2 - \omega_n^2$ alors 
>>$$ r_0 = - \gamma , \quad h(t) = (C_1 + C_2 t)e^{-\gamma t}, \quad C_1, C_2 \in \mathbb R $$
>>Si $\Delta < 0$ alors 
>>$$ r_\pm = - \gamma \left ( 1 \mp i \sqrt{ \frac{\omega_n^2}{ \gamma^2} - \frac{lambda}{\gamma^2} - 1  } \right ) = - \gamma \mp i \omega , \quad \text{avec} \quad \omega = \gamma \sqrt{ \frac{\omega_n^2}{ \gamma^2} - \frac{lambda}{\gamma^2} - 1  }, \quad h(t) = e^{-\gamma t} \left (  C_1 \cos \omega t + C_2 \sin \omega t\right )  =  e^{-\gamma t} \left (   \left ( \frac{C_1 - i C_2}{2}  \right ) e{i\omega t } +  \left ( \frac{C_1 + i C_2}{2}  \right ) e{-i\omega t } \right ), \quad C_1 , C_2 \in \mathbb R  $$
>>Si on prend $\lambda = 0$, alors on a l'est pas des solutions de l'équation homogène $L_n f = 0$. Pour avoir l'ensemble des solutions de l'équation $L_n f = F_n$ il faus juste translater l'espace vertorielle  des solution de l'equation homogène par solution particulier. On en a déja une sulition particulier est $f_p = \Re(H_n(\Omega_0)F_n)$







On voit directement que $\underline{H}_n(\Omega_0)$ est un filtre passe-bas, c'est-à-dire qu'il garde les mondes ($\omega_n$) proche de la fréquence d'oscillation de l'extrèmité de la corde ($\Omega_0$). Pour avoir $q_n$ on repasse dans le monde réelle ($q_n(t) = \Re(\underline{q}_n(t))$) :
$$
q_n(t)  = \Re\left({H}_n(\Omega_0) \underline{F}_n(t)\right).
$$

>[!info]- $\arg(z)$ 
>Pour $z=a+ib\neq 0$, on peut définir un argument principal $\varphi\in]-\pi,\pi]$ par :
>
>$$
>\arg(z)= \begin{cases} \arctan\left(\dfrac ba\right) & \text{si }a>0,\\[8pt] \arctan\left(\dfrac ba\right)+\pi & \text{si }a<0,\ b\geq 0,\\[8pt]\arctan\left(\dfrac ba\right)-\pi & \text{si }a<0,\ b<0,\\[8pt] \dfrac{\pi}{2} & \text{si }a=0,\ b>0,\\[6pt] -\dfrac{\pi}{2} & \text{si }a=0,\ b<0. \end{cases} =  \begin{cases} \arctan\left(\dfrac ba\right) & a>0,\\[8pt] \arctan\left(\dfrac ba\right)+\pi\,\operatorname{sgn}(b) & a<0,\ b\neq 0,\\[8pt] \pi & a<0,\ b=0,\\[6pt] \dfrac{\pi}{2}\operatorname{sgn}(b) & a=0,\ b\neq 0. \end{cases}
>$$



0n peut écrire 
$$
\underline{H}_{n,\Omega_0} =  \vert \underline{H}_{n,\Omega_0} \vert  e^{ \left ( i \arg\underline{H}_{n,\Omega_0} \right ) } \quad \text{avec} \quad  \vert \underline{H}_{n,\Omega_0} \vert = \frac{1}{\sqrt{ \left(\omega_n^2 - \Omega_0^2 \right)^2 + 4 \gamma^2 \Omega_0^2 }} \quad \text{et } \quad \arg\underline{H}_{n,\Omega_0}= -\begin{cases} \arctan\left(\frac{2\gamma \Omega_0}{\omega_n^2 - \Omega_0^2}\right) & \text{si }\omega_n^2 - \Omega_0^2>0,\\[8pt] \arctan\left(\frac{2\gamma \Omega_0}{\omega_n^2 - \Omega_0^2}\right)+ \pi \operatorname{sgn}(2\gamma \Omega_0) & \text{si }\omega_n^2 - \Omega_0^2<0,\ 2\gamma \Omega_0\neq 0,\\[8pt] \pi  & \text{si }\omega_n^2 - \Omega_0^2<0,\ 2\gamma \Omega_0=0,\\[8pt] \dfrac{\pi}{2}\operatorname{sgn}(2\gamma \Omega_0) & \text{si }\omega_n^2 - \Omega_0^2=0,\ 2\gamma \Omega_0\neq 0.\end{cases}, 
$$
sans oublier que ($\Omega_0, \gamma \geq 0$). Et on peut écrire que :

$$
\underline{F}_{n,\Omega_0} = \vert \underline{F}_{n,\Omega_0} \vert  e^{ \left ( i \arg\underline{F}_{n,\Omega_0}  \right ) } \quad \text{avec} \quad  \vert \underline{F}_{n,\Omega_0}  \vert = a\frac{\sqrt{2L}}{n\pi}\sqrt{\Omega_0^2 + 4 \gamma^2  } \quad \text{et} \quad  \arg\underline{F}_{n,\Omega_0}= - \operatorname{sgn}(n) \begin{cases} \arctan\left(\frac{2\gamma}{\Omega_0}\right) & \text{si }\Omega_0>0,\\[8pt] \arctan\left(\frac{2\gamma}{\Omega_0}\right)+ \pi \operatorname{sgn}(\gamma) & \text{si }\Omega_0<0,\ \gamma\neq 0,\\[8pt] \pi  & \text{si } \Omega_0<0,\ \gamma =0,\\[8pt] \dfrac{\pi}{2}\operatorname{sgn}(\gamma) & \text{si }\Omega_0=0,\ \gamma\neq 0.\end{cases}, 
$$
sans oublier que ($n>0$). On a :
$$
\underline{H}_n(\Omega_0) \underline{F}_n(t) =  \underline{q}_{n, \Omega_0} e^{i \Omega_0t }, \quad \text{avec} \quad \underline{q}_{n, \Omega_0} = a\frac{\sqrt{2L}}{n\pi}\sqrt{\frac{\Omega_0^2+4\gamma^2}{\left(\omega_n^2 - \Omega_0^2 \right)^2 + 4 \gamma^2 \Omega_0^2}} e^{i \left (  \arg\underline{H}_{n,\Omega_0} + \arg\underline{F}_{n,\Omega_0}  \right )}.
$$
Et on a finalement dans le monde réel :
$$
q_n(t) = a\frac{\sqrt{2L}}{n\pi} \sqrt{\frac{\Omega_0^2+4\gamma^2}{\left(\omega_n^2 - \Omega_0^2 \right)^2 + 4 \gamma^2 \Omega_0^2}} \cos \left ( \Omega_0 t + \arg\underline{H}_{n,\Omega_0} + \arg\underline{F}_{n,\Omega_0}    \right )
$$

On peut aussi écrire 
$$\underline{H}_n(\Omega_0) =  \Re(\underline{H}_n(\Omega_0)) + i \Im(\underline{H}_n(\Omega_0)), \quad \text{avec} \quad  \Re(\underline{H}_n(\Omega_0)) =  \frac{ \omega_n^2 - \Omega_0^2}{ (\omega_n^2 - \Omega_0^2)^2 +4 \gamma^2 \Omega_0^2}  \quad \text{et} \quad  \Im(\underline{H}_n(\Omega_0)) =  \frac{ -2 \gamma \Omega_0 }{ (\omega_n^2 - \Omega_0^2)^2 +4 \gamma^2 \Omega_0^2}. $$
Et 
$$ \underline{F}_n =  \Re(\underline{F}_n) + i \Im(\underline{F}_n(t))  , \quad \text{avec} \quad \Re(\underline{F}_n)(t) = a\,\frac{\sqrt{2L}}{n\pi}\left(\Omega_0^2\cos\Omega_0 t+2\gamma\Omega_0\sin\Omega_0 t\right) \quad \text{et} \quad \Im(\underline{F}_n)(t) = a\,\frac{\sqrt{2L}}{n\pi}\left(\Omega_0^2\sin\Omega_0 t-2\gamma\Omega_0\cos\Omega_0 t\right)$$
Et 

$$\underline q_n = \underline{H}_n(\Omega_0)\underline{F}_n = \underbrace{\Re(\underline{H}_n(\Omega_0))\Re(\underline{F}_n) - \Im(\underline{H}_n(\Omega_0))\Im(\underline{F}_n)}_{\Re(\underline{q}_n)} + i \underbrace{\left ( \Re(\underline{H}_n(\Omega_0)) \Im(\underline{F}_n) +  \Im(\underline{H}_n(\Omega_0)) \Re(\underline{F}_n)  \right)}_{\Im(\underline{q}_n)} \quad  $$
On retrouve la méthode complexe. Elle donne le **régime permanent** ; la solution complète ajoute le régime libre, fixé par les conditions initiales et amorti en $e^{-\gamma t}$.

Pour chaque mode, l'amplitude est proportionnelle à

$$\frac{1}{\sqrt{(\omega_n^2-\Omega_0^2)^2+4\gamma^2\Omega_0^2}}$$

Quand $\Omega_0\approx\omega_n$ (et $\gamma$ petit), le mode $n$ domine : on voit $n$ fuseaux.

La solution totale est reconstruite par :

$$u(t,x)= \underbrace{a\cos(\Omega_0 t)(1-x/L)}_{\text{mouvement imposé aux bords}} + \underbrace{\sum_{n=1}^{\infty}q_n(t)e_n(x)}_{\text{déformation à bords fixes}}.$$

C'est une décomposition particulièrement intéressante : le mouvement de la corde est séparé en une partie imposée par le vibreur et une partie développée sur les modes propres.

**À retenir :** la transformation \(u\mapsto v\) ne sert pas à séparer les variables temporelle et spatiale. Elle sert à homogénéiser les conditions aux limites. C'est ensuite le théorème spectral qui permet de découpler l'EDP en oscillateurs indépendants

### Pourquoi passer dans les complexes ?

Prenons $Px=x''+2\gamma x'+\omega_0^2x=F_0\cos\Omega t$.

- **Vecteur propre.** $\partial_t e^{i\Omega t}=i\Omega\, e^{i\Omega t}$, donc $P$ agit sur l'exponentielle par une simple multiplication. Le cosinus n'est pas vecteur propre de $\partial_t$.
- **Retour au réel.** $P$ est linéaire à coefficients réels, donc $P(\mathrm{Re}\,z)=\mathrm{Re}(Pz)$. Si $Pz=F_0e^{i\Omega t}$, alors $x=\mathrm{Re}\,z$ résout le problème réel.

### 4. Avec la transformée de Fourier

Avec $\hat x(\omega)=\int x(t)e^{-i\omega t}dt$, une intégration par parties donne $\widehat{x'}=i\omega\,\hat x$. L'équation différentielle devient algébrique :

$$\hat x(\omega)=H(\omega)\,\hat F(\omega),\qquad H(\omega)=\frac{1}{\omega_0^2-\omega^2+2i\gamma\omega}$$

Pour $F=F_0\cos\Omega t$, au sens des distributions, $\hat F=\pi F_0\,[\delta(\omega-\Omega)+\delta(\omega+\Omega)]$. Comme $H(-\Omega)=\overline{H(\Omega)}$, la transformée inverse donne

$$x(t)=\mathrm{Re}\big[H(\Omega)\,F_0\,e^{i\Omega t}\big]$$

On retrouve la méthode complexe. Elle donne le **régime permanent** ; la solution complète ajoute le régime libre, fixé par les conditions initiales et amorti en $e^{-\gamma t}$.

Pour chaque mode, l'amplitude est proportionnelle à

$$\frac{1}{\sqrt{(\omega_n^2-\Omega^2)^2+4\gamma^2\Omega^2}}$$

Quand $\Omega\approx\omega_n$ (et $\gamma$ petit), le mode $n$ domine : on voit $n$ fuseaux.

### 5. Et sans bords ?

Sur tout l'espace, une transformée de Fourier en $(t,\vec x)$ change $\square u=0$ en

$$\left(|\vec k|^2-\omega^2/c^2\right)\hat u=0$$

Donc $\hat u$ est portée par le cône $\omega=\pm c|\vec k|$ : la solution est une **superposition continue d'ondes planes**. La somme discrète de la corde devient une intégrale.

On cherche des solutions séparées **pour construire la base** dans laquelle on décomposera ensuite la solution. Cela marche quand ces quatre conditions sont réunies.

1. **L'équation est linéaire**, pour pouvoir additionner les solutions.
2. **L'opérateur se sépare** : $A_t u+B_x u=0$, où $A_t$ n'agit que sur $t$ et $B_x$ que sur $x$ (éventuellement après multiplication ou division par une fonction).
3. **Le domaine est un produit**, par exemple $t>0$ et $0<x<L$. Pour un disque, c'est le cas en coordonnées polaires $(r,\theta)$, pas en cartésiennes.
4. **Les conditions aux limites sont homogènes** et portent séparément sur chaque variable : $u=0$ en $x=0$ et $x=L$.

Il faut ensuite que les fonctions propres de $B_x$ forment une **base**. C'est garanti dans le cas classique de Sturm-Liouville : opérateur auto-adjoint sur un intervalle borné, avec des coefficients réguliers et des conditions convenables.

|Situation|Séparable ?|Que faire|
|---|---|---|
|Corde fixée, homogène|Oui|$u=\sum q_n(t)e_n(x)$|
|Masse linéique $\mu(x)$ : $\mu(x)\,\partial_t^2u=T\,\partial_x^2u$|Oui|Résoudre $-Te''=\omega^2\mu(x)e$ ; les $e_n$ ne sont plus des sinus|
|Force $F(t,x)$|Pas la solution en général|Garder les $e_n$ du problème sans force et projeter $F$|
|Extrémité agitée|Pas directement|Soustraire un relèvement, puis projeter|
|Vitesse $c(t,x)$ dépendant des deux variables|En général non|Autre méthode, souvent numérique|
|Droite infinie|Oui, mais spectre continu|Transformée de Fourier|

**En pratique** : on écrit d'abord le problème sans force avec des bords nuls, on y pose $u=g(t)f(x)$ pour trouver les $f_n$, puis on écrit la solution du problème complet sous la forme $\sum q_n(t)f_n(x)$.

