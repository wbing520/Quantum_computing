# Week 12: Shor’s Algorithm & Period Finding

## Lecture: Factoring with Quantum Circuits

**Duration:** 45 minutes

### Objectives
- Explain the high‑level structure of Shor's algorithm: period finding + classical post‑processing.
- Introduce modular exponentiation circuits and their resource requirements.
- Discuss implications for RSA and post‑quantum cryptography.

### Agenda
1. **(0–10 min)** Recall classical factoring difficulty and relation to RSA.
2. **(10–20 min)** Describe the period-finding subroutine and why QFT helps.
3. **(20–30 min)** Show simple modular multiplication circuit for a small composite number (e.g. N=15).
4. **(30–40 min)** Outline overall algorithm steps: pick random a, find period r, compute gcd(a^{r/2}±1, N).
5. **(40–45 min)** Discuss resource estimates and why large-scale implementation is still far off; mention post‑quantum cryptography [Ref1].

### Definitions
- **Period:** smallest r such that a^r ≡ 1 mod N.
- **Modular exponentiation:** computing a^x mod N efficiently with circuits.

> **References:** Shor (1994), IBM Q blog posts on factoring

## Lab 12: Simulating Shor

### Tasks
1. Notebook `W12_shor.ipynb`.
2. Implement a function to perform modular multiplication by a constant modulo N using controlled adders (for small N like 15 or 21).
3. Use the QFT routine from Week 6 as the phase estimation engine to estimate the period of a chosen a modulo N.
4. Verify that the extracted period leads to nontrivial factors via gcd.
5. Optionally, use built-in Qiskit `Shor` class and compare then comment on simplifications.

### Submission
- Notebook with code, results, and discussion.

*End of Week 12 materials.*