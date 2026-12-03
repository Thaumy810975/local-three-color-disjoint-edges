# The Fano-plane asymptotic for locally three-colored complete graphs

## Problem Statement

Partition the edges of $K_n$ into $n$ labeled groups, allowing empty groups, with at most three groups visible at each vertex. Let $F_3(n)$ be the minimum number of unordered disjoint edge pairs in a common group. [Original problem by Fabius Wiesner, MathOverflow 455668](https://mathoverflow.net/questions/455668/simpler-lower-bound-for-couples-of-disjoint-sets).

## Main Result

$F_3(n)=n^4/56+O(n^3)$. For $n\ge6000$ every minimizing coloring uses exactly seven colors, which can be labeled by Fano-plane points so that each vertex sees colors from a single line. The paper gives explicit finite bounds.

[中文证明](中文证明.md) · [English paper (PDF)](proof.pdf) · [LaTeX source](proof.tex)

## How to Verify

Run `python3 verify.py` using Python 3.8 or later. It checks the rational inequalities and the Fano construction. Its output matches [certificate.txt](certificate.txt), ending with `PASS: rational bounds and constructions.` Run `tectonic proof.tex` to rebuild the paper.

## Proof Overview

Vertex palettes intersect pairwise. The classification of maximal intersecting triple systems reduces the squared color fractions to finitely many templates. Outside the Fano template, the fractions satisfy a strictly stronger lower bound. A balanced Fano-plane construction attains the leading term.

## AI Assistance Disclosure

Zhang Weizhi directed the investigation. OpenAI Codex developed the proof, wrote and ran the verifier, and drafted the materials. The proof and code are supplied for independent review. No independent human review has been recorded.

## License

The code is available under the [MIT License](LICENSE). The paper and documentation are available under [CC BY 4.0](LICENSE-CC-BY-4.0.txt).
