
# W01_getting_started.py
# This code demonstrates how to create a simple quantum circuit that 
# puts a qubit in superposition and measures it, using Qiskit and the Aer simulator.
# The circuit consists of a single qubit and a single classical bit.
# The Hadamard gate (H) is applied to the qubit, which creates a superposition state.
# Finally, the qubit is measured, and the results are visualized using a histogram.
# The expected outcome is that the qubit will be measured as 0 or 1 with equal probability,
# indicating that it is in a superposition state.

# Qiskit is a powerful open-source framework for quantum computing, developed by IBM.
# It provides tools for creating, simulating, and running quantum circuits on real quantum hardware.
    # The QuantumCircuit class is used to create quantum circuits, which consist of quantum gates and measurements.
    # The transpile function is used to optimize the quantum circuit for a specific backend, such as the Aer simulator.    
# The Aer simulator is a high-performance simulator that allows us to test and debug quantum circuits before running them on actual quantum devices.
# In this example, we will create a simple quantum circuit that demonstrates the concept of superposition, which is a fundamental principle of quantum mechanics.

from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

qc = QuantumCircuit(1,1) # Create a quantum circuit with 1 qubit and 1 classical bit
qc.h(0)                  # Apply the Hadamard gate to the qubit, putting it in superposition
qc.measure(0,0)          # Measure the qubit and store the result in the classical bit

backend = Aer.get_backend("aer_simulator")   # Use the Aer simulator as the backend for running the circuit
job     = backend.run(transpile(qc, backend), shots=1024)   #  Run the circuit on the simulator with 1024 shots (repetitions) to get a statistical distribution of results
counts  = job.result().get_counts()                      # Get the counts of measurement outcomes, which will show how many times the qubit was measured as 0 or 1
fig = plot_histogram(counts)                             # Plot a histogram of the measurement results, which will show the distribution of outcomes (0 and 1) from the measurements
plt.show()                                               # Display the histogram plot, which will visually represent the probabilities of measuring the qubit as 0 or 1.

#the result show that the qubit is in superposition state, 
# with equal probability of being measured as 0 or 1.