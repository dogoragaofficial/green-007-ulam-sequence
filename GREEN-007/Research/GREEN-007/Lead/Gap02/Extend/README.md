# GREEN-007 | Held-out generation for Gap02

17 December 2026, Europe/Stockholm. Prepared by the Lead’s new-block computational assistant (AI). **Exploratory and unverified.** This folder supplies input data and diagnostic checks only. No Lean certificate, independent clean-room review, human review, novelty assessment or conclusion about the infinite sequence.

## Scope and reproducibility

- [Research brief](../../../Research.md), classical U(1,2). [Protocol](../Protocol.md) specifies the next value block and was hashed before the run. Statistical tests belong to the Lead and are outside this folder.
- [E02](../../../Experiments/E02/README.md), Computational Experimenter, 17 December 2026. Reuse its [prefix](../../../Experiments/E02/run/terms.tsv) through 33,554,431 and its unchanged [whole-table checker](../../../Experiments/E02/convolution.cpp). The generator is new. No external data or random seeds.
- [Forward program](forward.cpp), [build and run script](rebuild.sh), [command and check log](run01/log.txt), [full table](run01/terms.tsv). Tab-separated decimal columns x, a, b hold the child and its two earlier summands, with 0, 0 placeholders for seeds. LF line endings. The log contains all input hashes, environment and program versions. Compilation is C++20 with g++ on Ubuntu under WSL. Built executables are unnecessary for reproduction.

The original PowerShell call used the following command.

```powershell
rtk proxy wsl.exe -d Ubuntu --cd /mnt/c/Users/Mathias/OpenBot/Shared/MathVerification/GREEN-007/Lead/Gap02/Extend --exec bash rebuild.sh run01
```

From this directory inside Ubuntu, with the original relative layout and an unused output name, run the following. For an evidence bundle including the full output but omitting the input prefix, the prefix can first be recovered as its first 2,482,472 lines including header at the E02 input path. Its exact SHA-256 is required by the script. Keep the original unchanged if present.

```bash
bash rebuild.sh replay
sha256sum replay/terms.tsv
cmp run01/terms.tsv replay/terms.tsv
```

## Calculation method and scope of the checks

Set X = 2^25. The output ends at 2X−1. For each integer at least 3, the selection test requires exactly one unordered pair of distinct positive earlier members. This is the value rule in the project brief and construction study. The following is the algorithm rationale, with no formal proof attached.

1. Reconstruct the old rows. Validate seed indices and each listed parent. Square the old indicator polynomial with a length 2X modular transform. Check the coefficient sum against the squared cardinality and the parity against the diagonal. Remove self-pairs, divide by two, and check the prefix membership at every nonseed candidate. Use these unordered counts as the initial values for the new block.
2. Two new members sum to at least 2X. Each extra possible representation is a new member plus an old member. Process subintervals of the new block from left to right. In each interval of length 2h, finish the left half, then convolve its indicator with the old indicator at offsets 0 through 2h−1. The cyclic product of length 2h has no contamination at output indices h through 2h−1 since the maximum ordinary product index 3h−2 wraps to h−2. Add these counts at the corresponding right-half targets before processing the right half. The old indicator transform is reused at a given interval length.
3. At lengths up to 8192, update later positions in that same leaf directly with each accepted member plus each eligible old summand. A contribution from a new member to a later candidate occurs at the first recursive split that separates them, or once in a common leaf. When the total count is one, recover a witness by scanning old members until finding the first distinct increasing pair. Emit the row and include the new member.
4. The generator uses a modular transform with positive powers of 3 modulo 469762049. Primality and the order at each transform size are checked in code. The forward transform is decimation in frequency, with bit-reversed output. The reverse-order butterfly stages use positive powers again, reversing indices modulo the transform length before normalization. Coefficients count at most the number of possible first summands and fit below the modulus. Pair-count updates use 32-bit unsigned integers. Products and total checks use 64-bit unsigned integers.
5. On the combined table, the E02 checker separately squares the entire indicator with modulus 2013265921 and transform length 2^27, without the online recursion. It checks all distinct witnesses, membership at every candidate after the seeds, coefficient range, diagonal parity and total ordered weight. The generator and checker share the data, the rule and the convolution idea. They use different transform code, roots, moduli and processing order. This reduces some implementation risks but is not formal verification or independent reproduction by a reviewer.

## Process

- 11:59 CET. Read the protocol, examined E02 sources and their input layout. Chose separate transform code and a different prime for the generator to avoid sharing its main arithmetic implementation with the checker.
- 12:00 CET. Checked the input digest, compiled both programs, extended the prefix below 2^18 through 2^19−1 as a control, byte-compared that complete table with the corresponding E02 cut and ran the full checker on it. The control matched. Began the full run at 12:00:29 CET. [Execution log](run01/log.txt) records every step including the control.
- The full run and artifact identities are recorded in [Result.md](Result.md).
