# Week 13: NISQ Era & VQAs (Advanced)

## Lecture: Hybrid Quantum-Classical Algorithms

**Duration:** 45 minutes

### Objectives
- Deepen understanding of variational quantum eigensolver (VQE) and QAOA.
- Discuss hardware-aware ansätze and cost-evaluation on simulators vs devices.
- Explore real-world applications (chemistry, optimization).

### Agenda
1. **(0–10 min)** Recap Week 7 ansatz concept; introduce VQE and QAOA formally.
2. **(10–20 min)** VQE workflow: choose Hamiltonian, encodings (Jordan-Wigner), ansatz, optimizer.
3. **(20–30 min)** QAOA: construct problem Hamiltonian for MaxCut or MIS; explain mixing and phase operators.
4. **(30–40 min)** Hardware considerations: gate counts, noise considerations, classical optimizer choice.
5. **(40–45 min)** Survey of recent NISQ-era experiments (e.g., H₂ VQE on hardware); open problems and benchmarking techniques.

### Definitions
- **VQE:** variational algorithm for estimating ground-state energy of a Hamiltonian.
- **QAOA:** quantum algorithm for combinatorial optimization via alternating operators.

> **References:** Farhi et al., Peruzzo et al., Qiskit Nature tutorials

## Lab 13: VQE/QAOA Mini‑Project

### Tasks
1. Notebook `W13_vqe_qaoa.ipynb`.
2. Choose either:
   - **Chemistry path:** Use Qiskit Nature to build H₂ Hamiltonian in minimal basis and run VQE with a hardware-efficient ansatz.
   - **Optimization path:** Formulate MaxCut on a small graph (4–5 nodes) and implement one layer of QAOA; measure cost function.
3. Run experiments on simulator; if hardware is available, try one experiment on real device and record results.
4. Plot convergence of energy (VQE) or cost (QAOA) vs iteration.
5. Write a short reflection comparing theoretical expectations to observed behaviour and noise effects.

### Submission
- Notebook with code, results, plots, and commentary.

*End of Week 13 materials.*