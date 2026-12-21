# Research, blueprint, and Lean correspondence

Compare the exact research statement, blueprint when one exists, and elaborated Lean declaration. A paper, note, or approved mathematical statement can supply the research column; do not require a book or a separate blueprint for every task.

## Matrix fields

Compare the main theorem and each essential supporting result in turn.

| Field | Research statement | Blueprint card, if any | Lean declaration |
| --- | --- | --- | --- |
| Carrier/category | | | |
| Dimension/boundary | | | |
| Connected/nonempty | | | |
| Compact/proper/complete | | | |
| Regularity | | | |
| Parameters/domains | | | |
| Quantifier order | | | |
| Conventions/normalization | | | |
| Hypotheses | | | |
| Witnesses/canonical maps | | | |
| Conclusion/laws | | | |
| Edge cases | | | |
| Delegated inputs | | | |

Expand typeclass assumptions and implicit arguments in the Lean column. Record a mismatch even if the
current proof compiles.

## Which variations did the proof test?

Let $F\colon \mathbb R^2\to\mathbb R$ and $p=(0,0)$. We call $F$ **stationary at $p$** if $(F\circ\gamma)'(0)=0$ for every curve $\gamma$ differentiable at $0$ with $\gamma(0)=p$.

Does the declaration let you choose the curve, or only the parameter along a fixed curve? For $F(x,y)=y$, the derivative along $\gamma(t)=(t,0)$ is zero. Along $\gamma(t)=(0,t)$ it is one.

**When do the two axes suffice?** Suppose $F$ is differentiable at $p$ and both partial derivatives vanish there. The differential $DF(p)$ is linear. For a curve with velocity $\gamma'(0)=(a,b)$, the chain rule gives

$$
(F\circ\gamma)'(0)
=DF(p)(a,b)
=a\,DF(p)(1,0)+b\,DF(p)(0,1)=0.
$$

**What if we know only continuity?** Set $G(p)=0$ and $G(x,y)=x^2y/(x^2+y^2)$ away from $p$. The bound $|G(x,y)|\leq |y|$ gives continuity at $p$. The function vanishes on both axes, yet for $t\ne 0$ we have

$$
\frac{G(t,t)-G(p)}{t}=\frac{t^3}{2t^2\,t}=\frac12.
$$

The diagonal derivative is therefore $1/2$. If $G$ were differentiable at $p$, the chain rule above would give zero instead.

**What should we check in Lean?** The equality `fderiv ℝ f p = 0` holds even when `f` is the function $G$ above. [Mathlib assigns zero to `fderiv` at a point of nondifferentiability](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Analysis/Calculus/FDeriv/Basic.html#fderiv_zero_of_not_differentiableAt). To use the chain rule above, look for `DifferentiableAt ℝ f p` as well, or a proof of `HasFDerivAt f L p` with `L` the zero continuous linear map over $\mathbb R$. The examples here are calculations on paper.

## Geometric conventions

When relevant, compare:

- curvature operator and tensor signs, Ricci contraction, Laplacian, Hessian, and mean curvature;
- sectional versus Ricci hypotheses and normalization by dimension;
- metric, distance, connection, norm, and measure at the correct time;
- open/closed balls, real versus extended-valued measures, and radius domains;
- geodesic, unit speed, minimizing, cut-time, and angle conventions;
- metric/geodesic completeness and the actual Hopf--Rinow bridge;
- local, global, pointwise, uniform, support, barrier, weak, and almost-everywhere meanings;
- parabolic scaling and soliton normalization;
- topological, PL, smooth, and Riemannian categories;
- homeomorphism, diffeomorphism, isotopy, covering, quotient, and normal-bundle maps.

## Status integrity

Verify that the ledger's source, proof, statement, build, trust, and correspondence axes match fresh
evidence, and separately verify dependency closure and declared-scope coverage. In particular,
`proof_wanted` and proposed code are not declarations, a source link is not a build, and an elaborated
statement is not a proof.

Correspondence passes only when every material row agrees or an explicit, mathematically justified
translation is recorded.
