# week06_lab.py
# Lab 6 – Circuit Model, Universality & State Preparation
#
# Goals
# -----
# - Build simple multi-qubit circuits in Qiskit and interpret their diagrams.
# - Use a basic universal gate set (H, T, CNOT) in practice.
# - Prepare specific states from |0...0> and verify via measurement.
# - Compare empirical distributions to theoretical expectations.

import numpy as np

from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

print("=== Lab 6: Circuit Model & State Preparation ===")

# Choose backend
try:
    backend = Aer.get_backend("aer_simulator")
    print("Using backend:", backend)
except Exception as e:
    print("Error accessing Aer backend:", e)
    backend = None


def run_and_plot(qc, title="Circuit", shots=1024):
    """
    Transpile, run, and plot histogram for a given circuit.
    """
    if backend is None:
        print("Backend not available; skipping execution.")
        return {}

    tqc = transpile(qc, backend)
    job = backend.run(tqc, shots=shots)
    result = job.result()
    counts = result.get_counts()

    print(f"\n=== {title} ===")
    print("Circuit:")
    print(qc)
    print("Counts:", counts)

    fig = plot_histogram(counts, title=title)
    plt.show()
    return counts


# 1. Basic Circuit: H on q0, X on q1
# -----------------------------------
# Prepare |+1> from |00>.

qc1 = QuantumCircuit(2, 2)
qc1.x(1)        # |01>
qc1.h(0)        # |+1>
qc1.measure(0, 0)
qc1.measure(1, 1)

counts1 = run_and_plot(qc1, title="State |+1> from |00>", shots=1024)

if counts1:
    total1 = sum(counts1.values())
    print("\nEmpirical probabilities for |+1>:")
    for bitstring, c in counts1.items():
        print(f"  P({bitstring}) ≈ {c/total1:.3f}")
    print("Theoretical: q0 in |+> => P(0)=P(1)=1/2, q1 fixed to 1.")


# 2. Using {H, T, CNOT}: A Simple 2-Qubit Circuit
# -----------------------------------------------
# We'll construct a small 2-qubit circuit using only H, T, CNOT
# and observe the measurement outcomes.

qc2 = QuantumCircuit(2, 2)
qc2.h(0)
qc2.t(0)
qc2.cx(0, 1)
qc2.h(1)
qc2.measure(0, 0)
qc2.measure(1, 1)

counts2 = run_and_plot(qc2, title="Example circuit with {H, T, CNOT}", shots=2048)


# 3. Arbitrary Single-Qubit State via Rz(φ)Ry(θ)
# ----------------------------------------------
# Prepare:
#   |ψ> = cos(θ/2)|0> + e^{iφ} sin(θ/2)|1>
# Choose θ = π/3, φ = π/4, then measure in Z basis.

theta = np.pi / 3   # 60 degrees
phi = np.pi / 4     # 45 degrees

qc3 = QuantumCircuit(1, 1)
qc3.ry(theta, 0)
qc3.rz(phi, 0)
qc3.measure(0, 0)

counts3 = run_and_plot(qc3,
                       title="Single-qubit state via Rz(φ)Ry(θ)",
                       shots=4096)

if counts3:
    total3 = sum(counts3.values())
    p0_emp = counts3.get('0', 0) / total3
    p1_emp = counts3.get('1', 0) / total3

    # Theoretical probabilities
    p0_th = (np.cos(theta / 2))**2
    p1_th = (np.sin(theta / 2))**2

    print("\nEmpirical vs theoretical probabilities:")
    print(f"Empirical: P(0) ≈ {p0_emp:.3f}, P(1) ≈ {p1_emp:.3f}")
    print(f"Theoretical: P(0) = {p0_th:.3f}, P(1) = {p1_th:.3f}")


# 4. Two-Qubit State Preparation: Custom Superposition
# ----------------------------------------------------
# Create approximately:
#   |ψ> = (1/2)|00> + (√3/2)|11>
#
# 1. Prepare a single qubit in cos(θ/2)|0> + sin(θ/2)|1> with θ chosen
#    so cos(θ/2) = 1/2, sin(θ/2) = √3/2
# 2. Use CNOT to entangle.

theta2 = 2 * np.arccos(1/2)   # θ such that cos(θ/2) = 1/2

qc4 = QuantumCircuit(2, 2)
qc4.ry(theta2, 0)   # qubit 0: cos(θ2/2)|0> + sin(θ2/2)|1>
qc4.cx(0, 1)        # entangle → amplitudes on |00> and |11>
qc4.measure(0, 0)
qc4.measure(1, 1)

counts4 = run_and_plot(
    qc4,
    title="2-qubit state approx (1/2)|00> + (√3/2)|11>",
    shots=4096
)

if counts4:
    total4 = sum(counts4.values())
    p00_emp = counts4.get('00', 0) / total4
    p11_emp = counts4.get('11', 0) / total4
    p_others = 1.0 - (p00_emp + p11_emp)

    p00_th = (1/2)**2
    p11_th = (np.sqrt(3)/2)**2

    print("\nEmpirical vs theoretical for 2-qubit custom state:")
    print(f"Empirical: P(00) ≈ {p00_emp:.3f}, P(11) ≈ {p11_emp:.3f}, others ≈ {p_others:.3f}")
    print(f"Theoretical: P(00) = {p00_th:.3f}, P(11) = {p11_th:.3f}, others = 0")


# 5. Conceptual Prompts
# ---------------------
# 1. In qc1 (|+1>), how do the measurement results reflect the
#    tensor-product structure of the state?
#
# 2. In qc3, we used Rz(φ)Ry(θ) to prepare a single-qubit state.
#    Why do the theoretical probabilities P(0) and P(1) depend only on θ
#    and not on φ when measuring in the computational basis?
#
# 3. For qc4, we effectively used a single rotation plus a CNOT to encode
#    amplitudes into a 2-qubit entangled state. How would you modify the
#    circuit if you wanted nonzero amplitudes on |01> or |10> as well?
#
# End of Lab 6.
print("\n=== End of Lab 6 ===")


# (.venv) PS G:\courses\quantum_computing> python .\w06_lab.py
# === Lab 6: Circuit Model & State Preparation ===
# Using backend: AerSimulator('aer_simulator')

# === State |+1> from |00> ===
# Circuit:
#      ┌───┐┌─┐
# q_0: ┤ H ├┤M├───
#      ├───┤└╥┘┌─┐
# q_1: ┤ X ├─╫─┤M├
#      └───┘ ║ └╥┘
# c: 2/══════╩══╩═
#            0  1
# Counts: {'11': 521, '10': 503}

# Empirical probabilities for |+1>:
#   P(11) ≈ 0.509
#   P(10) ≈ 0.491
# Theoretical: q0 in |+> => P(0)=P(1)=1/2, q1 fixed to 1.

# === Example circuit with {H, T, CNOT} ===
# Circuit:
#      ┌───┐┌───┐          ┌─┐   
# q_0: ┤ H ├┤ T ├──■───────┤M├───
#      └───┘└───┘┌─┴─┐┌───┐└╥┘┌─┐
# q_1: ──────────┤ X ├┤ H ├─╫─┤M├
#                └───┘└───┘ ║ └╥┘
# c: 2/═════════════════════╩══╩═
#                           0  1
# Counts: {'11': 469, '00': 513, '01': 533, '10': 533}

# === Single-qubit state via Rz(φ)Ry(θ) ===
# Circuit:
#      ┌─────────┐┌─────────┐┌─┐
#   q: ┤ Ry(π/3) ├┤ Rz(π/4) ├┤M├
#      └─────────┘└─────────┘└╥┘
# c: 1/═══════════════════════╩═
#                             0
# Counts: {'0': 3054, '1': 1042}

# Empirical vs theoretical probabilities:
# Empirical: P(0) ≈ 0.746, P(1) ≈ 0.254
# Theoretical: P(0) = 0.750, P(1) = 0.250

# === 2-qubit state approx (1/2)|00> + (√3/2)|11> ===
# Circuit:
#      ┌──────────┐     ┌─┐
# q_0: ┤ Ry(2π/3) ├──■──┤M├───
#      └──────────┘┌─┴─┐└╥┘┌─┐
# q_1: ────────────┤ X ├─╫─┤M├
#                  └───┘ ║ └╥┘
# c: 2/══════════════════╩══╩═
#                        0  1
# Counts: {'11': 3027, '00': 1069}

# Empirical vs theoretical for 2-qubit custom state:
# Empirical: P(00) ≈ 0.261, P(11) ≈ 0.739, others ≈ 0.000
# Theoretical: P(00) = 0.250, P(11) = 0.750, others = 0

# === End of Lab 6 ===