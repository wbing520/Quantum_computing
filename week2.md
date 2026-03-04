# Week 2 – Mathematical Foundations: Linear Algebra, Dirac Notation & Complex Vector Spaces

## Context

- Audience: $$\text{Undergraduate quantum computing majors}$$
- Duration: $$45 \text{ minutes (lecture)}$$
- Related exercises: Hilbert space and state-vector calculations

---

## 1. Complex Numbers and Vectors

### 1.1 Complex Numbers Refresher

A complex number has the form:
$$
z = a + i b,
\quad a, b \in \mathbb{R},
\quad i^2 = -1.
$$

- Complex conjugate:
  $$
  z^* = a - i b.
  $$
- Magnitude:
  $$
  \lvert z \rvert = \sqrt{a^2 + b^2}.
  $$

We often use the **polar form**:
$$
z = r e^{i\phi},
\quad r = \lvert z \rvert,
\quad \phi \in \mathbb{R}.
$$

Euler’s formula:
$$
e^{i\phi} = \cos \phi + i \sin \phi.
$$

---

### 1.2 Complex Vectors

A complex vector in $$\mathbb{C}^n$$ is written as:
$$
\mathbf{v} =
\begin{bmatrix}
v_1 \\
v_2 \\
\vdots \\
v_n
\end{bmatrix},
\quad v_i \in \mathbb{C}.
$$

The **conjugate transpose** (also called Hermitian adjoint) of $$\mathbf{v}$$ is:
$$
\mathbf{v}^\dagger =
\begin{bmatrix}
v_1^* & v_2^* & \dots & v_n^*
\end{bmatrix}.
$$

The **inner product** of two vectors $$\mathbf{u}, \mathbf{v} \in \mathbb{C}^n$$ is:
$$
\langle \mathbf{u}, \mathbf{v} \rangle
= \mathbf{u}^\dagger \mathbf{v}
= \sum_{i=1}^n u_i^* v_i.
$$

**Properties:**

- $$\langle \mathbf{u}, \mathbf{v} \rangle
  = \langle \mathbf{v}, \mathbf{u} \rangle^*.$$
- $$\langle \mathbf{v}, \mathbf{v} \rangle \ge 0,$$ and equals $$0$$ only if $$\mathbf{v} = \mathbf{0}.$$

The **norm** of $$\mathbf{v}$$ is:
$$
\lVert \mathbf{v} \rVert
= \sqrt{\langle \mathbf{v}, \mathbf{v} \rangle}
= \sqrt{\sum_i \lvert v_i \rvert^2}.
$$

---

### 1.3 Example: Inner Product Computation

Let:
$$
\mathbf{u} =
\begin{bmatrix}
1 + i \\
2
\end{bmatrix},
\quad
\mathbf{v} =
\begin{bmatrix}
2 \\
- i
\end{bmatrix}.
$$

Compute:
$$
\langle \mathbf{u}, \mathbf{v} \rangle
= (1 + i)^* \cdot 2
+ (2)^* \cdot (-i).
$$

We have:
- $$(1 + i)^* = 1 - i,$$
- $$2^* = 2.$$

Thus:
$$
\langle \mathbf{u}, \mathbf{v} \rangle
= (1 - i) \cdot 2
+ 2 \cdot (-i)
= 2 - 2i - 2i
= 2 - 4i.
$$

---

## 2. Dirac Notation: Bras and Kets

### 2.1 Kets as Column Vectors

In quantum mechanics, a pure state is represented by a **ket**:
$$
\lvert \psi \rangle.
$$

For a single qubit, we can write:
$$
\lvert \psi \rangle
=
\begin{bmatrix}
\alpha \\
\beta
\end{bmatrix},
\quad
\alpha, \beta \in \mathbb{C},
\quad
\lvert \alpha \rvert^2 + \lvert \beta \rvert^2 = 1.
$$

Standard basis for a single qubit:
- $$\lvert 0 \rangle
   =
   \begin{bmatrix}
   1 \\
   0
   \end{bmatrix},$$
- $$\lvert 1 \rangle
   =
   \begin{bmatrix}
   0 \\
   1
   \end{bmatrix}.$$

These states satisfy:
- $$\langle 0 \vert 0 \rangle = 1,$$
- $$\langle 1 \vert 1 \rangle = 1,$$
- $$\langle 0 \vert 1 \rangle = 0,$$
- $$\langle 1 \vert 0 \rangle = 0.$$

---

### 2.2 Bras as Row Vectors

The **bra** $$\langle \psi \vert$$ is defined as the conjugate transpose of $$\lvert \psi \rangle$$:
$$
\langle \psi \vert
= \left( \lvert \psi \rangle \right)^\dagger.
$$

If:
$$
\lvert \psi \rangle
=
\begin{bmatrix}
\alpha \\
\beta
\end{bmatrix},
$$
then:
$$
\langle \psi \vert
=
\begin{bmatrix}
\alpha^* & \beta^*
\end{bmatrix}.
$$

---

### 2.3 Inner and Outer Products in Dirac Notation

**Inner product:**

Given $$\lvert \phi \rangle$$ and $$\lvert \psi \rangle$$:
$$
\langle \phi \vert \psi \rangle
= (\lvert \phi \rangle)^\dagger \lvert \psi \rangle
= \sum_i \phi_i^* \psi_i.
$$

This is a **complex number**.

**Outer product:**

Given $$\lvert \psi \rangle$$ and $$\lvert \phi \rangle$$:
$$
\lvert \psi \rangle \langle \phi \vert
$$
is an operator (matrix) whose action can map vectors to vectors.

Example for a 2D system:

If:
$$
\lvert \psi \rangle
=
\begin{bmatrix}
\psi_1 \\
\psi_2
\end{bmatrix},
\quad
\langle \phi \vert
=
\begin{bmatrix}
\phi_1^* & \phi_2^*
\end{bmatrix},
$$
then:
$$
\lvert \psi \rangle \langle \phi \vert
=
\begin{bmatrix}
\psi_1 \phi_1^* & \psi_1 \phi_2^* \\
\psi_2 \phi_1^* & \psi_2 \phi_2^*
\end{bmatrix}.
$$

---

### 2.4 Projector Example

The **projector** onto state $$\lvert 0 \rangle$$ is:
$$
P_0 = \lvert 0 \rangle \langle 0 \vert.
$$

In matrix form:
$$
\lvert 0 \rangle
=
\begin{bmatrix}
1 \\
0
\end{bmatrix},
\quad
\langle 0 \vert
=
\begin{bmatrix}
1 & 0
\end{bmatrix}.
$$

Thus:
$$
P_0 = 
\begin{bmatrix}
1 \\
0
\end{bmatrix}
\begin{bmatrix}
1 & 0
\end{bmatrix}
=
\begin{bmatrix}
1 & 0 \\
0 & 0
\end{bmatrix}.
$$

If we apply $$P_0$$ to an arbitrary state:
$$
\lvert \psi \rangle
=
\begin{bmatrix}
\alpha \\
\beta
\end{bmatrix},
$$
we get:
$$
P_0 \lvert \psi \rangle
=
\begin{bmatrix}
\alpha \\
0
\end{bmatrix},
$$
which corresponds to projecting onto the $$\lvert 0 \rangle$$ component.

---

## 3. Quantum States as Vectors in Hilbert Space

### 3.1 Norm and Normalization of States

A physical quantum state $$\lvert \psi \rangle$$ must be **normalized**:
$$
\lVert \lvert \psi \rangle \rVert^2
= \langle \psi \vert \psi \rangle
= 1.
$$

For a single qubit:
$$
\lvert \psi \rangle
=
\begin{bmatrix}
\alpha \\
\beta
\end{bmatrix}
\Rightarrow
\langle \psi \vert \psi \rangle
= \lvert \alpha \rvert^2 + \lvert \beta \rvert^2 = 1.
$$

Interpretation:

- $$\lvert \alpha \rvert^2$$ is the probability of measuring outcome $$0$$.
- $$\lvert \beta \rvert^2$$ is the probability of measuring outcome $$1$$.

---

### 3.2 Multi-Qubit States and Tensor Products

For multiple qubits, the state space is constructed using the **tensor product**.

If we have two single-qubit states:
- $$\lvert \psi \rangle
   =
   \alpha \lvert 0 \rangle + \beta \lvert 1 \rangle,$$
- $$\lvert \phi \rangle
   =
   \gamma \lvert 0 \rangle + \delta \lvert 1 \rangle,$$
then the joint state of the two qubits is:
$$
\lvert \psi \rangle \otimes \lvert \phi \rangle
=
\alpha \gamma \lvert 00 \rangle
+ \alpha \delta \lvert 01 \rangle
+ \beta \gamma \lvert 10 \rangle
+ \beta \delta \lvert 11 \rangle.
$$

In vector form, with basis $$\{\lvert 00 \rangle, \lvert 01 \rangle, \lvert 10 \rangle, \lvert 11 \rangle\}$$:
$$
\lvert \psi \rangle \otimes \lvert \phi \rangle
=
\begin{bmatrix}
\alpha \gamma \\
\alpha \delta \\
\beta \gamma \\
\beta \delta
\end{bmatrix}.
$$

**Dimension:**

- Single qubit: $$\dim(\mathcal{H}) = 2.$$
- $$n$$ qubits: $$\dim(\mathcal{H}) = 2^n.$$

---

### 3.3 Example: Tensor Product of Basis States

Compute:
$$
\lvert 0 \rangle \otimes \lvert 1 \rangle.
$$

We have:
- $$\lvert 0 \rangle
   =
   \begin{bmatrix}
   1 \\
   0
   \end{bmatrix},$$
- $$\lvert 1 \rangle
   =
   \begin{bmatrix}
   0 \\
   1
   \end{bmatrix}.$$

Tensor product:
$$
\lvert 0 \rangle \otimes \lvert 1 \rangle
=
\begin{bmatrix}
1 \\
0
\end{bmatrix}
\otimes
\begin{bmatrix}
0 \\
1
\end{bmatrix}
=
\begin{bmatrix}
1 \cdot 0 \\
1 \cdot 1 \\
0 \cdot 0 \\
0 \cdot 1
\end{bmatrix}
=
\begin{bmatrix}
0 \\
1 \\
0 \\
0
\end{bmatrix}.
$$

This corresponds to $$\lvert 01 \rangle$$ in the standard ordering
$$
\lvert 00 \rangle, \lvert 01 \rangle, \lvert 10 \rangle, \lvert 11 \rangle.
$$

---

## 4. Linear Operators and Unitarity

### 4.1 Operators as Matrices

A linear operator $$A$$ acting on an $$n$$-dimensional Hilbert space can be represented as an $$n \times n$$ matrix.

Action on a state:
$$
\lvert \psi' \rangle = A \lvert \psi \rangle.
$$

Quantum evolution (ignoring measurement) must preserve normalization. This motivates **unitary** operators.

---

### 4.2 Unitary Operators

A matrix $$U$$ is **unitary** if:
$$
U^\dagger U = U U^\dagger = I.
$$

Consequences:

- Norm preservation:
  $$
  \lVert U \lvert \psi \rangle \rVert^2
  = \langle \psi \vert U^\dagger U \lvert \psi \rangle
  = \langle \psi \vert I \lvert \psi \rangle
  = \lVert \lvert \psi \rangle \rVert^2.
  $$
- Inner products preserved:
  $$
  \langle \phi \vert \psi \rangle
  = \langle \phi \vert U^\dagger U \vert \psi \rangle
  = \langle \phi' \vert \psi' \rangle,
  $$
  where $$\lvert \phi' \rangle = U \lvert \phi \rangle$$ and $$\lvert \psi' \rangle = U \lvert \psi \rangle.$$

**Interpretation:**

- Unitary operators are the quantum analogue of rotations (possibly with complex phases).
- Time evolution in closed quantum systems is unitary.

---

### 4.3 Example: Pauli X Gate

The Pauli X gate is defined as:
$$
X =
\begin{bmatrix}
0 & 1 \\
1 & 0
\end{bmatrix}.
$$

Check action on basis states:

- $$X \lvert 0 \rangle
   =
   \begin{bmatrix}
   0 & 1 \\
   1 & 0
   \end{bmatrix}
   \begin{bmatrix}
   1 \\
   0
   \end{bmatrix}
   =
   \begin{bmatrix}
   0 \\
   1
   \end{bmatrix}
   = \lvert 1 \rangle.$$

- $$X \lvert 1 \rangle
   =
   \begin{bmatrix}
   0 & 1 \\
   1 & 0
   \end{bmatrix}
   \begin{bmatrix}
   0 \\
   1
   \end{bmatrix}
   =
   \begin{bmatrix}
   1 \\
   0
   \end{bmatrix}
   = \lvert 0 \rangle.$$

Check unitarity:

Compute:
$$
X^\dagger = X^T = X
=
\begin{bmatrix}
0 & 1 \\
1 & 0
\end{bmatrix}.
$$

Then:
$$
X^\dagger X =
\begin{bmatrix}
0 & 1 \\
1 & 0
\end{bmatrix}
\begin{bmatrix}
0 & 1 \\
1 & 0
\end{bmatrix}
=
\begin{bmatrix}
1 & 0 \\
0 & 1
\end{bmatrix}
= I.
$$

Thus, $$X$$ is unitary.

---

### 4.4 Example: Hadamard Gate

The Hadamard gate:
$$
H = \frac{1}{\sqrt{2}}
\begin{bmatrix}
1 & 1 \\
1 & -1
\end{bmatrix}.
$$

Action on basis states:

- $$
  H \lvert 0 \rangle
  = \frac{1}{\sqrt{2}}
  \begin{bmatrix}
  1 & 1 \\
  1 & -1
  \end{bmatrix}
  \begin{bmatrix}
  1 \\
  0
  \end{bmatrix}
  =
  \frac{1}{\sqrt{2}}
  \begin{bmatrix}
  1 \\
  1
  \end{bmatrix}
  = \frac{1}{\sqrt{2}}
  (\lvert 0 \rangle + \lvert 1 \rangle).
  $$

- $$
  H \lvert 1 \rangle
  = \frac{1}{\sqrt{2}}
  \begin{bmatrix}
  1 & 1 \\
  1 & -1
  \end{bmatrix}
  \begin{bmatrix}
  0 \\
  1
  \end{bmatrix}
  =
  \frac{1}{\sqrt{2}}
  \begin{bmatrix}
  1 \\
  -1
  \end{bmatrix}
  = \frac{1}{\sqrt{2}}
  (\lvert 0 \rangle - \lvert 1 \rangle).
  $$

These are often denoted:
- $$\lvert + \rangle
   = \frac{1}{\sqrt{2}}
   (\lvert 0 \rangle + \lvert 1 \rangle),$$
- $$\lvert - \rangle
   = \frac{1}{\sqrt{2}}
   (\lvert 0 \rangle - \lvert 1 \rangle).$$

Check unitarity:
$$
H^\dagger H = I.
$$
(Students can verify this by matrix multiplication.)

---

## 5. Example Calculations and Exercises

### 5.1 Probability of Measurement Outcomes

Given a single-qubit state:
$$
\lvert \psi \rangle
=
\alpha \lvert 0 \rangle + \beta \lvert 1 \rangle,
\quad
\lvert \alpha \rvert^2 + \lvert \beta \rvert^2 = 1,
$$
if we measure in the computational basis $$\{\lvert 0 \rangle, \lvert 1 \rangle\}$$, then:

- $$P(0) = \lvert \alpha \rvert^2,$$
- $$P(1) = \lvert \beta \rvert^2.$$

Example:

Let:
$$
\lvert \psi \rangle
=
\frac{1}{\sqrt{3}} \lvert 0 \rangle
+ \sqrt{\frac{2}{3}} \lvert 1 \rangle.
$$

Check normalization:
$$
\left\lvert \frac{1}{\sqrt{3}} \right\rvert^2
+ \left\lvert \sqrt{\frac{2}{3}} \right\rvert^2
= \frac{1}{3} + \frac{2}{3}
= 1.
$$

Measurement probabilities:

- $$P(0) = 1/3,$$
- $$P(1) = 2/3.$$

---

### 5.2 Two-Qubit Example

Consider the state:
$$
\lvert \psi \rangle
=
\frac{1}{\sqrt{3}} \lvert 00 \rangle
+ \frac{\sqrt{2}}{\sqrt{3}} \lvert 11 \rangle.
$$

Check normalization:
$$
\left\lvert \frac{1}{\sqrt{3}} \right\rvert^2
+ \left\lvert \frac{\sqrt{2}}{\sqrt{3}} \right\rvert^2
= \frac{1}{3} + \frac{2}{3}
= 1.
$$

Measurement probabilities in basis $$\{\lvert 00 \rangle, \lvert 01 \rangle, \lvert 10 \rangle, \