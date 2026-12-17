# Finite seeds in Rule 163 and conjectures of Hofmann, Barker, Yurramendi and Spezia

**Authors:** Haobo Ma, Wenlin Zhang

We give a written proof of Hofmann's even-subsequence conjecture in OEIS A392003 (rev. 30, Formula), also established in Genbox's formal proof, and the formulas of Barker and Yurramendi in Price's A266753 (rev. 49, Formula). The central word at time n >= 1 in single-seed Rule 163 is 100(10)^(n-1), with every exterior cell equal to 1. Reading the same word in base ten also proves the conjectured recurrence and generating functions of Barker and Spezia in A266752. For an arbitrary nonempty finite seed, we determine both extreme zero positions at every positive time, bound the time for each site to stabilize in a left-moving frame, and describe the limiting row by the blocks 01 and 001.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25309531](https://doi.org/10.5281/zenodo.25309531)
- Concept DOI: [https://doi.org/10.5281/zenodo.25309530](https://doi.org/10.5281/zenodo.25309530)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [rule-163](https://mathesis-omega-research.apps.chrono-ai.fun/papers/rule-163?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Finite seeds in Rule 163 and conjectures of Hofmann, Barker, Yurramendi and Spezia. Mathesis, version 2. https://doi.org/10.5281/zenodo.25309531

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/d9193f3ab956aab93222e42d03f94aac3d1f5bc0/D5/S3/StatisticalMechanics/CellularAutomata/Rule163EvenSubsequence.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/d9193f3ab956aab93222e42d03f94aac3d1f5bc0/D5/S3/StatisticalMechanics/CellularAutomata/Rule163EvenSubsequence.lean) | No public receipt |
| Theorem (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/d9193f3ab956aab93222e42d03f94aac3d1f5bc0/D5/S3/StatisticalMechanics/CellularAutomata/Rule163EvenSubsequence.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
