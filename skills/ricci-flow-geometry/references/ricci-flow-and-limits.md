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

### Can one radius work for the whole sequence?

Let $r\ge 0$ be the distance from the endpoint of a ray. For a real function $u$ with bounded weighted error $(1+r)|u(r)|$, define

$$
\|u\|_w=\sup_{r\ge 0}(1+r)|u(r)|.
$$

A draft argues that $u_j$ tends to zero in this norm because it tends to zero uniformly on every bounded interval and, for each $j$, the weighted error tends to zero as $r\to\infty$. Can you choose a single radius $R$ so that $(1+r)|u_j(r)|<1/2$ for every $r\ge R$ and all sufficiently large $j$?

For positive integers $j$, try

$$
u_j(r)=\frac{1}{(1+r)(1+(r-j)^2)}.
$$

On $[0,R]$ with $j>R$, the inequality $j-r\ge j-R$ gives

$$
(1+r)u_j(r)\le \frac{1}{1+(j-R)^2}.
$$

For each fixed $j$, the weighted error $1/(1+(r-j)^2)$ also tends to zero as $r\to\infty$. Yet it attains its maximum of $1$ at $r=j$. For any fixed $R$, choose $j>R$ and evaluate at $r=j$. Thus $\|u_j\|_w=1$ for every $j$.

**One extra power of decay.** Put $v_j(r)=u_j(r)/(1+r)$. Now for every $j$ and $r\ge R$,

$$
(1+r)v_j(r)=u_j(r)\le \frac{1}{1+r}\le \frac{1}{1+R}.
$$

Given $\varepsilon>0$, first choose $R$ so that $1/(1+R)<\varepsilon$. On $[0,R]$, use $(1+r)v_j(r)\le (1+r)u_j(r)$ and the earlier bound $1/(1+(j-R)^2)$ for $j>R$. With $R$ fixed, this bound is smaller than $\varepsilon$ for all sufficiently large $j$. Thus $\|v_j\|_w\to 0$. Since $(1+r)v_j(r)=u_j(r)$, even the original $u_j$ converge uniformly to zero on the whole ray in the ordinary supremum norm.

In a geometric argument, first identify where the maps used to compare the metrics are defined. If they cover only larger and larger compact regions, explain how to compare the metrics farther out. Then give the uniform estimate there for each term of the norm, including any derivatives it measures.

## Surgery interfaces

Treat a Ricci-flow-with-surgery history as structured data: regular time slabs, surgery times, pre- and
post-surgery manifolds, retained regions, comparison maps, scale parameters, curvature and canonical-
neighborhood control, discarded components, and finiteness/local-finiteness conditions. Static model
caps do not by themselves provide dynamic existence, uniqueness, persistence, or parameter selection.

Make parameter choices in dependency order and record uniform dependence. Avoid definitions that make
the final theorem true by storing its conclusion as a field.
