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

### Which curves may join the points?

For points $p,q$ in a plane domain $U$, the ambient distance is $|p-q|$. The intrinsic distance $d_U(p,q)$ is the infimum of the lengths of piecewise smooth curves in $U$ joining them. Every such curve has length at least $|p-q|$. To bound $d_U(p,q)$ from above, exhibit curves that stay in $U$.

Remove the vertical segment from $(0,-a)$ to $(0,a)$, including its endpoints, where $a\geq 0$. In the remaining domain $U_a$, take $p=(-t,0)$ and $q=(t,0)$ with $t>0$. The first coordinate of any joining curve $\gamma$ changes sign, so $\gamma$ meets the vertical axis at some $(0,y)$ with $|y|>a$. Split the curve at this point. Each part has length at least the Euclidean distance between its endpoints. Hence

$$
\operatorname{Length}(\gamma)\geq 2\sqrt{t^2+y^2}>2\sqrt{t^2+a^2}.
$$

For $\varepsilon>0$, join $p$ to $(0,a+\varepsilon)$ and then to $q$ by straight segments. This path meets the axis only above the slit. Its length $2\sqrt{t^2+(a+\varepsilon)^2}$ tends to the lower bound as $\varepsilon$ tends to zero. Thus

$$
d_{U_a}(p,q)=2\sqrt{t^2+a^2}.
$$

When $a=0$, only the origin is missing. The two distances agree, yet no curve realizes the infimum. When $a>0$ is fixed and $t$ tends to zero, the ambient distance $2t$ tends to zero while the intrinsic distance tends to $2a$.

Before choosing a minimizing segment, identify both the distance in the hypothesis and the reason a curve realizes it.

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

Let $g$ be a Riemannian metric in dimension $n$. To make a distance $r>0$ into a unit distance, set $\tilde g=r^{-2}g$. For a tangent vector $v$, we have $\tilde g(v,v)=r^{-2}g(v,v)$. Taking square roots and integrating along a curve divides its length by $r$. Taking the infimum over curves divides distance by the same factor.

| Quantity | Factor under this change of metric |
| --- | --- |
| Distance and injectivity radius | $r^{-1}$ |
| Volume of a fixed region | $r^{-n}$ |
| Inverse metric | $r^2$ |
| Ricci tensor with both indices down | $1$ |
| Scalar curvature and norm of the Ricci tensor | $r^2$ |

The volume factor follows by taking the square root of $\det(\tilde g_{ij})=r^{-2n}\det(g_{ij})$.

**Why does the Ricci tensor keep its components while its norm changes?** Use the same coordinates for both metrics. In the Christoffel symbols the factor $r^2$ from the inverse metric cancels the factor $r^{-2}$ from the spatial derivatives of the metric. The connection and its curvature with one index up are unchanged. The trace defining the Ricci tensor therefore stays the same. Lowering the upper curvature index with $\tilde g$ instead of $g$ multiplies the fully covariant curvature tensor by $r^{-2}$.

The unchanged connection gives the same exponential map on the tangent space. A ball of radius $a$ there for $g$ has radius $a/r$ for $\tilde g$, which explains the factor for the injectivity radius.

The scalar curvature is a trace, so it uses one inverse metric. The squared norm of the Ricci tensor uses two. Writing $R$ for scalar curvature, we obtain

$$
\tilde R=\tilde g^{ij}\operatorname{Ric}_{ij}=r^2 R,
\qquad
\lVert\operatorname{Ric}\rVert_{\tilde g}^2
=\tilde g^{ik}\tilde g^{j\ell}\operatorname{Ric}_{ij}\operatorname{Ric}_{k\ell}
=r^4\lVert\operatorname{Ric}\rVert_g^2.
$$

For a flow, [check the time interval too](ricci-flow-and-limits.md#scaling-and-normalization). For the rescaling convention with metric multiplier $\lambda=r^{-2}$, see Danny Calegari, [*Ricci Flow*, pp. 2–3](https://math.uchicago.edu/~dannyc/courses/ricci_2019/ricci_flow.pdf#page=2).
