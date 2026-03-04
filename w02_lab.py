# week02_lab.py

# week02_lab.py
# Lab 2 – Linear Algebra & State Vectors
#
# Goals
# -----
# By the end of this lab, you should be able to:
#
# - Represent single- and two-qubit states as complex vectors in Python.
# - Compute norms and inner products using NumPy.
# - Normalize arbitrary vectors to valid quantum states.
# - Use Qiskit to prepare simple states and compare simulated measurement statistics
#   with theoretical probabilities.
#
# This lab connects the mathematical foundations from Week 2 to concrete
# calculations and simple simulations.

# 1. Setup
# --------
# We import:
# - numpy for vector and matrix operations.
# - qiskit and qiskit_aer for simple quantum circuits.
# - plot_histogram to visualize measurement results.

import numpy as np

from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram

import matplotlib.pyplot as plt

print("NumPy version:", np.__version__)
try:
    backend = Aer.get_backend("aer_simulator")
    print("Qiskit Aer simulator backend available.")
except Exception as e:
    print("Problem accessing Aer simulator:", e)


# 2. Single-Qubit States as Vectors
# ---------------------------------
# Recall that a single-qubit state can be written as:
#
#   |ψ⟩ = α |0⟩ + β |1⟩,  with  |α|² + |β|² = 1.
#
# In the computational basis, this is a 2D complex vector:
#
#   |ψ⟩ = [α, β]^T.
#
# Let's create a simple state and check its norm in Python.

alpha = 1 / np.sqrt(3)
beta = np.sqrt(2 / 3)

psi = np.array([alpha, beta], dtype=complex)
print("State vector |psi>:", psi)

# Compute the norm squared: <psi|psi>
norm_sq = np.vdot(psi, psi)  # vdot does conjugate of first argument
print("<psi|psi> =", norm_sq)
print("Norm =", np.sqrt(norm_sq))


# Exercise 2.1
# ------------
# Try changing `alpha` and `beta` to other complex values and then re-normalize:
#
# 1. Pick arbitrary complex numbers a and b.
# 2. Form the vector [a, b].
# 3. Divide by its norm to obtain a normalized state.

# Example starting point (you can change these):
a = 1 + 1j
b = 2 - 1j

phi = np.array([a, b], dtype=complex)
print("Unnormalized state:", phi)

# Compute norm
norm_phi = np.sqrt(np.vdot(phi, phi))
print("Norm of phi:", norm_phi)

# Normalize
phi_normalized = phi / norm_phi
print("Normalized state:", phi_normalized)
print("Norm of normalized state:",
      np.sqrt(np.vdot(phi_normalized, phi_normalized)))


# 3. Two-Qubit States and Tensor Products
# ---------------------------------------
# For two qubits, the basis is:
#   {|00⟩, |01⟩, |10⟩, |11⟩}
# and a general state is a 4D complex vector.
#
# The tensor product in NumPy is via np.kron(u, v).
#
# Let's verify that |0> ⊗ |1> is [0, 1, 0, 0]^T in the ordering
#   |00>, |01>, |10>, |11>.

zero = np.array([1, 0], dtype=complex)
one = np.array([0, 1], dtype=complex)

state_01 = np.kron(zero, one)
print("|0> tensor |1> =", state_01)
print("Norm^2 =", np.vdot(state_01, state_01))


# Exercise 3.1
# ------------
# 1. Construct |+> ⊗ |0>, where:
#      |+> = (1/√2) (|0⟩ + |1⟩).
# 2. Write down its components by hand.
# 3. Verify using np.kron.

plus = (1 / np.sqrt(2)) * (zero + one)
state_plus0 = np.kron(plus, zero)

print("|+> =", plus)
print("|+0> =", state_plus0)
print("Norm^2 of |+0> =", np.vdot(state_plus0, state_plus0))


# 4. Inner Products and Overlaps
# ------------------------------
# The inner product ⟨φ|ψ⟩ tells us how close two states are.
#
# If |φ⟩ and |ψ⟩ are normalized:
# - |⟨φ|ψ⟩| = 1: same up to global phase.
# - |⟨φ|ψ⟩| = 0: orthogonal.
#
# Compute the overlap between |0⟩ and |+⟩.
# Recall:
#   |+⟩ = (1/√2)(|0⟩ + |1⟩).

overlap = np.vdot(zero, plus)  # <0|+>
print("<0|+> =", overlap)
print("|<0|+>|^2 =", np.abs(overlap) ** 2)
print("Expected probability of measuring 0 from |+>: 0.5")


# 5. Connecting to Qiskit: Simple Measurement Test
# ------------------------------------------------
# Now:
# 1. Use Qiskit to prepare |+> with H on |0>.
# 2. Measure in computational basis.
# 3. Compare counts vs theoretical probabilities.

qc = QuantumCircuit(1, 1)
qc.h(0)        # H|0> = |+>
qc.measure(0, 0)

backend = Aer.get_backend("aer_simulator")
tqc = transpile(qc, backend)
job = backend.run(tqc, shots=1000)
result = job.result()
counts = result.get_counts()

print("Measurement counts (1-qubit |+>):", counts)
fig = plot_histogram(counts)
plt.show()


# 6. Two-Qubit Circuit Example
# ----------------------------
# Prepare:
#   Start in |00>
#   Apply H to qubit 0
#   Measure both qubits
#
# The ideal state before measurement is:
#   H|0> ⊗ |0> = (1/√2)(|00> + |10>)
# So:
#   P(00) = 1/2, P(10) = 1/2, P(01) = P(11) = 0.

qc2 = QuantumCircuit(2, 2)
qc2.h(0)
qc2.measure(0, 0)
qc2.measure(1, 1)

backend = Aer.get_backend("aer_simulator")
tqc2 = transpile(qc2, backend)
job2 = backend.run(tqc2, shots=1000)
result2 = job2.result()
counts2 = result2.get_counts()

print("Measurement counts (2-qubit):", counts2)
fig2 = plot_histogram(counts2)
plt.show()


# 7. Conceptual Questions (for written answers)
# --------------------------------------------
# 1. Why must quantum states be normalized?
#    What happens to measurement probabilities if they are not?
#
# 2. Consider a two-qubit state represented as a 4D vector.
#    How can you tell if it is a product state (|ψ⟩ ⊗ |φ⟩) just by
#    looking at the vector entries?
#
# 3. Conceptually, what does the Kronecker product np.kron represent
#    in terms of combining systems?


# 8. Summary
# ----------
# In this lab, we:
# - Represented single- and two-qubit states as complex vectors.
# - Computed norms, inner products, and tensor products using NumPy.
# - Connected the abstract vector description of states to Qiskit
#   circuits and measurements.
#
# This linear algebra machinery underpins everything we will do with
# quantum circuits and algorithms.
#
# Next: Week 3 – single-qubit gates and the Bloch sphere.