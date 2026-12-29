$X_k=\sum_{n=0}^{N-1}x_ne^{-2\pi ikn/N}$, inverse $x_n=\frac1N\sum_kX_ke^{2\pi ikn/N}$ (convention NumPy).
## Cooley–Tukey ($N$ pair)
Avec $E$, $O$ les TFD des indices pairs et impairs et $w=e^{-2\pi ik/N}$ : $X_k=E_k+wO_k$, $X_{k+N/2}=E_k-wO_k$. D'où $T(N)=2T(N/2)+O(N)=O(N\log N)$.
## Échantillonnage
**Shannon** : un signal à spectre nul hors de $]-B,B[$ est déterminé par ses échantillons à la fréquence $f_e\ge2B$. Sinon : repliement.
## Liens
[[Python — Atlas scientifique]] · [[Spectroscopie infrarouge FTIR]]
