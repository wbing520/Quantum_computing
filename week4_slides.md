---
title: Week 4 – Multi-Qubit Gates & Reversible Logic
paginate: true
---

# Week 4
## Multi-Qubit Gates:
### CNOT, Toffoli & Reversible Logic

- Undergraduate quantum computing majors
- 45-minute lecture

---

## Two-Qubit Hilbert Space

Two qubits:

- Space:
  $$
  \mathcal{H} = \mathcal{H}_2 \otimes \mathcal{H}_2
  $$
- Dimension:
  $$
  \dim(\mathcal{H}) = 2^2 = 4
  $$

Basis:
$$
\{\lvert 00 \rangle, \lvert 01 \rangle, \lvert 10 \rangle, \lvert 11 \rangle\}
$$

General state:
$$
\lvert \psi \rangle =
\sum_{i,j \in \{0,1\}} \alpha_{ij} \lvert ij \rangle
$$
with
$$
\sum_{i,j} |\alpha_{ij}|^2 = 1
$$

---

## CNOT Gate (Definition)

Control = first qubit, target = second.

Action on basis:

- $$\lvert 00 \rangle \to \lvert 00 \rangle$$
- $$\lvert 01 \rangle \to \lvert 01 \rangle$$
- $$\lvert 10 \rangle \to \lvert 11 \rangle$$
- $$\lvert 11 \rangle \to \lvert 10 \rangle$$

Flip target iff control = 1.

---

## CNOT Matrix

In basis $$\{\lvert 00 \rangle, \lvert 01 \rangle, \lvert 10 \rangle, \lvert 11 \rangle\}$$:

$$
\text{CNOT} =
\begin{bmatrix}
1 & 0 & 0 & 0 \\
0 & 1 & 0 & 0 \\
0 & 0 & 0 & 1 \\
0 & 0 & 1 & 0
\end{bmatrix}
$$

Unitary:
$$
\text{CNOT}^\dagger \text{CNOT} = I_4
$$

---

## CNOT and Entanglement

Start in:
$$
\lvert \psi_0 \rangle = \lvert 00 \rangle
$$

Apply H to first qubit:
$$
(H \otimes I) \lvert 00 \rangle
= \frac{1}{\sqrt{2}}(\lvert 00 \rangle + \lvert 10 \rangle)
$$

Then CNOT:
$$
\lvert \psi_2 \rangle
= \frac{1}{\sqrt{2}}(\lvert 00 \rangle + \lvert 11 \rangle)
= \lvert \Phi^+ \rangle
$$

This Bell state cannot be written as a product state.

---

## Toffoli (CCX) Gate

Three qubits:

- Two controls, one target.

Action:
$$
\lvert a, b, c \rangle
\mapsto
\lvert a, b, c \oplus (a \land b) \rangle
$$

- If $$a = b = 1$$: flip $$c$$.
- Else: do nothing.

Reversible:
- Each input basis state maps to a unique basis state.

---

## Toffoli Truth Table (Summary)

Selected entries:

- $$\lvert 000 \rangle \to \lvert 000 \rangle$$  
- $$\lvert 001 \rangle \to \lvert 001 \rangle$$  
- $$\lvert 010 \rangle \to \lvert 010 \rangle$$  
- $$\lvert 011 \rangle \to \lvert 011 \rangle$$  
- $$\lvert 100 \rangle \to \lvert 100 \rangle$$  
- $$\lvert 101 \rangle \to \lvert 101 \rangle$$  
- $$\lvert 110 \rangle \to \lvert 111 \rangle$$  
- $$\lvert 111 \rangle \to \lvert 110 \rangle$$  

No two inputs map to the same output.

---

## Reversible vs Irreversible Gates

Classical AND:

- Input: $$a,b$$
- Output: $$c = a \land b$$
- Irreversible: many inputs share same output.

Quantum gates must be **unitary** (reversible).

Solution:
- Embed irreversible functions into larger reversible transformations with ancilla bits.

---

## AND via Toffoli

Goal:
$$
\lvert a, b, 0 \rangle \mapsto \lvert a, b, a \land b \rangle
$$

Circuit:

1. Inputs: $$a, b$$; ancilla $$c = 0$$
2. Toffoli with controls = $$a, b$$; target = $$c$$

Result:
- If $$a = b = 1$$: $$c \to 1$$
- Otherwise: $$c \to 0$$

Preserves $$a, b$$ (reversible embedding of AND).

---

## OR via Toffoli and X

Use De Morgan:

$$
a \lor b = \neg(\neg a \land \neg b)
$$

Steps:

1. X on $$a, b$$: $$a \to \neg a, b \to \neg b$$
2. Toffoli on $$\neg a, \neg b$$ → target ancilla $$c$$
3. X on $$c$$: $$c \to \neg c$$
4. X on $$a, b$$ again to restore original $$a, b$$

Net effect:
$$
c_{\text{out}} = a \lor b
$$

---

## CNOT as Classical Operation

CNOT (control = $$a$$, target = $$b$$):

$$
\lvert a, b \rangle \mapsto \lvert a, a \oplus b \rangle
$$

Truth table (a, b → a, a⊕b):

- $$(0,0) \to (0,0)$$
- $$(0,1) \to (0,1)$$
- $$(1,0) \to (1,1)$$
- $$(1,1) \to (1,0)$$

Reversible: invertible mapping.

---

## Copying Classical Bits with CNOT

Given:
$$
\lvert a \rangle \otimes \lvert 0 \rangle
$$

CNOT with control = first qubit:

- If $$a=0$$: $$\lvert 00 \rangle \to \lvert 00 \rangle$$
- If $$a=1$$: $$\lvert 10 \rangle \to \lvert 11 \rangle$$

We effectively copy the classical bit value to second qubit.

Note: does **not** violate no-cloning theorem (works only for known basis states).

---

## Example Reversible Function (XOR)

Function:
$$
f(a,b) = a \oplus b
$$

Implementation:

- Start: $$\lvert a, b, 0 \rangle$$
- Apply CNOT with control = $$a$$, target = ancilla
- Apply CNOT with control = $$b$$, target = ancilla

Ancilla becomes $$a \oplus b$$; $$a, b$$ are preserved.

---

## Discussion / Checkpoint

Questions:

1. Why must quantum gates be reversible, while many classical gates are not?
2. How can we embed an irreversible classical function into a reversible quantum circuit?
3. How does CNOT create entanglement when applied to superposition states?

Next week:

- Entanglement in depth:
  - Bell states
  - EPR pairs
  - Non-local correlations