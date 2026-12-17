# Finite seeds in Rule 163

The short note by Haobo Ma and Wenlin Zhang is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Build and check

Build `note.tex` with Tectonic 0.17.0 (`tectonic --untrusted note.tex`), or run `pdflatex note.tex` twice. The TeX includes the bibliography.

Run `python3 verify.py` for exact integer and rational checks through time 300, including ordinary and exponential series coefficients in the ranges stated by the script. The single-seed simulation begins on `[-602,602]` with a single `1` and loses one site at each end per step, so every retained cell has its full dependency window. The finite-seed check covers all 511 nonempty supports in nine consecutive sites in each constant background through time 20. The written proofs establish the all-time statements and the limiting block structure.

In the [Lean source](https://github.com/the-omega-institute/trureturing/blob/d9193f3ab956aab93222e42d03f94aac3d1f5bc0/D5/S3/StatisticalMechanics/CellularAutomata/Rule163EvenSubsequence.lean), `row_word` proves the whole-row invariant and `result` proves the A392003 even-subsequence identity and the four base-two formulas in A266753. `A_closed` includes the endpoint `n=1`. The arbitrary-base formulas, the identities with companion sequences and the base-ten exponential generating function are proved in the text.
