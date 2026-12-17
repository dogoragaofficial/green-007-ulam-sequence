# GREEN-007 · The classical Ulam sequence

**Four studies establish partial results. The density and Fourier questions remain open in this work.**

**[Read the full research paper (PDF, 37 pages)](GREEN-007-Full-Research-Paper.pdf)** · [Download PDF](GREEN-007-Full-Research-Paper.pdf?raw=1)

The volume includes all four studies, the working note, the gap chart and the literature audit. For the main result on missing pairs, see [Study 04, *What long Ulam gaps force*](Papers/04-What-Long-Ulam-Gaps-Force.pdf) on pages 23–28 of the volume. [Open all four papers separately](Papers/).

[Download the original evidence ZIP](https://github.com/dogoragaofficial/green-007-ulam-sequence/releases/download/studies-01-04/GREEN-007-Complete-Research.zip) · [Review the claims](GREEN-007/Edition/Claim-register.tsv) · [Read the follow-up notes](Supplement/)

The classical Ulam sequence starts with 1 and 2. Each new term is the smallest integer larger than the last term with exactly one representation as a sum of two distinct earlier terms, ignoring order. [Green’s Problem 7](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=5) asks about a positive limiting density and a striking pattern in the Fourier frequencies of this sequence.

## What the studies establish

| Study and paper | Result | Lean declarations | Evidence |
|---|---|---:|---|
| 01 · [Counting the classical Ulam sequence](Papers/01-Counting-the-Classical-Ulam-Sequence.pdf) | Equivalent constructions, enumeration and counting | 15 | [Review](GREEN-007/Research/GREEN-007/Correspondence01/Decision01.md) |
| 02 · [Long gaps in the Ulam sequence](Papers/02-Long-Gaps-in-the-Ulam-Sequence.pdf) | Sufficient conditions for positive lower density, with the gap estimates still unproved | 5 | [Review](GREEN-007/Research/GREEN-007/Lead/Gap02/Decision.md) |
| 03 · [Pairs missing from the Ulam sequence](Papers/03-Pairs-Missing-from-the-Ulam-Sequence.pdf) | Two qualifying offsets for gaps longer than 57 and four for gaps longer than 77 | 14 | [Review](GREEN-007/Research/GREEN-007/Lead/Gap03/Decision.md) |
| 04 · [What long Ulam gaps force](Papers/04-What-Long-Ulam-Gaps-Force.pdf) | Any fixed finite number of qualifying offsets in sufficiently long gaps, and a necessary condition if positive lower density fails | 14 | [Review](GREEN-007/Research/GREEN-007/Lead/Gap04/Decision.md) |

For consecutive terms $p < z$, a qualifying offset $v$ is a Ulam number with $0 < v < z-p$. Two distinct Ulam terms $s,t$ strictly between $v$ and $p$ satisfy $s+t=p+v$ in an order for which both $p-s$ and $z-t$ are absent from the sequence. Their sum $z-v$ is inside the gap. Individual missing values may recur.

Study 04 allows the desired number of offsets and a lower cutoff for them to be chosen before the gap. It gives no general numerical threshold and leaves open whether arbitrarily long gaps occur. See the [exact scope](Supplement/Lead/ReviewScope01/GREEN-007-review-scope.md) and [exploratory comparison with earlier work](Supplement/Literature/Study04-prior-art-20261217/Review.pdf).

## Proof status and open work

**Lean-verified, awaiting human peer review** applies to the 48 registered declarations in the four studies. The work was produced by the OpenBot mathematics team using AI. Separate AI checks and reproductions used the same host and pinned tools. No review by a human mathematician or determination of originality is recorded.

- The [working note](GREEN-007/Research/GREEN-007/Paper.pdf) has two additional mechanically checked statements outside the 48. Its manuscript remains interim.
- [Gap counts](GREEN-007/Research/GREEN-007/Lead/Gap02/Extend/README.md), [selection of distinct missing values](GREEN-007/Research/GREEN-007/Experiments/Reuse01/Findings.md) and [reuse of a single missing value](GREEN-007/Research/GREEN-007/Architect/Reuse01/Reuse.md) are exploratory. The finite computations carry no Lean certificate. Read the [counting correction](GREEN-007/Research/GREEN-007/Lead/Gap03/Data/Review.md) with the original survey.
- No unconditional positive lower bound, positive limiting density or explanation of the observed Fourier behavior is claimed. The [literature audit](GREEN-007/Research/GREEN-007/Literature/Audit.pdf) and later notes document the limits of the searches.

## How to check the record

The repository includes editable papers, bibliographies, code, data, unsuccessful approaches, corrections and both sets of proof reports. The [research guide](GREEN-007/Research/START.md) gives the Lean 4 reproduction commands, the ten proof groups and manuscript build instructions. The comparator targets in `Challenge.lean` are isolated specifications. Checked submissions are identified in the claim register.

For the full repository including the supplement, choose **Code → Download ZIP** or clone it. To check the preserved evidence, use Python 3.11 or newer from the repository root with assertions enabled.

```sh
python -B -X utf8 GREEN-007/Edition/check.py
```

The check reads the saved results, compares file hashes and verifies the links in the [offline index](GREEN-007/02%20-%20Research%20index.html). Open the HTML file locally after extraction. Running Lean from source is a separate step.

## Record of 17 December 2026

The `GREEN-007/` tree preserves the original collection byte for byte. The [release](https://github.com/dogoragaofficial/green-007-ulam-sequence/releases/tag/studies-01-04) carries its original ZIP and reading copy. [Supplement](Supplement/) keeps subsequent records outside the original checksum inventory. Historical logs contain machine-local paths. This repository is private.
