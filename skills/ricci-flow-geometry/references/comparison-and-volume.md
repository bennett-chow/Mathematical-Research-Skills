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

A **line** in a Riemannian manifold $M$ is a geodesic $\gamma\colon\mathbb R\to M$ with $d(\gamma(s),\gamma(t))=|s-t|$ for all $s,t$, where $d$ denotes Riemannian distance. A ray has the same property on $[0,\infty)$. When a proof constructs a minimizing segment or an asymptotic ray, check what extends the distance equality to the whole real line.

**Cheeger–Gromoll splitting theorem.** If a complete connected Riemannian manifold without boundary has **nonnegative Ricci curvature** and contains a line, it is isometric to a Riemannian product $\mathbb R\times N$. See Xianzhe Dai and Guofang Wei, [*Comparison Geometry for Ricci Curvature*, Theorem 2.1.5](https://web.math.ucsb.edu/~dai/Ricci-book.pdf#page=28).

When checking the proof, fix the Busemann sign convention. Identify the weak or barrier Laplacian comparison and the maximum principle used. Show how the resulting affine function gives a global isometry.

### Does a line force a product?

Suppose we replace $\operatorname{Ric}\ge 0$ by $\operatorname{Ric}\ge -c^2g$ for a small $c>0$. On the cylinder $\mathbb R\times S^1$, let $r$ denote position on the real line and $\theta$ the angle on the circle. To include the case $c=0$ for comparison, consider the family

$$
g_c=dr^2+f(r)^2\,d\theta^2,\qquad f(r)=\cosh(cr).
$$

**What stays the same?** A piecewise smooth curve has speed $\sqrt{\dot r^2+f(r)^2\dot\theta^2}\ge |\dot r|$, so its length is at least the absolute change in $r$. For any fixed angle $\theta_0$, the curve $\gamma(s)=(s,\theta_0)$ has unit speed and realizes that bound on every interval. Thus it is a line.

Each metric is complete. Since $f\ge 1$, every $g_c$-Cauchy sequence is Cauchy for the complete product metric $g_0$. Its limit for $g_0$ is also its limit for $g_c$, since both metrics induce the cylinder's usual topology.

**What changes?** For $c=0$ the metric is a product. For $c>0$ we can rule out every isometric splitting by computing the Gaussian curvature $K$. Write $E=\partial_r$, $F=\partial_\theta$ and use primes for derivatives in $r$. Only $g_c(F,F)=f^2$ varies, and its derivative is $2ff'$. The Christoffel formula for the Levi-Civita connection $\nabla$ gives

$$
\nabla_E E=0,\qquad
\nabla_E F=\nabla_F E=\frac{f'}{f}F,\qquad
\nabla_F F=-ff'E.
$$

Since $[E,F]=0$ and $F(f'/f)=0$, the curvature tensor $R$ satisfies

$$
\begin{aligned}
R(E,F)F
&=\nabla_E\nabla_F F-\nabla_F\nabla_E F\\
&=-\big((f')^2+ff''\big)E+(f')^2 E=-ff''E.
\end{aligned}
$$

The vectors $E$ and $F$ are orthogonal with lengths $1$ and $f$. Thus

$$
K=\frac{g_c(R(E,F)F,E)}{f^2}=-\frac{f''}{f}=-c^2.
$$

For each unit vector $v$, the Ricci curvature $\operatorname{Ric}_{g_c}(v,v)$ sums the sectional curvatures of the planes spanned by $v$ and the other vectors in an orthonormal basis. In dimension two there is just one term, so $\operatorname{Ric}_{g_c}=-c^2g_c$.

A product of two one-dimensional Riemannian manifolds is locally Euclidean in arclength coordinates. Its curvature is zero. Thus for every $c>0$ the cylinder contains a line and satisfies the weaker bound, yet admits no isometric splitting. The number of ends also fails to distinguish these metrics. Removing $[-L,L]\times S^1$ leaves two unbounded components for every $L>0$, and each persists as $L$ increases.

### Counting ends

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
