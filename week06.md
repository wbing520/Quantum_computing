# Week 6 – Circuit Model: Universality, Circuit Diagrams & State Preparation

## Context

- Audience: $$\text{Undergraduate quantum computing majors}$$
- Duration: $$45 \text{ minutes (lecture)}$$
- Topics:
  - Quantum circuit model of computation
  - Circuit diagrams and notation
  - Universal gate sets
  - State preparation techniques
  - Connection to running Qiskit on real hardware

---

## 1. Quantum Circuit Model

### 1.1 Circuits as Sequences of Unitaries

The **quantum circuit model** describes computation as a sequence of quantum gates acting on qubits.

- State space for $$n$$ qubits:
  $$
  \mathcal{H} = (\mathbb{C}^2)^{\otimes n},\quad
  \dim(\mathcal{H}) = 2^n.
  $$

- A quantum gate acts on one or more qubits:
  - Single-qubit gate: $$U \in \mathbb{C}^{2 \times 2}.$$
  - Two-qubit gate: $$U \in \mathbb{C}^{4 \times 4}.$$
  - In general, $$k$$-qubit gate: $$U \in \mathbb{C}^{2^k \times 2^k}.$$

Each gate is unitary:
$$
U^\dagger U = I.
$$

A circuit on $$n$$ qubits is a product of unitaries:
$$
U_{\text{circuit}}
= U_L U_{L-1} \cdots U_2 U_1,
$$
applied to some initial state (often $$\lvert 0 \rangle^{\otimes n}$$).

---

### 1.2 Measurement

At the end of the circuit, we usually measure some or all qubits in the computational basis.

- Measurement projectors for a single qubit:
  - $$P_0 = \lvert 0 \rangle \langle 0 \rvert,$$
  - $$P_1 = \lvert 1 \rangle \langle 1 \rvert.$$

For $$n$$ qubits, computational basis:
$$
\{\lvert x \rangle : x \in \{0,1\}^n\}.
$$

Measurement outcome $$x$$ occurs with probability:
$$
P(x) = \lvert \langle x \vert \psi_{\text{final}} \rangle \rvert^2.
$$

---

## 2. Circuit Diagrams & Notation

### 2.1 Visual Representation

Conventions:

- Time flows **left to right**.
- Each horizontal line is a qubit.
- Gates drawn as boxes or symbols on lines.

Example: single-qubit H on qubit 0:

```text
q0: ──H──
CNOT (control q0, target q1):

text
q0: ──●──
      │
q1: ──X──
Bell State Circuit (H + CNOT)
text
q0: ──H──●──M──
          │
q1: ─────X──M──
Pre-measurement state:

<!-- ∣Φ+⟩=(∣00⟩+∣11⟩)/ sqrt(2)​ -->

 
Parallel vs Sequential Gates
Example:

text
q0: ──H────X──
q1: ──Z────H──
Step 1: H on q0, Z on q1 (parallel)
Step 2: X on q0, H on q1 (parallel)

Overall:

(X⊗H)(H⊗Z)
(X⊗H)(H⊗Z)

Universal Gate Sets
Universal set:

Any n-qubit unitary can be approximated to arbitrary accuracy using gates from the set.
Examples:

{H,T,CNOT}
{H,T,CNOT}
{H,S,T,CNOT}
{Rx(θ), Rz(ϕ),CNOT}
{Rx​(θ),Rz​(ϕ),CNOT} (continuous)
Need:

Universal single-qubit gates
At least one entangling two-qubit gate
Solovay–Kitaev (Conceptual)
Informal:

Finite universal gate set ⇒ any unitary can be approximated with circuit length polynomial in log(1/ϵ)
log(1/ϵ).

Takeaway:

Discrete gate libraries are enough for efficient approximations.
State Preparation: Start from |0...0⟩
Initial state:

∣
ψ
0
⟩
=
∣
0
⟩
⊗
n
∣ψ 
0
​
 ⟩=∣0⟩ 
⊗n
 
Goal:

∣
ψ
target
⟩
=
U
prep
∣
ψ
0
⟩
∣ψ 
target
​
 ⟩=U 
prep
​
 ∣ψ 
0
​
 ⟩
Example: |+1⟩
Target:

∣
ψ
⟩
=
∣
+
1
⟩
=
1
2
(
∣
0
⟩
+
∣
1
⟩
)
⊗
∣
1
⟩
∣ψ⟩=∣+1⟩= 
2
​
 
1
​
 (∣0⟩+∣1⟩)⊗∣1⟩
Circuit:

Start |00⟩
X on qubit 1 → |01⟩
H on qubit 0 → |+1⟩
Diagram:

text
q0: ──H──
q1: ──X──
Arbitrary Single-Qubit State
Given:

∣
ψ
⟩
=
cos
⁡
(
θ
/
2
)
∣
0
⟩
+
e
i
ϕ
sin
⁡
(
θ
/
2
)
∣
1
⟩
∣ψ⟩=cos(θ/2)∣0⟩+e 
iϕ
 sin(θ/2)∣1⟩
Preparation:

∣
ψ
⟩
=
R
z
(
ϕ
)
R
y
(
θ
)
∣
0
⟩
∣ψ⟩=R 
z
​
 (ϕ)R 
y
​
 (θ)∣0⟩
Measurement in Z basis:

P
(
0
)
=
cos
⁡
2
(
θ
/
2
)
P(0)=cos 
2
 (θ/2)
P
(
1
)
=
sin
⁡
2
(
θ
/
2
)
P(1)=sin 
2
 (θ/2)
Two-Qubit State: |Φ⁺⟩
Target:

∣
Φ
+
⟩
=
1
2
(
∣
00
⟩
+
∣
11
⟩
)
∣Φ 
+
 ⟩= 
2
​
 
1
​
 (∣00⟩+∣11⟩)
Circuit:

Start |00⟩
H on qubit 0
CNOT (0→1)
Logical vs Physical Qubits
Qiskit: logical qubits (q0, q1, …)
Hardware: physical qubits with fixed connectivity
Transpiler:

Maps logical → physical
Decomposes gates into basis gates
Inserts SWAPs as needed
Basis Gates & Transpilation
Device example:

Basis gates:
R
z
(
θ
)
,
R
x
(
π
/
2
)
,
CNOT
R 
z
​
 (θ),R 
x
​
 (π/2),CNOT
Logical gates (like H, S, T) compiled into basis-gate sequences.

Deeper circuits ⇒ more noise
Goal: keep circuits shallow and hardware-friendly.

Workflow: Running on Real Device
Build logical circuit in Qiskit.
Choose backend (simulator or hardware).
Transpile for that backend.
Run job, collect counts.
Compare to ideal simulator.
Discussion / Checkpoint
Questions:

Why do we need an entangling gate for universality?
How would you prepare a product state |ψ⟩⊗|φ⟩ on two qubits?
What is the role of the transpiler in making circuits run on real devices?
Next week:

Quantum ethics:
Macroethics vs microethics
Positionality
Democratization and bias in quantum tech