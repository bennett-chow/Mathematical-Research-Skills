# Comparison geometry and volume

## Toponogov

Choose the exact variant before formalization:

- local versus global;
- hinge versus triangle form;
- lower sectional-curvature bound by `k`;
- Riemannian-manifold versus Alexandrov/length-space conclusion;
- angle, opposite-side, or distance-between-side-points comparison;
- realized-connector local core versus its complete Hopf--Rinow corollary.

Make side segments, common vertex, domains, unit-speed or constant-speed parametrizations, and
minimizing hypotheses explicit. Define the comparison triangle and prove existence in the model space.
For positive `k`, state the exact admissibility condition for the selected variant: hinge, triangle,
comparison-angle, and model-segment formulations can use different side-length, perimeter, or
non-antipodal hypotheses. Prove model-object existence and uniqueness on that domain instead of citing a
generic “spherical restriction.” Treat zero side lengths and collinear hinges explicitly rather than
dividing by their lengths.

Keep these interfaces separate when useful:

1. model trigonometry and comparison-angle definition;
2. first/second variation and squared-distance convexity on a safe local domain;
3. local hinge comparison;
4. open-closed or shortening globalization;
5. triangle and angle corollaries;
6. equality or rigidity results, which do not follow merely from the inequality statement.

Do not use triangle comparison to prove a hinge lemma that is intended as an upstream input. Verify the
direction of every inequality on Euclidean and constant-curvature models.

When reusing the inherited nonnegative-curvature hinge route, the local hinge core assumes that the first arm is
radially minimizing and that the distance from its endpoint to every point of the second arm is realized
by a minimizing connector. The second hinge arm is a unit-speed geodesic but need not itself be
minimizing. The triangle corollary separately chooses both radial arms minimizing, while the shortening
theorem assumes realized connectors for every pair of side points. Completeness appears only in
corollaries through Hopf--Rinow. This core is designed for incomplete smooth horns and avoids
differentiating the distance function at the cut locus. Keep the hinge, triangle-angle, and shortening
nodes distinct.

## Bishop--Gromov

Freeze dimension and normalization, typically a Ricci lower bound corresponding to the chosen model
curvature. Define the model Jacobi function, sphere-area density, and ball volume with their `k = 0`,
positive, and negative branches. Prove positivity on the exact radius domain before forming ratios.

Separate the proof into:

1. polar coordinates before cut time;
2. radial Jacobi/Riccati or index-form comparison;
3. monotonicity of the radial Jacobian ratio on its valid interval;
4. measurability and almost-everywhere treatment of the cut locus;
5. polar integration and monotonicity of ball-volume ratios;
6. annular comparison, doubling, and project-specific corollaries.

State whether balls are open or closed and which volume measure is used. Track conversions among real,
nonnegative real, and extended nonnegative real values. Handle radius zero by a limit or a separate
definition, not division by zero. Do not replace an almost-everywhere radial assertion with a pointwise
global Jacobian claim.

For `0 < r <= R` and positive model volumes, record the monotonic direction explicitly: the normalized
ball-volume ratio at `R` is at most the ratio at `r`. Prefer a cross-multiplied public form when it avoids
division and codomain coercions; derive quotient forms after proving denominator positivity. Fix one ball
convention, or prove the boundary-null statement needed to identify open- and closed-ball volumes. Do
not treat that identification as definitional.

## Splitting, lines, and ends

Fix the Busemann sign convention before proving any inequality. Distinguish a ray, a line, an asymptotic
ray, and a globally minimizing segment. The Cheeger--Gromoll splitting route needs completeness,
connectedness, a Ricci lower bound, a line, weak/support Laplacian comparison, a maximum principle, and
the passage from an affine function to a global isometric product.

For ends, use an explicit exhaustion-independent predicate or prove invariance. “At least two ends
produces a line” requires compact separating data and a limiting minimizing-geodesic argument. For
`N × R`, prove the end count from compactness or noncompactness of `N`; do not infer compactness of `N`
from connectedness.

## Soul theorem

The soul theorem assumes complete noncompact nonnegative **sectional** curvature, not merely Ricci
curvature. Keep compactness, connectedness, total convexity, total geodesy, and the normal-bundle
diffeomorphism as separate outputs when consumers use them.

For the classical strict-positive corollary, distinguish positivity on every two-plane from positivity
at one point. A point soul yields a diffeomorphism with its normal bundle and hence with a tangent
space after choosing linear coordinates. Do not identify this diffeomorphism with the Riemannian
exponential map, and do not infer soul-specific mixed flatness from total geodesy alone.
