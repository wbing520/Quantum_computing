# Week 2: Single-Qubit Gates and State Visualization

## Lecture: Gates, States, and Representations

**Duration:** 45 minutes

### Objectives
- Understand the basic single-qubit gates and their action on the Bloch sphere.
- Distinguish between statevector and shot-based (sampling) representations.
- Practice writing simple circuits and predicting outcomes.

### Agenda & timing
1. **(0–5 min)** Quick recap of Week 1 and connection to new material.
2. **(5–20 min)** Single-qubit gates
   - Review the Pauli matrices (X, Y, Z) and their matrix forms.
   - Introduce rotation gates: RX(θ), RY(θ), RZ(θ) and their action on the Bloch sphere.
   - Discuss the Hadamard gate as a 45° rotation around the X+Z axis.
   - Show matrix multiplication examples transforming basis states.
   - In-class demonstration using Qiskit to plot the Bloch vector after applying a gate.
3. **(20–30 min)** Statevector versus sampling:
   - Define statevector: the complete quantum state (complex amplitudes).
   - Define shot sampling: running a circuit many times and collecting counts.
   - Discuss when each is appropriate (theoretical reasoning vs. practical hardware limitations).
   - Live notebook: create a simple circuit, display statevector, then run on qasm_simulator with 1024 shots and show histogram.
4. **(30–40 min)** Small activity
   - Given a list of gate sequences, students predict the resulting state or measurement distribution.
   - Examples: HZ|0⟩, XH|0⟩, RY(π/2)|0⟩, etc.
5. **(40–45 min)** Wrap-up and outlook to Week 3 (entanglement).

### Key definitions (for undergraduates)
- **Pauli X:** flips |0⟩↔|1⟩, matrix \(\begin{pmatrix}0&1\\1&0\end{pmatrix}\).
- **Pauli Y, Z:** Y = \(\begin{pmatrix}0&-i\\i&0\end{pmatrix}\), Z = \(\begin{pmatrix}1&0\\0&-1\end{pmatrix}\).
- **Rotation gate:** a unitary that rotates the Bloch vector by θ about a specified axis.
- **Statevector:** vector of amplitudes; for one qubit, \([\alpha,\beta]^T\).
- **Shots:** number of repetitions used when measuring; used to estimate probabilities.

> **References:** Nielsen & Chuang [7], Mermin [6], Wong [11].

## Lab 2: Single-Qubit Experiments

### Objectives
- Apply single-qubit gates in Qiskit and visualize results.
- Compare statevector output to shot-based histograms.

### Tasks
1. **Create a new notebook** named `W02_single_qubit.ipynb`.
2. **Gate exploration:**
   ```python
   from qiskit import QuantumCircuit, Aer, transpile
   from qiskit.visualization import plot_bloch_multivector, plot_histogram

   qc = QuantumCircuit(1)
   qc.h(0)
   qc.s(0)            # S = phase gate
   qc.rx(0.5, 0)      # rotation about X by 0.5 radian

   backend = Aer.get_backend('statevector_simulator')
   result = backend.run(transpile(qc, backend)).result()
   plot_bloch_multivector(result.get_statevector())
   ```
   - Modify the sequence to try other gates (Z, Y, RY(π/4), etc.) and observe the Bloch sphere.
3. **Sampling comparison:**
   ```python
   qc.measure_all()
   backend = Aer.get_backend('qasm_simulator')
   job = backend.run(transpile(qc, backend), shots=1024)
   plot_histogram(job.result().get_counts())
   ```
   - Observe how the histogram matches the probabilities implied by the statevector.
4. **Write a short markdown explanation** summarizing several gate results and why the histograms look the way they do.

### Submission
- Save the notebook in repository root and push to class repo.
- Include answers to a couple of questions:
  1. What is the effect of applying H followed by Z to |0⟩? Provide both statevector and histogram.
  2. How many shots are needed to approximate the statevector within ±5%? (empirical).

---

*Week 2 materials complete.*