# Future Research Roadmap

## Priority 1 — Rigorous Resolution of Conjecture `EIDOLON-C1`
- **Analytical proof attempt:** Investigate whether greedy/lex-min firing `L_π^sink` is conjugate on each flip-equivalence class to a Coxeter element / chip-firing critical cycle where the minimum-index vertex acts as a distinguished sink-vertex fixing a unique admissible permutation $\sigma \in S_n$ of period $n$.
- **Adversarial counterexample hunt:** Construct targeted non-random graphs beyond $n = 14$ — high-girth cubic graphs, ladders, grids, Petersen graph, cages, and graphs with asymmetric long handles — and test multiple adversarial vertex orderings $\pi$.

## Priority 2 — Deep Literature Verification & Novelty Audit
- Use `literature-search-openalex` (with an optional free API key) to verify DOIs and full texts for Stanley (1973), Pretzel (1986), Eriksson (1994), and parallel chip-firing / source-to-sink firing literature to determine exact novelty status of Theorems 4–6 and Conjecture `EIDOLON-C1`.

## Priority 3 — Complete Lean 4 Formalization
- Add `isAcyclic` predicate and prove `parallelSinkFlip_preserves_acyclic` and `flip_extremal_preserves_acyclic` in Lean 4.
- Lift `parallel_walk_lyapunov` to a verified `L(P_sink O) ≤ L(O)` theorem and periodic-orbit constancy corollary.
- Formalize the connected non-complete graph lemma (`∃ u, non-cut ∧ non-universal`) to complete Theorem 5 entirely in Lean 4.
- Export discovered telescoping certificates from Python directly into automatically checked Lean 4 proof terms.

## Priority 4 — Explain the `C_6` Phase-Locking Bifurcation
- Characterize exact conditions under which a flip-equivalence class splits into multiple periodic orbits under $P_{\mathrm{sink}}$ (and when trapped attractors satisfy $L_{\mathrm{orb}} > L_{\min}$). Test whether `P_sink` orbit count on even cycles $C_{2k}$ obeys a closed-form necklace/Lyndon-word formula!
- Investigate the exact `2×` orbit-count doubling between `coxeter_sink_sweep` and `coxeter_toggle_sweep` observed on $C_6, C_7, C_8$ vs. the $>2\times$ explosion on `Prism_3`, `Bowtie_bridge`, and `TwoK3_P3`.

## Priority 4 — Generalize Discovery Engine to Adjacent Complex Systems
- Extend `DiscreteSystem` to: (a) signed-graph triad balance-flipping dynamics, (b) Abelian & non-Abelian sandpiles / rotor-routers, (c) Boolean threshold networks (Goles–Olivos Lyapunov generalizations), and (d) higher-order hypergraph acyclic orientations.
