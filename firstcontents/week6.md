# Week 6: Algorithms II – QFT & Phase Estimation

## Lecture: QFT Building Blocks

**Duration:** 45 minutes

### Objectives
- Learn the quantum Fourier transform and its circuit implementation.
- Understand controlled rotation gates used in QFT.
- See how QFT is used in phase estimation algorithms.

### Agenda
1. **(0–15 min)** Define the QFT on n qubits; show matrix form and simple two‑qubit circuit with H and controlled‑R_k.
2. **(15–25 min)** Controlled rotation gates R_k and their effect on basis states.
3. **(25–35 min)** Inverse QFT and its role in phase estimation; discuss measurement interpretation.
4. **(35–45 min)** Demonstrate small QFT in Qiskit and apply it to basis and phase states; show how phase bits appear.

### Definitions
- **QFT:** unitary performing discrete Fourier transform on amplitudes.
- **Phase estimation:** uses QFT to estimate eigenphase of a unitary.

> **References:** Nielsen & Chuang [7], QFT lecture notes

## Lab 6: QFT Implementation

### Tasks
1. Notebook `W06_qft_pe.ipynb`.
2. Write a function that builds an n‑qubit QFT circuit and its inverse.
3. Test the circuit on basis states |0…0⟩, |0…1⟩, etc., and display output statevector.
4. Implement a simple phase estimation using 3 counting qubits and one target qubit with unitary = phase shift RZ(2π·θ); choose a known θ and verify estimation.

### Submission
- Notebook with code, results, and a brief reflection on scaling.

*End of Week 6 materials.*