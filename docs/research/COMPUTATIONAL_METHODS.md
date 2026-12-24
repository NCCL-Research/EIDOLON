# Computational Methods

## 1. Exact State-Space Representation

For a `SimpleGraph` $G = (V, E)$ with sorted edge list $e_0, \dots, e_{m-1}$ ($u_k < v_k$), each orientation is encoded as an arbitrary-precision Python integer bitmask `bits` in $[0, 2^m - 1]$:
- Bit $k = 0 \implies u_k \to v_k$.
- Bit $k = 1 \implies v_k \to u_k$.

For each vertex $v \in V$, three precomputed bitmasks (`_flip_mask[v]`, `_sink_mask[v]`, `_source_mask[v]`) reduce sink/source tests and vertex flips to constant-time bitwise operations (`(bits & fm) == sm`, `bits ^ fm`).

## 2. Exact Enumeration of $\mathrm{AO}(G)$

`AcyclicOrientationSystem.enumerate_states()` enumerates all acyclic orientations without generating cyclic states via backtracking over edges $e_0, \dots, e_{m-1}$ while maintaining transitive reachability bitmasks `reach[v]`. An edge $u \to v$ is legal iff $u$ is not currently reachable from $v$. This avoids the $2^m$ blow-up of brute-force filtering and reproduces known Stanley (1973) counts exactly (verified in `tests/test_systems.py`).

## 3. Exact Functional-Graph Decomposition

`explore_orbits()` constructs the exact transition map $s \mapsto T(s)$ on $\mathrm{AO}(G)$ and performs a linear-time $O(|\mathrm{AO}(G)|)$ three-color DFS/path trace to extract:
- Canonicalized periodic orbits (rotated to start at minimum bitmask).
- Exact transient distance to the attractor cycle for every state.
- Basin sizes, Garden-of-Eden counts (in-degree 0), and bijectivity flags.
- Acyclicity verification via Kahn's topological sort on every successor state.
- Flip-equivalence class partition via BFS over single sink $\leftrightarrow$ source flips.

## 4. Exact Arithmetic Invariant & Homomesy Discovery

`analyze_observables()` evaluates global, topological (fundamental cycle basis via BFS spanning tree), bipartite, and local per-vertex/per-edge observables across all states. All orbit averages and homomesy comparisons use exact `fractions.Fraction` arithmetic, completely eliminating floating-point false positives.

## 5. Exact Rational Telescoping-Certificate Solver

Inspired by Mao (2026, `arXiv:2610.40882v1`), `find_local_telescoping_certificate()` tests whether a homomesic statistic $f$ with exact mean $c$ admits a sparse local coboundary potential $g(s) = \sum_j \alpha_j \phi_j(s)$ satisfying:
$$g(T(s)) - g(s) = f(s) - c \quad \forall s \in \mathcal{P},$$
where $\mathcal{P}$ is the set of periodic states (and separately checks extension to transient states). Linear systems are solved via exact Gaussian elimination over $\mathbb{Q}$ (`Fraction`), setting free variables to `0` for sparsity, and re-verified by direct substitution.

## 6. Lean 4 Automated Verification Bridge

`run_lean_verification()` locates `lean` and `lake`, builds `formalization/EIDOLON`, strips comments, scans every `.lean` source for forbidden tokens (`sorry`, `admit`, `axiom`, `unsafe`), enumerates proved theorems, and exports a structured JSON audit (`experiments/results/processed/lean_audit.json`).
