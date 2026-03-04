---
title: Week 2 – Mathematical Foundations
paginate: true
---

# Week 2
## Mathematical Foundations:
### Linear Algebra, Dirac Notation & Complex Vector Spaces

- Undergraduate quantum computing majors
- 45-minute lecture

---

## Complex Numbers

- Complex number:
  $$
  z = a + i b,\quad a,b \in \mathbb{R},\quad i^2 = -1
  $$
- Conjugate:
  $$
  z^* = a - i b
  $$
- Magnitude:
  $$
  \lvert z \rvert = \sqrt{a^2 + b^2}
  $$
- Polar form:
  $$
  z = r e^{i\phi},\quad r = \lvert z \rvert
  $$
- Euler:
  $$
  e^{i\phi} = \cos \phi + i \sin \phi
  $$

---

## Complex Vectors and Inner Products

Vector in $$\mathbb{C}^n$$:
$$
\mathbf{v} =
\begin{bmatrix}
v_1 \\
\vdots \\
v_n
\end{bmatrix},\quad
v_i \in \mathbb{C}
$$

Conjugate transpose:
$$
\mathbf{v}^\dagger =
\begin{bmatrix}
v_1^* & \dots & v_n^*
\end{bmatrix}
$$

Inner product:
$$
\langle \mathbf{u}, \mathbf{v} \rangle
= \mathbf{u}^\dagger \mathbf{v}
= \sum_i u_i^* v_i
$$

Norm:
$$
\lVert \mathbf{v} \rVert
= \sqrt{\langle \mathbf{v}, \mathbf{v} \rangle}
$$

---

## Example: Inner Product

Let:
$$
\mathbf{u} =
\begin{bmatrix}
1 + i \\
2
\end{bmatrix},\quad
\mathbf{v} =
\begin{bmatrix}
2 \\
- i
\end{bmatrix}
$$

Compute:
$$
\langle \mathbf{u}, \mathbf{v} \rangle
= (1 + i)^* \cdot 2 + 2^* \cdot (-i)
= (1 - i)2 + 2(-i)
= 2 - 2i - 2i
= 2 - 4i
$$

---

## Dirac Notation: Kets

Quantum states as **kets**:

Single qubit:
$$
\lvert \psi \rangle =
\begin{bmatrix}
\alpha \\
\beta
\end{bmatrix},\quad
\lvert \alpha \rvert^2 + \lvert \beta \rvert^2 = 1
$$

Computational basis:
- $$
  \lvert 0 \rangle =
  \begin{bmatrix}
  1 \\
  0
  \end{bmatrix}
  $$
- $$
  \lvert 1 \rangle =
  \begin{bmatrix}
  0 \\
  1
  \end{bmatrix}
  $$

Orthonormality:
- $$\langle 0 \vert 0 \rangle = 1,\quad \langle 1 \vert 1 \rangle = 1$$
- $$\langle 0 \vert 1 \rangle = 0,\quad \langle 1 \vert 0 \rangle = 0$$

---

## Dirac Notation: Bras

Given:
$$
\lvert \psi \rangle =
\begin{bmatrix}
\alpha \\
\beta
\end{bmatrix}
$$

Bra:
$$
\langle \psi \vert = \lvert \psi \rangle^\dagger =
\begin{bmatrix}
\alpha^* & \beta^*
\end{bmatrix}
$$

Inner product:
$$
\langle \phi \vert \psi \rangle
= \sum_i \phi_i^* \psi_i
$$

---

## Inner vs Outer Products

**Inner product**:
$$
\langle \phi \vert \psi \rangle
= \text{complex number}
$$

**Outer product**:
$$
\lvert \psi \rangle \langle \phi \vert
= \text{matrix/operator}
$$

Example:
$$
\lvert \psi \rangle =
\begin{bmatrix}
\psi_1 \\
\psi_2
\end{bmatrix},\quad
\langle \phi \vert =
\begin{bmatrix}
\phi_1^* & \phi_2^*
\end{bmatrix}
$$
$$
\Rightarrow
\lvert \psi \rangle \langle \phi \vert
=
\begin{bmatrix}
\psi_1 \phi_1^* & \psi_1 \phi_2^* \\
\psi_2 \phi_1^* & \psi_2 \phi_2^*
\end{bmatrix}
$$

---

## Projector Example

Projector onto $$\lvert 0 \rangle$$:
$$
P_0 = \lvert 0 \rangle \langle 0 \vert
$$

Matrix:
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
\end{bmatrix}
$$

Acts as:
$$
P_0
\begin{bmatrix}
\alpha \\
\beta
\end{bmatrix}
=
\begin{bmatrix}
\alpha \\
0
\end{bmatrix}
$$

---

## Quantum States and Normalization

State must satisfy:
$$
\lVert \lvert \psi \rangle \rVert^2
= \langle \psi \vert \psi \rangle = 1
$$

Single qubit:
$$
\lvert \psi \rangle =
\begin{bmatrix}
\alpha \\
\beta
\end{bmatrix}
\Rightarrow
\lvert \alpha \rvert^2 + \lvert \beta \rvert^2 = 1
$$

Measurement in $$\{\lvert 0 \rangle, \lvert 1 \rangle\}$$:
- $$P(0) = \lvert \alpha \rvert^2$$
- $$P(1) = \lvert \beta \rvert^2$$

---

## Tensor Products and Multi-Qubit States

Two single-qubit states:
$$
\lvert \psi \rangle = \alpha \lvert 0 \rangle + \beta \lvert 1 \rangle
$$
$$
\lvert \phi \rangle = \gamma \lvert 0 \rangle + \delta \lvert 1 \rangle
$$

Joint state:
$$
\lvert \psi \rangle \otimes \lvert \phi \rangle
=
\alpha \gamma \lvert 00 \rangle
+ \alpha \delta \lvert 01 \rangle
+ \beta \gamma \lvert 10 \rangle
+ \beta \delta \lvert 11 \rangle
$$

Dimension for $$n$$ qubits:
$$
\dim(\mathcal{H}) = 2^n
$$

---

## Example: Tensor Product of Basis States

Compute:
$$
\lvert 0 \rangle \otimes \lvert 1 \rangle
$$

Vectors:
$$
\lvert 0 \rangle =
\begin{bmatrix}
1 \\
0
\end{bmatrix},\quad
\lvert 1 \rangle =
\begin{bmatrix}
0 \\
1
\end{bmatrix}
$$

Tensor:
$$
\lvert 0 \rangle \otimes \lvert 1 \rangle
=
\begin{bmatrix}
0 \\
1 \\
0 \\
0
\end{bmatrix}
= \lvert 01 \rangle
$$

---

## Linear Operators as Matrices

Operator $$A$$ on $$n$$-dimensional space:
$$
A \in \mathbb{C}^{n \times n}
$$

Action:
$$
\lvert \psi' \rangle = A \lvert \psi \rangle
$$

Quantum gates are linear operators; valid time evolution must be **unitary**.

---

## Unitary Operators

Unitary $$U$$ satisfies:
$$
U^\dagger U = U U^\dagger = I
$$

Properties:
- Norm preserving:
  $$
  \lVert U \lvert \psi \rangle \rVert = \lVert \lvert \psi \rangle \rVert
  $$
- Inner product preserving:
  $$
  \langle \phi \vert \psi \rangle
  = \langle \phi' \vert \psi' \rangle
  $$
  where $$\lvert \phi' \rangle = U \lvert \phi \rangle$$, $$\lvert \psi' \rangle = U \lvert \psi \rangle$$.

Physical meaning:
- Quantum evolution of closed systems is unitary.

---

## Example: Pauli X Gate

Pauli X:
$$
X =
\begin{bmatrix}
0 & 1 \\
1 & 0
\end{bmatrix}
$$

Action:
- $$X \lvert 0 \rangle = \lvert 1 \rangle$$
- $$X \lvert 1 \rangle = \lvert 0 \rangle$$

Check unitarity:
$$
X^\dagger = X
$$
$$
X^\dagger X = XX = I
$$

---

## Example: Hadamard Gate

Hadamard:
$$
H = \frac{1}{\sqrt{2}}
\begin{bmatrix}
1 & 1 \\
1 & -1
\end{bmatrix}
$$

Action:
$$
H \lvert 0 \rangle
= \frac{1}{\sqrt{2}}
(\lvert 0 \rangle + \lvert 1 \rangle)
$$
$$
H \lvert 1 \rangle
= \frac{1}{\sqrt{2}}
(\lvert 0 \rangle - \lvert 1 \rangle)
$$

Defines:
- $$\lvert + \rangle
   = \frac{1}{\sqrt{2}}(\lvert 0 \rangle + \lvert 1 \rangle)$$
- $$\lvert - \rangle
   = \frac{1}{\sqrt{2}}(\lvert 0 \rangle - \lvert 1 \rangle)$$

---

## Measurement Example

State:
$$
\lvert \psi \rangle
=
\frac{1}{\sqrt{3}} \lvert 0 \rangle
+ \sqrt{\frac{2}{3}} \lvert 1 \rangle
$$

Probabilities:
$$
P(0) = \left\lvert \frac{1}{\sqrt{3}} \right\rvert^2 = \frac{1}{3}
$$
$$
P(1) = \left\lvert \sqrt{\frac{2}{3}} \right\rvert^2 = \frac{2}{3}
$$

---

## Two-Qubit Example

State:
$$
\lvert \psi \rangle
=
\frac{1}{\sqrt{3}} \lvert 00 \rangle
+ \frac{\sqrt{2}}{\sqrt{3}} \lvert 11 \rangle
$$

Probabilities:
- $$P(00) = \frac{1}{3}$$
- $$P(11) = \frac{2}{3}$$
- $$P(01) = P(10) = 0$$

---

## Discussion / Checkpoint

Questions:

1. Why must valid quantum gates be unitary?
2. What is the dimension of the state space for $$n$$ qubits?
3. How does the tensor product differ from ordinary vector addition?

Next week:

- Single-qubit gates
- Bloch sphere representation
- Geometric view of quantum states