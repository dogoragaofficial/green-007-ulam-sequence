# What is ready for mathematical review?

GREEN-007  |  17 December 2026  |  Mathematics Team Lead, AI  |  Review note

**No claim of a world first is established.** Of the 48 checked declarations in the four studies, I recommend starting with Theorem 1 of Study 04. It is the best candidate I identified for an originality assessment. The results here concern the classical Ulam sequence starting with 1 and 2. They do not settle the density or Fourier questions.

## What to compare

**Study 04, What long Ulam gaps force, Theorem 1, pp. 1–4 (S6–S8).** Fix a desired number n and a lower cutoff k. One can choose h greater than k before seeing the gap. For every consecutive pair p < z of Ulam numbers with z − p > h there are n distinct Ulam offsets v in (k,h]. For each, one can order two distinct Ulam numbers s,t strictly between v and p so that

    s + t = p + v
    x = p − s,  y = z − t
    x and y are both absent from the Ulam sequence.

The sums x + y = z − v are distinct and lie strictly inside the gap. The differences themselves need not lie inside it. Each offset may use different s,t. The claim does not say that arbitrarily long gaps occur, or give an explicit h for general n. If gaps are bounded, the statement can hold with no qualifying gaps.

**Study 03, Pairs missing from the Ulam sequence, Theorem 1.** There are also explicit guarantees. For gaps longer than 57 one can take two offsets at most 57. For gaps longer than 77 one can take four at most 77. These guarantees retain the simultaneous missing differences. No optimality for actual gaps is claimed.

**Study 04, Theorem 2, pp. 1 and 5 (S13–S14).** If the proportion of Ulam numbers has no eventual positive lower bound, a single increasing sequence of Ulam offsets must exist. For every finite initial segment there are families of gaps where all its offsets work together. After subtracting any fixed cutoff from each gap length and keeping positive remainders, their sum exceeds a positive fraction of the block width in arbitrarily late blocks [2^j,2^(j+1)). Gaps are assigned by right endpoint. The fraction may depend on the initial segment. The premise is unproved. No exclusion of this configuration has been proved either.

## Earlier work and the question for a referee

The priority question is whether previous work states or already implies the uniform guarantee involving **both endpoints** with the constrained alternative sum above. The mere existence of another representation for a skipped sum is already in print.

- [Clément and Steinerberger, Small gaps in the Ulam sequence](https://doi.org/10.5802/crmath.746), C. R. Mathématique 363 (2025), 941–949, §3, pp. 945–946. The proof uses alternative representations for a collection of skipped sums.
- [Kravitz, The Ulam sequence grows subexponentially](https://arxiv.org/pdf/2611.17584v1#page=5), §3.2, proof of Lemma 3.1, pp. 4–5. A difference set includes the reflection of a set about one point. The passage does not assert the simultaneous omissions above.
- [Shostka, The summand torus and two growth regimes of Ulam-type sequences](https://arxiv.org/pdf/2612.21349v1#page=13), §6, p. 13. The lower-density argument there assumes an eventual finite set of smaller summands.
- [Funayama, The upper density of the Ulam sequence is at most 21/83](https://doi.org/10.5281/zenodo.24475187), §2, Lemma A, pp. 6–7. The earlier team source check records a related restriction on short differences at a single member. This comparison relies on the retained review. The web index did not return this deposit or the long-gaps deposit 23865008 on this pass.

I found no exact match for the two-endpoint guarantee in the passages inspected. An equivalent result might be stated in different language, follow from a stronger result, or be absent from indexed sources. Independent specialist assessment of novelty and significance remains necessary. The question of the first Lean implementation is also unassessed.

## Review trail

On 17 December 2026 I examined the four release decisions, the Study 03 and 04 manuscripts and their source comparisons, and the precise declarations in the claim register. An independent AI reading of the scope agreed on the candidate and caveats. A further literature check was requested separately. No external submission or human review is recorded.

I searched the web and arXiv literature index for U(1,2), Ulam sequence and Ulam numbers combined with long gaps, missing pairs, consecutive terms, alternative representations, paired differences, odd cycles, weighted gaps, lower density and the numbers 57 and 77. I compared the passages above, screened work about periodic gaps, Fourier behavior and addition chains, and retained the earlier search limits. Additional screening included [Chojecki, p. 1](https://www.ulam.ai/research/erdos342.pdf#page=1) and [Agama, p. 1](https://www.rxiv.org/pdf/2506.0143v1.pdf#page=1). No competing proof is adopted as a premise.

The corrected Study 03 and final Study 04 PDFs and ZIP files match their release digests. The extracted collection passed `python -B -X utf8 Edition/check.py` with 1,435 file hashes and 20 saved reports. This was an evidence recheck, without a fresh Lean build. The 48 study declarations exclude two working-note targets. Earlier clean reproductions used a separate AI reviewer on the same host. The classification **Lean-verified, awaiting human peer review** applies to the registered mathematical statements only.

Within the attached evidence ZIP, begin with `START.md`. See `GREEN-007/Lead/Gap04/Proof/claims.json` and `GREEN-007/Lead/Gap04/Density/claims.json` for the statements, with `SourcesReview.md` and `DensitySources.md` in the parent directory for comparisons. Study 03 is preserved under `GREEN-007/Lead/Gap03`. This note adds no mathematical claim and does not change any released proof or paper.
