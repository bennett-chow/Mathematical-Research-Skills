# Evidence for a Lean proof

Record the source revision, local changes, Lean toolchain and dependency versions. Apply the checks required for the requested review to the same version of the source. For a review of a statement alone, identify the checks that remain outside the assignment.

| Question | Evidence to examine |
| --- | --- |
| Which results did the author claim? | The list of theorems and applications, including special cases. |
| What does Lean say? | The fully qualified names, definitions and elaborated types, including implicit assumptions. |
| Do the statements agree? | A [comparison](research-lean-correspondence.md) of the source, conventions, hypotheses and conclusions. |
| Could the theorem hold for an unintended reason? | A constant or unrelated witness, an empty domain, an impossible premise, or a hypothesis that supplies the conclusion. |
| Does the next proof get the information it needs? | A short application that uses the [public declarations](public-api-review.md) alone. |
| Which mathematical inputs are assumed? | The proof bodies and the chain of results they use. Record each unfinished step and each result taken as an input. |
| Which axioms occur? | Fresh `#print axioms` output for the main results and their essential supporting lemmas. |
| Do the files build? | Commands and results for the changed files, the files that use them and the project's required build targets. |
| What did the linters find? | The project's source and declaration checks, run without hiding diagnostics. |
| Does an earlier correction still work? | Repeat the example that exposed the defect after the final change. |

## Read the evidence in context

If a theorem takes a derivative estimate as a hypothesis, a successful proof verifies the implication under that hypothesis. To claim the estimate as well, locate its proof and verify that the setting and constants agree.

Look for placeholders such as `sorry`, unapproved axioms, suppressed diagnostics and unregistered modules. Search helps locate a problem. The axiom list records dependencies through intermediate theorems that a search of the current file may miss. Distinguish axioms accepted by the project from missing arguments such as those represented by `sorryAx`.

A linter can reveal an unused hypothesis. Determine whether the statement is more general than expected, whether the hypothesis is implicit elsewhere, or whether Lean assigns a value to an expression outside its usual mathematical domain. Explain the cause before proposing a change.

Report separately what is proved, what still depends on assumptions and which checks could not run. Attribute pre-existing build failures accurately. If the project requires a completely silent build, a diagnostic prevents acceptance under that rule even when the mathematical proof is sound.
