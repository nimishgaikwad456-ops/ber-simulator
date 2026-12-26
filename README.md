# Digital Modulation BER Simulator

## Project Overview
A Python simulation of the Bit Error Rate (BER) of BPSK, QPSK and 16QAM over an AWGN channel, compared with theory.

## Objectives
- Simulate digital modulation and demodulation.
- Measure BER at different Eb/N0 values.
- Compare simulated results with theoretical curves.

## Tools
Python, NumPy, Matplotlib



- Simulated points closely match theory.
- BPSK and QPSK have the same BER per bit.
- 16QAM needs about 4 dB more Eb/N0, but carries more bits per symbol.

## How to Run
    pip install numpy matplotlib
    python ber.py

## Future Scope
Add Rayleigh fading, higher-order QAM and error-correcting codes.

## Author
Nimish Gaikwad, 

Electronics and Telecommunication Engineering
