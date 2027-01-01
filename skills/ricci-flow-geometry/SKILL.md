---
name: ricci-flow-geometry
description: "Resolve geometric conventions, scaling or domain questions in Ricci flow, comparison geometry, geometric limits and surgery. Use when the formulation affects the proof."
---

# Which geometric conventions matter here?

Write the equation in the notation of the current problem. Pin down the dimension, boundary, completeness and regularity actually used. State what varies with time. Identify whether the reasoning uses only distances, smooth tensors, a measure, or a time-dependent metric.

Read [geometric conventions](references/geometric-conventions.md) when translating between sources. Specify the contraction or model computation that fixes a sign. For a constant rescaling, [compare the tensor with its norm](references/geometric-conventions.md#scaling-table). For a flow, [translate both endpoints](references/ricci-flow-and-limits.md#scaling-and-normalization) of the time interval before applying an estimate. Test the formula on a familiar model.

If a proof joins points inside a region, ask [which curves may join them](references/geometric-conventions.md#which-curves-may-join-the-points). Even when the intrinsic and ambient distances agree, the region may contain no minimizing curve between the points.

If a proof uses convergence in a weighted norm on a noncompact end, ask [how far out the estimate holds](references/ricci-flow-and-limits.md#can-one-radius-work-for-the-whole-sequence). Can the radius be chosen independently of the sequence index?

## Choose the relevant questions

- [Comparison and volume](references/comparison-and-volume.md) covers curvature bounds, minimizing segments, volume ratios and ends. For a splitting argument, [check the Ricci bound separately from the existence of a line](references/comparison-and-volume.md#does-a-line-force-a-product).
- [Flow and limits](references/ricci-flow-and-limits.md) covers evolution estimates, solitons, time intervals and compactness.
- [Surgery and three-manifolds](references/surgery-and-three-manifolds.md) tracks the topology of cutting, capping and reconstruction. Before claiming a deck group is finite, [check the fiber and the connectedness of the covering space](references/surgery-and-three-manifolds.md#does-a-compact-quotient-force-a-finite-deck-group).
- [Long-time behavior](references/long-time-flow-and-geometric-decomposition.md) addresses collapse, thick and thin regions and the decomposition along tori. When comparing ball volumes, [check whether the radius changes with the metric](references/long-time-flow-and-geometric-decomposition.md#at-which-radius-does-the-volume-ratio-tend-to-zero).

State how a formula in one convention translates to the other. Identify the first line that would change if the conventions were confused. Mark the domain where a claim holds and the sense of each differential inequality. A formula away from the cut locus may require a separate argument at the cut locus. For a formalization, compare the underlying definitions before claiming equivalence.

Practice generous attribution when translating geometry into Lean. Name the source of the convention or argument and the authors of the implementation you adapt. Give each contribution its own citation and flag uncertain credit.
