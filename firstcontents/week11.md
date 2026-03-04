# Week 11: Search Algorithms – Advanced Grover

## Lecture: Extending Grover’s Algorithm

**Duration:** 45 minutes

### Objectives
- Review basic Grover search from Week 5.
- Extend to multiple marked items and non‑uniform initial states.
- Understand how Grover can be applied to 3-SAT and other NP problems.

### Agenda
1. **(0–10 min)** Quick recap of one-target Grover and success probability formula.
2. **(10–20 min)** Generalization to multiple solutions; adjustment of iteration count.
3. **(20–30 min)** Example: encoding simple 3-SAT clauses as oracle.
4. **(30–40 min)** Discuss performance bounds and amplitude amplification more generally.
5. **(40–45 min)** Qiskit demonstration of 3‑SAT search on 3 qubits.

### Definitions
- **Amplitude amplification:** repeated application of Oracle + diffuser increases amplitude in marked subspace.

> **References:** Nielsen & Chuang [7], Grover’s paper, complexity texts

## Lab 11: Multi-Target Grover

### Tasks
1. Notebook `W11_grover_advanced.ipynb`.
2. Choose a small SAT instance (e.g. (x1 OR NOT x2) AND (x2 OR x3)); construct an oracle that flips phase of satisfying assignments.
3. Use 3 qubits and run Grover with 1–3 iterations; collect counts and identify solutions.
4. Experiment with two marked states; verify that optimal iteration count changes.
5. Write a short paragraph explaining how the oracle was built and results obtained.

### Submission
- Notebook with code, results, and commentary.

*End of Week 11 materials.*