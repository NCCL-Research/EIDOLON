# Formal Verification (Lean 4)

## 1. Environment

- **Compiler:** `Lean (version 4.37.1, x86_64-w64-windows-gnu, Release)`
- **Build tool:** `Lake 5.0.0`
- **Project path:** `formalization/EIDOLON/`
- **Dependencies:** **Pure Lean 4 core only** (zero Mathlib dependency, enabling full clean builds in ~8 seconds).
- **Cleanliness audit:** Verified via `src/eidolon/verification/lean_checker.py` (`experiments/results/processed/lean_audit.json`):
  - `compiled_ok`: `true` (`exit_code = 0`)
  - `forbidden_hits`: `[]` (**zero `sorry`, zero `admit`, zero `axiom`, zero `unsafe`**)
  - `strictly_verified`: `true`

## 2. Formalized Modules & Proved Theorems

### `EIDOLON/AcyclicOrientations.lean`
- `sinks_independent`: No two adjacent vertices can both be sinks.
- `sources_independent`: Dual — no two adjacent vertices can both be sources.
- `flipVertex_involutive`: Single-vertex edge reversal is an involution.
- `flip_sink_is_source`: Flipping a sink converts it to a source.
- `flip_source_is_sink`: Flipping a source converts it to a sink.
- `isSinkBool_eq_true` / `isSourceBool_eq_true`: Decidable boolean predicates exactly reflect propositional definitions.
- `sink_becomes_source_parallel`: Every sink of $O$ becomes a source of `parallelSinkFlip O`.

### `EIDOLON/ToggleAndInvariants.lean`
- `toggle_flips_extremal_bool`: Flipping a vertex preserves its extremal status.
- `orientation_ext`: Pointwise extensionality of orientations.
- `toggleAt_involutive`: Strict local toggle $\tau_v$ is a strict involution on all orientations.
- `toggleSweep_reverse_inv`: `toggleSweep vs.reverse (toggleSweep vs O) = O` for every graph, orientation, and vertex list `vs`.
- `toggleSweep_injective`: Universal injectivity (hence bijectivity on finite $\mathrm{AO}(G)$) of every Coxeter toggle sweep $T_\pi$.

### `EIDOLON/LyapunovWalk.lean`
- `parallel_edge_target_not_sink`: No directed edge in $P_{\mathrm{sink}}(O)$ enters a former sink of $O$.
- `parallel_edge_between_nonsinks_preserved`: Edges between non-sinks keep their direction under $P_{\mathrm{sink}}$.
- `DirectedWalk.snoc` & `DirectedWalk.target_has_neighbor`: Structural walk lemmas.
- `parallel_walk_from_nonsink_preserved`: Any walk in $P_{\mathrm{sink}}(O)$ starting at a non-sink already exists in $O$.
- `nonsink_has_outgoing_edge`: Every non-isolated non-sink has an outgoing edge.
- `parallel_walk_lyapunov`: Every directed walk of length $k+1$ in $P_{\mathrm{sink}}(O)$ implies a directed walk of length $k+1$ already in $O$.
- `parallel_collision_lemma`: General non-injectivity criterion for $P_{\mathrm{sink}}(O) = P_{\mathrm{sink}}(\mathrm{flip}_u(O))$.

### `EIDOLON/CycleFlux.lean`
- `local_flux_conserved_at_flip`: Flipping an extremal vertex conserves `edgeSign a w + edgeSign w b`.
- `cycle_flux_invariant_avoiding`: Flipping a vertex disjoint from a walk leaves `walkFlux` unchanged.
- `cycle_flux_invariant_under_flip`: Exact signed cycle flux invariance for any cycle through a flipped extremal vertex.
- `edge_flip_parity_balance`: If $|k_u - k_v| \le 1$ and $(k_u + k_v) \bmod 2 = 0$, then $k_u = k_v$.

### `EIDOLON/VerifiedExamples.lean`
- `P3_O1_ne_O2` & `P3_parallel_collision`: Kernel-verified minimal collision witness on $P_3$.
- `C4_alt_period_2`, `C4_alt_flux_zero`, `C4_alt_flux_preserved_after_parallel`: Period-2 orbit and flux conservation on $C_4$.
- `K3_parallel_period_3` & `K3_flux_constant_orbit`: Period-3 orbit and constant flux on $K_3$.

## 3. Formalization Boundaries (What Is NOT Yet Formalized)

In keeping with strict verification honesty, the following are **not** yet formalized inside Lean 4:
1. **Acyclicity preservation (`isAcyclic`)** — proven mathematically (a flipped sink becomes a source and cannot lie on a cycle), not yet encoded as a Lean theorem.
2. **Full graph-theoretic bridge** linking `parallel_walk_lyapunov` to a computable `longestPathLength : Orientation G → Nat` function and deducing orbit invariance inside Lean.
3. **Full Bijectivity Dichotomy** (`∃ non-cut non-universal vertex` in every connected non-complete graph + reverse-BFS orientation construction).
4. **Conjecture `EIDOLON-C1`** (`lex_min_sink_flip` unique orbit of period $n$ on connected graphs) — currently open analytically and formally.
