# Week 7 – Quantum Ethics: Macroethics, Microethics & Positionality

## Context

- Audience: $$\text{Undergraduate quantum computing majors}$$  
- Duration: $$45 \text{ minutes (lecture)}$$  
- Topics:
  - Why ethics matters in quantum computing
  - Macroethics vs microethics
  - Researcher positionality
  - Democratization of technology and algorithmic bias
  - Setup for Week 7 case study: “Democratization of Tech”

---

## 1. Why Ethics in Quantum Computing?

### 1.1 Impact Beyond the Lab

Quantum technologies are not just technical curiosities; they may reshape:

- **Security & cryptography**
  - Potential to break widely-used public-key cryptosystems (e.g., RSA via Shor’s algorithm).
  - New forms of secure communication (QKD).
- **Economy & industry**
  - Optimization for logistics, finance, energy.
  - Materials and drug discovery via simulation.
- **Inequality & power**
  - Who gains early access to powerful machines?
  - Who sets standards and decides on acceptable risks?

Ethical questions arise at:

- Design stage (what problems we prioritize).
- Deployment stage (who benefits or is harmed).
- Governance stage (who regulates and how).

---

### 1.2 Ethical Questions Specific to Quantum

Some domain-specific questions:

- **Cryptography transition**:
  - When (and how) should we move to post-quantum cryptography?
  - Who bears the cost of migration?
- **Access to hardware**:
  - If only large corporations or rich countries can build large quantum computers, what happens to smaller actors?
- **Hype vs reality**:
  - Overpromising can distort funding priorities and public understanding.
  - Under-characterizing limitations can create misplaced trust.

Ethics is not only about “bad actors” but also about:

- Systemic effects.
- Structural inequalities.
- Institutional choices.

---

## 2. Macroethics vs Microethics

### 2.1 Macroethics

**Macroethics**: Ethical issues at the level of:

- Societies
- Governments
- Institutions
- Fields of research

Examples in quantum:

- **Global standards** for post-quantum cryptography.
- **Export controls** and national security policies on quantum tech.
- **Funding priorities**:
  - Which quantum applications get public investment?
- **Global inequality**:
  - Who has access to quantum education and infrastructure?

Macroethical questions tend to involve:

- Public policy.
- Collective decision-making.
- Long-term societal impact.

---

### 2.2 Microethics

**Microethics**: Ethical issues in:

- Day-to-day decisions of individual researchers and engineers.
- Local contexts (labs, research groups, companies).

Examples in quantum:

- **Data honesty**:
  - Accurately reporting noise, error rates, and limitations.
- **Benchmarking choices**:
  - Choosing benchmarks that reflect real use cases, not just those flattering your system.
- **Publication choices**:
  - Avoiding misleading graphs or cherry-picked results.
- **Software defaults**:
  - How do your library’s defaults encourage or discourage good practices?

Microethics often involves:

- Personal responsibility.
- Professional norms (e.g., IEEE, ACM codes of ethics).
- Lab and company culture.

---

### 2.3 Connections Between Macro and Micro

Macroethics and microethics are linked:

- Macro-level policies shape what options are available at the micro level.
- Micro-level behaviors, aggregated, create macro-level outcomes.

Example:

- If many researchers over-hype results in their publications (micro), this can fuel unrealistic public expectations (macro) and distort funding.

Understanding both levels helps you:

- See your work in context.
- Recognize how “small” decisions can scale up.

---

## 3. Researcher Positionality

### 3.1 What Is Positionality?

**Positionality**: The idea that you, as a researcher, are not “neutral” or “view from nowhere.”

Your perspectives are shaped by:

- Background (e.g., race, gender, class, nationality).
- Training and discipline (physics, CS, engineering, policy).
- Institutional context (university, national lab, company).
- Personal values and experiences.

These shape:

- Which problems you see as important.
- What risks you consider serious.
- Who you see as “stakeholders.”

---

### 3.2 Examples of Positionality in Quantum

Consider two researchers:

1. A cryptographer working at a national security agency.
   - May focus on:
     - Quantum threats to existing encryption.
     - Secure communications for critical infrastructure.
   - Might prioritize:
     - National competitiveness and defense.

2. A researcher in a Global South university with limited resources.
   - May focus on:
     - Open-source tooling.
     - Low-cost educational access to quantum programming.
   - Might prioritize:
     - Democratizing access, avoiding new forms of technological colonization.

Both are doing “quantum computing,” but their positionalities lead them to:

- Different problem framings.
- Different values and concerns.

---

### 3.3 Why Positionality Matters for You

As a quantum computing student:

- You will make:
  - Choices about research topics.
  - Choices about which problems to optimize for.
  - Choices about how transparent you are about limitations.

Being aware of positionality helps you:

- Reflect on **who benefits** from your work.
- Identify **blind spots** (e.g., ignoring certain communities).
- Engage more thoughtfully with stakeholders outside of your immediate circle.

A useful practice:

- Periodically write a short positionality statement for your projects:
  - Who are you?
  - Who is impacted by your work?
  - Whose perspectives are you including or excluding?

---

## 4. Democratization of Tech & Algorithmic Bias

### 4.1 “Democratization of Quantum Computing”

Often used to describe:

- Cloud access to quantum hardware (e.g., IBM Quantum, AWS Braket).
- Open-source software (Qiskit, Cirq, PennyLane).
- Educational materials and MOOCs.

Potential benefits:

- Lower barrier to entry.
- Global participation in early quantum development.
- More diverse innovation.

But also consider:

- **Access is not equal**:
  - Requires internet, hardware, time, and background knowledge.
- **Platform power**:
  - A few companies may control the main cloud platforms and technical roadmaps.
- **Data and lock-in**:
  - Dependence on proprietary APIs or user data controlled by a small number of organizations.

Democratization is not just about **access** but about **meaningful participation and control**.

---

### 4.2 Algorithmic Bias in Quantum Context

Algorithmic bias is usually discussed in classical ML/AI, but similar concerns can emerge in quantum:

- **Which benchmarks do we optimize for?**
  - Certain problem instances (e.g., financial optimization) may be prioritized over social good applications.
- **What data or models do we use in hybrid quantum-classical algorithms?**
  - E.g., quantum-enhanced ML still relies on classical data, which can be biased.
- **Whose problems are we solving?**
  - For example, focusing on quantum speedups for high-frequency trading vs public health logistics.

Bias can appear in:

- Problem selection.
- Metrics of “success” (e.g., speed vs fairness vs interpretability).
- Who gets to define what counts as a “valuable” quantum application.

---

### 4.3 Ethical Questions to Ask as Developers

When building quantum algorithms or tools, you can ask:

- **Stakeholders**:
  - Who is directly impacted by this application?
  - Who might be indirectly affected?
- **Benefits and burdens**:
  - Who benefits most?
  - Who bears the risks or costs?
- **Alternatives**:
  - Is quantum necessary, or could classical solutions be improved instead?
  - Are we using quantum because it is “cool,” or because it is justified for this use case?
- **Transparency**:
  - Are we honest about noise, scalability, and limitations?
  - Could others meaningfully audit or critique our claims?

---

## 5. Case Study Setup: “Democratization of Tech”

This week’s associated activity (lab) is not primarily coding; instead, it is:

- A structured reflection and discussion around:
  - Cloud quantum access,
  - Open-source quantum software,
  - Who is empowered or marginalized by current trends.

We will look at:

- A hypothetical scenario:
  - A consortium providing free quantum cloud access to students worldwide, but collecting usage data and restricting some problem domains.
- Questions:
  - Is this truly “democratization”?
  - What is the trade-off between access and dependence?

(See `week07_lab.py` for prompts.)

---

## 6. Summary of Week 7

Key points:

- **Macroethics**: societal, institutional, and global questions about quantum tech (security, inequality, governance).
- **Microethics**: everyday professional decisions (data honesty, benchmarking, transparency).
- **Positionality**: your background and context shape what you see as important, and how you frame problems.
- **Democratization and bias**:
  - Access to quantum resources is uneven.
  - Problem selection and benchmarks can encode values and biases.
- Ethics is not an optional add-on; it is part of responsible quantum computing practice.

Next week (Week 8):

- We return to a more technical focus with **quantum communication**:
  - BB84 and Ekert (E91) protocols,
  - Quantum Key Distribution (QKD),
  - Lab simulating Alice, Bob, and Eve.