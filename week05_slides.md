---
```markdown
---
title: Week 5 – Entanglement & Bell States
paginate: true
---

# Week 5
## Entanglement:
### Bell States, EPR Pairs & Non-Locality

- Undergraduate quantum computing majors
- 45-minute lecture

---

## Product vs Entangled States

Two-qubit product state:

$$
|\psi\rangle = |\psi_A\rangle \otimes |\psi_B\rangle
$$

Examples:

- $$|00\rangle = |0\rangle \otimes |0\rangle$$
- $$|+0\rangle = |+\rangle \otimes |0\rangle$$

Entangled state:

- Cannot be written as a tensor product.

Example:

$$
|\Phi^+\rangle = \frac{1}{\sqrt{2}}(|00\rangle + |11\rangle)
$$

---

## Bell States

Four maximally entangled two-qubit states:

$$
|\Phi^+\rangle =
\frac{1}{\sqrt{2}}(|00\rangle + |11\rangle)
$$

$$
|\Phi^-\rangle =
\frac{1}{\sqrt{2}}(|00\rangle - |11\rangle)
$$

$$
|\Psi^+\rangle =
\frac{1}{\sqrt{2}}(|01\rangle + |10\rangle)
$$

$$
|\Psi^-\rangle =
\frac{1}{\sqrt{2}}(|01\rangle - |10\rangle)
$$

Orthonormal basis for two-qubit space.

---

## Preparing |Φ⁺⟩ with H + CNOT

Start:
$$
|00\rangle
$$

Apply H on qubit 0:
$$
(H \otimes I)|00\rangle
=
\frac{1}{\sqrt{2}}(|00\rangle + |10\rangle)
$$

Apply CNOT (control=0, target=1):
- $$|00\rangle \to |00\rangle$$
- $$|10\rangle \to |11\rangle$$

Result:
$$
|\Phi^+\rangle =
\frac{1}{\sqrt{2}}(|00\rangle + |11\rangle)
$$

---

## EPR Pairs and Correlations

Consider:
$$
|\Phi^+\rangle =
\frac{1}{\sqrt{2}}(|00\rangle + |11\rangle)
$$

Measure both qubits in Z basis:

- $$P(00) = 1/2$$
- $$P(11) = 1/2$$
- $$P(01) = P(10) = 0$$

Perfect correlations:
- Alice: 0 ⇒ Bob: 0
- Alice: 1 ⇒ Bob: 1

---

## Conditional States

If Alice measures first:

- Outcome 0 (prob 1/2):
  - State collapses to $$|00\rangle$$
  - Bob’s qubit = $$|0\rangle$$

- Outcome 1 (prob 1/2):
  - State collapses to $$|11\rangle$$
  - Bob’s qubit = $$|1\rangle$$

Locally:
- Each outcome is random 50/50.
- No faster-than-light signalling.

---

## Local Hidden Variables (LHV)

Idea:

- Outcomes predetermined by shared classical variables (hidden variables).
- No influence faster than light.

Bell’s insight:

- LHV models impose constraints (Bell inequalities) on possible correlations.

---

## Bell Inequalities (Conceptual)

In CHSH scenario:

- Construct quantity $$S$$ from correlations at different settings.
- Any local hidden-variable model:
  $$
  |S| \le 2
  $$

Quantum mechanics (with Bell states):

- Can achieve:
  $$
  |S| \le 2\sqrt{2}
  $$

Experiments:

- Violate classical bound
- Agree with quantum predictions

---

## No Superluminal Signalling

Even with Bell violation:

- Each party’s marginal outcomes are locally random.
- Only joint statistics violate inequality.
- Requires classical communication to compare results.

=> Entanglement ≠ faster-than-light communication.

---

## GHZ State (3 Qubits)

Three-qubit GHZ state:

$$
|\text{GHZ}_3\rangle =
\frac{1}{\sqrt{2}}(|000\rangle + |111\rangle)
$$

Preparation:

1. Start with $$|000\rangle$$
2. H on qubit 0
3. CNOT from qubit 0 to qubit 1
4. CNOT from qubit 0 to qubit 2

---

## GHZ Correlations

Measure all qubits in Z basis:

- $$P(000) = 1/2$$
- $$P(111) = 1/2$$
- Others: 0 (ideal, noise-free)

Measuring any one qubit:

- Collapse remaining two into perfectly correlated pair (00 or 11).

Multi-party entanglement with different structure than Bell pairs.

---

## Entangled Chains (4 Qubits)

Generalization:

$$
\frac{1}{\sqrt{2}}(|0000\rangle + |1111\rangle)
$$

Preparation:

- Start |0000⟩
- H on qubit 0
- CNOT from qubit 0 to each of qubits 1, 2, 3

Used in:

- Multi-party protocols
- Some error-correcting code constructions (building blocks)

---

## Qiskit Sketch: Bell State

Circuit:

```python
qc = QuantumCircuit(2, 2)
qc.h(0)
qc.cx(0, 1)
qc.measure(0, 0)
qc.measure(1, 1)