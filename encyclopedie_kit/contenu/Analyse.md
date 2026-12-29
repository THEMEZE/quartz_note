## Limite, dérivée, différentielle
$f:U\subset\mathbb R^n\to\mathbb R^m$ est **différentiable** en $a$ s'il existe $Df_a$ linéaire avec $f(a+h)=f(a)+Df_a h+o(\|h\|)$.
>[!tip]+ Accroissements finis. Si $f$ est dérivable sur $]a,b[$, continue sur $[a,b]$ : $\exists c,\ f(b)-f(a)=f'(c)(b-a)$.
>*Démonstration.* Rolle appliqué à $g(x)=f(x)-f(a)-\frac{f(b)-f(a)}{b-a}(x-a)$. $\square$
## Intégrale
$\int_a^bf'=f(b)-f(a)$ pour $f$ de classe $C^1$. **Convergence dominée** (Lebesgue) : $f_n\to f$ p.p. et $|f_n|\le g\in L^1$ impliquent $\int f_n\to\int f$.
## Taylor avec reste intégral
$f(x)=\sum_{k\le n}\frac{f^{(k)}(a)}{k!}(x-a)^k+\int_a^x\frac{(x-t)^n}{n!}f^{(n+1)}(t)\,dt$.
## Liens
[[Équations différentielles]] · [[Calcul des variations]] · [[Topologie]]
