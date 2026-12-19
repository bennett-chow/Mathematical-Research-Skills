# Which parts have been checked?

A reader may need answers to several different questions about the same theorem. Use the terminology of the project and record evidence for each relevant claim.

| Question | Evidence |
| --- | --- |
| Which version are we using? | Exact source passage, revision and conventions. |
| Does the written proof work? | Argument checked step by step, including named external inputs and any gaps. |
| Has the formal statement been agreed on? | The proposed type and comparison with the intended statement. |
| Did Lean accept the type? | The declaration Lean read in the chosen checkout. |
| Is there a proof? | Proof body, compiler result and a check for unfinished steps. |
| What does it assume? | Dependencies and transitive axiom list, including results supplied as hypotheses. |
| How much of the claim is covered? | The list of requested theorems, variants and applications compared with the results obtained. |
| What was built? | Command, target, toolchain, revision and result. |
| Does the final theorem agree with the source? | A comparison of the actual parameters, assumptions, conclusion and conventions after the last change. |

For example, Lean may accept a file that uses `sorry`. The occurrence of `sorryAx` in the dependencies records a missing proof. Apply the project's stated policy to foundational axioms such as `Classical.choice`, `propext` and `Quot.sound`.

## How does a change affect later results?

Separate the following three questions.

1. Which proofs use the mathematical result?
2. Which declarations use its objects or maps to state their own conclusions?
3. Which modules import this file?

An import may be needed only for notation. Conversely, two proposed lemmas can rely on each other mathematically even if their files compile with unfinished proofs. Check logical circularity directly.

When a statement changes, follow each affected use and repeat the relevant checks. A change to the written theorem can invalidate a claim of agreement even when the Lean code is unchanged.
