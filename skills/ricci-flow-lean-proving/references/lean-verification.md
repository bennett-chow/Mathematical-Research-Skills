# Implementation evidence

Use the repository’s build and review instructions. To check whether a lemma proves the intended step, try applying it with exactly the hypotheses available at that step.

## During implementation

- Build or elaborate the smallest changed module after meaningful edits.
- Use temporary `#check`, `#print`, `#synth`, search tactics, and small `example` probes to expose exact
  types and instances.
- Inspect the first diagnostic and classify it before changing the proof.
- Rebuild the parent whenever a child interface changes.
- Keep scratch files outside production modules and remove them before delivery.

## On which ball is the comparison known?

Fix a point $p$ in a set $X$ with two metrics. Write $d(x)$ and $\rho(x)$ for the distances from $p$ to $x$ in the two metrics. Suppose $r>0$ and a real-valued function $u$ satisfies $u(x)\le K$ whenever $d(x)<r$. We want the same bound whenever $\rho(x)<r/2$.

**Work from the new ball.** Start with $x$ satisfying $\rho(x)<r/2$. A comparison $d\le 2\rho$ on this ball gives

$$
d(x)\le 2\rho(x)<r.
$$

Now the original estimate gives $u(x)\le K$. If the comparison itself requires $d(x)<r$, applying it here would assume the very membership we need to prove.

**Test both the domain and the direction.** Take $X=\{p,q\}$ with $p\ne q$. Any positive distance between the two points defines a metric. Let $u(x)=d(x)$ and set $r=K=4$. Keep $\rho(q)=1$ fixed.

- If $d(q)=2$, the comparison holds everywhere and the bound transfers.
- If $d(q)=5$, the original ball contains only $p$. On that ball $d(x)\le 2\rho(x)$ holds because both distances vanish at $p$. The comparison with the distances interchanged, $\rho(x)\le 2d(x)$, holds everywhere. Yet $q$ lies in the new ball and $u(q)=5>4$.

```lean
theorem transferOnBall {X : Type} (d ρ u : X → Rat) (r K : Rat)
    (bound : ∀ x, d x < r → u x ≤ K)
    (compare : ∀ x, ρ x < r / 2 → d x ≤ 2 * ρ x) :
    ∀ x, ρ x < r / 2 → u x ≤ K := by
  intro x hx
  apply bound x
  have h := compare x hx
  grind

def dFromP (x : Bool) : Rat := if x then 5 else 0
def rhoFromP (x : Bool) : Rat := if x then 1 else 0

example :
    (∀ x, dFromP x < 4 → dFromP x ≤ 4) ∧
    (∀ x, dFromP x < 4 → dFromP x ≤ 2 * rhoFromP x) ∧
    (∀ x, rhoFromP x ≤ 2 * dFromP x) ∧
    ¬ (∀ x, rhoFromP x < 4 / 2 → dFromP x ≤ 4) := by
  decide +kernel
```

In `transferOnBall`, `apply bound x` leaves the goal `d x < r`. The proof can use `compare x hx` because `hx` already gives membership in the new ball. The last example uses `false` for $p$ and `true` for $q$. It checks both insufficient comparisons together with the failure of the proposed bound.

Lean checks the implication for rational-valued functions. The proof uses only the inequalities. A geometric application still needs the comparison for the actual metrics, on the required ball, with the appropriate scalar type.

## Evidence for each theorem

Follow the project’s requirements and report which checks you ran.

1. Record the source revision, dependency versions and Lean toolchain.
2. Give the fully qualified declaration name and its elaborated type.
3. Build its module from the current source.
4. Rebuild affected dependents and the required top-level targets.
5. Run the project’s declaration and style linters.
6. Inspect the list of axioms used by the proof.
7. Check the source for placeholders, new axioms, `proof_wanted`, debug commands, traces and suppressed warnings.
8. Review the full diff and check whitespace.
9. Verify that the intended top-level import makes the declaration available.
10. Compare the final Lean statement with the corresponding text and proof plan, when supplied or required.

Use `#print axioms` to check which axioms the proof depends on through all its lemmas. Apply the project’s policy on foundational axioms. Reject `sorryAx`, unauthorized axioms and any attempt to bypass proof checking. Read the hypotheses in the theorem type separately. For instance, `compare` above is an input to the proof and will not appear in the list of axioms.

## Diagnostics

Meet the repository's requirements for warnings and linters. Resolve diagnostics introduced by the change and
never pass by suppressing a relevant warning, disabling a linter, or weakening the build. If the user or
repository requires literally silent output, treat every diagnostic as a failure and distinguish normal
build-progress lines from diagnostics.

A cached root build cannot replace fresh elaboration of changed source when the build system may reuse
stale artifacts.
