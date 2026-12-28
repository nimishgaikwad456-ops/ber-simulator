<!-- readme-templates:project -->
<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/block-party-hero-dark.svg">
  <img alt="ber-simulator. The name is built from bricks beside a blocky street concert, with a host on stage, an equaliser wall and a jumping crowd. 0 stars, 0 forks." src="./assets/block-party-hero-light.svg" width="100%">
</picture>
</p>

<p align="center"><b>ber-simulator</b></p>

<p align="center"><a href="#project-overview">Project overview</a> · <a href="#installation">Installation</a> · <a href="#technologies-used">Technologies used</a> · <a href="#project-structure">Project structure</a> · <a href="#contributing">Contributing</a></p>

## Project overview

A Python simulation of the Bit Error Rate (BER) of BPSK, QPSK and 16QAM over an AWGN channel, compared with theory.

## Installation

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/block-party-install-dark.svg">
  <img alt="The install steps as an obstacle course: Clone (Get the code)." src="./assets/block-party-install-light.svg" width="100%">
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

## Contributing

1. Fork the repository.
2. Create a branch for your change.
3. Commit and push it.
4. Open a pull request that says what changed and why.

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
  <source media="(prefers-color-scheme: dark)" srcset="./assets/block-party-encore-dark.svg">
  <img alt="The whole crowd waving goodbye. Badge unlocked: You stayed for the encore." src="./assets/block-party-encore-light.svg" width="100%">
</picture>
</p>
