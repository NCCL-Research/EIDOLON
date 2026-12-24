# EIDOLON Final Handover Report

**Prepared by:** Autonomous EIDOLON Research Team (NCCL)  
**Window:** December 24–27, 2026 (consolidated execution completed in autonomous session on December 24, 2026)  
**Repository:** `C:\Users\user\.gemini\antigravity\scratch\eidolon`  
**Config Hash:** `de17db63fac7dd73` | **Master Seed:** `20261224`

## 1. What Was Completed

1. **Primary Research Question & Literature Grounding:** Evaluated all 6 candidate directions (A–F), executed live arXiv searches via `literature-search-arxiv` (20 verified references with URLs/DOIs archived in `literature_cache/`), and selected **`EIDOLON-RQ1`** (local sink/source reversal dynamics on $\mathrm{AO}(G)$).
2. **Modular Computational Discovery Engine (`src/eidolon/`):**
   - `core/`: `DiscreteSystem` ABC, environment fingerprinting, SHA-256 config hashing, exact `Fraction`-preserving JSON/CSV I/O.
   - `systems/`: `SimpleGraph` (fundamental cycle basis, bipartition, canonical labeling, exhaustive non-isomorphic generator, ER generator) + `AcyclicOrientationSystem` with 6 local reversal operators and bitmask acceleration.
   - `discovery/`: Linear-time exact functional-graph orbit/transient/basin/flip-class explorer, exact `Fraction` invariant/monovariant/homomesy classifier, and minimal-counterexample hypothesis tester.
   - `analysis/`: Exact rational Gaussian-elimination telescoping-certificate solver + structural graph invariants (girth, Laplacian rank, Kirchhoff spanning trees).
   - `verification/`: Automated Lean 4 compilation and zero-`sorry`/zero-axiom auditor.
   - `visualization/`: Reproducible matplotlib plotting pipeline reading strictly from saved results.
3. **Executed Experimental Programme (14.90 s total):**
   - **86 connected graphs** (all 29 non-isomorphic graphs $n=3..5$ + 20 structured $n=6..8$ + 37 seeded ER graphs) × **5 operators** (430 full exact state-space decompositions).
   - **19 hypothesis tests** (`processed/hypothesis_results.json`): 14 survived 86/86; 5 refuted with minimal counterexamples (`C_6`, `G4_4`, `G4_2`).
   - **55 exact rational telescoping certificates** (`processed/telescoping_certificates.json`).
   - **120 vertex-ordering permutation trials** (`raw/vertex_order_sensitivity.csv`).
   - **Boundary-case audit** (`raw/boundary_cases.json`).
   - **900 randomized ER trajectory stress tests** ($n=7..14$) for Conjecture `EIDOLON-C1` (0 exceptions).
4. **Lean 4 Formal Verification (`formalization/EIDOLON/`):**
   - Installed **Lean 4 v4.37.1 + Lake 5.0.0** via `elan`.
   - Authored and compiled **5 pure-core modules, 32 theorems** (`compiled_ok = true`, `exit_code = 0`, **`forbidden_hits = []`** — zero `sorry`, zero `admit`, zero `axiom`, zero `unsafe`).
5. **Automated Test Suite (`tests/`):** 16/16 `pytest` tests passing.
6. **6 Reproducible Figures (`figures/`):** Generated strictly from recorded raw/processed files.
7. **Complete Documentation Suite:** All 11 required top-level documents plus `HANDOVER.md` and `documentation/DAILY_LOG.md`.
8. **Prior Draft Preservation:** Initial Dec 24 morning neural-ODE draft preserved unmodified under `archive/initial_neural_ode_draft/` (nothing deleted).

## 2. What Failed / Was Refuted / Remains Open

- **Refuted hypotheses (valuable negative/falsification findings):**
  - `H6` & `H7`: Single periodic orbit per flip class fails for $P_{\mathrm{sink}}$ and $C_\pi^{\mathrm{sink}}$ starting at **`C_6`** (despite passing 29/29 for $n \le 5$).
  - `H9`: Trapped-height attractors exist under $P_{\mathrm{sink}}$ (`C_6`: `L_orb = 3 > L_min = 2`).
  - `H10`: `deg_weighted_sink_minus_source` is NOT universally 0-homomesic under $T_\pi$ (minimal counterexample: diamond `G4_4`).
  - `H13`: `n_sinks_minus_sources` is NOT universally 0-homomesic under $P_{\mathrm{sink}}$ (minimal counterexample: paw `G4_2` with mean `-1/3`).
- **Initial minor tooling issues resolved during execution:** PowerShell quoting in first `search_arxiv.py` batch (resolved via Python `subprocess.run`); PowerShell UTF-16 redirection on `homomesy.json` (converted to UTF-8); pytest auto-collecting imported `test_hypothesis` (aliased); missing constructor check for `bipartite_sink_sweep` (added); initial Lean 4 `simp`/tactic errors (all resolved to clean zero-error build).
- **Open items requiring researcher attention:**
  1. Analytical/formal proof (or large-$n$ counterexample) for **Conjecture `EIDOLON-C1`** (`lex_min_sink_flip` unique orbit of period $n$).
  2. OpenAlex/publisher DOI verification for classical references (Stanley 1973, Pretzel 1986) and deeper novelty audit against Eriksson/chip-firing literature.
  3. Extending Lean 4 formalization to acyclicity preservation and the full graph-theoretic proof of Theorem 5.
  4. Investigating the exact formula for `C_{2k}` orbit splitting under $P_{\mathrm{sink}}$ and `2×` orbit doubling under $T_\pi$ vs. $C_\pi^{\mathrm{sink}}$.

## 3. Recommended Next Action for Researcher

Set `C:\Users\user\.gemini\antigravity\scratch\eidolon` as the active workspace, inspect `RESULTS.md`, `figures/fig3_hypothesis_verdicts.png`, `figures/fig4_flip_class_splitting.png`, and `formalization/EIDOLON/EIDOLON/LyapunovWalk.lean`, then prioritize `ROADMAP.md` Priority 1 (`EIDOLON-C1`).
