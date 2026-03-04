# Week 3 – Single-Qubit Gates & the Bloch Sphere

## Context

- Audience: $$\text{Undergraduate quantum computing majors}$$
- Duration: $$45 \text{ minutes (lecture)}$$
- Topics:
  - Standard single-qubit gates: $$X, Y, Z, H$$
  - Rotation gates $$R_x, R_y, R_z$$
  - Global vs relative phase
  - Bloch sphere representation and geometry

---

## 1. Single-Qubit Gates as Unitary Matrices

### 1.1 Pauli Matrices

The three Pauli matrices are:

- Pauli X:
  $$
  X =
  \begin{bmatrix}
  0 & 1 \\
  1 & 0
  \end{bmatrix}
  $$
- Pauli Y:
  $$
  Y =
  \begin{bmatrix}
  0 & -i \\
  i & 0
  \end{bmatrix}
  $$
- Pauli Z:
  $$
  Z =
  \begin{bmatrix}
  1 & 0 \\
  0 & -1
  \end{bmatrix}
  $$

These are Hermitian and unitary:

- $$X^\dagger = X, \quad X^2 = I,$$
- $$Y^\dagger = Y, \quad Y^2 = I,$$
- $$Z^\dagger = Z, \quad Z^2 = I.$$

They generate rotations on the Bloch sphere (up to global phase).

---

### 1.2 Action on Computational Basis

Recall:
- $$\lvert 0 \rangle =
   \begin{bmatrix}
   1 \\
   0
   \end{bmatrix}$$
- $$\lvert 1 \rangle =
   \begin{bmatrix}
   0 \\
   1
   \end{bmatrix}$$

**X gate:**

- $$X \lvert 0 \rangle = \lvert 1 \rangle,$$
- $$X \lvert 1 \rangle = \lvert 0 \rangle.$$

It acts as a classical NOT in the computational basis.

**Z gate:**

- $$Z \lvert 0 \rangle = + \lvert 0 \rangle,$$
- $$Z \lvert 1 \rangle = - \lvert 1 \rangle.$$

Z flips the **phase** of $$\lvert 1 \rangle$$.

**Y gate:**

- $$Y \lvert 0 \rangle = i \lvert 1 \rangle,$$
- $$Y \lvert 1 \rangle = -i \lvert 0 \rangle.$$

Y combines bit-flip and phase-flip (up to phase factors).

---

### 1.3 Hadamard Gate

The Hadamard gate is:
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
  = \frac{1}{\sqrt{2}}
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
  = \frac{1}{\sqrt{2}}
    \begin{bmatrix}
    1 \\
    -1
    \end{bmatrix}
  = \frac{1}{\sqrt{2}}
    (\lvert 0 \rangle - \lvert 1 \rangle).
  $$

Define:
- $$\lvert + \rangle
   = \frac{1}{\sqrt{2}} (\lvert 0 \rangle + \lvert 1 \rangle),$$
- $$\lvert - \rangle
   = \frac{1}{\sqrt{2}} (\lvert 0 \rangle - \lvert 1 \rangle).$$

Then:
- $$H \lvert 0 \rangle = \lvert + \rangle,$$
- $$H \lvert 1 \rangle = \lvert - \rangle.$$

Measurement probabilities for $$H \lvert 0 \rangle$$ in computational basis:

- $$P(0) = \lvert 1/\sqrt{2} \rvert^2 = 1/2,$$
- $$P(1) = \lvert 1/\sqrt{2} \rvert^2 = 1/2.$$

---

## 2. Rotation Gates

### 2.1 General Form

Rotations around the $$x, y, z$$ axes of the Bloch sphere are implemented by:

- $$
  R_x(\theta)
  =
  \begin{bmatrix}
  \cos(\theta/2) & -i \sin(\theta/2) \\
  -i \sin(\theta/2) & \cos(\theta/2)
  \end{bmatrix}
  $$

- $$
  R_y(\theta)
  =
  \begin{bmatrix}
  \cos(\theta/2) & -\sin(\theta/2) \\
  \sin(\theta/2) & \cos(\theta/2)
  \end{bmatrix}
  $$

- $$
  R_z(\theta)
  =
  \begin{bmatrix}
  e^{-i\theta/2} & 0 \\
  0 & e^{i\theta/2}
  \end{bmatrix}
  $$

These can be written compactly as:
$$
R_n(\theta) = e^{-i \theta \sigma_n / 2},
$$
where $$\sigma_n$$ is the corresponding Pauli matrix $$X, Y, Z$$.

---

### 2.2 Example: $$R_x(\pi)$$ and Relation to X

Compute $$R_x(\pi)$$:

- $$\cos(\pi/2) = 0,$$
- $$\sin(\pi/2) = 1.$$

So:
$$
R_x(\pi)
=
\begin{bmatrix}
0 & -i \\
- i & 0
\end{bmatrix}
= -i
\begin{bmatrix}
0 & 1 \\
1 & 0
\end{bmatrix}
= -i X.
$$

Thus, $$R_x(\pi)$$ implements the same transformation as $$X$$ up to a **global phase** factor $$-i$$.

Global phase does not affect measurement probabilities.

---

### 2.3 Example: $$R_z(\theta)$$ as Phase Shift

For state $$\lvert 0 \rangle$$:
$$
R_z(\theta) \lvert 0 \rangle
=
\begin{bmatrix}
e^{-i\theta/2} & 0 \\
0 & e^{i\theta/2}
\end{bmatrix}
\begin{bmatrix}
1 \\
0
\end{bmatrix}
=
\begin{bmatrix}
e^{-i\theta/2} \\
0
\end{bmatrix}
= e^{-i\theta/2} \lvert 0 \rangle.
$$

For state $$\lvert 1 \rangle$$:
$$
R_z(\theta) \lvert 1 \rangle
=
\begin{bmatrix}
0 \\
e^{i\theta/2}
\end{bmatrix}
= e^{i\theta/2} \lvert 1 \rangle.
$$

Relative phase between $$\lvert 0 \rangle$$ and $$\lvert 1 \rangle$$ changes by $$e^{i\theta}$$.

---

## 3. Global Phase vs Relative Phase

### 3.1 Global Phase

If $$\lvert \psi \rangle$$ is a state, then $$e^{i\phi} \lvert \psi \rangle$$ represents the **same physical state**.

Measurement probabilities are unchanged:

- Suppose:
  $$
  \lvert \psi \rangle = \alpha \lvert 0 \rangle + \beta \lvert 1 \rangle.
  $$
- Multiply by $$e^{i\phi}$$:
  $$
  e^{i\phi} \lvert \psi \rangle
  =
  (e^{i\phi} \alpha) \lvert 0 \rangle
  + (e^{i\phi} \beta) \lvert 1 \rangle.
  $$

Probabilities:

- $$P(0) = \lvert \alpha \rvert^2 = \lvert e^{i\phi} \alpha \rvert^2,$$
- $$P(1) = \lvert \beta \rvert^2 = \lvert e^{i\phi} \beta \rvert^2.$$

So global phase is **unobservable**.

---

### 3.2 Relative Phase Matters

Consider:

- $$\lvert + \rangle
   = \frac{1}{\sqrt{2}} (\lvert 0 \rangle + \lvert 1 \rangle),$$
- $$\lvert - \rangle
   = \frac{1}{\sqrt{2}} (\lvert 0 \rangle - \lvert 1 \rangle).$$

These differ by a **relative sign** (phase $$\pi$$) between components.

In computational basis, both yield:

- $$P(0) = 1/2,$$
- $$P(1) = 1/2.$$

But if we measure in the $$\{\lvert + \rangle, \lvert - \rangle\}$$ basis:

- $$\lvert + \rangle$$ gives $$P(+)=1, P(-)=0,$$
- $$\lvert - \rangle$$ gives $$P(+)=0, P(-)=1.$$

So relative phase affects interference and measurement in different bases.

---

## 4. Bloch Sphere Representation

### 4.1 Parametrizing a Single-Qubit State

Any pure qubit state (up to global phase) can be written as:
$$
\lvert \psi \rangle
=
\cos\left(\frac{\theta}{2}\right) \lvert 0 \rangle
+ e^{i\phi} \sin\left(\frac{\theta}{2}\right) \lvert 1 \rangle,
$$
where:
- $$0 \le \theta \le \pi,$$
- $$0 \le \phi < 2\pi.$$

This form is normalized by construction:
$$
\left\lvert \cos\left(\frac{\theta}{2}\right) \right\rvert^2
+
\left\lvert e^{i\phi} \sin\left(\frac{\theta}{2}\right) \right\rvert^2
=
\cos^2\left(\frac{\theta}{2}\right)
+ \sin^2\left(\frac{\theta}{2}\right)
= 1.
$$

We map $$\lvert \psi \rangle$$ to a point on the **unit sphere** in $$\mathbb{R}^3$$ via:
$$
(x, y, z)
=
(\sin \theta \cos \phi,\;
 \sin \theta \sin \phi,\;
 \cos \theta).
$$

---

### 4.2 Examples on the Bloch Sphere

- $$\lvert 0 \rangle$$:
  - Corresponds to $$\theta = 0$$.
  - Then:
    $$
    (x, y, z) = (0, 0, 1),
    $$
    the **north pole**.

- $$\lvert 1 \rangle$$:
  - Corresponds to $$\theta = \pi$$.
  - Then:
    $$
    (x, y, z) = (0, 0, -1),
    $$
    the **south pole**.

- $$\lvert + \rangle
   = \frac{1}{\sqrt{2}}
     (\lvert 0 \rangle + \lvert 1 \rangle).$$

  Compare with general form:
  $$
  \cos\left(\frac{\theta}{2}\right) = \frac{1}{\sqrt{2}},
  \quad
  \sin\left(\frac{\theta}{2}\right) = \frac{1}{\sqrt{2}},
  \quad
  \phi = 0.
  $$

  This gives $$\theta = \pi/2, \phi = 0$$, so:
  $$
  (x, y, z) = (1, 0, 0).
  $$

- $$\lvert - \rangle
   = \frac{1}{\sqrt{2}}
     (\lvert 0 \rangle - \lvert 1 \rangle)$$

  corresponds to $$\theta = \pi/2, \phi = \pi$$, giving:
  $$
  (x, y, z) = (-1, 0, 0).
  $$

---

### 4.3 Gates as Rotations on the Bloch Sphere

Single-qubit unitaries (with determinant 1 up to global phase) correspond to rotations of the Bloch vector.

Examples:

- X gate:
  - Rotates the Bloch vector by $$\pi$$ around the **x-axis**.
  - Maps north pole $$\lvert 0 \rangle$$ to south pole $$\lvert 1 \rangle$$.

- Z gate:
  - Rotates by $$\pi$$ around the **z-axis**.
  - Maps $$\lvert + \rangle$$ to $$\lvert - \rangle$$ (flips x-axis direction).

- H gate:
  - Maps:
    - $$\lvert 0 \rangle$$ (north pole) to $$\lvert + \rangle$$ (x-axis).
    - $$\lvert 1 \rangle$$ (south pole) to $$\lvert - \rangle$$ (negative x-axis).
  - Geometrically, it is a rotation that takes the z-axis to the x-axis.

---

### 4.4 Visual Intuition

Using the Bloch sphere, we can think of single-qubit operations as:

- Rotations about axes:
  - $$R_x(\theta)$$: rotate around x-axis by angle $$\theta$$.
  - $$R_y(\theta)$$: rotate around y-axis.
  - $$R_z(\theta)$$: rotate around z-axis.
- Composition of rotations = sequence of gates.

This geometric picture is very useful:

- For understanding interference and phase.
- For designing and debugging single-qubit parts of algorithms.

---

## 5. Example Calculations / In-Class Exercises

### 5.1 Exercise: Measurement Probabilities

Given:
$$
\lvert \psi \rangle
=
\cos\left(\frac{\theta}{2}\right) \lvert 0 \rangle
+ e^{i\phi} \sin\left(\frac{\theta}{2}\right) \lvert 1 \rangle,
$$
what are the probabilities of measuring $$0$$ and $$1$$ in the computational basis?

Answer:

- $$P(0) = \cos^2(\theta/2),$$
- $$P(1) = \sin^2(\theta/2).$$

Note that $$\phi$$ does not appear, because measurement is in the computational basis.

---

### 5.2 Exercise: Effect of $$R_z(\theta)$$ on $$\lvert + \rangle$$

Start from:
$$
\lvert + \rangle
=
\frac{1}{\sqrt{2}}(\lvert 0 \rangle + \lvert 1 \rangle).
$$

Apply $$R_z(\theta)$$:
$$
R_z(\theta) \lvert + \rangle
=
\frac{1}{\sqrt{2}}
\left(
e^{-i\theta/2} \lvert 0 \rangle
+ e^{i\theta/2} \lvert 1 \rangle
\right).
$$

Factor out a global phase $$e^{-i\theta/2}$$:
$$
R_z(\theta) \lvert + \rangle
=
e^{-i\theta/2}
\frac{1}{\sqrt{2}}
\left(
\lvert 0 \rangle
+ e^{i\theta} \lvert 1 \rangle
\right).
$$

Global phase can be ignored physically, but the **relative phase** $$e^{i\theta}$$ changes interference in other bases.

---

## 6. Summary of Week 3

Key points:

- Single-qubit gates $$X, Y, Z, H$$ are unitary matrices acting on $$\mathbb{C}^2$$.
- Rotation gates $$R_x, R_y, R_z$$ implement continuous rotations around Bloch sphere axes.
- Global phase is unobservable; relative phase is crucial.
- Any pure qubit state can be represented by a point on the Bloch sphere via angles $$\theta, \phi$$.
- Single-qubit gates correspond to geometric rotations of the Bloch vector.

Next week (Week 4):

- Multi-qubit gates (CNOT, Toffoli).
- Reversible logic.
- Introduction to entanglement creation via multi-qubit gates.