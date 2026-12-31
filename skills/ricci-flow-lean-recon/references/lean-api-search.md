# Searching the project and its pinned dependencies

Adapt every command to the repository. Do not assume a Mathlib source layout, Lake target, or tactic is
available until the pinned checkout confirms it.

## Search sequence

1. Read the intended theorem and list its key types and operations.
2. Search project declarations and imports by several standard names.
3. Search by distinctive type fragments, structures, namespaces, notation definitions, and consumer
   patterns.
4. Inspect nearby source, module documentation, and actual definitions.
5. Try the declaration in a small file with the intended imports. If it is missing, add the candidate module and try again.
6. Write a short proof that applies the lemma to the intended goal. Include any conversion it needs.
7. Inspect axioms before treating a theorem as a closed dependency.

Useful local tools may include fast text search, editor declaration search, generated docs for the exact
revision, Lean query commands, and small `example` declarations. Tactic search can suggest a route but is
not a stable public API decision.

## When does the application supply the hypothesis?

Fix a natural number $k$. We want to prove $n-k+k=n$ for all sufficiently large natural numbers $n$. Try the following in a fresh Lean file.

```lean
#check Nat.add_sub_cancel
#check Nat.sub_add_cancel
```

The order matters. The first lemma gives $n+k-k=n$ for every $n$. The second gives the desired equality under the hypothesis $k\le n$. Natural number subtraction stops at zero, so for $n=2$ and $k=5$ the expression $n-k+k$ equals $5$.

“For all sufficiently large $n$” means that we may choose a threshold $N$ and prove the equality for every $n\ge N$. Since $k$ is already fixed, take $N=k$. The hypothesis `h` that $N\le n$ then gives exactly the inequality needed by `Nat.sub_add_cancel`.

```lean
example (k : Nat) : ∃ N : Nat, ∀ n : Nat, N ≤ n → n - k + k = n :=
  ⟨k, fun _ h => Nat.sub_add_cancel h⟩

example : (2 : Nat) - 5 + 5 ≠ 2 := by decide
```

What if $k$ varies with $n$? For $k=n+1$, subtraction gives zero, so adding $k$ back gives $n+1$ for every $n$. No threshold works. In a new application, check which parameters are fixed before choosing $N$.

Both code blocks were checked with Lean 4.29.0 and 4.33.1 using only the core library. The argument for $k=n+1$ is given in words.

## Which list must we recover?

Let `ts` be a list of observation times and `rs` a list of radii. The operation `ts.zip rs` pairs entries in order and stops when either list runs out. Reading the first coordinate of each pair with `map Prod.fst` recovers the entire list of times **if and only if there are at least as many radii as times**.

Suppose there are $m$ times and $n$ radii. The lemma `List.unzip_zip` assumes $m=n$ and recovers **both** lists by splitting the pairs. To recover just the times, search for `Prod.fst` and `zip` together. In `Init.Data.List.Zip`, the lemma `List.map_fst_zip` proves that $m\le n$ suffices.

Why is $m\le n$ necessary? The list of pairs has length $\min(m,n)$. Taking first coordinates preserves that length. If we recover all $m$ times, then

$$
m=\min(m,n)\le n.
$$

Try the following in a fresh Lean file. The step `congrArg List.length h` takes lengths on both sides of the asserted list equality. After the two rewrites, `lengths` says $\min(m,n)=m$. The substitution `lengths ▸` replaces $\min(m,n)$ by $m$ in the inequality $\min(m,n)\le n$.

```lean
import Init.Data.List.Zip

#check List.unzip_zip
#check List.map_fst_zip

theorem recoverTimes {T R : Type} (ts : List T) (rs : List R) :
    (ts.zip rs).map Prod.fst = ts ↔ ts.length ≤ rs.length := by
  constructor
  · intro h
    have lengths := congrArg List.length h
    rw [List.length_map, List.length_zip] at lengths
    exact lengths ▸ Nat.min_le_right ts.length rs.length
  · exact List.map_fst_zip

#print axioms recoverTimes

example : ([0, 1].zip [5, 4, 3]).map Prod.fst = [0, 1] := rfl
example : ([0, 1].zip [5]).map Prod.fst ≠ [0, 1] := by decide
```

With times `[0, 1]` and radii `[5, 4, 3]`, the last radius is unused. With just `[5]`, the second time disappears. Even equal lengths would tell us only that each time has a partner. Whether the radius was measured at that time requires separate evidence.

We checked this block with Lean 4.29.0 and 4.33.1 using the core library. Both versions report only propositional extensionality (`propext`) for `recoverTimes`.

## Does the first entry determine the pair?

Let $n$ be the number of seats in a row. In each of the following Lean types, the first entry of a pair `⟨n, b⟩` is the number of seats. What does the second entry record?

- In `{n : Nat // 0 < n}`, `b` is a proof that $0<n$. Two such pairs with the same $n$ are equal because Lean treats any two proofs of the same proposition as equal.
- In `Sigma Fin`, `b` is a seat index of type `Fin n`, a natural number less than $n$. A row with two seats allows the distinct indices $0$ and $1$.

An **extensionality lemma** tells us which equalities of parts suffice for equality of the whole object. In a fresh Lean file, compare the types of `Subtype.ext` and `Sigma.ext` and try applying them.

```lean
#check @Subtype.ext
#check @Sigma.ext

theorem sameSize (a b : {n : Nat // 0 < n}) (h : a.val = b.val) : a = b :=
  Subtype.ext h

theorem sameMarkedIndex {n : Nat} (i j : Fin n) (h : i.val = j.val) :
    (⟨n, i⟩ : Sigma Fin) = ⟨n, j⟩ :=
  Sigma.ext rfl (heq_of_eq (Fin.ext h))

theorem marksDiffer : (⟨2, 0⟩ : Sigma Fin) ≠ ⟨2, 1⟩ := by
  intro h
  exact Nat.zero_ne_one (congrArg (fun p : Sigma Fin => p.2.val) h)
```

Prefixing a name with `@` in `#check` exposes the implicit parameters. `Subtype.ext` asks only for equality of the values. For pairs `a b : Sigma Fin`, `Sigma.ext` asks for `a.1 = b.1` and `a.2 ≍ b.2`. Here `≍` denotes **heterogeneous equality**. It lets us compare the indices even before Lean knows whether their types `Fin a.1` and `Fin b.1` agree.

In `sameMarkedIndex`, both sizes are already $n$, so `rfl` proves their equality. The lemma `Fin.ext` turns equality of the index values into `i = j`. Then `heq_of_eq` supplies the heterogeneous equality. In `marksDiffer`, `congrArg` reads the seat index on both sides of the proposed equality. This would give $0=1$.

**Why can a search for the theorem name fail?** In Lean 4.33.1, [`Init.Core`](https://github.com/leanprover/lean4/blob/v4.33.1/src/Init/Core.lean#L1364) proves `ext` inside the `Subtype` namespace. In [`Init.Ext`](https://github.com/leanprover/lean4/blob/v4.33.1/src/Init/Ext.lean#L82), applying the `ext` attribute to `Sigma` generates `Sigma.ext`. Search for the structure and its attributes as well as the full theorem name.

We checked the block with the core library of Lean 4.29.0 and 4.33.1. Both report no axioms for `sameSize` and `sameMarkedIndex` and only propositional extensionality (`propext`) for `marksDiffer`.

## Do the samples determine the function?

Let $T$ be a set of times and $V$ a set of values. Take two functions $f,g:T\to V$. For a list of times `ts`, Lean writes `ts.map f` for the list of values of $f$ in the same order. If `ts.map f = ts.map g`, we know $f(t)=g(t)$ at every listed time. What about a time missing from the list?

Take $f(t)=t^2$ and $g(t)=t$ on the natural numbers. At times $0$ and $1$ the two lists of values are both `[0, 1]`. At $t=2$ the values are $4$ and $2$. If we restrict the domain to $T=\{0,1\}$, the same two samples establish equality everywhere on that domain.

Search for `map_inj` in `Init.Data.List.Lemmas`. Compare the left sides of the two equivalences below, writing `ts` for the list called `l` in the first declaration.

- `List.map_inj_left` starts with `List.map f ts = List.map g ts` for **one list**. If every time occurs in `ts`, this gives $f=g$.
- `List.map_inj` starts with `List.map f = List.map g`. These are functions on lists. They agree on **every list**, so we can test the list `[t]` to obtain $f(t)=g(t)$ for any $t$.

Save this block as `Samples.lean` and run `lean Samples.lean`. In the two examples `id` is the function $g(t)=t$.

```lean
#check @List.map_inj_left
#check @List.map_inj

theorem agreeOfCover {T V : Type} (ts : List T) (f g : T → V)
    (h : ts.map f = ts.map g) (cover : ∀ t, t ∈ ts) : f = g := by
  funext t
  exact List.map_inj_left.mp h t (cover t)

theorem agreeOfAllLists {T V : Type} (f g : T → V)
    (h : ∀ ts : List T, ts.map f = ts.map g) : f = g :=
  List.map_inj.mp (funext h)

example : [0, 1].map (fun t : Nat => t * t) = [0, 1].map id := rfl
example : [2].map (fun t : Nat => t * t) ≠ [2].map id := by decide
```

In both proofs `.mp` uses the forward implication. In `agreeOfCover`, `funext t` reduces the goal to equality at an arbitrary time $t$, and `cover t` shows that this time occurs in the list. In `agreeOfAllLists`, `funext h` converts agreement on every list into equality of the two functions on lists. Trying `List.map_inj.mp h` with the hypothesis from `agreeOfCover` fails because `h` still refers to a particular list.

We checked the block with Lean 4.29.0 and 4.33.1 using only the core library. In both versions, `#print axioms` reports `propext` and `Quot.sound` for each theorem.

## Type-shape checks

Compare:

- implicit versus explicit parameters;
- instance arguments and universe levels;
- bundled versus raw maps;
- equality versus equivalence or iff;
- subtypes, sets, and predicates;
- `Real`, extended nonnegative real, and nonnegative real codomains;
- open versus closed intervals and one-sided endpoints;
- pointwise versus uniform or almost-everywhere statements;
- Riemannian distance versus an ambient metric-space distance;
- exact regularity order and model-with-corners data.

Print enough information to expose coercions and synthesized instances when ambiguity matters. Avoid
making the public API depend on diagnostic pretty-printer output.

## Import analysis

Determine the module that defines the candidate and the weakest practical public import supported by
the repository. A syntactically minimal import is not automatically the best stable import. Check:

- current module layering;
- whether the proposed home imports its consumer;
- transitive imports that hide an accidental dependency;
- namespaces or scoped notation consumers must open;
- whether a general lemma belongs in a lower topic module.

### Did the import make the declaration available?

Save this block as `Probe.lean`. The first `#check` displays the type of the [lemma about paired lists](#which-list-must-we-recover). The second asks whether Lean recognizes a table with natural numbers as keys and values.

```lean
import Std.Data.HashMap.Basic

#check List.map_fst_zip
#check Std.HashMap Nat Nat
```

Run `lean Probe.lean`. Both checks succeed. Remove the import in a copy called `Without.lean` and run `lean Without.lean`. Which check fails?

- `List.map_fst_zip` still works. It is defined in `Init.Data.List.Zip`. An ordinary Lean file already imports `Init`, which makes this lemma available.
- Lean reports an unknown identifier for `Std.HashMap`. Restoring `import Std.Data.HashMap.Basic` supplies it. The broader `import Std` also works.

**Check the evidence.** On Lean 4.29.0 and 4.33.1, `lean --deps Without.lean` lists `Init.olean` and exits successfully even though `lean Without.lean` fails. The dependency listing tells us which modules the file imports. To test the proof itself, run the [full `recoverTimes` example](#which-list-must-we-recover) in a fresh file without its explicit import. It still compiles in both versions.

## Candidate record

For each accepted or rejected candidate record:

| Field | Content |
| --- | --- |
| Requested role | Exact mathematical need |
| Classification | exact, adapter, partial, near miss, or absent |
| Qualified name | Exact name or none |
| Elaborated type | Compiler output from the pinned checkout |
| Module/import | Defining module and recommended import |
| Source/revision | Path and Git/toolchain revision |
| Axioms | Fresh footprint when proof status matters |
| Difference | Binder-by-binder mismatch or adapter proof |
| Consumer impact | How the theorem card or module plan changes |

## External sources

Use official Lean, Mathlib, or repository documentation only as navigation when local evidence is
insufficient. Documentation for another revision cannot establish availability in the target checkout.
If network search is used, link the exact primary source and label any inference.
