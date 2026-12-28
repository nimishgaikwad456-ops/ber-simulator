<!-- readme-templates:project -->
<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/liftoff-hero-dark.svg">
  <img alt="ber-simulator. A rocket launch drawn like a long-exposure photograph, its trail curving over water. First command: git clone https://github.com/nimishgaikwad456-ops/ber-simulator.git" src="./assets/liftoff-hero-light.svg" width="100%">
</picture>
</p>

<p align="center"><b>ber-simulator</b></p>

```bash
git clone https://github.com/nimishgaikwad456-ops/ber-simulator.git
```

<p align="center"><a href="#project-overview">Project overview</a> · <a href="#installation">Installation</a> · <a href="#technologies-used">Technologies used</a> · <a href="#project-structure">Project structure</a></p>

## Project overview

A Python simulation of the Bit Error Rate (BER) of BPSK, QPSK and 16QAM over an AWGN channel, compared with theory.

## Installation

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/liftoff-plan-dark.svg">
  <img alt="The flight plan for installing: Clone (Get the code)." src="./assets/liftoff-plan-light.svg" width="100%">
</picture>
</p>

```bash
git clone https://github.com/nimishgaikwad456-ops/ber-simulator.git
cd ber-simulator
```

## Technologies used

Python, NumPy, Matplotlib



- Simulated points closely match theory.
- BPSK and QPSK have the same BER per bit.
- 16QAM needs about 4 dB more Eb/N0, but carries more bits per symbol.

## Project structure

```text
ber-simulator/
├── ber figure 2.png
├── ber figure.png
├── ber.py
└── README.md
```

## Objectives

- Simulate digital modulation and demodulation.
- Measure BER at different Eb/N0 values.
- Compare simulated results with theoretical curves.

## How to Run

    pip install numpy matplotlib
    python ber.py

## Future Scope

Add Rayleigh fading, higher-order QAM and error-correcting codes.

## Author

Nimish Gaikwad, 

Electronics and Telecommunication Engineering

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/liftoff-orbit-dark.svg">
  <img alt="Now go build something." src="./assets/liftoff-orbit-light.svg" width="100%">
</picture>
</p>
