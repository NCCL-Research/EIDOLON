# Results

All empirical numbers below come directly from the frozen run `eidolon_rq1_full_v1` (`config_hash = de17db63fac7dd73`, seed `20261224`, wall time `14.90 s`, `N = 86` connected graphs: all 29 non-isomorphic graphs for $n \in \{3, 4, 5\}$ + 20 structured $n = 6..8$ graphs + 37 seeded Erdős–Rényi graphs). Raw data are stored in `experiments/results/raw/` and processed summaries in `experiments/results/processed/`.

## 1. Global Operator Comparison ($N = 86$ Connected Graphs)

| Operator | Acyclicity OK | Orbits $\subseteq$ Flip Class | Bijective | #Orbits = #Flip Classes | Mean Periodic Fraction | Max Transient | Max Period |
|---|---|---|---|---|---|---|---|
| `parallel_sink_to_source` ($P_{\mathrm{sink}}$) | 86/86 | 86/86 | 3/86 ($K_3, K_4, K_5$) | 80/86 | 35.98% | 6 | 8 |
| `parallel_source_to_sink` ($P_{\mathrm{src}}$) | 86/86 | 86/86 | 3/86 ($K_3, K_4, K_5$) | 80/86 | 35.98% | 6 | 8 |
| `coxeter_sink_sweep` ($C_\pi^{\mathrm{sink}}$) | 86/86 | 86/86 | 0/86 | 78/86 | 19.45% | 7 | 7 |
| `coxeter_toggle_sweep` ($T_\pi$) | 86/86 | 86/86 | **86/86** | 0/86 | **100.0%** | **0** | **24** |
| `lex_min_sink_flip` ($L_\pi^{\mathrm{sink}}$) | 86/86 | 86/86 | 3/86 ($K_3, K_4, K_5$) | **86/86** | 48.79% | **21** | 8 |

*Figure:* `figures/fig1_operator_comparison.png`, `figures/fig2_periodic_fraction_and_transients.png`.

## 2. Hypothesis & Counterexample Verdicts (19 Checks, 86 Graphs Each)

### Survived All 86/86 Graphs (0 Counterexamples)
- **`H1_*` (all 5 operators):** Acyclicity preserved on every state of every graph.
- **`H2_parallel_sink_to_source` & `H2_coxeter_toggle_sweep`:** Every fundamental cycle signed flux is a strict step invariant and flip-class invariant across all cyclic graphs (23/23 cyclic atlas graphs; 80/80 cyclic total; 86/86 including vacuously true trees).
- **`H3_parallel_bij_iff_complete`:** $P_{\mathrm{sink}}$ is bijective iff $G \cong K_n$ (analytically proved).
- **`H4_ldp_monovariant`:** $L(P_{\mathrm{sink}}(O)) \le L(O)$ on every single transition (walk lemma Lean 4 verified; also verified across 3,798 individual transitions in initial check with 0 violations).
- **`H5_uniform_flips_and_avg_deg_ratio`:** Every vertex flips equally often $k(\mathcal{C})$ per period and $\sum \deg(\text{sinks}) / \sum |\text{sinks}| = 2|E|/|V|$ identically in exact `Fraction` arithmetic (parity lemma Lean 4 verified).
- **`H8_lex_min_orbits_eq_fc`:** Every flip-equivalence class hosts exactly one periodic orbit under $L_\pi^{\mathrm{sink}}$ — **and every single orbit has period exactly $n$ (86/86)**.
- **`H11_coxeter_toggle_bijective`:** $T_\pi$ is bijective on 86/86 graphs (universally Lean 4 verified).
- **`H12_*` (all 5 operators):** Every periodic orbit lies strictly within a single flip-equivalence class.

### Refuted by Exact Minimal Counterexamples
- **`H6_parallel_orbits_eq_fc` (80/86):** **First failure at `C_6`** ($n=6, m=6$): 5 flip classes, **7 periodic orbits** (`periods = {2: 1, 3: 2, 6: 4}`). Also splits on `C_7` (6 vs 8), `C_8` (7 vs 13), `Prism_3` (26 vs 28), `Bowtie_bridge` (4 vs 8), and `TwoK3_P3` (4 vs 12). Crucially, **every single one of the 29 connected graphs with $n \le 5$ passed**, illustrating how small-$n$ exhaustive checks can mask phase-locking bifurcations!
- **`H7_coxeter_sink_orbits_eq_fc` (78/86):** **First failure at `C_6`** (5 flip classes, **7 orbits**, `periods = {1: 1, 5: 6}`).
- **`H9_parallel_orbits_achieve_min_ldp` (83/86):** **First failure at `C_6`**: two period-6 orbits stay trapped at `L_orb = 3 > L_min = 2` within their flip classes (same phenomenon on `C_7`: `L_orb = 4 > L_min = 3`).
- **`H10_toggle_deg_weighted_homomesy` (39/86):** **Minimal counterexample `G4_4` (diamond $K_4 - e$, $n=4, m=5$)** with distinct exact orbit means `['1', '1/2', '-1', '-1', '-1/2', '0']`.
- **`H13_parallel_sinks_minus_sources_hom0` (33/86):** **Minimal counterexample `G4_2` (paw graph, $n=4, m=4$)** where `n_sinks_minus_sources` is homomesic with mean `-1/3`, not `0`.

*Figures:* `figures/fig3_hypothesis_verdicts.png`, `figures/fig4_flip_class_splitting.png`.

## 3. Exact Rational Telescoping Certificates

Across 8 canonical graphs × 3 operators, EIDOLON's exact $\mathbb{Q}$ Gaussian-elimination solver automatically constructed **55 verified local coboundary certificates** (`experiments/results/processed/telescoping_certificates.json`). Notable example:
- On `P_4` under `coxeter_toggle_sweep`, `n_sinks_minus_sources` (mean `0`) satisfies $g(T(s)) - g(s) = f(s)$ on **all states** (including non-trivial coefficients `{'n_sinks': '-1', 'n_sources': '1', 'is_sink_v0': '1'}`).
- Several trivial certificates with empty coefficients (`coeffs = {}`) reflect observables that are already constant on periodic orbits (e.g., `n_sinks = 2` on `P_4` under `P_sink`).

## 4. Vertex-Order Sensitivity (40 Trials per Operator)

Across 8 graphs × 5 permutations (`raw/vertex_order_sensitivity.csv`, `figures/fig6_vertex_order_sensitivity.png`):
- **`lex_min_sink_flip`:** `orbits == FC` on **40/40** trials; **0 graphs** showed order-dependent period distributions (every orbit had period $n$).
- **`coxeter_sink_sweep`:** `orbits == FC` on **20/40** trials; **5/8 graphs** (`C_4`, `Theta_2_2_1`, `C_6`, `C_7`, `Prism_3`) showed order-dependent period spectra.
- **`coxeter_toggle_sweep`:** `orbits == FC` on **0/40** trials; **5/8 graphs** showed order-dependent period spectra.

## 5. Additional Stress Test for Conjecture `EIDOLON-C1`

In a separate randomized trajectory check across connected Erdős–Rényi graphs with $n \in \{7, 8, 10, 12, 14\}$ and $p \in \{0.28, 0.45, 0.65\}$ (**900 trajectories total**), `lex_min_sink_flip` terminated in a cycle of period **exactly $n$** on **900/900** runs (0 exceptions).

## 6. Boundary Cases (`raw/boundary_cases.json`)

- **`K_2` & `K_2 + isolated`:** Identical dynamics — confirming isolated vertices are inert under all definitions.
- **`K_3 ⊔ K_3` (disconnected):** Under `P_sink`, 4 flip classes yield **12 orbits** of period 3 (3 relative phase lags per flip class). Under `L_π^sink`, 4 flip classes yield **12 orbits** of period **3 $\ne$ 6** (the smaller-index $K_3$ continuously holds priority and the second $K_3$ never flips!), confirming **connectedness is strictly necessary for `EIDOLON-C1`**.
