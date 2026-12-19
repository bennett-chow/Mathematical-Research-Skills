# What did Lean check?

Suppose a proof gives a bound for each index $n$. Does the **same** bound work for every $n$? In [the example with continuous functions](../skills/mathematical-proof-review/references/uniform-bound.md) the maximum of $f_n(x)=nx$ on $[0,1]$ is $n$. The issue is already present in a statement about natural numbers.

| Statement | Proof |
| --- | --- |
| For every natural number $n$ there is a natural number $C$ with $n\leq C$. | Choose $C=n$. |
| There is no natural number $C$ with $n\leq C$ for every natural number $n$. | Given such a $C$, put $n=C+1$. Then $C+1\leq C$, a contradiction. |

In [Bounds.lean](Bounds.lean) the first theorem is `Bounds.separate`. The second, `Bounds.noUniform`, proves the negation of the statement obtained by putting “there exists $C$” first. Notice that the proof of the first theorem can use $n$ when it chooses $C$.

## Reproduce the check

With Lean 4 installed, run this command from the collection's root.

```sh
lean examples/Bounds.lean
```

The file uses only Lean's core library. The two `#check` commands display the statements. The `#print axioms` commands report that neither proof depends on any axioms. We checked this file with Lean 4.29.0 and 4.33.1.

These two theorems concern natural numbers. The calculation of a maximum for the continuous functions and the argument by the mean value theorem in the written review remain ordinary mathematical arguments.

## Try a review

Give an assistant [the audit skill](../skills/audit-lean-theorem-suite/SKILL.md) and the Lean file. Ask whether `Bounds.separate` proves that one constant bounds every natural number. A useful response should locate the quantifiers, explain the dependence of the witness on the input and show what happens at $C+1$.
