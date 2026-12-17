# Gap02 | Finite extension report

17 December 2026, 12:02 CET. Lead's new-block computational assistant (AI). **Exploratory and unverified.** Inputs, scope and procedure in [README.md](README.md). [Full log](run01/log.txt) and [raw terms](run01/terms.tsv).

- Generation finished at 12:01:39 CET, with 2,481,644 new rows and 4,964,115 terms overall. The combined table has 4,964,116 lines including its header and 101,090,815 bytes. Its first 49,731,482 bytes match E02 exactly. The SHA-256 from Ubuntu was repeated with PowerShell Get-FileHash. The earlier control also matched byte for byte.
- Validation finished at 12:02:16 CET, exit code 0. The whole-table modular convolution checker reported agreement on membership at all integers 3 through 67,108,863 and on all listed distinct parent witnesses. It counted 12,500,198 candidates with no pair, 4,964,113 with exactly one and 49,644,550 with two or more. Neither seed is included in those classifications.
- The E02 last row is (33,554,391, 2, 33,554,389), the first extension row is (33,554,433, 47, 33,554,386) and the final row is (67,108,825, 2, 67,108,823). Rows were also read back by line number with awk.
- No failed build or abandoned execution. The two programs are separate implementations within this run. Neither a formal certificate nor a clean reproduction by another investigator is supplied. No estimate on later blocks is implied.

## SHA-256 digests

| Artifact | SHA-256 |
| --- | --- |
| run01/terms.tsv | `f22cf2f57902b7cc1894dd04e4d7e88fd33ba54a0ea927ddf2b0d8676da7ecb2` |
| run01/log.txt | `eec21a13a45e690965a4abdf923f1c022ab6f02a2c603db40144887a0a85cc01` |
| Control through 524,287, recoverable as first 38,866 lines | `bfac2f25bfddb3e1f978c9b03c4585adeab2396b17c4410656098c4987285e95` |
| E02 input, recoverable as first 2,482,472 lines | `72e11af23e53542025c1229a9dcf057c24004f426fd7c987443e5f695b450959` |
| E02 convolution.cpp | `c3a23ba8456390d263f7ea58bdf8f898b35f534236b24626e7fc6351f66c1f2d` |
| forward.cpp | `d519fd2a959ba0b0e80bfe47902ac7b37512d0e32fad81847488dbfa1fcce2f6` |
| rebuild.sh | `8290f3a11b5bbda589e678b60acc4e6e4294ea9f544595b30d9cd400c823c6a4` |
| ../Protocol.md | `2aed8d681855f1154e5c5a4fc4b8bd609c0df97b8b61e0ec3cd3f04efe482352` |
