# A linear bound for the rectangular Rota basis problem

**Exactly $m$ rainbow bases when $m \ge 36r$, with a formal proof in Lean 4.**

Give each of $m$ bases of a rank-$r$ matroid its own row. When $m \ge 36r$
and $r > 0$, all $mr$ entries can be partitioned into exactly $m$ new bases.
Each new basis uses at most one entry from any row. The input bases may
overlap or coincide.

This attains the number of parts asked for in the
[generalized Rota basis conjecture](https://arxiv.org/html/2508.19473v3#S6.SS1)
of Arndt, Moseley, Pruhs and Zlatin in this range of widths. A contraction
gives a square case. If $n$ bases of a rank-$n$ matroid share a set of at
least $35n/36$ elements, they can be permuted within their rows so that all
$n$ columns are bases.

> **A square example.** Suppose 72 bases of rank 72 all contain the same 70
> elements. Contracting those elements leaves 72 bases of rank 2, exactly at
> the width bound. The rectangular theorem fills two cells in each row and
> column. Seventy perfect matchings fill the vacant cells, one for each common
> element. This is [Corollary 1.2](paper/rota_rectangular.pdf#page=1) with $n=72$.

| Resource | Link |
|---|---|
| Paper | [A linear bound for the rectangular Rota basis problem](paper/rota_rectangular.pdf) · [LaTeX source](paper/rota_rectangular.tex) |
| Lean 4 / Mathlib proof | [Theorem 1.1](RotaRectangular/Theorem.lean#L69) · [Corollary 1.2](RotaRectangular/Theorem.lean#L93) |
| Checks | [Ancillary files](paper/README.txt) · [Statements in Mathlib terms and axioms](Audit.lean) · [Build and kernel replay](scripts/verify.py) |
| Finite examples | [Python checks of Lemma 5.1](scripts/check_compression.py) |

## From rank tests to a partition

A cell can hold at most one entry. First give entries permission to use cells
without requiring them to choose a single destination. A rank test asks whether
some group of entries would have too little room in the permitted columns.

The [simplex argument](paper/rota_rectangular.pdf#page=4) finds permissions
that pass all the tests at once. The key difficulty is breaking ties without
losing continuity. [Section 6](paper/rota_rectangular.pdf#page=8) bounds the
number of ties at each scale by counting independent ratios. Deleting redundant
permissions then leaves one destination per entry.

## Related results

[Arndt, Moseley, Pruhs and Zlatin, §6.1](https://arxiv.org/html/2508.19473v3#S6.SS1)
ask for $\max(m,r)$ rainbow independent sets and give an algorithm with
$m+r-1$ parts. Here the exact count follows by an existence proof.
[Ercan, Theorem B](https://arxiv.org/pdf/2612.11136#page=2) gives stronger
online guarantees for vector spaces in certain characteristics.
The unrestricted square case remains open in this paper.

## The theorems (`RotaRectangular/Theorem.lean`)

```lean
theorem rectangularBases (M : Matroid α) (B : Fin m → Finset α)
    (hr : 0 < r) (width : 36*r ≤ m) (rank : M.eRank = r)
    (rows : ∀ i, M.IsBase (B i : Set α)) :
    ∃ π : Occ m r → α, (∀ i, Function.Injective (fun k => π (i,k)) ∧
      Set.range (fun k => π (i,k)) = ↑(B i)) ∧ ∃ Q, Rainbow M π Q
```

An [occurrence](RotaRectangular/Partition.lean#L16) is a pair in `Occ m r = Fin m × Fin r`,
a row and a position in it. The map `π` enumerates each input basis without repetition. Copies of
one label in different rows stay distinct. [`Rainbow M π Q`](RotaRectangular/Partition.lean#L47) says that every
occurrence lies in exactly one of the $m$ sets `Q j`, and that each `Q j`
has $r$ occurrences from distinct rows with distinct labels forming a basis of `M`.

```lean
theorem commonCore (M : Matroid α) (B : Fin n → Finset α) (K : Finset α)
    (rank : M.eRank = n) (base : ∀ i, M.IsBase (B i : Set α))
    (common : ∀ i, K ⊆ B i) (large : 35*n ≤ 36*K.card) : Grid M B
```

[`Grid M B`](RotaRectangular/Core.lean#L12) gives an $n\times n$ array whose $i$th row enumerates `B i` and
whose columns are bases. The size condition on the common set is written
without fractions. The statement includes $n=0$ and residual rank zero.

[`Audit.lean`](Audit.lean) proves both conclusions again with the
definitions `Rainbow`, `Partition` and `Grid` unfolded, so that the goals
mention only Mathlib notions.

## Status

* Lean `v4.36.0`, Mathlib `v4.36.0`.
* No `sorry`, `admit`, `native_decide` or user-declared `axiom` in the Lean sources.
* `#print axioms` gives `[propext, Classical.choice, Quot.sound]` for both
  theorems and for the other declarations listed in [`Audit.lean`](Audit.lean).
* Lean proves Theorem 1.1 and Corollary 1.2 in full. Neither statement takes
  a score estimate, a simplex lemma or an assignment lemma as a hypothesis.
* The comparison with earlier results in Section 1 of the paper is not part
  of the formalization.

## Layout

| File in [`RotaRectangular/`](RotaRectangular/) | Contents |
|---|---|
| [Allocation.lean](RotaRectangular/Allocation.lean) | Occurrence ranks and the selection of a partition from permissions, as in Lemma 2.1 |
| [Subdivision.lean](RotaRectangular/Subdivision.lean) | Barycentric subdivision and the parity form of Sperner’s lemma |
| [Simplex.lean](RotaRectangular/Simplex.lean) | Shrinking meshes, compactness and the open-cover statement of Lemma 3.1 |
| [Profiles.lean](RotaRectangular/Profiles.lean) | Closures, threshold sets, flat profiles, compression and the center of Section 4 |
| [Greedy.lean](RotaRectangular/Greedy.lean) | Independent subsets along nested threshold sets |
| [Steps.lean](RotaRectangular/Steps.lean) | Integrability of threshold functions and their rank discrepancies |
| [Lovasz.lean](RotaRectangular/Lovasz.lean) | Ranks integrated over thresholds and the distance between profiles |
| [Averages.lean](RotaRectangular/Averages.lean) | Averages of deficient tests over a distribution |
| [Rows.lean](RotaRectangular/Rows.lean) | Row profiles and the row and column discrepancies |
| [Estimates.lean](RotaRectangular/Estimates.lean) | Total cost and the bound at the center |
| [Peak.lean](RotaRectangular/Peak.lean) | The bound on the largest gap |
| [Compression.lean](RotaRectangular/Compression.lean) | One retained witness per level and the charge bound of Lemma 5.1 |
| [Scales.lean](RotaRectangular/Scales.lean) | The scale of a cell and continuity of the scores in Section 6.1 |
| [Budget.lean](RotaRectangular/Budget.lean) | Elimination of the scales and the budget of level parameters |
| [Parameters.lean](RotaRectangular/Parameters.lean) | Algebraically independent reals and the count of independent ratios |
| [Main.lean](RotaRectangular/Main.lean) | Matching cells to parameters, the tie bound and regular bipartite matchings |
| [Scores.lean](RotaRectangular/Scores.lean) | Strict winners and simultaneous hits |
| [Partition.lean](RotaRectangular/Partition.lean) | The partition for a Mathlib matroid, given the scores |
| [Core.lean](RotaRectangular/Core.lean) | Restoring a common set after contraction |
| [Theorem.lean](RotaRectangular/Theorem.lean) | The score construction at width $36r$, Theorem 1.1 and Corollary 1.2 |

## Differences from the paper’s proofs

The paper counts the number of independent multipliers by transcendence
degree. [Parameters.lean](RotaRectangular/Parameters.lean) expresses the same
bound using Mathlib's algebraic matroid. The proof of the square corollary
also handles residual rank zero, where the matchings alone fill the grid.

## Building

Install [elan](https://github.com/leanprover/elan), Git and Python 3.10 or
later, then run

```
lake exe cache get
python3 scripts/verify.py
```

The script runs `lake build`, then checks [`Audit.lean`](Audit.lean) and
fails if any listed declaration depends on an axiom other than the three
above. Finally [`scripts/Replay.lean`](scripts/Replay.lean) replays the
declarations of every project module through Lean’s kernel in import order.
To build without these checks, run `lake build` alone.

To run the finite checks of the compression lemma, use
`python3 scripts/check_compression.py`. The script uses only the standard
library. It covers 274,900 triples of two flat profiles and a scale on five
small matroids. These examples test the formulas of Lemma 5.1 and prove
nothing beyond the cases enumerated.

To rebuild the [paper](paper/README.txt) with TeX Live, run

```sh
(cd paper && latexmk -pdf -halt-on-error rota_rectangular.tex)
```

## License

The Lean code and Python checks are licensed under the Apache License 2.0.
See [`LICENSE`](LICENSE). Copyright 2026 Coresource AI, Inc.

The paper (the `.tex` and `.pdf` files in `paper/`) is not covered by that license.
Copyright 2026 Coresource AI, Inc. All rights reserved.
