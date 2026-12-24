# Holographic entropy inequalities for time-dependent states with symmetric regions

**Arhan Canli** (Quantavane). Preprint, version 1.2, 24 December 2026 (version 1.0: 23 December 2026): [`paper/main.pdf`](paper/main.pdf). Not peer reviewed.

**Parts of this were found first by Ansh Mishra and Aryan Senthilkumar.** Their public repository [anshM123/MAJOR](https://github.com/anshM123/MAJOR) has, since 28 November 2026: the graph and all static inequalities for concentric discs, annuli, bands and polar caps with rotational symmetry in four bulk dimensions, also with two boundaries; the same for strips in every dimension; and a theorem on small perturbations near a common time slice. We did not know their work when version 1.0 was written. Our proofs are separate.

In a static holographic spacetime the entropy of a boundary region is the area of a minimal surface (Ryu and Takayanagi). These entropies obey infinitely many linear inequalities, for example strong subadditivity and the monogamy of mutual information. In a time-dependent spacetime the entropy is the area of an extremal surface (Hubeny, Rangamani and Takayanagi, HRT). Do the HRT entropies obey the same inequalities? In general this is open. This paper treats regions with a common symmetry, in any dimension.

## Whose tools these are
- A. Wall ([arXiv:1211.3494](https://arxiv.org/abs/1211.3494)) proved strong subadditivity and monogamy for HRT entropies in every dimension. Those theorems are the input here, with Wall's assumption that stable maximin surfaces exist.
- B. Czech and X. Dong ([arXiv:1905.03787](https://arxiv.org/abs/1905.03787)) proved, in three bulk dimensions and for simply connected bulks, all static inequalities that are provable by contraction maps. Theorem 1 is their method, applied to the quotient by a symmetry group.
- N. Bao, S. Nezami, H. Ooguri, B. Stoica, J. Sully and M. Walter ([arXiv:1505.07839](https://arxiv.org/abs/1505.07839)): static entropies are minimum cuts of graphs.
- B. Grado-White, G. Grimaldi, M. Headrick and V. Hubeny ([arXiv:2407.07165](https://arxiv.org/abs/2407.07165), [arXiv:2508.21823](https://arxiv.org/abs/2508.21823)): HRT surfaces with finite symmetries, and the remark that saturation by the same surfaces is robust.

## What this paper adds
- Theorem 1 for every compact connected symmetry group with a disc as quotient: bands and caps in five or more bulk dimensions, products of rotation groups, several ends on one axis.
- A proof that every component of every extremal surface of a symmetric region has the symmetry, for all these groups (Lemma 2).
- Proposition 9: near symmetric states with strong time dependence, where the surfaces lie on no common time slice, the hypothesis of Theorem 7 on saturation holds.

## Changes in version 1.2

Version 1.2 (24 December 2026): wording only; no statement, proof, number or program is changed.

## Changes in version 1.1
Credit to Mishra and Senthilkumar on the first page, in the abstract, in the examples and in the section on perturbations. The sentences of version 1.0 that no earlier statement of Theorem 1 in four or more dimensions and no proof of a statement like Theorem 7 had been found are withdrawn. Theorems, proofs and the program are unchanged.

## Results
**Theorem 1.** Let a compact connected group act by isometries on an asymptotically anti-de Sitter spacetime, and let the quotient of a time slice be a disc. Assume Wall's hypotheses. Take any number of boundary regions that are bounded by orbits of codimension one. Then the HRT entropies of all their unions are the minimum cuts of one finite planar graph, and they obey every inequality that holds for all static states.

Examples:
- latitude bands and polar caps about one axis, in any spacetime with this rotational symmetry: collapsing matter (Vaidya), at any time, for any strength of the time dependence;
- in four bulk dimensions axisymmetric spacetimes whose time slices are balls, including rotating ones;
- bands on both sides of a two-sided black hole, with infalling shells or shock waves whose source lies on the axis.

**Theorem 7.** Near a configuration in which an inequality is saturated only because the same surfaces stand on both sides, all static inequalities persist under small perturbations, without any symmetry, and at phase transitions too. This is conditional: it is assumed that the surfaces, and their property of having least area on a slice, deform regularly, also at the conformal boundary (conditions (D1) to (D3) of the paper). Propositions 8 and 9 show that saturation is of this kind if all extremal surfaces are minimal on one time slice, and in the generic case of Theorem 1.

## The idea
An extremal surface with the symmetry is an arc in a disc. Its ends are entangling surfaces or points of the axis. So the extremal surface of a union of bands is a way to join points on a circle. Strong subadditivity says that a crossing pair of arcs is never shorter than the uncrossed pair. This is enough to draw all entropies as minimum cuts of one graph, even though in general the extremal surfaces themselves lie on no common time slice.

## What is not proved
- Nothing about general regions in four or more bulk dimensions. Two polar caps with different axes are not covered.
- The existence of stable maximin surfaces is assumed, as in Wall's paper, and the usual regularity of extremal surfaces up to the boundary. Neither is proved for the examples.
- The conditions (D1) to (D3) of Theorem 7 are not proved, and no size of the allowed perturbation is given.
- No quantum corrections. All statements are at leading order in Newton's constant.

## Program
`programs/chords_exact.py` tests the combinatorial part (Lemma 5 and Proposition 6) and the cyclic inequalities in exact arithmetic on random examples. It needs Python 3.9 or newer, nothing else, and less than a second. Three wrong statements are included as controls, and the program must reject them. The proofs do not depend on it. It does not compute extremal surfaces.

    cd programs && ./run_and_check.sh python3 chords_exact.py

## Status
Not peer reviewed, and nobody outside the project has checked it. The proofs have not been formalized in a proof assistant. AI tools were used for assistance in all parts of this work: finding and writing the proofs, the program, the literature search, the internal checks and the text. The author takes responsibility for the content.

## Licence
Copyright (c) 2026 Arhan Canli (Quantavane). Text: CC BY 4.0 (`LICENSE`). Program: MIT (`LICENSE-CODE`).
