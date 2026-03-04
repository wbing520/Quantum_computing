# Week 8: Error Mitigation & Real Hardware

## Lecture: Reducing Noise on NISQ Devices

**Duration:** 45 minutes

### Objectives
- Introduce common error-mitigation techniques: readout error correction, zero-noise extrapolation (ZNE), probabilistic error cancellation.
- Discuss constraints of running on actual quantum hardware and strategies for reliable experiments.

### Agenda
1. **(0–10 min)** Recap noise types; why mitigation is needed.
2. **(10–20 min)** Readout-error mitigation: calibration matrices and correction of measurement counts.
3. **(20–30 min)** Zero‑noise extrapolation: stretching gates or inserting extra noise to extrapolate to zero; demonstration concept.
4. **(30–40 min)** Other techniques: measurement error mitigation, randomized compiling; relation to classical post‑processing.
5. **(40–45 min)** Outline process for submitting jobs to IBMQ or other hardware; best practices (job queuing, use of backend properties).

### Definitions
- **Readout error:** misidentification of |0⟩ vs |1⟩ during measurement.
- **Zero‑noise extrapolation:** technique to infer ideal expectation by running at multiple noise levels and extrapolating to zero.

> **References:** Qiskit documentation, Temme et al. (2017) on error mitigation

## Lab 8: Hardware & Mitigation

### Tasks
1. Notebook `W08_error_mitigation.ipynb`.
2. Choose a simple 2‑qubit circuit (e.g., Bell state); run it on `qasm_simulator` and record counts.
3. Run same circuit on real hardware (IBM Quantum) if account available; collect raw counts.
4. Apply readout-error mitigation using Qiskit's Ignis or primitives; compare corrected vs raw histograms.
5. Implement a basic ZNE experiment by inserting identity gates (e.g. extra CNOT pairs) to stretch noise and perform linear extrapolation of ⟨Z⊗Z⟩.
6. Write a short discussion: how effective were mitigation methods? what challenges did hardware runs present?

### Submission
- Notebook with data, code, and narrative.

*End of Week 8 materials.*