"""FFT récursive de Cooley-Tukey (N puissance de 2), comparée à NumPy."""
import numpy as np

def fft(x):
    N = len(x)
    if N == 1:
        return np.asarray(x, complex)
    E, O = fft(x[0::2]), fft(x[1::2])
    wO = np.exp(-2j * np.pi * np.arange(N // 2) / N) * O
    return np.concatenate([E + wO, E - wO])

if __name__ == "__main__":
    t = np.arange(1024) / 1024
    x = np.sin(2*np.pi*50*t) + 0.5*np.sin(2*np.pi*120*t)
    X = fft(x)
    assert np.allclose(X, np.fft.fft(x))
    print("pics (Hz):", np.sort(np.argsort(np.abs(X[:512]))[-2:]))
