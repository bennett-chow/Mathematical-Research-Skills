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

## Which contraction did Lean bound?

Suppose a proof needs an upper bound for the squared Hilbert–Schmidt norm of a real bilinear form on a Euclidean plane. In an orthonormal basis let $A$ be its matrix. Write $Q$ for the squared norm and $T$ for the trace of the matrix square. If a lemma gives $T\le K$ for a real constant $K$, can we conclude $Q\le K$?

$$
A=\begin{pmatrix}a&b\\c&d\end{pmatrix},\qquad
Q=\sum_{i,j} A_{ij}^2,\qquad
T=\operatorname{tr}(A^2)=\sum_{i,j} A_{ij}A_{ji}.
$$

The second factor in $T$ has its indices reversed. Subtracting gives

$$
Q-T=(a^2+b^2+c^2+d^2)-(a^2+2bc+d^2)=(b-c)^2.
$$

Thus $T\le Q$. An upper bound for $Q$ also bounds $T$. In the other direction, $Q\le K$ holds exactly when $(b-c)^2\le K-T$. For a symmetric form, $b=c$ gives $Q=T$.

**Test a change of sign.** Set $a=d=0$ and $b=1$. With $c=1$ both quantities equal $2$. With $c=-1$ we still have $Q=2$, but $T=-2$. The lemma’s hypothesis $T\le 0$ holds in the second case, while $Q\le 0$ fails.

**Check the scope of the formal proof.** The following example uses integer entries and an integer bound. Save it as `Contractions.lean` and run `lean Contractions.lean`. It uses only Lean’s core library and was checked with Lean 4.29.0 and 4.33.1.

```lean
def sumSquares (a b c d : Int) := a * a + b * b + c * c + d * d
def traceSquare (a b c d : Int) := a * a + b * c + c * b + d * d

theorem difference (a b c d : Int) :
    sumSquares a b c d - traceSquare a b c d = (b - c) * (b - c) := by
  unfold sumSquares traceSquare
  grind

theorem boundWithSymmetry (a b c d K : Int) (symm : b = c)
    (h : traceSquare a b c d ≤ K) : sumSquares a b c d ≤ K := by
  have gap := difference a b c d
  rw [Int.sub_eq_zero.mpr symm, Int.zero_mul] at gap
  omega

example : traceSquare 0 1 (-1) 0 ≤ 0 ∧ sumSquares 0 1 (-1) 0 > 0 := by
  decide
```

The theorem `difference` proves the scalar identity for integers. The theorem `boundWithSymmetry` takes both symmetry and the trace bound as inputs. The final example checks the failure without symmetry. For a geometric application over the reals, look for the identity over the required scalars, the identification of the norm in the chosen frame and the proof that the two mixed entries agree. A diagonal test alone would miss the issue.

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
