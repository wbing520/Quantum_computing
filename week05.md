# Week 5 – Entanglement: Bell States, EPR Pairs & Non-Locality

## Context

- Audience: $$\text{Undergraduate quantum computing majors}$$
- Duration: $$45 \text{ minutes (lecture)}$$
- Topics:
  - Bell states and their preparation
  - EPR pairs and measurement correlations
  - Conceptual introduction to non-locality and Bell inequalities
  - Multi-qubit entangled chains (GHZ states)

---

## 1. What Is Entanglement?

### 1.1 Product vs Entangled States

For two qubits, a **product state** has the form:
$$
\lvert \psi \rangle
= \lvert \psi_A \rangle \otimes \lvert \psi_B \rangle.
$$

Example product states:

- $$\lvert 00 \rangle = \lvert 0 \rangle \otimes \lvert 0 \rangle,$$
- $$\lvert 01 \rangle = \lvert 0 \rangle \otimes \lvert 1 \rangle,$$
- $$\lvert + \rangle \otimes \lvert 0 \rangle,$$ etc.

A state is **entangled** if it **cannot** be written as a tensor product of single-qubit states.

---

### 1.2 Test for Entanglement (Conceptual)

Given a pure two-qubit state:
$$
\lvert \psi \rangle
=
\alpha \lvert 00 \rangle
+ \beta \lvert 01 \rangle
+ \gamma \lvert 10 \rangle
+ \delta \lvert 11 \rangle,
$$
one simple test (for pure states) uses the determinant of the coefficient matrix:
$$
M =
\begin{bmatrix}
\alpha & \beta \\
\gamma & \delta
\end{bmatrix}.
$$

If:
$$
\det(M) = \alpha \delta - \beta \gamma = 0,
$$
then $$\lvert \psi \rangle$$ is a product state.  
If:
$$
\det(M) \neq 0,
$$
then $$\lvert \psi \rangle$$ is entangled.

(You do **not** need this formula memorized; it’s just one convenient criterion.)

---

## 2. Bell States

### 2.1 Definition

The four Bell states form a maximally entangled basis for two qubits:

- $$
  \lvert \Phi^+ \rangle
  =
  \frac{1}{\sqrt{2}}
  (\lvert 00 \rangle + \lvert 11 \rangle)
  $$
- $$
  \lvert \Phi^- \rangle
  =
  \frac{1}{\sqrt{2}}
  (\lvert 00 \rangle - \lvert 11 \rangle)
  $$
- $$
  \lvert \Psi^+ \rangle
  =
  \frac{1}{\sqrt{2}}
  (\lvert 01 \rangle + \lvert 10 \rangle)
  $$
- $$
  \lvert \Psi^- \rangle
  =
  \frac{1}{\sqrt{2}}
  (\lvert 01 \rangle - \lvert 10 \rangle)
  $$

Each is normalized and mutually orthogonal.

---

### 2.2 Preparing $$\lvert \Phi^+ \rangle$$ with H + CNOT

Start from:
$$
\lvert 00 \rangle.
$$

Step 1: Apply Hadamard to first qubit:
$$
(H \otimes I) \lvert 00 \rangle
= \frac{1}{\sqrt{2}} (\lvert 00 \rangle + \lvert 10 \rangle).
$$

Step 2: Apply CNOT with control on qubit 0, target on qubit 1:
- $$\lvert 00 \rangle \to \lvert 00 \rangle,$$
- $$\lvert 10 \rangle \to \lvert 11 \rangle.$$

So:
$$
\text{CNOT} (H \otimes I) \lvert 00 \rangle
= \frac{1}{\sqrt{2}} (\lvert 00 \rangle + \lvert 11 \rangle)
= \lvert \Phi^+ \rangle.
$$

---

### 2.3 Checking Non-Factorizability

Assume $$\lvert \Phi^+ \rangle$$ can be written as:
$$
\lvert \Phi^+ \rangle
=
(\alpha \lvert 0 \rangle + \beta \lvert 1 \rangle)
\otimes
(\gamma \lvert 0 \rangle + \delta \lvert 1 \rangle).
$$

Expand:
$$
\lvert \Phi^+ \rangle
=
\alpha \gamma \lvert 00 \rangle
+ \alpha \delta \lvert 01 \rangle
+ \beta \gamma \lvert 10 \rangle
+ \beta \delta \lvert 11 \rangle.
$$

We require:
- $$\alpha \gamma = \frac{1}{\sqrt{2}},$$
- $$\alpha \delta = 0,$$
- $$\beta \gamma = 0,$$
- $$\beta \delta = \frac{1}{\sqrt{2}}.$$

From $$\alpha \delta = 0$$ and $$\beta \gamma = 0$$:

- Either $$\alpha = 0$$ or $$\delta = 0$$.
- Either $$\beta = 0$$ or $$\gamma = 0$$.

But we also need nonzero $$\alpha \gamma$$ and $$\beta \delta$$ to match the Bell state coefficients.  
One can show there is **no** solution with all constraints satisfied. Therefore, $$\lvert \Phi^+ \rangle$$ is entangled.

(Equivalently, form the coefficient matrix and check that its determinant is nonzero.)

---

## 3. EPR Pairs and Correlations

### 3.1 EPR Pair Concept

An EPR pair is simply a maximally entangled two-qubit state, such as $$\lvert \Phi^+ \rangle$$.

Consider:
$$
\lvert \Phi^+ \rangle
=
\frac{1}{\sqrt{2}}(\lvert 00 \rangle + \lvert 11 \rangle).
$$

Suppose we have two distant parties:

- Alice holds qubit A.
- Bob holds qubit B.

---

### 3.2 Measuring in the Computational Basis

Measure both qubits in the $$\{\lvert 0 \rangle, \lvert 1 \rangle\}$$ basis.

Probabilities:

- $$P(00) = \left\lvert \frac{1}{\sqrt{2}} \right\rvert^2 = 1/2,$$
- $$P(11) = \left\lvert \frac{1}{\sqrt{2}} \right\rvert^2 = 1/2,$$
- $$P(01) = P(10) = 0.$$

Thus, outcomes are **perfectly correlated**:

- If Alice measures $$0$$, Bob always gets $$0$$.
- If Alice measures $$1$$, Bob always gets $$1$$.

---

### 3.3 Conditional States After Measurement

If Alice measures her qubit first:

- Outcome $$0$$ (probability $$1/2$$):
  - State collapses to $$\lvert 00 \rangle$$.
  - Bob’s qubit is then $$\lvert 0 \rangle$$.

- Outcome $$1$$ (probability $$1/2$$):
  - State collapses to $$\lvert 11 \rangle$$.
  - Bob’s qubit is then $$\lvert 1 \rangle$$.

Important:

- This **does not** enable faster-than-light communication;
- Alice’s outcome is random (50/50), and Bob’s marginal distribution alone is also 50/50.

---

## 4. Non-Locality and Bell’s Inequality (Conceptual)

### 4.1 Local Hidden Variable Models

A **local hidden variable** (LHV) model tries to explain correlations as arising from:

- Pre-existing shared classical variables (hidden variables),
- No faster-than-light influence between measurements.

Rough idea:

- Before measurement, each particle carries an instruction set specifying what outcome to give for each possible measurement setting.
- Correlations come from shared randomness, but each party’s outcome depends only on local setting and hidden variable.

---

### 4.2 Bell Inequalities (High-Level)

John Bell (1964) showed:

- Any LHV model must satisfy certain **inequalities** (Bell inequalities).
- Quantum mechanics predicts violations of these inequalities for entangled states.

One common form is the CHSH inequality. Without detailed derivation:

- Define a correlation quantity $$S$$ combining measurement outcomes at different settings.
- Classical local models satisfy:
  $$
  \lvert S \rvert \le 2.
  $$
- Quantum mechanics (using Bell states and appropriate measurement angles) can achieve:
  $$
  \lvert S \rvert \le 2\sqrt{2}.
  $$

Experiments confirm quantum predictions, ruling out a broad class of LHV theories.

---

### 4.3 No Signalling Despite Strong Correlations

Even with maximal CHSH violation:

- Each individual party’s outcome statistics remain locally random.
- Only **joint** statistics (comparing data later over a classical channel) reveal Bell inequality violation.
- Therefore, entanglement does not allow superluminal signalling.

---

## 5. Multi-Qubit Entangled States: GHZ State

### 5.1 Three-Qubit GHZ State

The GHZ (Greenberger–Horne–Zeilinger) state for three qubits is:
$$
\lvert \text{GHZ}_3 \rangle
=
\frac{1}{\sqrt{2}}(\lvert 000 \rangle + \lvert 111 \rangle).
$$

It is a natural generalization of $$\lvert \Phi^+ \rangle$$ to three qubits.

---

### 5.2 Preparing GHZ with H + Controlled Gates

Start from:
$$
\lvert 000 \rangle.
$$

1. Apply H to first qubit:
   $$
   H \otimes I \otimes I:
   \quad
   \lvert 000 \rangle
   \mapsto
   \frac{1}{\sqrt{2}}(\lvert 000 \rangle + \lvert 100 \rangle).
   $$

2. Apply CNOT with qubit 0 as control, qubit 1 as target:
   - $$\lvert 000 \rangle \mapsto \lvert 000 \rangle,$$
   - $$\lvert 100 \rangle \mapsto \lvert 110 \rangle.$$

   State becomes:
   $$
   \frac{1}{\sqrt{2}}(\lvert 000 \rangle + \lvert 110 \rangle).
   $$

3. Apply another CNOT with qubit 0 as control, qubit 2 as target:
   - $$\lvert 000 \rangle \mapsto \lvert 000 \rangle,$$
   - $$\lvert 110 \rangle \mapsto \lvert 111 \rangle.$$

   Final state:
   $$
   \lvert \text{GHZ}_3 \rangle
   =
   \frac{1}{\sqrt{2}}(\lvert 000 \rangle + \lvert 111 \rangle).
   $$

---

### 5.3 Entanglement Structure of GHZ

Properties:

- Measuring any one qubit in the computational basis collapses the other two into a perfectly correlated state.
- Example: Measure first qubit:
  - Outcome $$0$$ with probability $$1/2$$:
    - Remaining state: $$\lvert 00 \rangle$$ on qubits 1 and 2.
  - Outcome $$1$$ with probability $$1/2$$:
    - Remaining state: $$\lvert 11 \rangle$$ on qubits 1 and 2.

GHZ states exhibit a different type of multi-party correlation than pairwise Bell states.

---

### 5.4 Entangled Chains (4-Qubit Example)

A 4-qubit chain:
$$
\frac{1}{\sqrt{2}}(\lvert 0000 \rangle + \lvert 1111 \rangle)
$$
can be produced similarly:

- Start from $$\lvert 0000 \rangle$$.
- Apply H to qubit 0.
- Apply CNOT from qubit 0 to each of the other qubits in turn.

In lab, you may explore:

- 2-qubit Bell state.
- 3-qubit GHZ state.
- 4-qubit GHZ-like state.

---

## 6. Example: Qiskit Implementation Sketch

### 6.1 Bell State Circuit

Pseudocode (Qiskit-like):

```python
qc = QuantumCircuit(2, 2)
qc.h(0)
qc.cx(0, 1)
qc.measure(0, 0)
qc.measure(1, 1)