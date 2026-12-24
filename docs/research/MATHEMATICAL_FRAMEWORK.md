# Mathematical Framework

## 1. Objects & Definitions

Let $G = (V, E)$ be a finite simple undirected graph with $|V| = n$, $|E| = m$, no self-loops, and no multiple edges.

- **Orientation:** A map assigning each edge $\{u, v\} \in E$ a direction $u \to v$ or $v \to u$ (antisymmetric boolean relation `dir u v = !(dir v u)` on edges).
- **Acyclic orientation:** An orientation containing no directed cycle. Let $\mathrm{AO}(G)$ denote the set of all acyclic orientations of $G$.
- **Sink / Source / Extremal vertex:** A vertex $v$ with $\deg(v) \ge 1$ is a *sink* if every incident edge enters $v$, a *source* if every incident edge leaves $v$, and *extremal* if it is either. (Isolated vertices are non-extremal.)
- **Single-vertex flip:** $\mathrm{flip}_v(O)$ reverses every edge incident to $v$.
- **Flip-equivalence classes:** Two orientations $O_1, O_2 \in \mathrm{AO}(G)$ lie in the same flip-equivalence class $\mathcal{F} \subset \mathrm{AO}(G)$ if $O_2$ is reachable from $O_1$ by a finite sequence of sink $\leftrightarrow$ source flips.
- **Longest directed path length:** $L(O)$ is the maximum number of edges in a directed path of $O$.
- **Signed cycle flux:** For a cycle $C = (e_1, \dots, e_r)$ with fixed traversal orientation, $\Phi_C(O) = \sum_{j=1}^r \sigma_C(e_j, O)$, where $\sigma_C(e_j, O) = +1$ if $O$ agrees with the traversal direction and $-1$ otherwise.

## 2. Five Local Transition Operators

Let $\pi = (v_0, \dots, v_{n-1})$ be a fixed vertex ordering of $V$:

1. **Parallel sink-to-source ($P_{\mathrm{sink}}$):** Simultaneously flip all vertices in $\mathrm{Sinks}(O)$.
2. **Parallel source-to-sink ($P_{\mathrm{src}}$):** Dual — simultaneously flip all vertices in $\mathrm{Sources}(O)$.
3. **Sequential Coxeter sink sweep ($C_\pi^{\mathrm{sink}}$):** For $v = v_0, \dots, v_{n-1}$, if $v$ is currently a sink, apply $\mathrm{flip}_v$.
4. **Strict Coxeter toggle sweep ($T_\pi$):** For $v = v_0, \dots, v_{n-1}$, let $\tau_v(O) = \mathrm{flip}_v(O)$ if $v$ is extremal in $O$, else $O$. Then $T_\pi = \tau_{v_{n-1}} \circ \dots \circ \tau_{v_0}$.
5. **Lex-min sink firing ($L_\pi^{\mathrm{sink}}$):** Flip only the smallest vertex in $\pi$ that is currently a sink (identity if none).

## 3. Proved Structural Theorems

### Theorem 1 — Sinks and Sources are Independent Sets *(Lean 4 verified)*
For any orientation $O$ of $G$, no two adjacent vertices can both be sinks (or both be sources). Hence $P_{\mathrm{sink}}(O)$ flips each edge at most once, turns every sink of $O$ into a source of $P_{\mathrm{sink}}(O)$, and preserves acyclicity.

### Theorem 2 — Universal Bijectivity of $T_\pi$ *(Lean 4 verified)*
Each local toggle $\tau_v$ is an involution ($\tau_v^2 = \mathrm{id}$). Therefore $T_\pi$ is a bijection on $\mathrm{AO}(G)$ for every finite graph $G$ and every ordering $\pi$, with explicit inverse $T_{\pi^{\mathrm{rev}}}$.

### Theorem 3 — Signed Cycle Flux Conservation *(Lean 4 verified)*
For any extremal vertex $w$ on a simple cycle $C$ with consecutive cycle edges $(a, w)$ and $(w, b)$, flipping $w$ changes $\sigma_C(a,w) + \sigma_C(w,b)$ from $(+1)+(-1)=0$ to $(-1)+(+1)=0$ (or vice versa), leaving all other cycle edges untouched. Thus $\Phi_C(O)$ is strictly invariant under every sink/source flip.

### Theorem 4 — Longest-Directed-Path Lyapunov Inequality *(Walk lemma Lean 4 verified)*
For every finite simple graph $G$ and every $O \in \mathrm{AO}(G)$:
$$L(P_{\mathrm{sink}}(O)) \le L(O).$$
*Proof:* Let $Q = (w_0 \to w_1 \to \dots \to w_\ell)$ be a directed path of length $\ell \ge 1$ in $O' = P_{\mathrm{sink}}(O)$. Because every sink of $O$ becomes a source in $O'$, none of $w_1, \dots, w_\ell$ was a sink in $O$ (`parallel_edge_target_not_sink`). Thus every edge $w_1 \to \dots \to w_\ell$ existed unchanged in $O$ (`parallel_walk_from_nonsink_preserved`). Moreover, since $w_\ell$ is not a sink in $O$ and has degree $\ge 1$, it has an outgoing edge $w_\ell \to z$ in $O$ (`nonsink_has_outgoing_edge`). Appending $z$ yields a directed walk of length $\ell$ in $O$ (`parallel_walk_lyapunov`). Because $O$ is acyclic, every directed walk in $O$ is a simple path, so $L(O) \ge \ell$. $\blacksquare$

*Corollary:* Along every periodic orbit of $P_{\mathrm{sink}}$, $L(O)$ is strictly constant.

### Theorem 5 — Bijectivity Dichotomy for $P_{\mathrm{sink}}$ *(Analytically proved; collision lemma Lean 4 verified)*
For any finite connected simple graph $G$ with $n \ge 2$, $P_{\mathrm{sink}}: \mathrm{AO}(G) \to \mathrm{AO}(G)$ is bijective **if and only if** $G \cong K_n$.
- ($\Leftarrow$) Every $O \in \mathrm{AO}(K_n)$ is a total order with a unique sink; $P_{\mathrm{sink}}$ cyclically moves the sink to the front, yielding a bijection of order $n$ with $(n-1)!$ orbits.
- ($\Rightarrow$) Suppose $G$ is connected and not complete. Then there exists a non-cut, non-universal vertex $u \in V$ (if $G$ is 2-connected, pick any non-universal vertex; otherwise pick a component $C_1$ of $G - c$ for a cut vertex $c$ and take $u \in C_1$ at maximum distance from $c$, which is non-cut and non-adjacent to vertices in other components). Choose $w \notin N[u]$. Orient the connected graph $G - u$ by reverse-BFS layers toward $w$ so $w$ is its unique sink. Set $O_1$ with $u$ a sink and $O_2 = \mathrm{flip}_u(O_1)$ with $u$ a source. Then $O_1, O_2 \in \mathrm{AO}(G)$, $O_1 \ne O_2$, $\mathrm{Sinks}(O_1) = \{u, w\}$, and $\mathrm{Sinks}(O_2) = \{w\}$, so $P_{\mathrm{sink}}(O_1) = P_{\mathrm{sink}}(O_2)$ (exact mechanism verified by `parallel_collision_lemma` and witness `P3_parallel_collision`). $\blacksquare$

### Theorem 6 — Uniform Flip Multiplicity & Average-Degree Ratio *(Parity lemma Lean 4 verified)*
Let $\mathcal{C}$ be any periodic orbit of $P_{\mathrm{sink}}$ on a connected graph $G$. Let $k_v(\mathcal{C})$ be the number of times vertex $v$ flips during one period. For every edge $\{u, v\} \in E$:
1. Flipping alternates the edge's orientation, so $|k_u - k_v| \le 1$.
2. Returning to the initial orientation forces $k_u + k_v \equiv 0 \pmod 2$.
By `edge_flip_parity_balance`, $k_u = k_v$. By connectedness, $k_v(\mathcal{C}) = k(\mathcal{C})$ for all $v \in V$. Summing over $\mathcal{C}$ and applying the Handshaking Lemma gives:
$$\frac{\sum_{O \in \mathcal{C}} \sum_{v \in \mathrm{Sinks}(O)} \deg(v)}{\sum_{O \in \mathcal{C}} |\mathrm{Sinks}(O)|} = \frac{k \cdot 2|E|}{k \cdot |V|} = \frac{2|E|}{|V|} = \bar{d}(G). \quad \blacksquare$$

## 4. Open Conjecture (`EIDOLON-C1`)

> **Conjecture EIDOLON-C1 (Canonical Lex-Min Periodicity — Unproved):**  
> For every finite connected simple graph $G$ with $n \ge 2$ and every vertex ordering $\pi$, every flip-equivalence class $\mathcal{F} \subset \mathrm{AO}(G)$ contains a **unique** periodic orbit of $L_\pi^{\mathrm{sink}}$, and that orbit has period **exactly $n$** (each vertex fires exactly once per period), independent of $\pi$.

*(Boundary condition: connectedness is strictly necessary; `K3_disjoint_K3` yields 12 orbits of period 3 across 4 flip classes.)*
