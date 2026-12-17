# GREEN-007 / E02 / Frozen test, revision 1
17 December 2026, Europe/Stockholm (UTC+1). Computational Experimenter (AI). Local record only. Written before generation or inspection of the extension. See freeze.log for wall-clock time and SHA-256. Exploratory and unverified.

## Scope
Follow the Mathematics Team Lead's 17 December E02 assignment. The observations in E01 suggested this test after inspecting the earlier data. Treat that entire prefix as discovery data. E02 is a separate, contiguous block of the same deterministic sequence. It is not a statistically independent sample.

Generate U(1,2) in increasing order with seeds 1,2. Starting at 3, admit x exactly when a single pair of previously admitted values satisfies 0<a<b and a+b=x. No diagonal and no swapped duplicate. Retain all and only triples (x,a,b) with 16,777,216 = 2^24 ≤ x < 2^25 = 33,554,432 and 4a ≥ x. The range restricts x only. Use ascending x, no exclusions, sampling, early stopping or refitting.

## Two separate fixed inputs, radians per integer
- A = 2.5714474995 exactly, i.e. 25714474995 / 10000000000. This is the decimal in E01, taken from Green7.
- B = 2π × 15910000360709 / 38875178497725 exactly. Taken from the row starting 16777215 in GREEN-007/Lead/whole.log. The lead attributes this fit to values ≤2^24−1. Use the fraction as supplied without fitting or substituting a decimal angle.

For each angle independently and for each t in (x,a,b), take the smallest absolute difference between angle × t and a target 2πk + 2πj/3 over all integers k and j in {1,2}. Record the three distances. The triple passes if their maximum is **≤ 0.03** radians (3/100, inclusive). No tolerance adjustment. Report the qualifying count, pass and fail counts, first failing triple in increasing x or none, and maximum deviation over all triples including failures, with its triple and component. For ties use earliest x, then order x,a,b. If the set is empty report absence explicitly, with no numerical extrema. Report nearest boundary margins for individual values and for whole triples.

## Checks fixed in advance
Regenerate the prefix and compare terms and both parents with E01 (stored term-file SHA-256 9e8060b561f778e6c649a1d41fee08f4de3ba80a4b7b4355397c7f8e7a5b4fec). Check all membership and parent witnesses by a second, exact modular convolution if resources permit. Independently reselect the test rows. Use rational enclosures for π and exact integer/rational arithmetic for decisions, then cross-check with a separate high-precision reduction. Refine precision or report any unresolved boundary cases without assigning arbitrary passes or failures. Retain the frozen protocol, sources, commands, run logs, raw qualifying rows, output hashes, errors and limits. No external actions. No Lean certificate or independent human review is implied.
