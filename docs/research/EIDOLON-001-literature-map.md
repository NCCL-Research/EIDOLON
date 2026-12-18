# EIDOLON-001 — Literature Map and Problem Selection

**Status:** Initial scoping document  
**Programme:** EIDOLON  
**Date:** 2026-12-18  
**Purpose:** Establish what is already known, identify defensible open questions, and select a tractable first computational investigation.

---

## 1. Executive finding

Neural population representations, representational geometry, low-dimensional neural manifolds, and computation through population dynamics are established research areas. EIDOLON must not present any of these concepts as its own discovery.

The literature supports a broad picture: population activity can be studied as structured trajectories or geometries in neural state space; those structures can constrain what downstream readouts can decode; and learning can change both population geometry and latent dynamics. However, descriptive geometry, dynamical explanation, and biological mechanism are not interchangeable. A geometric pattern in recorded activity does not by itself establish the circuit mechanism that produced it or prove that the pattern caused a behavioral change.

**Initial direction:** investigate the identifiability and robustness of geometry–dynamics analyses under controlled changes in neural population activity, especially when observations are noisy, incomplete, or sampled differently across learning stages. This is a candidate direction, not a novelty claim or a finalized theory.

## 2. What the literature already establishes

### 2.1 Population dynamics are a framework for studying computation

Vyas, Golub, Sussillo, and Shenoy review how coordinated neural population activity can be studied with dynamical-systems tools. Their framework connects population trajectories to computations in domains including motor control, timing, decision-making, and working memory. They also identify the challenge of determining how population dynamics implement specific computations and contribute to behavior.

Reference: [Computation Through Neural Population Dynamics (2020)](https://doi.org/10.1146/annurev-neuro-092619-094115).

### 2.2 Representational geometry links population activity to decodability

Chung and Abbott review geometric approaches to understanding distributed representations in biological and artificial neural networks. Their discussion includes classification capacity, untangling, abstraction, cognitive maps, and dynamic changes in motor systems. Geometry is a useful population-level description, but its interpretation depends on the task, measurements, and analysis.

Reference: [Neural Population Geometry: An Approach for Understanding Biological and Artificial Neural Networks (2021)](https://doi.org/10.1016/j.conb.2021.10.010).

Kriegeskorte and Wei explain the relationship between neuronal tuning and representational geometry. Tuning shapes population geometry, while geometry relates to Fisher information, mutual information, and ideal-observer performance. Importantly, different tuning configurations can produce the same geometry, so geometry does not uniquely identify the underlying neuronal code.

Reference: [Neural Tuning and Representational Geometry (2021)](https://doi.org/10.1038/s41583-021-00502-3).

### 2.3 Learning can reshape population representations

Gurnani and Cayco Gajic review learning-related changes in neural representations, including changes in manifold geometry and latent dynamics. Their review also discusses how task learning and continual learning in artificial networks may help frame questions about flexibility, compositionality, and interference.

Reference: [Signatures of Task Learning in Neural Representations (2023)](https://doi.org/10.1016/j.conb.2023.102759).

A recent review by Perich, Narain, and Gallego describes neural manifolds as low-dimensional descriptions of possible collective states of neural populations, shaped by intrinsic circuit constraints and extrinsic behavioral factors.

Reference: [A Neural Manifold View of the Brain (2025)](https://doi.org/10.1038/s41593-025-02031-z).

### 2.4 Methods are already being developed to connect geometry and dynamics

Gosztolai and colleagues introduced MARBLE, a geometric deep-learning approach that represents dynamical systems through local flow-field features and supports comparisons across systems. It has been evaluated on simulated systems and neural recordings. This is important prior work: EIDOLON should not simply reimplement MARBLE and call it a new framework.

Reference: [Interpretable Statistical Representations of Neural Population Dynamics and Geometry (2025 version of record)](https://doi.org/10.1038/s41592-024-02582-2).

Pollock and Jazayeri developed a method for synthesizing recurrent neural networks from task-relevant manifolds and dynamics, demonstrating it on a working-memory task with ring-manifold dynamics.

Reference: [Engineering Recurrent Neural Networks from Task-Relevant Manifolds and Dynamics (2020)](https://doi.org/10.1371/journal.pcbi.1008128).

### 2.5 Geometry can be linked to generalization under explicit assumptions

Wakhloo and colleagues developed an analytical account connecting neural population geometry to linear-readout generalization across tasks with shared latent structure, and examined the theory against macaque ventral-stream recordings. This provides a concrete example of how a mathematical theory can connect representational structure to computational performance.

Reference: [Neural Population Geometry and Optimal Coding of Tasks with Shared Latent Structure (2026)](https://doi.org/10.1038/s41593-025-02183-y). The paper first appeared as a 2024 preprint (https://arxiv.org/abs/2402.16770) and was published in Nature Neuroscience in February 2026.

---

## 3. Synthesis: established, unresolved, and unsafe-to-claim

| Area | Supported by existing work | Still unresolved / careful boundary |
|---|---|---|
| Population geometry | Population activity can have meaningful geometric structure related to decoding and task performance. | Geometry alone does not uniquely identify neuronal tuning, circuit mechanism, or causal role. |
| Population dynamics | Dynamical-systems methods can relate neural trajectories to computations. | A trajectory description does not by itself explain how a biological circuit implements a computation. |
| Learning | Learning can be accompanied by changes in population geometry and latent dynamics. | Which changes are general across tasks, regions, species, and learning regimes remains unsettled. |
| Generalization | Geometric properties can constrain the performance of specified readouts. | Conclusions depend on assumptions about readout class, task structure, sampling, and data regime. |
| Analysis methods | Several methods now jointly analyze geometry and dynamics. | Their reliability and interpretability under realistic observation constraints need careful evaluation. |

The table is a scoping synthesis, not a systematic review. The extracted literature summaries are useful for orientation; every claim used in a paper must be checked against the source article itself.

## 4. Candidate research problem

### Working question

**Under what observation conditions can analyses of neural population activity distinguish changes in representational geometry from changes in latent population dynamics during learning?**

This is deliberately narrower than asking how all neural representations emerge. It makes the first investigation computationally testable without claiming that a simulation establishes a biological mechanism.

### Why this question is worth testing

1. Geometry and dynamics are related but conceptually distinct descriptions of population activity.
2. Learning can alter both descriptions.
3. Neural recordings are finite and can be noisy, incomplete, and non-identical across sessions.
4. If analysis methods confuse a true change in geometry with a change in dynamics—or with an observation artifact—then downstream interpretations of learning may be unreliable.

These points motivate a benchmark. They do **not** yet establish that existing methods fail, or that EIDOLON has a novel solution.

### Initial hypothesis to test

In controlled systems where the ground-truth geometry and dynamics can be manipulated independently, some common analysis pipelines may fail to distinguish the two under specific combinations of noise, population subsampling, and temporal sampling.

This is a falsifiable methodological hypothesis. It may be rejected.

---

## 5. Proposed first computational investigation

### EIDOLON-001A — Controlled identifiability benchmark

Build a small, transparent generative testbed in which ground-truth factors are known.

**Independent factors to manipulate:**
- Population-state geometry.
- Latent temporal dynamics.
- Observation noise.
- Number of observed units.
- Temporal sampling density.
- Across-session unit correspondence.

**Analysis families to compare:**
- Linear dimensionality reduction and subspace comparisons.
- Representational dissimilarity / geometry comparisons.
- Simple dynamical-system summaries and trajectory comparisons.
- At least one established joint geometry–dynamics method, subject to implementation and licensing checks.

**Evaluation criteria:**
- Can the analysis recover a geometry change when dynamics are held fixed?
- Can it recover a dynamics change when geometry is held fixed?
- Does it falsely report a change when only observation conditions change?
- How do conclusions vary with noise, unit subsampling, and temporal sampling?
- Are results reproducible across random seeds and parameter settings?

### Controls

- A no-change condition.
- Geometry-only change.
- Dynamics-only change.
- Geometry-plus-dynamics change.
- Observation-only change, with the underlying generator held fixed.

### Minimum reproducibility requirements

- Fixed and documented random seeds.
- Explicit model equations and parameter definitions.
- Separate training, validation, and evaluation data where applicable.
- Unit tests for the generators and analysis metrics.
- Saved configuration files and machine-readable results.
- Baselines before any proposed new method.
- Negative results retained and reported.

### Interpretation boundary

The first benchmark would establish properties of the synthetic systems and analysis procedures only. It would not establish how a biological brain learns, nor validate a neural mechanism. Any later biological claim would require appropriate neural data and independent validation.

---

## 6. Decision gates

Do not expand this into a large model until the following are satisfied:

1. **Literature verification:** inspect the full methods and limitations of the most relevant papers; verify bibliographic metadata.
2. **Formal definitions:** define geometry change, dynamics change, and observation change mathematically.
3. **Identifiability:** show that the synthetic generator can vary the factors independently and that the intended ground truth is recoverable in principle.
4. **Baseline selection:** justify every analysis method from prior literature.
5. **Pilot:** run the smallest experiment that can reveal whether the question is measurable.
6. **Novelty check:** compare any observed result against the closest existing methods and benchmarks before describing it as a contribution.

If the benchmark merely reproduces known results, that is useful validation but not a novel scientific contribution. The project should then refine its question rather than inflate its claims.

---

## 7. Initial bibliography

1. Vyas, S., Golub, M. D., Sussillo, D., & Shenoy, K. V. (2020). *Computation Through Neural Population Dynamics*. Annual Review of Neuroscience. https://doi.org/10.1146/annurev-neuro-092619-094115
2. Chung, S., & Abbott, L. F. (2021). *Neural Population Geometry: An Approach for Understanding Biological and Artificial Neural Networks*. Current Opinion in Neurobiology. https://doi.org/10.1016/j.conb.2021.10.010
3. Kriegeskorte, N., & Wei, X.-X. (2021). *Neural Tuning and Representational Geometry*. Nature Reviews Neuroscience. https://doi.org/10.1038/s41583-021-00502-3
4. Gurnani, H., & Cayco Gajic, N. A. (2023). *Signatures of Task Learning in Neural Representations*. Current Opinion in Neurobiology. https://doi.org/10.1016/j.conb.2023.102759
5. Gosztolai, A., Peach, R. L., Arnaudon, A., Barahona, M., & Vandergheynst, P. (2025). *Interpretable Statistical Representations of Neural Population Dynamics and Geometry*. Nature Methods. https://doi.org/10.1038/s41592-024-02582-2
6. Pollock, E., & Jazayeri, M. (2020). *Engineering Recurrent Neural Networks from Task-Relevant Manifolds and Dynamics*. PLOS Computational Biology. https://doi.org/10.1371/journal.pcbi.1008128
7. Perich, M. G., Narain, D., & Gallego, J. A. (2025). *A Neural Manifold View of the Brain*. Nature Neuroscience. https://doi.org/10.1038/s41593-025-02031-z
8. Wakhloo, A. J., Slatton, W., & Chung, S. (2026). *Neural Population Geometry and Optimal Coding of Tasks with Shared Latent Structure*. Nature Neuroscience. https://doi.org/10.1038/s41593-025-02183-y

---

## 8. Implementation milestone: controlled generator

The first controlled generator is now implemented in `eidolon/generators/linear_population.py`.

Its latent process is:

\[
 z_{t+1}=A z_t+\epsilon_t,\qquad A=\rho R(\theta),\qquad \epsilon_t\sim\mathcal{N}(0,(1-\rho^2)I).
\]

The observed population is:

\[
 x_t=Wz_t+\eta_t,\qquad W=Q\,\mathrm{diag}(s_1,s_2),\qquad Q^TQ=I.
\]

Here, the rotation angle \(\theta\) changes temporal dynamics while preserving the theoretical stationary latent covariance. The singular values \(s_1,s_2\) change the population covariance geometry while leaving the latent transition matrix unchanged. Observation noise is independently configurable.

The generator returns the activity, latent states, observation map, transition matrix, and theoretical covariance so experiments can compare estimates with known ground truth. It is explicitly a synthetic method-validation system, not a biological model.

**Validation:** the local test suite passed all 12 tests, including deterministic reproducibility, independent geometry/dynamics parameter checks, observation-noise covariance, metric output shapes, and invalid-parameter handling.

## 9. Next computational step

Implement baseline analysis metrics and a small pilot experiment:

1. Estimate population covariance and participation ratio as descriptive geometry measures.
2. Estimate lag-one cross-covariance and a simple linear dynamical summary.
3. Compare baseline, geometry-only, dynamics-only, combined-change, and observation-only conditions.
4. Repeat across random seeds and report uncertainty rather than relying on a single simulation.
5. Verify that finite-sample estimation error is not mistaken for a true geometry or dynamics change.

Do not introduce a new method until these baselines reveal a specific failure mode worth addressing.

**Current status:** literature scoping committed; controlled generator implemented; 12 unit tests pass locally; no new theory claimed; no biological conclusion established.
