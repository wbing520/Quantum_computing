# week03_lab.py
# Lab 3 – Single-Qubit Gates & Bloch Sphere Intuition
#
# Goals
# -----
# - Use Qiskit to apply X, Y, Z, and H gates to |0> and |1>.
# - Observe measurement statistics and connect them to state vectors.
# - Explore rotation gates Rx, Ry, Rz.
# - Visualize states on the Bloch sphere (when supported).

import numpy as np

from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram, plot_bloch_vector
import matplotlib.pyplot as plt

print("=== Lab 3: Single-Qubit Gates & Bloch Sphere ===")

# Select simulator backend
try:
    backend = Aer.get_backend("aer_simulator")
    print("Using backend:", backend)
except Exception as e:
    print("Error accessing Aer backend:", e)
    backend = None


# Helper: run a 1-qubit circuit many times and print/plot counts
def run_and_plot(qc, title="Circuit"):
    """
    Transpile and run the given quantum circuit on the aer_simulator,
    print the measurement counts, and show a histogram.
    """
    if backend is None:
        print("Backend not available; skipping execution.")
        return

    tqc = transpile(qc, backend)
    job = backend.run(tqc, shots=1000)
    result = job.result()
    counts = result.get_counts()

    print(f"\n=== {title} ===")
    print("Circuit:")
    print(qc)
    print("Measurement counts:", counts)

    fig = plot_histogram(counts, title=title)
    plt.show()


# 1. X gate on |0> and |1>
# ------------------------

# X on |0>: expect |1>
qc_x0 = QuantumCircuit(1, 1)
qc_x0.x(0)
qc_x0.measure(0, 0)
run_and_plot(qc_x0, title="X gate on |0> (expect 1)")

# X on |1>: prepare |1> with X, then apply another X => back to |0>
qc_x1 = QuantumCircuit(1, 1)
qc_x1.x(0)          # |0> -> |1>
qc_x1.x(0)          # |1> -> |0>
qc_x1.measure(0, 0)
run_and_plot(qc_x1, title="X gate on |1> (expect 0)")


# 2. Z gate on |+>
# ----------------
# Prepare |+> = H|0>, then apply Z.
# In computational basis, |+> has P(0)=P(1)=0.5.
# Z|+> = |-> still has P(0)=P(1)=0.5 but different relative phase.

qc_z_plus = QuantumCircuit(1, 1)
qc_z_plus.h(0)      # |0> -> |+>
qc_z_plus.z(0)      # |+> -> |->
qc_z_plus.measure(0, 0)
run_and_plot(qc_z_plus, title="Z on |+> (expect ~50/50)")


# 3. H gate on |0> and |1>
# ------------------------

# H on |0> => |+>
qc_h0 = QuantumCircuit(1, 1)
qc_h0.h(0)
qc_h0.measure(0, 0)
run_and_plot(qc_h0, title="H on |0> => |+> (50/50)")

# H on |1> => |->
qc_h1 = QuantumCircuit(1, 1)
qc_h1.x(0)     # prepare |1>
qc_h1.h(0)     # -> |->
qc_h1.measure(0, 0)
run_and_plot(qc_h1, title="H on |1> => |-> (50/50)")


# 4. Rotation Gates: Rx(θ)
# ------------------------
# Explore how Rx(θ) changes measurement probabilities in the Z basis.
#
# Starting from |0>, apply Rx(θ) then measure in { |0>, |1> }.
# Theoretical state:
#   Rx(θ)|0> = cos(θ/2)|0> - i sin(θ/2)|1>
# => P(0) = cos^2(θ/2), P(1) = sin^2(θ/2).

def rx_experiment(theta, shots=1000):
    qc = QuantumCircuit(1, 1)
    qc.rx(theta, 0)
    qc.measure(0, 0)

    if backend is None:
        print("Backend not available; skipping Rx experiment.")
        return

    tqc = transpile(qc, backend)
    job = backend.run(tqc, shots=shots)
    counts = job.result().get_counts()

    print(f"\n=== Rx({theta}) on |0> ===")
    print("Circuit:")
    print(qc)
    print("Measurement counts:", counts)

    p0 = counts.get('0', 0) / shots
    p1 = counts.get('1', 0) / shots
    print(f"Empirical P(0) ≈ {p0:.3f}, P(1) ≈ {p1:.3f}")

    # Theoretical probabilities
    p0_th = np.cos(theta / 2) ** 2
    p1_th = np.sin(theta / 2) ** 2
    print(f"Theoretical P(0) = {p0_th:.3f}, P(1) = {p1_th:.3f}")


# Try a few values of θ
rx_experiment(theta=0)          # should be |0>
rx_experiment(theta=np.pi/2)   # halfway rotation
rx_experiment(theta=np.pi)     # should behave like X up to phase


# 5. Bloch Sphere Visualization (Optional)
# ----------------------------------------
# We can visualize some states as Bloch vectors using plot_bloch_vector.
# For pure state:
#   |ψ> = [α, β]^T
# Bloch components:
#   x = 2 Re(α* β)
#   y = 2 Im(α* β)
#   z = |α|^2 - |β|^2

def state_to_bloch(psi):
    """
    Given a 2D state vector psi = [α, β],
    return (x, y, z) Bloch coordinates.
    """
    alpha, beta = psi[0], psi[1]
    x = 2 * np.real(np.conjugate(alpha) * beta)
    y = 2 * np.imag(np.conjugate(alpha) * beta)
    z = np.abs(alpha) ** 2 - np.abs(beta) ** 2
    return np.array([x, y, z], dtype=float)


# Example: |0>, |1>, |+>, |->
zero_vec = np.array([1, 0], dtype=complex)
one_vec = np.array([0, 1], dtype=complex)
plus_vec = (1 / np.sqrt(2)) * np.array([1, 1], dtype=complex)
minus_vec = (1 / np.sqrt(2)) * np.array([1, -1], dtype=complex)

states = {
    "|0>": zero_vec,
    "|1>": one_vec,
    "|+>": plus_vec,
    "|->": minus_vec,
}

for name, vec in states.items():
    bloch_coords = state_to_bloch(vec)
    print(f"\n{name} Bloch coordinates:", bloch_coords)
    fig = plot_bloch_vector(bloch_coords, title=f"Bloch vector for {name}")
    plt.show()


# 6. Short Conceptual Prompts
# ---------------------------
# (Answer these in a separate writeup or comments if desired.)
#
# 1. For Rx(π/2) on |0>, how do the measured probabilities compare with
#    cos^2(π/4) and sin^2(π/4)? Explain any small differences.
#
# 2. Using the Bloch vectors printed above, verify:
#    - |0> is at (0, 0, 1)
#    - |1> is at (0, 0, -1)
#    - |+> is at (1, 0, 0)
#    - |-> is at (-1, 0, 0)
#
# 3. If you apply Rz(θ) to |+>, how would its Bloch vector move?
#    (Hint: rotation around the z-axis.)
#
# End of Lab 3.
print("\n=== End of Lab 3 ===")