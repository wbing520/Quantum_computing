# week04_lab.py
# Lab 4 – Multi-Qubit Gates: CNOT, Toffoli & Reversible Logic
#
# Goals
# -----
# - Implement and test CNOT on basis states and superpositions.
# - Use Toffoli (CCX) to implement classical AND reversibly.
# - Use X + Toffoli to implement classical OR.
# - Observe entanglement from H + CNOT (Bell state).

import numpy as np

from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

print("=== Lab 4: Multi-Qubit Gates & Reversible Logic ===")

# Choose backend
try:
    backend = Aer.get_backend("aer_simulator")
    print("Using backend:", backend)
except Exception as e:
    print("Error accessing Aer backend:", e)
    backend = None


def run_and_plot(qc, title="Circuit", shots=1024):
    """Transpile, run, and plot histogram for a given circuit."""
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


# 1. CNOT on Basis States
# -----------------------
# We'll test CNOT with control = qubit 0, target = qubit 1.

def test_cnot_on_basis(a, b):
    """
    Prepare |ab> and apply CNOT(control=0, target=1).
    Measure both qubits.
    """
    qc = QuantumCircuit(2, 2)
    # Prepare |ab>
    if a == 1:
        qc.x(0)
    if b == 1:
        qc.x(1)

    qc.cx(0, 1)       # CNOT
    qc.measure(0, 0)
    qc.measure(1, 1)

    title = f"CNOT on |{a}{b}>"
    run_and_plot(qc, title=title, shots=256)


print("\n--- Testing CNOT on computational basis states ---")
for a in [0, 1]:
    for b in [0, 1]:
        test_cnot_on_basis(a, b)


# 2. Entanglement via H + CNOT
# ----------------------------
# Prepare Bell state |Φ+> = (|00> + |11>)/sqrt(2).

qc_bell = QuantumCircuit(2, 2)
qc_bell.h(0)        # H on first qubit
qc_bell.cx(0, 1)    # CNOT
qc_bell.measure(0, 0)
qc_bell.measure(1, 1)

run_and_plot(qc_bell, title="Bell state |Φ+>: H + CNOT", shots=1024)
# Expect most counts in '00' and '11', roughly 50/50.


# 3. Toffoli as AND Gate
# ----------------------
# We want |a,b,0> -> |a,b,a AND b>.
#
# We'll test all combinations of a,b in {0,1}.

def test_toffoli_and(a, b):
    """
    Test Toffoli implementing AND:
    |a,b,0> -> |a,b,a AND b>.
    """
    qc = QuantumCircuit(3, 3)
    # Prepare |a,b,0>
    if a == 1:
        qc.x(0)
    if b == 1:
        qc.x(1)
    # Ancilla (qubit 2) is already |0>

    qc.ccx(0, 1, 2)       # Toffoli with controls 0,1 target 2
    qc.measure(0, 0)
    qc.measure(1, 1)
    qc.measure(2, 2)

    title = f"Toffoli AND for a={a}, b={b}"
    run_and_plot(qc, title=title, shots=256)


print("\n--- Testing Toffoli AND ---")
for a in [0, 1]:
    for b in [0, 1]:
        test_toffoli_and(a, b)


# 4. OR Gate via X + Toffoli + X
# ------------------------------
# Using De Morgan: a OR b = NOT(NOT a AND NOT b).
# We will compute a OR b into ancilla qubit 2.
#
# Steps:
# 1. X on qubits 0 and 1 (NOT a, NOT b)
# 2. Toffoli(control=0,1 target=2)  => ancilla = ancilla XOR ((NOT a) AND (NOT b))
# 3. X on ancilla to invert
# 4. X on qubits 0 and 1 to restore original a,b
#
# Input:  |a,b,0>
# Output: |a,b,a OR b>

def test_or_via_toffoli(a, b):
    qc = QuantumCircuit(3, 3)

    # Prepare |a,b,0>
    if a == 1:
        qc.x(0)
    if b == 1:
        qc.x(1)

    # Step 1: X on 0 and 1
    qc.x(0)
    qc.x(1)

    # Step 2: Toffoli with controls 0,1, target 2
    qc.ccx(0, 1, 2)

    # Step 3: X on ancilla
    qc.x(2)

    # Step 4: Restore original a, b
    qc.x(0)
    qc.x(1)

    qc.measure(0, 0)
    qc.measure(1, 1)
    qc.measure(2, 2)

    title = f"OR via Toffoli for a={a}, b={b}"
    run_and_plot(qc, title=title, shots=256)


print("\n--- Testing OR via Toffoli & X ---")
for a in [0, 1]:
    for b in [0, 1]:
        test_or_via_toffoli(a, b)


# 5. Conceptual Checks (for written answers)
# ------------------------------------------
# 1. From the measurement results of the Toffoli AND tests, confirm that
#    the third bit matches a AND b.
#
# 2. From the OR tests, confirm that the third bit matches a OR b for
#    all four input combinations.
#
# 3. When creating the Bell state with H + CNOT, compare the empirical
#    probabilities P(00), P(11) with the ideal 0.5 / 0.5. How close are they?
#
# End of Lab 4.
print("\n=== End of Lab 4 ===")


# # Output from running the code:
# (.venv) PS G:\courses\quantum_computing> python .\w04_lab.py
# === Lab 4: Multi-Qubit Gates & Reversible Logic ===
# Using backend: AerSimulator('aer_simulator')      

# --- Testing CNOT on computational basis states ---

# === CNOT on |00> ===
# Circuit:        
#           ┌─┐   
# q_0: ──■──┤M├───
#      ┌─┴─┐└╥┘┌─┐
# q_1: ┤ X ├─╫─┤M├
#      └───┘ ║ └╥┘
# c: 2/══════╩══╩═
#            0  1
# Counts: {'00': 256}

# === CNOT on |01> ===
# Circuit:
#                ┌─┐
# q_0: ───────■──┤M├───
#      ┌───┐┌─┴─┐└╥┘┌─┐
# q_1: ┤ X ├┤ X ├─╫─┤M├
#      └───┘└───┘ ║ └╥┘
# c: 2/═══════════╩══╩═
#                 0  1
# Counts: {'10': 256}

# === CNOT on |10> ===
# Circuit:
#      ┌───┐     ┌─┐
# q_0: ┤ X ├──■──┤M├───
#      └───┘┌─┴─┐└╥┘┌─┐
# q_1: ─────┤ X ├─╫─┤M├
#           └───┘ ║ └╥┘
# c: 2/═══════════╩══╩═
#                 0  1
# Counts: {'11': 256}

# === CNOT on |11> ===
# Circuit:
#      ┌───┐     ┌─┐
# q_0: ┤ X ├──■──┤M├───
#      ├───┤┌─┴─┐└╥┘┌─┐
# q_1: ┤ X ├┤ X ├─╫─┤M├
#      └───┘└───┘ ║ └╥┘
# c: 2/═══════════╩══╩═
#                 0  1
# Counts: {'01': 256}

# === Bell state |Φ+>: H + CNOT ===
# Circuit:
#      ┌───┐     ┌─┐
# q_0: ┤ H ├──■──┤M├───
#      └───┘┌─┴─┐└╥┘┌─┐
# q_1: ─────┤ X ├─╫─┤M├
#           └───┘ ║ └╥┘
# c: 2/═══════════╩══╩═
#                 0  1
# Counts: {'00': 516, '11': 508}

# --- Testing Toffoli AND ---

# === Toffoli AND for a=0, b=0 ===
# Circuit:
#           ┌─┐
# q_0: ──■──┤M├──────
#        │  └╥┘┌─┐
# q_1: ──■───╫─┤M├───
#      ┌─┴─┐ ║ └╥┘┌─┐
# q_2: ┤ X ├─╫──╫─┤M├
#      └───┘ ║  ║ └╥┘
# c: 3/══════╩══╩══╩═
#            0  1  2
# Counts: {'000': 256}

# === Toffoli AND for a=0, b=1 ===
# Circuit:
#                ┌─┐
# q_0: ───────■──┤M├──────
#      ┌───┐  │  └╥┘┌─┐
# q_1: ┤ X ├──■───╫─┤M├───
#      └───┘┌─┴─┐ ║ └╥┘┌─┐
# q_2: ─────┤ X ├─╫──╫─┤M├
#           └───┘ ║  ║ └╥┘
# c: 3/═══════════╩══╩══╩═
#                 0  1  2
# Counts: {'010': 256}

# === Toffoli AND for a=1, b=0 ===
# Circuit:
#      ┌───┐     ┌─┐
# q_0: ┤ X ├──■──┤M├──────
#      └───┘  │  └╥┘┌─┐
# q_1: ───────■───╫─┤M├───
#           ┌─┴─┐ ║ └╥┘┌─┐
# q_2: ─────┤ X ├─╫──╫─┤M├
#           └───┘ ║  ║ └╥┘
# c: 3/═══════════╩══╩══╩═
#                 0  1  2
# Counts: {'001': 256}

# === Toffoli AND for a=1, b=1 ===
# Circuit:
#      ┌───┐     ┌─┐
# q_0: ┤ X ├──■──┤M├──────
#      ├───┤  │  └╥┘┌─┐
# q_1: ┤ X ├──■───╫─┤M├───
#      └───┘┌─┴─┐ ║ └╥┘┌─┐
# q_2: ─────┤ X ├─╫──╫─┤M├
#           └───┘ ║  ║ └╥┘
# c: 3/═══════════╩══╩══╩═
#                 0  1  2
# Counts: {'111': 256}

# --- Testing OR via Toffoli & X ---

# === OR via Toffoli for a=0, b=0 ===
# Circuit:
#      ┌───┐     ┌───┐┌─┐
# q_0: ┤ X ├──■──┤ X ├┤M├──────
#      ├───┤  │  ├───┤└╥┘┌─┐
# q_1: ┤ X ├──■──┤ X ├─╫─┤M├───
#      └───┘┌─┴─┐├───┤ ║ └╥┘┌─┐
# q_2: ─────┤ X ├┤ X ├─╫──╫─┤M├
#           └───┘└───┘ ║  ║ └╥┘
# c: 3/════════════════╩══╩══╩═
#                      0  1  2
# Counts: {'000': 256}

# === OR via Toffoli for a=0, b=1 ===
# Circuit:
#      ┌───┐          ┌───┐┌─┐
# q_0: ┤ X ├───────■──┤ X ├┤M├──────
#      ├───┤┌───┐  │  ├───┤└╥┘┌─┐
# q_1: ┤ X ├┤ X ├──■──┤ X ├─╫─┤M├───
#      └───┘└───┘┌─┴─┐├───┤ ║ └╥┘┌─┐
# q_2: ──────────┤ X ├┤ X ├─╫──╫─┤M├
#                └───┘└───┘ ║  ║ └╥┘
# c: 3/═════════════════════╩══╩══╩═
#                           0  1  2
# Counts: {'110': 256}

# === OR via Toffoli for a=1, b=0 ===
# Circuit:
#      ┌───┐┌───┐     ┌───┐┌─┐
# q_0: ┤ X ├┤ X ├──■──┤ X ├┤M├──────
#      ├───┤└───┘  │  ├───┤└╥┘┌─┐
# q_1: ┤ X ├───────■──┤ X ├─╫─┤M├───
#      └───┘     ┌─┴─┐├───┤ ║ └╥┘┌─┐
# q_2: ──────────┤ X ├┤ X ├─╫──╫─┤M├
#                └───┘└───┘ ║  ║ └╥┘
# c: 3/═════════════════════╩══╩══╩═
#                           0  1  2
# Counts: {'101': 256}

# === OR via Toffoli for a=1, b=1 ===
# Circuit:
#      ┌───┐┌───┐     ┌───┐┌─┐
# q_0: ┤ X ├┤ X ├──■──┤ X ├┤M├──────
#      ├───┤├───┤  │  ├───┤└╥┘┌─┐
# q_1: ┤ X ├┤ X ├──■──┤ X ├─╫─┤M├───
#      └───┘└───┘┌─┴─┐├───┤ ║ └╥┘┌─┐
# q_2: ──────────┤ X ├┤ X ├─╫──╫─┤M├
#                └───┘└───┘ ║  ║ └╥┘
# c: 3/═════════════════════╩══╩══╩═
#                           0  1  2
# Counts: {'111': 256}

# === End of Lab 4 ===
# ############