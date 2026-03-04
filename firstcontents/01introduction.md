# Introduction

Welcome to the **10‑week quantum computing course** designed for undergraduates with basic Python experience.  The goal is to understand core quantum computing (QC) concepts and to run real circuits, algorithms, and small variational models.

---

## 📋 Overview

- **Audience:** Undergraduates comfortable with Python and NumPy.
- **Duration:** 10 weeks, 46 hours/week; each week includes a hands‑on lab.
- **Primary tooling:** Python + Qiskit (https://qiskit.org).  Optional: PennyLane (https://pennylane.ai) for variational/QML work.

---

## ✅ Prerequisites

- **Python:** functions, lists, basic NumPy.
- **Math:** complex numbers, vectors/matrices, basic probability, linear‑algebra ops (dot, tensor product).
- **Optional:** simple Git usage for managing notebooks.

---

## ⚙️ Environment Setup

1. Install Python 3.10+ and pip.
2. Create & activate a virtual environment (Windows example):
   `powershell
   python -m venv .venv
   .\.venv\Scripts\activate
   `
3. Install required packages:
   `bash
   pip install qiskit qiskit-aer matplotlib jupyter pennylane
   `
4. Launch a notebook server:
   `bash
   jupyter lab   # or jupyter notebook
   `
5. *(Optional)* Use **IBM Quantum Lab** for a no‑install option; sign up for a free IBMQ account to run on real hardware.

---

## 🗂️ Suggested Repository Layout

To keep the course materials organized, use the following directory structure:

```text
intro/          # course overview, syllabus, etc.
circuits/       # single‑ and multi‑qubit examples
algorithms/     # Grover, QFT, etc.
variational/    # VQA, VQE notebooks
qml/            # quantum‑machine‑learning material
projects/       # capstone and extras
solutions/      # instructor hints / answers
```

Each week corresponds to one notebook (e.g. W01_getting_started.ipynb).  I can scaffold these files on request.

---

## 📅 Week‑By‑Week Plan

### Week 1  QC Mindset & First Circuits
- **Concepts:** Qubits, |0⟩, |1⟩, superposition, measurement, Bloch sphere intuition.
- **Lab:** Install tooling; create a 1‑qubit superposition and plot a histogram.

`python
qc = QuantumCircuit(1,1)
qc.h(0)
qc.measure(0,0)
`

### Week 2  Single‑Qubit Gates
- **Concepts:** X, Y, Z, H, S, T, rotation gates; statevector vs. shot sampling.
- **Lab:** Visualize states and compare statevector_simulator vs. qasm_simulator.

### Week 3  Multi‑Qubit States & Entanglement
- **Concepts:** Tensor products, CNOT, Bell states, correlated measurements.
- **Lab:** Prepare |Φ⁺⟩, check 00/11 correlations; simple Bell‑inequality experiment.

### Week 4  Circuit Identities & Noise Basics
- **Concepts:** Depth, gate decomposition, transpilation, basic noise channels.
- **Lab:** Transpile circuits; inject Aer noise models and compare to ideal results.

### Week 5  Algorithms I: Grovers Search (toy)
- **Concepts:** Oracle construction, diffusion operator, amplitude amplification.
- **Lab:** 23 qubit search; plot success probability vs. iteration count.

### Week 6  Algorithms II: QFT & Phase Estimation (conceptual)
- **Concepts:** QFT building blocks, controlled rotations, PEA overview.
- **Lab:** Implement small QFT; test on basis and phase states.

### Week 7  Variational Circuits (VQA)
- **Concepts:** Parametrized circuits, cost functions, gradients, barren‑plateau intuition.
- **Lab:** Optimize a 2‑4 qubit ansatz to match a target state or energy.

### Week 8  Error Mitigation & Real Hardware
- **Concepts:** Readout‑error mitigation, zero‑noise extrapolation (high‑level).
- **Lab:** Run a circuit on hardware (if available); compare with simulator; apply mitigation.

### Week 9  Quantum Machine Learning (QML) Introduction
- **Concepts:** Data re‑uploading, feature maps, kernel methods (sketch).
- **Lab:** Binary classification on a tiny dataset using a variational classifier.

### Week 10  Capstone Project
- **Options:**
  1. Grover on a small SAT instance
  2. VQE for H₂ or LiH (minimal basis)
  3. QML‑classifier ablation study
  4. Custom error‑aware Bell test on hardware
- **Deliverable:** 8‑10 page notebook + 5‑minute walkthrough.

---

## 🛠 Hands‑On Lab Templates

### Week 1  First Circuit
`python
from qiskit import QuantumCircuit, Aer, transpile
from qiskit.visualization import plot_histogram

qc = QuantumCircuit(1,1)
qc.h(0)
qc.measure(0,0)

backend = Aer.get_backend("qasm_simulator")
job     = backend.run(transpile(qc, backend), shots=1024)
plot_histogram(job.result().get_counts())
`

### Week 3  Bell State & Correlations
`python
qc = QuantumCircuit(2,2)
qc.h(0); qc.cx(0,1)
qc.measure([0,1],[0,1])
# Run 8192 shots; expect equal 00/11 counts.
`

### Week 5  Grover (2‑qubit example)
- Phase‑flip |11⟩ as the oracle, build the diffuser, perform one iteration, measure success rate.

### Week 7  Simple VQA (PennyLane)
`python
import pennylane as qml
import torch as t

dev = qml.device("default.qubit", wires=2, shots=None)

@qml.qnode(dev, interface="torch")
def circuit(params):
    qml.RY(params[0], wires=0)
    qml.CNOT(wires=[0,1])
    # ...
    return qml.state()

cost = lambda params: 1 - torch.abs(qml.math.dot(circuit(params), target_state))**2
opt  = t.optim.Adam([params], lr=0.1)
`

### Week 9  QML Classifier
- Encode 2‑D points via RY/RZ gates.
- Use ansatz depth 2‑3; label by sign of ⟨Z⟩; train with cross‑entropy loss.

---

## 📝 Assessments

- **Weekly labs:** 3‑5 autograded questions (e.g. complete a function, assert counts).
- **Midterm quiz (Week 6):** Concepts + a short coding task.
- **Capstone grading:** problem framing (15 %), correctness/experiments (45 %), analysis/plots (25 %), clarity (15 %).

---

## 📚 Concept Boosters

- **Complex numbers:** Eulers formula, phase.
- **Linear algebra:** Dirac notation vs. vectors, tensor/Kronecker products, eigenvalues.
- **Probability:** Born rule, expectation values, sampling error 1/shots.

---

## 🎯 Good Practices

- Use seeds for reproducibility: ackend.run(..., seed_simulator=42)
- Keep circuits shallow; prefer basis gates matched to the backend.
- Separate ideal runs from noisy/hardware executions.
- Log results and plots each week in the repository.

---

## 🚀 Stretch Goals

- Explore toy error‑correcting codes (3‑qubit repetition).
- Try qiskit_nature for small‑molecule VQE.
- Compare gradients from Qiskit vs. PennyLane on a shared ansatz.

---

*Happy quantum coding!*
