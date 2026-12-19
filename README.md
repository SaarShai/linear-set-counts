# Counting linear sets of high minimum weight on a projective line

Saar Shai · Working preprint · 19 December 2026

[Read the paper](companion.pdf) · [LaTeX](companion.tex) · [Rank 11 catalogue](degree-12.csv) · [Rank 15 catalogue](degree-16.csv)

There are **q² + 2q + 3** projective linear classes of spanning rank-four linear sets over the field of order q on the projective line over its quartic extension. The paper also counts classes when field automorphisms are allowed.

| Binary rank | Extension degree | Minimum positive weight required | Projective linear | Projective semilinear |
|---|---|---|---|---|
| 11 | 12 | 2 | 85 | 23 |
| 15 | 16 | 2 | 291 | 43 |

These counts identify point sets, forgetting their presenting subspaces. For completeness of the two binary catalogues, the [paper](companion.pdf) uses Proposition 7.1 of the [completion preprint](https://github.com/SaarShai/affine-completion/blob/b04d53a/paper/completion.pdf). The count after reduction to full-rank families is independent of that proposition.

For q = 3, the two constructions discussed in [Clubs and their applications, arXiv v1](https://arxiv.org/pdf/2209.13339v1#page=7) yield three semilinear classes of rank-four 2-clubs. Section 4 explains the split. [Direct enumeration](direct.log) independently separates all three 37-point supports up to semilinear equivalence.

## Reproduction

Run `bash replay.sh` to check the saved results or `shasum -a 256 -c SHA256` to check file integrity.

From this folder run the following with Python 3.10 or later and assertions enabled. No external packages are required. The last command rebuilds both CSV files deterministically.

    python3 count.py
    python3 check.py
    python3 direct.py
    python3 representatives.py

Compile with Tectonic using `tectonic -X compile companion.tex`. The check script reads the manuscript table directly. Its small-field tests cover powers of 2, 3, 5, 7, 11 and 13 up to 1024. The counts are mathematical consequences of the proof, independent of the computation.

## Using the formula

In Python, `from count import count` then `count(p,e,n,c,w)` gives the number for base p**e, extension degree n, base rank n-c and minimum positive base weight at least w. Inputs are integers, p is prime, 0 ≤ c < min(n,w), w ≥ 2. Pass the optional keyword argument `linear=True` for PGL equivalence. The function rejects parameters admitting a parent rank above four. It returns 0 for an empty family. Use `parts(p,m)` for the three summands S, T, L in the paper, where m = en/4 when rank four is eligible.

## Reading the catalogues

The two files [degree 12](degree-12.csv) and [degree 16](degree-16.csv) give one binary presentation per projective semilinear support class. The first columns record the construction, orbit label, number of support points and minimum positive binary weight. Columns u1 through u(n−1) give the binary basis. The extra column completes the basis to a parent. The paper explains the bit encoding. Field multiplication uses a primitive residue X, verified by enumerating all its powers.

The label 0 denotes the quadratic two-space. Other two-space labels are cross ratios in the ambient field encoding. A slash separates an unordered pair. LP labels are exponents of the primitive residue used to lift a norm class. A dash indicates a parameter-free construction. Labels from different families are interpreted separately.

Direct checks establish the ranks, support sizes, minima, support equality after cutting, and literal distinctness. Semilinear separation and exhaustiveness rely on the proof. The records are representatives of supports, not all binary presentations or orbit sizes.

## Independent small-plane calculation

The script `direct.py` classifies rank-four parent supports for q = 2 and 3 directly by fractional linear transformations. It uses the polynomial basis modulo X^4+X−1 and verifies that every nonzero element has an inverse. A frame consists of the coordinate unit vectors. In the quotient by their base span, reduced row echelon forms enumerate two-dimensional subspaces of dimension-six ambient space. Lifting gives all framed parents. After collecting their unweighted supports, the code maps each ordered triple to zero, infinity and one using ratios of determinants. Every framed target contains this triple. A second pass includes all conjugates by the absolute Frobenius. No cross-ratio labels or parent classification are used to decide equivalence.

Run `bash replay.sh` from the extracted directory to compare all outputs and both regenerated catalogues against the distributed copies in a temporary directory. The saved outputs are counts.log, checks.log, direct.log and catalogues.log.

## Status and licensing

AI tools helped develop and review this work. The paper has not undergone human peer review. Corrections are welcome through GitHub issues.

The manuscript, documentation and results use [CC BY 4.0](LICENSE-CC-BY-4.0). The code uses the [MIT license](LICENSE).

[More mathematics by Saar Shai](https://github.com/SaarShai/mathematics)
