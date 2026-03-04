# Week 4 – Multi-Qubit Gates: CNOT, Toffoli & Reversible Logic

## Context

- Audience: $$\text{Undergraduate quantum computing majors}$$
- Duration: $$45 \text{ minutes (lecture)}$$
- Topics:
  - Tensor products and multi-qubit basis review
  - Controlled-NOT (CNOT) gate
  - Toffoli (CCX) gate and reversible computation
  - Emulating classical AND/OR with reversible quantum circuits

---

## 1. Multi-Qubit Basis and Tensor Product Review

### 1.1 Two-Qubit Basis

For two qubits, each qubit has basis $$\{\lvert 0 \rangle, \lvert 1 \rangle\}$$.

The joint Hilbert space is:
$$
\mathcal{H} = \mathcal{H}_2 \otimes \mathcal{H}_2
$$
with dimension:
$$
\dim(\mathcal{H}) = 2^2 = 4.
$$

Standard computational basis:
$$
\{\lvert 00 \rangle, \lvert 01 \rangle, \lvert 10 \rangle, \lvert 11 \rangle\}.
$$

We often order them as:

- $$\lvert 00 \rangle = \lvert 0 \rangle \otimes \lvert 0 \rangle,$$
- $$\lvert 01 \rangle = \lvert 0 \rangle \otimes \lvert 1 \rangle,$$
- $$\lvert 10 \rangle = \lvert 1 \rangle \otimes \lvert 0 \rangle,$$
- $$\lvert 11 \rangle = \lvert 1 \rangle \otimes \lvert 1 \rangle.$$

---

### 1.2 Vector Representation

Using the ordering $$\lvert 00 \rangle, \lvert 01 \rangle, \lvert 10 \rangle, \lvert 11 \rangle$$, we represent basis vectors as:

- $$\lvert 00 \rangle =
  \begin{bmatrix}
  1 \\
  0 \\
  0 \\
  0
  \end{bmatrix}, \quad
  \lvert 01 \rangle =
  \begin{bmatrix}
  0 \\
  1 \\
  0 \\
  0
  \end{bmatrix},$$

- $$\lvert 10 \rangle =
  \begin{bmatrix}
  0 \\
  0 \\
  1 \\
  0
  \end{bmatrix}, \quad
  \lvert 11 \rangle =
  \begin{bmatrix}
  0 \\
  0 \\
  0 \\
  1
  \end{bmatrix}.$$

A general two-qubit state:
$$
\lvert \psi \rangle
=
\alpha_{00} \lvert 00 \rangle
+ \alpha_{01} \lvert 01 \rangle
+ \alpha_{10} \lvert 10 \rangle
+ \alpha_{11} \lvert 11 \rangle,
$$
with:
$$
\sum_{i,j \in \{0,1\}} \lvert \alpha_{ij} \rvert^2 = 1.
$$

---

## 2. Controlled-NOT (CNOT) Gate

### 2.1 Definition and Action

The CNOT gate acts on two qubits:

- One qubit is the **control**.
- The other is the **target**.

Standard convention:

- Control = first (most significant) qubit.
- Target = second qubit.

CNOT action:

- If control is $$0$$: do nothing to target.
- If control is $$1$$: apply X (NOT) to target.

On basis states:

- $$\lvert 00 \rangle \mapsto \lvert 00 \rangle,$$
- $$\lvert 01 \rangle \mapsto \lvert 01 \rangle,$$
- $$\lvert 10 \rangle \mapsto \lvert 11 \rangle,$$
- $$\lvert 11 \rangle \mapsto \lvert 10 \rangle.$$

---

### 2.2 Matrix Representation of CNOT

In the ordered basis $$\{\lvert 00 \rangle, \lvert 01 \rangle, \lvert 10 \rangle, \lvert 11 \rangle\}$$:
$$
\text{CNOT} =
\begin{bmatrix}
1 & 0 & 0 & 0 \\
0 & 1 & 0 & 0 \\
0 & 0 & 0 & 1 \\
0 & 0 & 1 & 0
\end{bmatrix}.
$$

Check unitarity:
$$
\text{CNOT}^\dagger \text{CNOT} = I_4.
$$

---

### 2.3 CNOT on Superposition: Entanglement

Consider starting from:
$$
\lvert \psi_0 \rangle = \lvert 0 \rangle \otimes \lvert 0 \rangle = \lvert 00 \rangle.
$$

Apply Hadamard to first qubit:
$$
(H \otimes I) \lvert 00 \rangle
=
\frac{1}{\sqrt{2}}
(\lvert 00 \rangle + \lvert 10 \rangle).
$$

Then apply CNOT with first qubit as control, second as target:
$$
\lvert \psi_2 \rangle
= \text{CNOT} (H \otimes I) \lvert 00 \rangle
= \frac{1}{\sqrt{2}}(\lvert 00 \rangle + \lvert 11 \rangle).
$$

This is the Bell state:
$$
\lvert \Phi^+ \rangle
=
\frac{1}{\sqrt{2}}(\lvert 00 \rangle + \lvert 11 \rangle).
$$

This state **cannot** be written as a tensor product of single-qubit states; it is entangled.

---

## 3. Toffoli Gate (CCX) and Reversible Logic

### 3.1 Toffoli Gate Definition

The Toffoli gate (CCX) acts on three qubits:

- Two control qubits.
- One target qubit.

Action:

- If both controls are $$1$$, apply X to the target.
- Otherwise, do nothing.

In terms of bits $$a, b, c \in \{0,1\}$$:
$$
\lvert a, b, c \rangle
\mapsto
\lvert a, b, c \oplus (a \land b) \rangle.
$$

This operation is **reversible**:

- Each input maps to a unique output.
- The mapping can be inverted by applying the same gate again (since Toffoli is its own inverse).

---

### 3.2 Truth Table and Reversibility

List all inputs and outputs:

- $$\lvert 000 \rangle \mapsto \lvert 000 \rangle,$$
- $$\lvert 001 \rangle \mapsto \lvert 001 \rangle,$$
- $$\lvert 010 \rangle \mapsto \lvert 010 \rangle,$$
- $$\lvert 011 \rangle \mapsto \lvert 011 \rangle,$$
- $$\lvert 100 \rangle \mapsto \lvert 100 \rangle,$$
- $$\lvert 101 \rangle \mapsto \lvert 101 \rangle,$$
- $$\lvert 110 \rangle \mapsto \lvert 111 \rangle,$$
- $$\lvert 111 \rangle \mapsto \lvert 110 \rangle.$$

Only when first two bits are $$1$$ is the third bit flipped.

Note that all 8 basis states are permuted; none are merged. This is essential for reversibility.

---

### 3.3 Reversible Computation and Classical Logic

In classical computing, many gates (like AND, OR) are **irreversible**:

- AND:
  - Input: $$a, b \in \{0,1\}$$
  - Output: $$c = a \land b$$
- Knowing only $$c$$ does not uniquely determine $$a, b$$.

Quantum (unitary) evolution must be reversible. To implement classical logic, we embed irreversible operations into larger reversible ones using ancilla bits.

---

## 4. Emulating AND with Toffoli

### 4.1 AND Operation via Toffoli

We want a circuit that, given:
- Inputs $$a, b$$,
- Ancilla initialized to $$0$$,

produces $$a \land b$$ in the ancilla, without destroying $$a, b$$.

Start with:
$$
\lvert a, b, 0 \rangle.
$$

Apply Toffoli with controls on $$a,b$$ and target on the third qubit:

- If $$a = b = 1$$:
  - Third bit flips: $$0 \to 1$$.
- Otherwise:
  - Third bit stays $$0$$.

So:
$$
\lvert a, b, 0 \rangle
\xrightarrow{\text{Toffoli}}
\lvert a, b, a \land b \rangle.
$$

This is a reversible embedding of AND.

---

### 4.2 Example

Case $$a=1, b=1$$:

- Input: $$\lvert 1,1,0 \rangle = \lvert 110 \rangle.$$
- Output: $$\lvert 1,1,1 \rangle = \lvert 111 \rangle.$$

Case $$a=1, b=0$$:

- Input: $$\lvert 1,0,0 \rangle = \lvert 100 \rangle.$$
- Output: $$\lvert 1,0,0 \rangle = \lvert 100 \rangle.$$

No destruction of original inputs; ancilla holds the function result.

---

## 5. Emulating OR via Toffoli and X Gates

### 5.1 Using De Morgan’s Law

We can implement OR using AND and NOT:

De Morgan’s law:
$$
a \lor b = \neg(\neg a \land \neg b).
$$

In reversible form, we will use X gates (quantum NOT) plus Toffoli.

---

### 5.2 Circuit Sketch for OR

Goal: Given $$a, b$$ and ancilla $$c=0$$, we want:
$$
\lvert a, b, 0 \rangle \mapsto \lvert a, b, a \lor b \rangle.
$$

Steps:

1. Apply X to both $$a$$ and $$b$$:
   $$
   a \mapsto \neg a, \quad b \mapsto \neg b.
   $$

2. Use Toffoli with controls on $$\neg a, \neg b$$ and target ancilla $$c$$:
   - $$c \mapsto c \oplus (\neg a \land \neg b).$$

3. Apply X to ancilla:
   - $$c \mapsto \neg c.$$

4. Apply X again to $$a, b$$ to restore their original values.

Net effect:

- Third bit becomes:
  $$
  c_{\text{out}} = \neg (\neg a \land \neg b) = a \lor b.
  $$

Inputs $$a, b$$ are restored; ancilla holds $$a \lor b$$.

---

## 6. CNOT as Conditional X and Reversible Classical Operations

### 6.1 CNOT as a Classical Gate

Consider classical bits encoded in qubits in computational basis. CNOT with control bit $$a$$ and target bit $$b$$:

- $$b \mapsto b \oplus a,$$
- $$a$$ unchanged.

Truth table (control, target → control, target):

- $$(0,0) \to (0,0),$$
- $$(0,1) \to (0,1),$$
- $$(1,0) \to (1,1),$$
- $$(1,1) \to (1,0).$$

This is a reversible classical operation:
- Given output, you can recover input.

---

### 6.2 Using CNOT to Copy Classical Information

Although quantum states cannot be **cloned** in general, classical information (basis states) can be copied.

Given input:
$$
\lvert a \rangle \otimes \lvert 0 \rangle
$$

Apply CNOT with control on the first qubit and target on the second:

- If $$a=0$$:
  - $$\lvert 0 \rangle \lvert 0 \rangle \to \lvert 0 \rangle \lvert 0 \rangle.$$
- If $$a=1$$:
  - $$\lvert 1 \rangle \lvert 0 \rangle \to \lvert 1 \rangle \lvert 1 \rangle.$$

Thus we have effectively copied the classical bit value into the second qubit, but this only works because $$\lvert 0 \rangle, \lvert 1 \rangle$$ are orthogonal basis states (known states).

---

## 7. Example Multi-Qubit Circuit

### 7.1 Simple Reversible Function

Define function:
$$
f(a,b) = a \oplus b.
$$

We can implement this with a CNOT:

- Start with $$\lvert a, b \rangle$$.
- Use CNOT with control = first qubit $$a$$, target = second qubit $$b$$:
  $$
  \lvert a, b \rangle
  \mapsto
  \lvert a, a \oplus b \rangle.
  $$

If we want to preserve both inputs and store result in a third ancilla qubit:

1. Start with $$\lvert a, b, 0 \rangle.$$
2. Apply CNOT with control $$a$$, target ancilla.
3. Apply CNOT with control $$b$$, target ancilla.

Then third qubit becomes $$a \oplus b$$, and first two are unchanged.

---

## 8. Summary of Week 4

Key points:

- Multi-qubit Hilbert spaces are built via tensor products; dimension grows as $$2^n$$.
- CNOT gate flips a target qubit conditioned on a control qubit; it can create entanglement from superposition.
- Toffoli (CCX) gate is a universal **reversible** gate for classical logic when combined with NOT.
- Classical AND and OR can be embedded reversibly using ancilla bits and Toffoli + X gates.
- Quantum circuits are **reversible by design**, so classical irreversible functions must be represented in a larger reversible space.

Next week (Week 5):

- Deep dive into entanglement:
  - Bell states
  - Correlations
  - Non-locality concepts (Bell inequalities)