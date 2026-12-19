# Foundations and conventions

## Ambient structure

Inventory the carrier, topology, metric, smooth structure, model with corners, scalar field, dimension,
and Riemannian metric. Check which structures are typeclass instances and which are explicit data. Avoid
creating a second competing metric or topology through an unnoticed instance.

Distinguish:

- topological, metric, extended-metric, normed, and Riemannian-induced distances;
- a manifold without boundary from a manifold with corners or boundary;
- finite-dimensional model-space dimension from manifold dimension propositions;
- compactness from closedness, connectedness, and nonemptiness;
- a tensor field from its value at a point and a bundle map from coordinate components.

Use the checkout's canonical bundled maps, equivalences, embeddings, sections, and measures whenever
they expose the properties used in later proofs.

## Curves and completeness

Record a curve's interval, endpoint inclusion, regularity, velocity convention, and parametrization.
The predicates “geodesic,” “unit speed,” and “distance minimizing on every subinterval” are distinct.
An exponential-map geodesic need not remain minimizing beyond its cut time.

Separate metric completeness, geodesic completeness, properness of closed bounded sets, existence of
minimizing geodesics, and global exponential-map domain. Use the exact Hopf--Rinow implications
available under the active manifold hypotheses; do not identify the notions definitionally.

## Tensor and curvature conventions

Record the conventions that affect the calculation.

- the sign of the curvature operator and `(0,4)` tensor;
- slot order and metric pairing;
- Ricci contraction convention;
- sectional curvature normalization and treatment of dependent or zero vectors;
- Laplacian and Hessian signs;
- norm, trace, and volume-form conventions;
- orientation when determinants, volume forms, or degree occur.

A sectional-curvature bound should be stated on genuine two-planes or linearly independent vectors, or
with a denominator-safe formulation. Prove the bridge to any orthonormal-pair form used downstream.

## Smoothness and domains

Do not differentiate across a cut locus, a changing chart, an interval endpoint requiring a two-sided
derivative, or a piecewise construction without a separate regularity proof. Distinguish smoothness of
a total-space section from smoothness of its coordinates in a moving frame.

For every local formula record its chart, neighborhood, basepoint, and transition behavior. Prefer
intrinsic public statements; keep coordinate calculations private unless the coordinates are part of a
stable interface.

## Scaling table

Before using rescaling, derive how each object transforms: distance, time, metric, inverse metric,
volume, connection, curvature operator, `(0,4)` curvature, Ricci in the chosen variance, scalar
curvature, tensor norms, derivatives, injectivity radius, and model parameters. Confirm formulas on a
constant rescaling rather than relying on memory.
