# Week 1: QC Mindset & First Circuits

## Lecture: Introduction and Historical Context

**Duration:** 45 minutes (lecture + small activities)

### Agenda & timing
1. **(0‑5 min) Course logistics & expectations**
   - Overview of syllabus, assessments, and weekly structure.
   - Python/Notebook environment requirement; where to find materials.
2. **(5‑15 min) Classical computing recap**
   - Vacuum tubes → transistors → integrated circuits → Moore's Law.
   - Limits of classical scaling and motivation for new paradigms.
   - Brief mention of problems with exponential time (e.g., factoring).
3. **(15‑25 min) Intro to quantum mechanics for computing**
   - **Superposition:** a quantum system can exist in multiple basis states at once; formally, a state vector is a linear combination \(\alpha|0\rangle+\beta|1\rangle\). The coefficients encode probabilities via the Born rule.
   - **Eigenstate / basis state:** a state with definite value for an observable (e.g. |0⟩ or |1⟩ for the Z observable).
   - **Two‑level systems:** physical implementations with two energy levels or polarization modes (spin‑½ particle, photon polarization, etc.).
   - **Postulates:**
     * States are unit vectors in a complex Hilbert space.
     * Evolution is unitary (Schrödinger equation).
     * Measurement projects onto an eigenbasis and yields probabilistic outcomes.
4. **(25‑35 min) Qubit formalism & basic gates**
   - **Qubit:** the quantum analogue of a bit; a two‑level quantum system described by \(|\psi\rangle=\alpha|0\rangle+\beta|1\rangle\) with \(|\alpha|^2+|\beta|^2=1\).
   - **Bloch sphere:** a geometric representation of a qubit state as a point on the surface of a unit sphere; |0⟩ and |1⟩ are the north and south poles, superpositions lie on the equator.
   - **Gate:** a unitary operation acting on qubits; examples:
     * Pauli X (bit-flip) analogous to NOT.
     * Pauli Z (phase-flip).
     * Hadamard (H) creates equal superposition: H|0⟩ = (|0⟩+|1⟩)/√2.
   - Introduce circuit diagram notation (lines for qubits, boxes for gates).
   - Demonstration using Qiskit (live notebook snippet) to display statevector or Bloch representation.
5. **(35‑45 min) Measurement, no‑cloning & quick exercise**
   - What happens when you measure a qubit? Born Rule and collapse.
   - No‑cloning theorem (idea only) and why quantum info is fragile.
   - In‑class exercise: predict the outcome of measuring \(H|0\rangle\) repeatedly.
   - Save time for questions and point ahead to Week 2 topics.

### Teaching tips
- Use slides or live notebook to display Bloch sphere rotations.
- Encourage students to run the simple 1‑qubit circuit during class if possible.
- Relate concepts back to references for deeper reading.

> **References:** Mermin [6], Nielsen & Chuang [7], Wong [11].

## Lab 1: Environment Setup and "Hello Quantum"

### Objectives
- Ensure every student has a working Python environment with the required tools.
- Write and execute the first simple quantum circuit using Qiskit.

### Tasks
1. **Environment installation** (Windows example shown; adapt for macOS/Linux):
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\activate
   pip install qiskit qiskit-aer matplotlib jupyter
   jupyter lab  # or jupyter notebook
   ```
2. **Repository structure:** create `intro/` directory and place this `week1.md` inside.
3. **First circuit** (in a new notebook):
   ```python
   from qiskit import QuantumCircuit, Aer, transpile
   from qiskit.visualization import plot_histogram

   qc = QuantumCircuit(1,1)
   qc.h(0)
   qc.measure(0,0)

   backend = Aer.get_backend("qasm_simulator")
   job     = backend.run(transpile(qc, backend), shots=1024)
   plot_histogram(job.result().get_counts())
   ```
4. **Verify output**: histogram should show roughly equal counts for 0 and 1.

### Submission
- Save the notebook as `W01_getting_started.ipynb` in the root of the repository.
- Include a short paragraph (in markdown cell) describing what the circuit does and why the histogram looks as it does.

> **Hint:** refer to Mermin [6] or Nielsen & Chuang [7] for Bloch sphere explanation.

---

*End of Week 1 materials.*