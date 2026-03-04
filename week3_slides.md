---
title: Week 3 – Single-Qubit Gates & Bloch Sphere
paginate: true
---

# Week 3
## Single-Qubit Gates & the Bloch Sphere

- Undergraduate quantum computing majors
- 45-minute lecture

---

## Pauli Matrices

Single-qubit Pauli operators:

$$
X =
\begin{bmatrix}
0 & 1 \\
1 & 0
\end{bmatrix},
\quad
Y =
\begin{bmatrix}
0 & -i \\
i & 0
\end{bmatrix},
\quad
Z =
\begin{bmatrix}
1 & 0 \\
0 & -1
\end{bmatrix}
$$

Properties:

- Hermitian and unitary
- $$X^2 = Y^2 = Z^2 = I$$

---

## Action on Basis States

Computational basis:

$$
\lvert 0 \rangle =
\begin{bmatrix}
1 \\
0
\end{bmatrix},
\quad
\lvert 1 \rangle =
\begin{bmatrix}
0 \\
1
\end{bmatrix}
$$

- $$X \lvert 0 \rangle = \lvert 1 \rangle,\quad X \lvert 1 \rangle = \lvert 0 \rangle$$
- $$Z \lvert 0 \rangle = \lvert 0 \rangle,\quad Z \lvert 1 \rangle = -\lvert 1 \rangle$$
- $$Y \lvert 0 \rangle = i\lvert 1 \rangle,\quad Y \lvert 1 \rangle = -i\lvert 0 \rangle$$

Interpretation:

- X: bit-flip
- Z: phase-flip
- Y: bit + phase flip

---

## Hadamard Gate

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
=
\frac{1}{\sqrt{2}}
(\lvert 0 \rangle + \lvert 1 \rangle)
$$

$$
H \lvert 1 \rangle
=
\frac{1}{\sqrt{2}}
(\lvert 0 \rangle - \lvert 1 \rangle)
$$

Define:

- $$\lvert + \rangle
   = \frac{1}{\sqrt{2}}(\lvert 0 \rangle + \lvert 1 \rangle)$$
- $$\lvert - \rangle
   = \frac{1}{\sqrt{2}}(\lvert 0 \rangle - \lvert 1 \rangle)$$

---

## Measurement after H

From $$H \lvert 0 \rangle = \lvert + \rangle$$:

- $$P(0) = \lvert 1/\sqrt{2} \rvert^2 = 1/2$$
- $$P(1) = \lvert 1/\sqrt{2} \rvert^2 = 1/2$$

This matches what we saw in Lab 1/2:
- Repeated measurements give ~50% `0`, ~50% `1`.

---

## Rotation Gates

Rotations around Bloch axes:

$$
R_x(\theta)
=
\begin{bmatrix}
\cos(\theta/2) & -i \sin(\theta/2) \\
-i \sin(\theta/2) & \cos(\theta/2)
\end{bmatrix}
$$

$$
R_y(\theta)
=
\begin{bmatrix}
\cos(\theta/2) & -\sin(\theta/2) \\
\sin(\theta/2) & \cos(\theta/2)
\end{bmatrix}
$$

$$
R_z(\theta)
=
\begin{bmatrix}
e^{-i\theta/2} & 0 \\
0 & e^{i\theta/2}
\end{bmatrix}
$$

---

## Example: Rx(π) and X

Compute:

- $$\cos(\pi/2) = 0,\quad \sin(\pi/2) = 1$$

So:

$$
R_x(\pi)
=
\begin{bmatrix}
0 & -i \\
-i & 0
\end{bmatrix}
= -i
\begin{bmatrix}
0 & 1 \\
1 & 0
\end{bmatrix}
= -iX
$$

=> $$R_x(\pi)$$ is X up to global phase.

Global phase is physically irrelevant.

---

## Global vs Relative Phase

Global phase:

- States $$\lvert \psi \rangle$$ and $$e^{i\phi} \lvert \psi \rangle$$ are physically equivalent.

Relative phase:

- $$\lvert + \rangle
   = \frac{1}{\sqrt{2}}(\lvert 0 \rangle + \lvert 1 \rangle)$$
- $$\lvert - \rangle
   = \frac{1}{\sqrt{2}}(\lvert 0 \rangle - \lvert 1 \rangle)$$

Same probabilities in computational basis, but different in $$\{\lvert + \rangle, \lvert - \rangle\}$$ basis.

Relative phase affects interference.

---

## Bloch Sphere Parametrization

Any pure qubit (up to global phase):

$$
\lvert \psi \rangle
=
\cos\left(\frac{\theta}{2}\right) \lvert 0 \rangle
+ e^{i\phi} \sin\left(\frac{\theta}{2}\right) \lvert 1 \rangle
$$

with $$0 \le \theta \le \pi,\, 0 \le \phi < 2\pi.$$

Bloch vector:

$$
(x, y, z)
= (\sin \theta \cos \phi,\; \sin \theta \sin \phi,\; \cos \theta)
$$

---

## Examples on Bloch Sphere

- $$\lvert 0 \rangle$$:
  - $$\theta = 0 \Rightarrow (x, y, z) = (0,0,1)$$ (north pole)

- $$\lvert 1 \rangle$$:
  - $$\theta = \pi \Rightarrow (x, y, z) = (0,0,-1)$$ (south pole)

- $$\lvert + \rangle$$:
  - $$\theta = \pi/2, \phi = 0 \Rightarrow (1,0,0)$$ (x-axis)

- $$\lvert - \rangle$$:
  - $$\theta = \pi/2, \phi = \pi \Rightarrow (-1,0,0)$$

---

## Gates as Rotations

On Bloch sphere:

- X: rotate by $$\pi$$ around x-axis
- Z: rotate by $$\pi$$ around z-axis
- H: maps z-axis to x-axis:
  - $$\lvert 0 \rangle \to \lvert + \rangle$$
  - $$\lvert 1 \rangle \to \lvert - \rangle$$

Rotation gates:

- $$R_x(\theta)$$ – rotation around x-axis by $$\theta$$
- $$R_y(\theta)$$ – rotation around y-axis
- $$R_z(\theta)$$ – rotation around z-axis

---

## Example: Measurement Probabilities

State:

$$
\lvert \psi \rangle
=
\cos\left(\frac{\theta}{2}\right) \lvert 0 \rangle
+ e^{i\phi} \sin\left(\frac{\theta}{2}\right) \lvert 1 \rangle
$$

In computational basis:

- $$P(0) = \cos^2(\theta/2)$$
- $$P(1) = \sin^2(\theta/2)$$

Note: $$\phi$$ does not enter, because basis = $$\{\lvert 0 \rangle, \lvert 1 \rangle\}$$.

---

## Discussion / Checkpoint

Questions:

1. What does a single-qubit unitary correspond to geometrically on the Bloch sphere?
2. Why is a global phase unobservable, but relative phase is not?
3. Given $$\theta, \phi$$, can you sketch where the state lies on the Bloch sphere?

Next week:

- Multi-qubit gates: CNOT, Toffoli
- Reversible logic and entanglement creation