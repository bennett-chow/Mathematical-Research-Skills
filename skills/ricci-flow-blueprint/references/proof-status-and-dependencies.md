# Which parts have been checked?

A reader may need answers to several different questions about the same theorem. Use the terminology of the project and record evidence for each relevant claim.

| Question | Evidence |
| --- | --- |
| Which version are we using? | Exact source passage, revision and conventions. |
| Does the written proof work? | Argument checked step by step, including named external inputs and any gaps. |
| Has the formal statement been agreed on? | The proposed type and comparison with the intended statement. |
| Did Lean accept the type? | The declaration Lean read in the chosen checkout. |
| Is there a proof? | Proof body, compiler result and a check for unfinished steps. |
| What must the caller supply? | Read the type, including implicit arguments and instances. Identify the proof of each hypothesis in the application. |
| Which axioms does the declaration depend on? | Inspect the transitive axiom report separately with `#print axioms`. |
| How much of the claim is covered? | The list of requested theorems, variants and applications compared with the results obtained. |
| What was built? | Command, target, toolchain, revision and result. |
| Does the final theorem agree with the source? | A comparison of the actual parameters, assumptions, conclusion and conventions after the last change. |

For example, Lean may accept a file that uses `sorry`. The occurrence of `sorryAx` in the dependencies records a missing proof. Apply the project's stated policy to foundational axioms such as `Classical.choice`, `propext` and `Quot.sound`.

## What can an empty axiom list leave to prove?

A map $f:X\to Y$ is **onto** if every $y\in Y$ has a preimage. A **right inverse** of $f$ is a map $s:Y\to X$ satisfying $f(s(y))=y$ for every $y$. Given such an $s$, take $x=s(y)$. Then $f(x)=y$.

Suppose a draft says, “Lean checked that our map is onto.” Which declaration below would support that claim for the projection $p(a,b)=a$ from pairs of natural numbers to natural numbers?

Save this example as `Projection.lean` and run `lean Projection.lean`. It uses only Lean’s core library.

```lean
theorem ontoOfRightInverse {X Y : Type} (f : X → Y) (s : Y → X)
    (h : ∀ y, f (s y) = y) : ∀ y, ∃ x, f x = y :=
  fun y => ⟨s y, h y⟩

theorem projectionOnto : ∀ y : Nat, ∃ p : Nat × Nat, p.1 = y :=
  ontoOfRightInverse (fun p : Nat × Nat => p.1)
    (fun y => (y, 0)) (fun _ => rfl)

theorem axisMissesPoint : ¬ ∃ n : Nat, (n, 0) = (0, 1) := by
  intro h
  obtain ⟨n, hn⟩ := h
  exact Nat.zero_ne_one (congrArg Prod.snd hn)

#check ontoOfRightInverse
#check projectionOnto
#print axioms ontoOfRightInverse
#print axioms projectionOnto
#print axioms axisMissesPoint
```

With Lean 4.29.0 and 4.33.1, all three axiom reports are empty. Compare the first two types.

- **General implication.** In `ontoOfRightInverse`, the caller supplies $s$ and a proof `h` of the right inverse identity. The pair `⟨s y, h y⟩` gives the preimage and the proof that it works. The hypothesis `h` appears in the type displayed by `#check`. It is a parameter of the theorem, so the axiom report omits it.
- **Application.** In `projectionOnto`, the proof supplies $s(y)=(y,0)$. The term `rfl` works because $p(y,0)=y$ by definition. This declaration proves that the projection is onto.

**Try exchanging the maps.** For the inclusion $s$, the identity $p(s(y))=y$ says that $p$ is a left inverse. To apply the lemma to $s$ with $p$ as its right inverse, we would need $s(p(a,b))=(a,b)$ for every pair. Yet $s(p(0,1))=(0,0)$. In fact, `axisMissesPoint` rules out every possible preimage of $(0,1)$ by comparing second coordinates.

When only the general lemma is available, name the missing input beside the link. For example, “Lean checked that a map with a right inverse is onto. To apply this lemma we still need to construct a right inverse for our map.”

## Does symmetry put a minimizer on the diagonal?

Let $F\colon\mathbb R^2\to\mathbb R$ be symmetric, meaning $F(x,y)=F(y,x)$. A minimizer is a point $p$ with $F(p)\le F(q)$ for every point $q$. If $p=(x,y)$ is the **unique** minimizer, it lies on the diagonal, meaning $x=y$.

Consider this proof plan. Show $x=y$ by proving that swapping the coordinates fixes $p$. Prove that the swap fixes $p$ by using $x=y$. Both implications are correct.

$$
(y,x)=(x,y)\quad\Longleftrightarrow\quad x=y.
$$

The forward implication follows by comparing second coordinates. The reverse follows by substitution. The equivalence holds even at $(0,1)$, where both sides are false. Using each implication to supply the hypothesis of the other would be circular.

**Where does the proof start?** Write $s(x,y)=(y,x)$. Symmetry gives $F(s(p))=F(p)$, so $s(p)$ is also a minimizer. Uniqueness gives $s(p)=p$. Now the forward implication gives $x=y$.

- For $F(x,y)=x^2+y^2$, both squares are nonnegative and their sum vanishes only at $(0,0)$. This supplies uniqueness.
- For $F(x,y)=(x+y-1)^2$, the distinct points $(0,1)$ and $(1,0)$ both attain the minimum zero. The midpoint $(1/2,1/2)$ also minimizes $F$. This example refutes the claim that **every** minimizer lies on the diagonal.

**What does Lean check?** Let `X` be the type of each coordinate and `P` a property of pairs. In the application, `P q` means that `q` minimizes $F$.

```lean
theorem swapFixedIff {X : Type} (p : X × X) :
    p.swap = p ↔ p.1 = p.2 := by
  constructor
  · intro fixed
    exact congrArg Prod.snd fixed
  · intro equal
    exact Prod.ext equal.symm equal

theorem uniqueOnDiagonal {X : Type} (P : X × X → Prop) (p : X × X)
    (hp : P p) (swap : ∀ q, P q → P q.swap)
    (unique : ∀ q, P q → q = p) : p.1 = p.2 := by
  have fixed : p.swap = p := unique p.swap (swap p hp)
  exact (swapFixedIff p).mp fixed
```

In `swapFixedIff`, `congrArg Prod.snd` compares second coordinates and `Prod.ext` combines the two coordinate equalities. In `uniqueOnDiagonal`, `swap p hp` supplies the property at the swapped pair. Applying `unique` gives `p.swap = p`. The final `.mp` uses just the forward implication.

We checked both lemmas with Lean 4.29.0 and 4.33.1 using only the core library. The caller must show that the chosen point has the property, that swapping preserves the property and that only the chosen point has it. The calculations for the two functions above are ordinary mathematical proofs.

## How does a change affect later results?

Separate the following three questions.

1. Which proofs use the mathematical result?
2. Which declarations use its objects or maps to state their own conclusions?
3. Which modules import this file?

An import may be needed only for notation. Conversely, two proposed lemmas can rely on each other mathematically even if their files compile with unfinished proofs. Check logical circularity directly.

When a statement changes, follow each affected use and repeat the relevant checks. A change to the written theorem can invalidate a claim of agreement even when the Lean code is unchanged.
