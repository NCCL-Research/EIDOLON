# Research Question & Candidate Direction Evaluation

## 1. Evaluation of Six Candidate Directions

Before committing to a single primary question, EIDOLON evaluated the six candidate programme directions specified in the charter across six criteria: **mathematical depth**, **computational feasibility**, **literature context**, **distinct contribution potential**, **verification suitability (Lean 4)**, and **reproducibility**.

| Direction | Mathematical Depth | Computational Feasibility (4 days) | Lean 4 Verification (Core, no heavy Mathlib) | Counterexample / Invariant Richness | Decision |
|---|---|---|---|---|---|
| **A.** Emergent properties in complex networks | High | Medium | Low–Medium (often statistical/asymptotic) | High | Partial context |
| **B.** Topological properties of dynamically evolving networks | Very High | Medium | Low (requires simplicial/persistent homology) | High | Secondary lens (cycle rank $\beta_1$) |
| **C.** Structural transitions in interacting mathematical systems | High | High | Medium | Medium–High | Sub-component (flip-class splitting) |
| **D.** Information propagation & preservation | High | Medium | Low–Medium (entropy/measure theory) | Medium | Rejected (heavy analytic overhead) |
| **E.** Local interaction rules → global system behaviour | Very High | **Very High** (exact finite bitmasks) | **Very High** (decidable discrete predicates) | **Very High** | **Selected (Primary)** |
| **F.** Computational discovery of mathematical invariants | Very High | **Very High** (exact $\mathbb{Q}$ arithmetic) | **Very High** (exact algebraic identities) | **Very High** | **Selected (Primary)** |

**Why E + F on acyclic-orientation reversal dynamics?**
- State spaces are **exact, finite, and discrete** (eliminating floating-point drift and numerical-approximation ambiguity).
- Local interaction rules (`parallel_sink_to_source`, `coxeter_sink_sweep`, `coxeter_toggle_sweep`, `lex_min_sink_flip`) admit **direct comparison** between synchronous, sequential, reversible-toggle, and greedy-asynchronous update regimes on identical graph topologies.
- Observables can be tested in **exact rational arithmetic (`fractions.Fraction`)**, enabling exact homomesy detection and exact telescoping-function certificate synthesis.
- Structural theorems (independent sets, involutions, bijectivity, walk Lyapunov bounds, signed cycle-flux conservation, minimal collision witnesses) are **100% formalizable in pure Lean 4 core** with zero `sorry` and zero custom axioms.

## 2. Primary Research Question (`EIDOLON-RQ1`)

> *For finite simple graphs $G = (V, E)$, how do local sink/source reversal operators on acyclic orientations $\mathrm{AO}(G)$ — specifically parallel sink-to-source reversal $P_{\mathrm{sink}}$, its dual $P_{\mathrm{src}}$, sequential Coxeter sink sweeps $C_\pi^{\mathrm{sink}}$, strict sink–source toggles $T_\pi$, and canonical lex-min sink firing $L_\pi^{\mathrm{sink}}$ — determine exact orbit invariants, homomesic statistics, attractor/transient phase structure, and minimal topological obstructions to invariant preservation?*

## 3. Sub-Questions & Testable Hypotheses

1. **Exact conservation laws:** Which topological quantities (e.g., fundamental cycle signed fluxes) are conserved across *every* local flip operator and *every* graph?
2. **Reversibility vs. dissipation:** Which operators are bijective on $\mathrm{AO}(G)$ for all graphs, which are bijective only on specific graph classes, and what are the exact necessary-and-sufficient structural conditions?
3. **Lyapunov / monovariant structure:** Do non-bijective sink-reversal operators admit exact monotone quantities (such as longest directed path length $L(O)$) that constrain transients and periodic attractors?
4. **Flip-class splitting & phase locking:** Does every flip-equivalence class host a unique periodic orbit, or can synchronous/sequential updating trap distinct phase-locked orbits inside the same equivalence class — and what is the minimal counterexample?
5. **Homomesy & telescoping certificates:** Which combinatorial statistics exhibit constant exact rational orbit averages across all periodic orbits, and when can those averages be certified by local coboundaries $f(s) - c = g(T(s)) - g(s)$?
6. **Vertex-ordering sensitivity:** How strongly do orbit counts and period spectra depend on vertex ordering $\pi$ across sequential operators?

## 4. Programme Scope & Independence

An initial morning draft on December 24, 2026 explored numerical integration of neural population ODEs (Wilson–Cowan and Jansen–Rit). When the EIDOLON charter was broadened to autonomous computational discovery and formal verification of complex systems, that draft was preserved unmodified under `archive/initial_neural_ode_draft/` and superseded by `EIDOLON-RQ1`. EIDOLON shares no research questions, codebases, datasets, or manuscripts with NFOT, The Memory Machine, or Noggin Labs.
