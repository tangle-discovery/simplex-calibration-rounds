# Citation audit

Checked on 2026-12-15 against the downloaded PDFs. Page numbers below count from the first PDF page. The manuscript paraphrases the sources and contains no direct quotations. The bibliography has six entries. All six are cited in the paper.

| BibTeX key | Fetched source | Claim checked in the original |
|---|---|---|
| fv | Dean P. Foster and Rakesh V. Vohra, *Asymptotic calibration*, Biometrika 85(2), 379–390 (1998). [Journal record](https://doi.org/10.1093/biomet/85.2.379) · [Author PDF, p. 17](https://deanfoster.net/research/calibration.pdf#page=17) | Theorem 1 constructs a randomized approximately calibrated rule. The model and definition on pp. 12–13 use binary observations and a randomized forecasting rule. This supports the introductory existence claim. |
| peng | Binghui Peng, *High dimensional online calibration in polynomial time*, arXiv:2504.09096v1, 12 April 2025. [PDF](https://arxiv.org/pdf/2504.09096v1.pdf) | Theorem 1.1 (pp. 3, 7) gives the polynomial-in-d horizon at fixed accuracy. Algorithm 1 and (4), p. 8, give the block lengths, uniform initialization and distribution over levels used in Appendix A. Section 4, p. 14, provides the current distribution before prediction and the realized vertex afterward. Algorithm 2 uses K=d/R² and R−1 branching levels. The error parameter on p. 14 and Lemma 4.2 on p. 15 give R^(−6R) at the root. The closing proof, p. 21, gives T=K^(R−1). |
| fgms | Maxwell Fishelson, Noah Golowich, Mehryar Mohri and Jon Schneider, *High-Dimensional Calibration from Swap Regret*. [Version record](https://arxiv.org/abs/2505.21460v2) · [PDF](https://arxiv.org/pdf/2505.21460v2.pdf) | The version record dates v1 to 27 May 2025 and v2 to 11 August 2026. Section 1.1 and Corollary C.5 give the earlier simplex rate. Lemma 4.2 (p. 10) transfers calibration to swap regret by best responding. Theorem 4.3 (p. 11) gives the exponential lower horizon with powers 1/14 and 1/6. Lemma D.1 (p. 22) embeds the signed coordinates and slack into the simplex. Algorithm 1 (p. 16) averages completed siblings, permits any first-child forecast and mixes uniformly over active levels. |
| fm | Maxwell Fishelson and Mehryar Mohri, *High-Dimensional Online Calibration from Harmonic Weights*, arXiv:2610.07740v2, 13 November 2026. [Version record](https://arxiv.org/abs/2610.07740v2) · [PDF](https://arxiv.org/pdf/2610.07740v2.pdf) | Table 1 and the distributional protocol on p. 3 verify the grid baseline, simplex norm and information order. Algorithm 1 (p. 10) uses odd reciprocals for both smoothing and replay. Theorem 1.2 (p. 5, restated p. 11) gives an absolute constant times γ/ε in the exponential horizon. Equation (11) and the following display on p. 11 give 18γ/ε. Lemma 3.3 (p. 14) gives the simplex conclusion for every T ≥ d^(C/ε), d ≥ 2, with an absolute C. The geometric estimate absorbs an unspecified constant. |
| ddfg | Constantinos Daskalakis, Gabriele Farina, Noah Golowich, Tuomas Sandholm and Brian Hu Zhang, *A Lower Bound on Swap Regret in Extensive-Form Games*, arXiv:2406.13116v1 (2024). [PDF, p. 4](https://arxiv.org/pdf/2406.13116v1.pdf#page=4) | Theorem 4.1 starts at the foot of p. 4. It gives arbitrarily large tree-form strategy sets and an oblivious adversary with a swap horizon exponential in the minimum of the two stated powers. The calibration consequence is attributed separately to FGMS. |
| expanded | Ioannis Anagnostides, Constantinos Daskalakis, Gabriele Farina, Noah Golowich, Tuomas Sandholm and Brian Hu Zhang, arXiv:2605.17665v2 (2026). [Version record](https://arxiv.org/abs/2605.17665v2) · [PDF, p. 29](https://arxiv.org/pdf/2605.17665v2.pdf#page=29) | The bibliography follows the version record's title, *On the Complexity of Correlated Equilibria Beyond Normal-Form Games*. The PDF cover begins *The Complexity*. Theorem 5.6, p. 29, retains powers 1/14 and 1/6 for swap regret against an oblivious adversary. |

The following SHA-256 digests identify the PDFs used for these checks.

~~~text
fv        2d92660de542b5991bb387e841b7e64d5e6ff720eeafcd9a79217481091c744e
peng      fdf13424908ff2a082abc3777a03177113dc97d83ae9ba3a20c2c8c4d9ed7a62
fgms      c16dfd44823e051a530d7f45a0dd495c73168bf0f34c8e046d0e26341a436d63
fm        202ad40d6bf2d6dad677ee8b59205a01cc693b4f455a9875198ca3bba83ffc11
ddfg      f3e1d99de8d8b919e8ed9f0ddc6b0f3ad37d71d72ca07a71a9117252af121127
expanded  552ca3f0fef193fa5307e11e9fc1d6518eca62dca0a7f0e68bff743885c8cfd9
~~~
