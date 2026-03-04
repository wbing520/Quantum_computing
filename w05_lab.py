# week05_lab.py
# Lab 5 – Entanglement: Bell States, EPR Pairs & GHZ
#
# Goals
# -----
# - Prepare Bell states using H + CNOT in Qiskit.
# - Measure correlations in the computational basis.
# - Prepare a 3-qubit GHZ state and check its correlations.
# - (Optional) Explore 4-qubit GHZ-like states.

import numpy as np

from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

print("=== Lab 5: Entanglement – Bell & GHZ States ===")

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
        return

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


# 1. Prepare Bell State |Φ+> = (|00> + |11>)/√2
# ---------------------------------------------

qc_bell = QuantumCircuit(2, 2)
qc_bell.h(0)
qc_bell.cx(0, 1)
qc_bell.measure(0, 0)
qc_bell.measure(1, 1)

counts_bell = run_and_plot(qc_bell, title="Bell state |Φ+> (H + CNOT)", shots=2048)

# Compute empirical probabilities for '00' and '11'
if counts_bell:
    total_shots = sum(counts_bell.values())
    p00 = counts_bell.get('00', 0) / total_shots
    p11 = counts_bell.get('11', 0) / total_shots
    p01 = counts_bell.get('01', 0) / total_shots
    p10 = counts_bell.get('10', 0) / total_shots

    print("\nEmpirical probabilities for |Φ+>:")
    print(f"P(00) ≈ {p00:.3f}, P(11) ≈ {p11:.3f}")
    print(f"P(01) ≈ {p01:.3f}, P(10) ≈ {p10:.3f}")
    print("Theoretical: P(00) = 0.5, P(11) = 0.5, P(01) = P(10) = 0.")


# 2. Prepare Other Bell States
# ----------------------------
# We'll generate |Φ->, |Ψ+>, |Ψ-> by adding appropriate Z/X operations.

def bell_circuit(label):
    """
    Return a circuit that prepares the specified Bell state:
    label in {'phi_plus', 'phi_minus', 'psi_plus', 'psi_minus'}.
    """
    qc = QuantumCircuit(2, 2)
    # Start from |00>
    qc.h(0)
    qc.cx(0, 1)

    if label == 'phi_plus':
        # Already |Φ+> after H + CNOT
        pass
    elif label == 'phi_minus':
        # Apply Z to one qubit to introduce a relative phase
        qc.z(1)  # |Φ-> = (|00> - |11>)/√2
    elif label == 'psi_plus':
        # Flip target before entanglement or equivalent pattern
        qc = QuantumCircuit(2, 2)
        qc.x(1)       # |01>
        qc.h(0)
        qc.cx(0, 1)   # results in |Ψ+>
    elif label == 'psi_minus':
        qc = QuantumCircuit(2, 2)
        qc.x(1)
        qc.h(0)
        qc.cx(0, 1)
        qc.z(1)       # add relative phase for |Ψ->

    qc.measure(0, 0)
    qc.measure(1, 1)
    return qc


labels = ['phi_plus', 'phi_minus', 'psi_plus', 'psi_minus']
names = {
    'phi_plus':  "|Φ+> = (|00> + |11>)/√2",
    'phi_minus': "|Φ-> = (|00> - |11>)/√2",
    'psi_plus':  "|Ψ+> = (|01> + |10>)/√2",
    'psi_minus': "|Ψ-> = (|01> - |10>)/√2",
}

print("\n--- Testing all four Bell states ---")
for lab in labels:
    qc = bell_circuit(lab)
    title = f"Bell state {names[lab]}"
    counts = run_and_plot(qc, title=title, shots=2048)


# 3. GHZ State: |GHZ3> = (|000> + |111>)/√2
# -----------------------------------------

qc_ghz3 = QuantumCircuit(3, 3)
qc_ghz3.h(0)
qc_ghz3.cx(0, 1)
qc_ghz3.cx(0, 2)
qc_ghz3.measure(0, 0)
qc_ghz3.measure(1, 1)
qc_ghz3.measure(2, 2)

counts_ghz3 = run_and_plot(qc_ghz3, title="GHZ state |GHZ3> = (|000> + |111>)/√2", shots=4096)

if counts_ghz3:
    total_shots = sum(counts_ghz3.values())
    p000 = counts_ghz3.get('000', 0) / total_shots
    p111 = counts_ghz3.get('111', 0) / total_shots
    print("\nEmpirical probabilities for GHZ3:")
    print(f"P(000) ≈ {p000:.3f}, P(111) ≈ {p111:.3f}")
    print("Theoretical: P(000) = 0.5, P(111) = 0.5 (ideal).")


# 4. Optional: 4-Qubit GHZ-Like State
# -----------------------------------
# |GHZ4> = (|0000> + |1111>)/√2

qc_ghz4 = QuantumCircuit(4, 4)
qc_ghz4.h(0)
qc_ghz4.cx(0, 1)
qc_ghz4.cx(0, 2)
qc_ghz4.cx(0, 3)
qc_ghz4.measure(0, 0)
qc_ghz4.measure(1, 1)
qc_ghz4.measure(2, 2)
qc_ghz4.measure(3, 3)

counts_ghz4 = run_and_plot(qc_ghz4, title="GHZ4 = (|0000> + |1111>)/√2", shots=4096)


# 5. Conceptual Prompts
# ---------------------
# (Answer these in a separate writeup or comments.)
#
# 1. For the |Φ+> circuit:
#    - Compare the empirical probabilities P(00), P(11) with the ideal 0.5 / 0.5.
#    - How large are the deviations, and why are they expected (finite sampling)?
#
# 2. For the GHZ3 circuit:
#    - Are there any non-zero counts for bitstrings other than '000' and '111'?
#      If so, what do they represent (simulation noise, sampling variability)?
#
# 3. Suppose Alice has qubit 0 and Bob has qubit 1 in |Φ+>.
#    - What are Alice's marginal probabilities for 0 and 1?
#    - What are Bob's marginal probabilities?
#    - Why doesn’t this allow faster-than-light signalling?
#
# End of Lab 5.
print("\n=== End of Lab 5 ===")


# # 
# (.venv) PS G:\courses\quantum_computing> python .\w05_lab.py
# === Lab 5: Entanglement – Bell & GHZ States ===
# Using backend: AerSimulator('aer_simulator')

# === Bell state |Φ+> (H + CNOT) ===
# Circuit:
#      ┌───┐     ┌─┐   
# q_0: ┤ H ├──■──┤M├───
#      └───┘┌─┴─┐└╥┘┌─┐
# q_1: ─────┤ X ├─╫─┤M├
#           └───┘ ║ └╥┘
# c: 2/═══════════╩══╩═
#                 0  1
# Counts: {'00': 1008, '11': 1040}

# Empirical probabilities for |Φ+>:
# P(00) ≈ 0.492, P(11) ≈ 0.508
# P(01) ≈ 0.000, P(10) ≈ 0.000
# Theoretical: P(00) = 0.5, P(11) = 0.5, P(01) = P(10) = 0.

# --- Testing all four Bell states ---

# === Bell state |Φ+> = (|00> + |11>)/√2 ===
# Circuit:
#      ┌───┐     ┌─┐
# q_0: ┤ H ├──■──┤M├───
#      └───┘┌─┴─┐└╥┘┌─┐
# q_1: ─────┤ X ├─╫─┤M├
#           └───┘ ║ └╥┘
# c: 2/═══════════╩══╩═
#                 0  1
# Counts: {'00': 1054, '11': 994}

# === Bell state |Φ-> = (|00> - |11>)/√2 ===
# Circuit:
#      ┌───┐          ┌─┐
# q_0: ┤ H ├──■───────┤M├───
#      └───┘┌─┴─┐┌───┐└╥┘┌─┐
# q_1: ─────┤ X ├┤ Z ├─╫─┤M├
#           └───┘└───┘ ║ └╥┘
# c: 2/════════════════╩══╩═
#                      0  1
# Counts: {'00': 1009, '11': 1039}

# === Bell state |Ψ+> = (|01> + |10>)/√2 ===
# Circuit:
#      ┌───┐     ┌─┐
# q_0: ┤ H ├──■──┤M├───
#      ├───┤┌─┴─┐└╥┘┌─┐
# q_1: ┤ X ├┤ X ├─╫─┤M├
#      └───┘└───┘ ║ └╥┘
# c: 2/═══════════╩══╩═
#                 0  1
# Counts: {'01': 1010, '10': 1038}

# === Bell state |Ψ-> = (|01> - |10>)/√2 ===
# Circuit:
#      ┌───┐          ┌─┐
# q_0: ┤ H ├──■───────┤M├───
#      ├───┤┌─┴─┐┌───┐└╥┘┌─┐
# q_1: ┤ X ├┤ X ├┤ Z ├─╫─┤M├
#      └───┘└───┘└───┘ ║ └╥┘
# c: 2/════════════════╩══╩═
#                      0  1
# Counts: {'10': 1039, '01': 1009}

# === GHZ state |GHZ3> = (|000> + |111>)/√2 ===
# Circuit:
#      ┌───┐             ┌─┐
# q_0: ┤ H ├──■────■─────┤M├───
#      └───┘┌─┴─┐  │  ┌─┐└╥┘
# q_1: ─────┤ X ├──┼──┤M├─╫────
#           └───┘┌─┴─┐└╥┘ ║ ┌─┐
# q_2: ──────────┤ X ├─╫──╫─┤M├
#                └───┘ ║  ║ └╥┘
# c: 3/════════════════╩══╩══╩═
#                      1  0  2
# Counts: {'000': 2002, '111': 2094}

# Empirical probabilities for GHZ3:
# P(000) ≈ 0.489, P(111) ≈ 0.511
# Theoretical: P(000) = 0.5, P(111) = 0.5 (ideal).

# === GHZ4 = (|0000> + |1111>)/√2 ===
# Circuit:
#      ┌───┐                     ┌─┐
# q_0: ┤ H ├──■────■───────■─────┤M├───
#      └───┘┌─┴─┐  │  ┌─┐  │     └╥┘
# q_1: ─────┤ X ├──┼──┤M├──┼──────╫────
#           └───┘┌─┴─┐└╥┘  │  ┌─┐ ║
# q_2: ──────────┤ X ├─╫───┼──┤M├─╫────
#                └───┘ ║ ┌─┴─┐└╥┘ ║ ┌─┐
# q_3: ────────────────╫─┤ X ├─╫──╫─┤M├
#                      ║ └───┘ ║  ║ └╥┘
# c: 4/════════════════╩═══════╩══╩══╩═
#                      1       2  0  3
# Counts: {'0000': 1966, '1111': 2130}

# === End of Lab 5 ===