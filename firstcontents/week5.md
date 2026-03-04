# Week 5: Algorithms I – Grover’s Search (Toy)

## Lecture: Oracle, Diffusion & Amplification

**Duration:** 45 minutes

### Objectives
- Learn the structure of Grover's algorithm and its quadratic speed‑up.
- Understand oracle construction and the diffusion operator.
- Gain intuition for amplitude amplification through simple examples.

### Agenda
1. **(0–10 min)** Problem statement: unstructured search and classical cost.
2. **(10–20 min)** Oracle as phase flip on marked state; simple 2‑qubit example.
3. **(20–30 min)** Diffusion operator (inversion about the mean); circuit implementation.
4. **(30–40 min)** Iterate to amplify amplitude; show analytic formula for success probability.
5. **(40–45 min)** Live Qiskit demo for 2‑qubit (4‑item) search.

### Definitions
- **Oracle:** black‑box unitary that flips the sign of the target state.
- **Diffusion operator:** 2|s⟩⟨s|−I where |s⟩ is uniform superposition.

> **References:** Nielsen & Chuang [7], Grover original paper

## Lab 5: Grover Search

### Tasks
1. Notebook `W05_grover.ipynb`.
2. Implement a 3‑qubit toy search (8 items) with one marked element of your choice; build oracle with multi‑controlled Z or X.
3. Run the algorithm for 0–4 iterations; plot success probability vs iteration count (using counts for target state).
4. Answer: how many iterations maximize probability? Compare to theoretical N≈π/4√N.

### Submission
- Notebook with plots and a short explanation of results.

*End of Week 5 materials.*