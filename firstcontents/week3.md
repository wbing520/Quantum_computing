# Week 3: Multi-Qubit States & Entanglement

## Lecture: Tensor Products and Entangled States

**Duration:** 45 minutes

### Objectives
- Learn how to build multi-qubit systems using tensor products.
- Understand entanglement and prepare Bell states.
- Explore correlated measurements and their significance.

### Agenda
1. **(0–10 min)** Tensor‑product review and notation.  Construct |00⟩, |01⟩, etc.
2. **(10–25 min)** CNOT as the basic entangling gate; circuit examples.
3. **(25–35 min)** Bell states (Φ⁺, Φ⁻, Ψ⁺, Ψ⁻) and their symmetry properties.
4. **(35–45 min)** Measurement correlations; predict joint outcomes; outline simple Bell inequality experiment.

### Key definitions
- **Tensor product:** building composite Hilbert spaces.
- **Separable state:** |ψ⟩=|a⟩⊗|b⟩ versus **entangled state** where no factorization exists.
- **Correlation:** measurement outcomes that are statistically dependent.

> **References:** Nielsen & Chuang [7], Mermin [6]

## Lab 3: Bell States & Correlations

### Tasks
1. Create a new notebook `W03_entanglement.ipynb`.
2. Build circuits for each Bell state using H on qubit 0 then CNOT(0,1).
3. Measure both qubits and run 8192 shots; verify equal 00/11 or 01/10 statistics.
4. Compute correlation coefficients; optionally test CHSH inequality by rotating measurement bases and comparing counts.
5. Add a markdown section summarizing what entanglement means and why the results are nonclassical.

### Submission
- Notebook in repository root; push to class repo.

*End of Week 3 materials.*