# Week 9: Quantum Machine Learning Introduction

## Lecture: QML Concepts

**Duration:** 45 minutes

### Objectives
- Introduce the idea of using quantum circuits for machine learning tasks.
- Explain data re-uploading, feature maps, and quantum kernels.
- Show how a variational classifier works.

### Agenda
1. **(0–10 min)** Motivation: why consider quantum models? potential advantage in feature space.
2. **(10–20 min)** Feature maps: encoding classical data into quantum states via parametrized gates.
3. **(20–30 min)** Data re‑uploading concept: sequential encoding to build richer maps.
4. **(30–40 min)** Variational classifier: circuit ansatz + measurement + classical optimizer; compare to classical neural networks.
5. **(40–45 min)** Kernel methods: define quantum kernel as inner product of states; sketch training via SVM.

### Definitions
- **Feature map:** mapping x→|φ(x)⟩ using parameterized quantum circuit.
- **Re‑uploading:** repeatedly encoding data into different layers to increase expressivity.
- **Quantum kernel:** k(x,y)=|⟨φ(x)|φ(y)⟩|^2.

> **References:** Schuld et al. papers on QML, PennyLane tutorials

## Lab 9: Variational Classifier

### Tasks
1. Notebook `W09_qml.ipynb`.
2. Generate a tiny 2‑D dataset (e.g., 50 points per class, separable by circle).
3. Build a quantum circuit that encodes points with RY(x) RZ(y) etc. and uses a 1‑ or 2‑qubit ansatz.
4. Use a classical optimizer (from PennyLane or torch) to train parameters to classify points via expectation ⟨Z⟩ sign.
5. Plot decision boundary before and after training; compute accuracy.
6. Optional: compute quantum kernel matrix and train SVM classically.

### Submission
- Notebook with dataset generation, training, plots, and commentary.

*End of Week 9 materials.*