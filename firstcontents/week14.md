# Week 14: Physical Realizations & Error Correction

## Lecture: From Qubits to Devices

**Duration:** 45 minutes

### Objectives
- Survey physical platforms for qubits: superconducting, trapped ions, photonics, NMR.
- Introduce basics of quantum error correction (QEC) and simple codes.
- Discuss containerization and reproducibility for quantum experiments.

### Agenda
1. **(0–15 min)** Overview of major hardware technologies; compare coherence times, gate fidelities, connectivity.
2. **(15–25 min)** Motivation for error correction; the concept of logical vs physical qubits.
3. **(25–35 min)** Simple codes: three-qubit repetition code, surface code idea; syndrome measurement.
4. **(35–40 min)** Scalability challenges and current state of the art (Google, IBM, IonQ announcements).
5. **(40–45 min)** Quick mention of containerization for quantum workflows (Docker/Kubernetes) to package environment and experiments.

### Definitions
- **Physical qubit:** raw two-level system in hardware.
- **Logical qubit:** encoded qubit using multiple physical qubits with error correction.
- **Syndrome measurement:** detection of errors without collapsing logical state.

> **References:** Nielsen & Chuang [7], Lidar & Brun on QEC, IBM/Google hardware papers

## Lab 14: Containerization for Quantum

### Tasks
1. Notebook `W14_physical_codes.ipynb` plus a Dockerfile.
2. In the notebook, simulate the 3‑qubit repetition code: prepare |000⟩, apply a random X on one qubit, measure syndromes, and apply correction.
3. Show that decoding restores the logical state with some probability.
4. Write a Dockerfile that installs Python, Qiskit, PennyLane, and any dependencies used in the course; add instructions to build and run the notebook inside the container.
5. Optionally run the container locally and verify that the notebook executes.

### Submission
- Notebook and Dockerfile in `projects/` or `solutions/` directory; push to repo.

*End of Week 14 materials.*