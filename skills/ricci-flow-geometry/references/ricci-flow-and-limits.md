# Ricci flow and geometric limits

## Time-dependent data

Record the time set, included endpoints, regular times, and whether derivatives are two-sided,
right-sided, left-sided, weak, or barrier statements. A family smooth on an open slab does not by itself
supply one-sided endpoint equations. Joint smoothness in time and space is stronger than separate
smoothness.

Attach the time parameter to every metric-derived object: connection, distance, norm, volume, curvature,
Laplacian, gradient, and injectivity radius. When freezing a bundle or using Uhlenbeck's trick, state the
bundle isometry, pullback convention, and evolution equation that relates fixed and moving tensors.

## Evolution and maximum principles

- Derive signs and factors from the fixed curvature and Laplacian conventions.
- Separate exact tensor evolution from norm inequalities and scalar barrier inequalities.
- For systems, expose invariant convex sets, support functionals, null-eigenvector conditions, and the
  ODE/PDE bridge.
- On noncompact manifolds, name the cutoff, support, completeness, curvature bounds, and maximum-principle
  hypotheses. A formal maximum at infinity is not a pointwise maximum.
- For local estimates, track parabolic neighborhoods, shrinking domains, initial-time singular weights,
  and dependence of constants on dimension and derivative order.

## Scaling and normalization

Suppose $g(t)$ solves the unnormalized Ricci flow $\partial_t g=-2\operatorname{Ric}(g)$ for $t\in I$. Fix a time $t_0\in I$ and a length $r>0$. To make $r$ a unit distance and $t_0$ the new time zero, put

$$
t=t_0+r^2s,\qquad \tilde g(s)=r^{-2}g(t_0+r^2s).
$$

Under this parabolic rescaling, the factor $dt/ds=r^2$ cancels the metric multiplier. Since the [covariant Ricci tensor is unchanged](geometric-conventions.md#scaling-table) at corresponding times,

$$
\partial_s\tilde g=r^{-2}r^2\partial_t g=-2\operatorname{Ric}(g(t))=-2\operatorname{Ric}(\tilde g(s)).
$$

**Is the flow defined on the whole interval $[-1,0]$?** Substitute both endpoints. The original interval $I$ must contain $[t_0-r^2,t_0]$.

For example, take $I=[0,1)$, $t_0=1/4$ and $r=1/2$. Solving for $s$ gives $s=4t-1$, so the new interval is $[-1,3)$. If $I=(0,1)$ instead, the new interval is $(-1,3)$. A lemma requiring data at $s=-1$ now lacks an input, even though the evolution equation is the same.

For estimates involving derivatives or volume ratios, track each factor and translate the result back to the original units. For a normalized flow or a soliton, write the actual time change and pullback and check the extra terms in the evolution equation on a Gaussian, spherical or cylindrical model.

## Compactness and passage to limits

State basepoints, time intervals, exhaustion domains, diffeomorphisms or embeddings, regularity order,
and convergence topology. Identify the producers of curvature-derivative bounds, injectivity or
noncollapsing control, and completeness of the limit. Do not transport global topology, quotient data,
or noncollapsing to the limit without a theorem that supports it.

For reduced geometry or measure limits, separate pointwise convergence, local smooth convergence,
weak measure convergence, tightness/no loss of mass, cut-locus exceptional sets, and monotone quantities.
Every limit interchange needs a named compactness, domination, semicontinuity, or convergence input.

## Surgery interfaces

Treat a Ricci-flow-with-surgery history as structured data: regular time slabs, surgery times, pre- and
post-surgery manifolds, retained regions, comparison maps, scale parameters, curvature and canonical-
neighborhood control, discarded components, and finiteness/local-finiteness conditions. Static model
caps do not by themselves provide dynamic existence, uniqueness, persistence, or parameter selection.

Make parameter choices in dependency order and record uniform dependence. Avoid definitions that make
the final theorem true by storing its conclusion as a field.
