# Proof-state methods

Use only commands present in the pinned environment.

## Minimal probes

- `#check` a fully qualified candidate and its specialized form.
- `#print` a definition or theorem when reducibility or fields matter.
- `#synth` the exact instance goal.
- Create a small `example` with the same binders and goal.
- Temporarily display more implicit arguments when coercions or instances are ambiguous.
- Use local search tactics or suggestions to discover lemmas, then replace exploratory noise with a
  maintainable proof.
- Use a minimal-import tool when available, but choose imports according to repository layering rather
  than raw minimality alone.

Keep probes in a temporary file or remove them from production source before delivery.

## Goal normalization

Write down:

1. target head symbol and its arguments;
2. hypotheses that can produce it;
3. mismatched types, metrics, times, subtypes, coercions, or equality directions;
4. whether unfolding is mathematically appropriate;
5. the smallest intermediate proposition that closes the mismatch.

For dependent geometry, inspect basepoints, tangent-space fibers, pullbacks, and transports before using
rewriting. Two expressions that look identical on paper may inhabit different fibers.

## Why does rewriting the base point fail?

Let $p$ and $q$ be points of a Riemannian manifold $M$ with metric $g$. The squared length of a tangent vector $v\in T_pM$ is $g_p(v,v)$. Suppose $p=q$. To evaluate the same expression at $q$, we must also regard $v$ as a vector in $T_qM$.

In Lean, let `B` be the type of points and `E x` the type of objects at a point `x`. Let `F x` take an object of type `E x` and return a value of type `R`. For squared length, `E x` represents the tangent space $T_xM$ and `F x v` represents $g_x(v,v)$.

For `h : p = q` and `v : E p`, the expression `h ▸ v` uses the equality to view `v` as an element of `E q`. This is called **transport along an equality**.

```lean
theorem evalAtEqualPoints {B R : Type} (E : B → Type)
    (F : (x : B) → E x → R) {p q : B} (h : p = q) (v : E p) :
    F p v = F q (h ▸ v) := by
  cases h
  rfl
```

**Reproduce the error.** In a scratch copy, replace the two lines after `by` with `rw [h]`. To rewrite `p`, the tactic tries to form a statement in a variable `x` with left side `F x v`. But `v` still has type `E p`, while `F x` expects an element of `E x`. Lean calls the proposed family of statements the *motive* and reports `motive is not type correct`.

**Why does the repair work?** The line `cases h` reduces the proof to the case where `q` is `p` and `h` is the reflexive equality. Then `h ▸ v` reduces to `v`. Both sides are `F p v`, so `rfl` finishes the proof.

**What if the proof uses a map?** For a specified linear map $A:T_pM\to T_qM$, the equation $g_q(Av,Av)=g_p(v,v)$ says that $A$ preserves the length of $v$. Even when $q=p$ this depends on the map. Multiplying both arguments of $g_p$ by a real number $a$ gives a factor of $a^2$ by bilinearity. For $a=-1$ and $a=2$ we get

$$
g_p(-v,-v)=g_p(v,v),\qquad
g_p(2v,2v)=4g_p(v,v).
$$

Negation preserves length. Doubling changes it for every nonzero vector, since then $g_p(v,v)>0$.

We reproduced the rewrite failure and checked `evalAtEqualPoints` using only the core library in Lean 4.29.0 and 4.33.1. The metric calculations are on paper.

## Does the formula depend on the representative?

Suppose we record two integer positions $x,y$ on a line and forget the choice of origin. The pairs $(x,y)$ and $(x+d,y+d)$ represent the same configuration for any integer $d$. In Lean, `Shift` relates these pairs and `Quot Shift` is the type of configurations.

The signed displacement $y-x$ is well defined because

$$
(y+d)-(x+d)=y-x.
$$

For a pair `p`, write `Quot.mk Shift p` for its class. The two projections `p.1` and `p.2` are also called `p.fst` and `p.snd`. To define `displacement` on classes, `Quot.lift` asks for a proof that related pairs give equal values.

```lean
def Shift (p q : Int × Int) : Prop :=
  ∃ d : Int, q.1 = p.1 + d ∧ q.2 = p.2 + d

def displacement : Quot Shift → Int :=
  Quot.lift (fun p => p.2 - p.1) (by
    intro p q h
    obtain ⟨d, hx, hy⟩ := h
    change p.2 - p.1 = q.2 - q.1
    rw [hx, hy, Int.add_sub_add_right])

theorem displacement_mk (p : Int × Int) :
    displacement (Quot.mk Shift p) = p.2 - p.1 := rfl
```

**Why can the rewrite fail?** In a scratch copy, omit the `change` line. With no imports, Lean 4.29.0 reported that `rw` could not find `q.fst` while applying `hx` in the goal

```text
(fun p => p.snd - p.fst) p = (fun p => p.snd - p.fst) q
```

Applying the function on the right to `q` exposes `q.snd - q.fst`. The `change` line asks Lean to check that the expanded goal is definitionally equal to the original one. Now `hx` and `hy` replace the two coordinates of `q`, and the common translation cancels. The direct rewrite succeeded on Lean 4.33.1. The displayed proof worked on both versions.

**When would the definition itself fail?** The first coordinate takes different values on $(0,2)$ and $(1,3)$, which represent the same configuration. No function on configurations can return the first coordinate of every representative.

```lean
theorem noFirstCoordinate :
    ¬ ∃ f : Quot Shift → Int, ∀ p, f (Quot.mk Shift p) = p.1 := by
  intro h
  obtain ⟨f, hf⟩ := h
  have same : Quot.mk Shift (0, 2) = Quot.mk Shift (1, 3) :=
    Quot.sound ⟨1, rfl, rfl⟩
  have eq := congrArg f same
  rw [hf, hf] at eq
  exact (by decide : (0 : Int) ≠ 1) eq
```

Here `Quot.sound` identifies the two configurations. Applying `f` to that equality and using its proposed formula gives $0=1$. This contradiction rules out the proposed function even before we try to define it with `Quot.lift`.

## Why did the coordinate proof stop working?

A lattice point here is a pair of integers. Let `hx` and `hy` say that two points have equal first coordinates and equal second coordinates, respectively. If `LatticePoint.ext hx hy` fails to prove equality of the points, check the structure declaration before changing the theorem.

**A direct proof.** Try the following in a fresh Lean file.

```lean
structure LatticePoint where
  x : Int
  y : Int

theorem samePoint (p q : LatticePoint)
    (hx : p.x = q.x) (hy : p.y = q.y) : p = q := by
  cases p
  cases q
  cases hx
  cases hy
  rfl
```

The first two `cases` expose the coordinates of both points. The next two use the coordinate equalities to identify the corresponding integers. The goal now equates a pair with itself.

**Unknown name.** In a scratch copy, replace the entire proof from `by` onward with `LatticePoint.ext hx hy`. Lean reports `Unknown constant` for `LatticePoint.ext`.

Keep that replacement and put `@[ext]` immediately before `structure LatticePoint`. This [attribute](https://github.com/leanprover/lean4/blob/v4.33.1/src/Init/Ext.lean#L26-L33) generates a theorem that reduces equality of points to equality of their fields. Check its type with `#check @LatticePoint.ext`. Now `LatticePoint.ext hx hy` proves the original claim. If the project already provides this lemma, you can use it directly. The direct proof above leaves the structure and its attributes unchanged.

**Type mismatch.** Keep `@[ext]` and add a third field `label : Nat` directly below `y : Int`. The same expression `LatticePoint.ext hx hy` now has type

```text
p.label = q.label → p = q
```

It still needs equality of the labels. The points `⟨0, 0, 0⟩` and `⟨0, 0, 1⟩` have identical coordinates and different labels, so the original conclusion now fails. If a later proof needs equality of the labeled points, find the reason their labels agree. If it needs only equality of positions, the original coordinate hypotheses suffice.

We reproduced the two errors and checked both proofs for the two-field structure with Lean 4.29.0 and 4.33.1 using the core library.

## Stability checks

- Prefer qualified names when ambiguity is likely, without needlessly hardcoding internal namespaces.
- Use narrow simp sets for domain-specific normalization.
- Prefer public lemmas, including those generated by documented attributes. Avoid relying on internal compiler names or accidental import order.
- Re-test after removing each exploratory import or annotation.
- Re-run the exact source after the final contents are fixed; a scratch example alone does not verify the
  production declaration.
