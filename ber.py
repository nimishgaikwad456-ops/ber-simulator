import numpy as np
import matplotlib.pyplot as plt
from math import erfc, sqrt

rng = np.random.default_rng(0)
N = 1_000_000                       # bits per point
snr_db = np.arange(0, 13)           # Eb/N0 in dB

def noise(n, sigma):
    return sigma * rng.standard_normal(n)

def bpsk(ebn0):
    b = rng.integers(0, 2, N)
    r = (2*b - 1) + noise(N, sqrt(1/(2*ebn0)))
    return np.mean((r > 0) != b)

def qpsk(ebn0):                     # I and Q each carry one bit
    return (bpsk(ebn0) + bpsk(ebn0)) / 2

def qam16(ebn0):                    # Gray coded, 2 bits per axis
    b0, b1 = rng.integers(0, 2, (2, N//2))
    s = (2*b0 - 1) * (3 - 2*b1)     # levels -3, -1, +1, +3
    r = s + noise(N//2, sqrt(1.25/ebn0))
    return (np.mean((r > 0) != b0) + np.mean((np.abs(r) < 2) != b1)) / 2

schemes = [
    ("BPSK",  bpsk,  lambda g: 0.5*erfc(sqrt(g)),          "o"),
    ("QPSK",  qpsk,  lambda g: 0.5*erfc(sqrt(g)),          "x"),
    ("16QAM", qam16, lambda g: 0.375*erfc(sqrt(0.4*g)),    "s"),
]

linear = 10**(snr_db/10)
for name, simulate, theory, mark in schemes:
    sim = [simulate(g) for g in linear]
    line, = plt.semilogy(snr_db, [theory(g) for g in linear], label=f"{name} theory")
    plt.semilogy(snr_db, sim, mark, color=line.get_color(), label=f"{name} simulated")

plt.ylim(1e-6, 1)
plt.xlabel("Eb/N0 (dB)"); plt.ylabel("Bit Error Rate")
plt.title("BER of BPSK, QPSK and 16QAM over AWGN")
plt.grid(True, which="both"); plt.legend()
plt.savefig("ber_all.png", dpi=150)
plt.show()