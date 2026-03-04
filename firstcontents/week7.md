# Week 7: Variational Circuits (VQA)

## Lecture: Parameterized Ansatz & Optimization

**Duration:** 45 minutes

### Objectives
- Understand what parametrized quantum circuits (ansätze) are.
- Learn about cost functions and gradient estimation (parameter-shift rule).
- Discuss barren plateau phenomenon and strategies to mitigate.

### Agenda
1. **(0–10 min)** Motivation for variational algorithms in the NISQ era.
2. **(10–25 min)** Structure of an ansatz: layers of rotations + entanglement.
3. **(25–35 min)** Define cost functions (expectation value of Hamiltonian or fidelity) and optimization loop.
4. **(35–45 min)** Barren plateaus: explain landscape and importance of initialization; mention hardware noise effects.

### Definitions
- **Ansatz:** parameterized quantum circuit used as a trial state.
- **Cost function:** classical objective to minimize, e.g., ⟨ψ(θ)|H|ψ(θ)⟩.
- **Parameter-shift rule:** method to compute gradients using circuit evaluations.

> **References:** Variational Quantum Eigensolver papers, PennyLane docs

## Lab 7: Simple VQA with PennyLane

### Tasks
1. Notebook `W07_vqa.ipynb`.
2. Using PennyLane (or Qiskit with autograd), build a 2‑qubit ansatz with RX, RY gates and a CNOT entangler.
3. Define a target state |ψ_target⟩ (e.g. Bell state) or simple Hamiltonian (Z⊗Z) and cost function.
4. Use a classical optimizer (Adam or Nelder-Mead) to train the parameters; plot cost vs iteration.
5. Answer: did you encounter flat gradients? How many iterations before convergence?

### Submission
- Notebook including plots, code, and observations.

*End of Week 7 materials.*