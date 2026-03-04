# Week 4: Circuit Identities & Noise Basics

## Lecture: Depth, Decomposition & Noise

**Duration:** 45 minutes

### Objectives
- Understand why shallow circuits are preferred on NISQ devices.
- Learn basic circuit identities and how to decompose gates into a native basis.
- Introduce common noise channels and their physical origins.

### Agenda
1. **(0–10 min)** Define circuit depth and size; examples of equivalent circuits with different depths.
2. **(10–20 min)** Gate decomposition: e.g., arbitrary single‑qubit rotations into RX/RZ, CNOT patterns.
3. **(20–30 min)** Transpilation concept: mapping logical gates to backend basis.
4. **(30–40 min)** Noise basics: depolarizing, dephasing, amplitude‑damping; how they affect states.
5. **(40–45 min)** Quick demo: show transpile command and simple noise simulation.

### Definitions
- **Transpilation:** rewriting a circuit in terms of backend-native gates.
- **Depolarizing channel:** with probability p replace state by maximally mixed.
- **Dephasing:** random phase kicks along Z axis.

> **References:** Nielsen & Chuang [7], Qiskit documentation

## Lab 4: Transpile & Noise

### Tasks
1. Notebook `W04_identities_noise.ipynb`.
2. Write a circuit that implements an arbitrary single‑qubit rotation using U3 or RX/RZ, then transpile to `['u3','cx']` basis; inspect the result and depth.
3. Use Aer noise models (depolarizing or custom) to run the same circuit and compare statevector/histogram to ideal.
   ```python
   from qiskit.providers.aer.noise import NoiseModel, depolarizing_error
   noise = NoiseModel()
   error = depolarizing_error(0.01, 1)
   noise.add_all_qubit_quantum_error(error, ['u3','cx'])
   ```
4. Plot counts for noisy vs ideal runs; comment on differences.

### Submission
- Notebook saved and pushed; include brief observations on noise sensitivity.

*End of Week 4 materials.*