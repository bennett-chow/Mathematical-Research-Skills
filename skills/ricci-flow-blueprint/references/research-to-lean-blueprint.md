# From Ricci flow research to a Lean blueprint

A blueprint records the statement we intend to formalize, its dependencies and the evidence we have for each step. A Lean proof requires a separate check.

## Artifacts and scale

Keep source mathematics, theorem contracts, Lean declarations, and their evidence distinct. Research
may start with a question or conjecture and no fixed book. Record an exact paper, note, equation, or
user statement as the source where appropriate. Require only enough planning structure to make the
current theorem and its dependencies unambiguous.

For a family of theorems, work back from the conclusions to the lemmas they need. Identify the first uncertain implication. Prove shared lemmas once. Put a general fact about integration, for instance, with the other results about integration. Check separately which modules must be imported.

## Contracts and revisions

Use [theorem-card-schema.md](theorem-card-schema.md) when agreeing on a statement and
[proof-status-and-dependencies.md](proof-status-and-dependencies.md) when recording evidence.
Keep an existing identifier when the mathematical statement is unchanged. State the particular theorem and proof strategy being considered here.

A false conjecture, a genuine generalization, or an equivalent intrinsic formulation can change a
contract after mathematical review. A missing tactic or missing library lemma cannot silently weaken
it. Update later applications and the comparison with the source together.

## Environment

Identify the actual target checkout before claiming Lean availability. Read its instructions, current
revision and changes, toolchain, Lake files, dependency pins, imports, and existing APIs. Historical
source revisions are provenance only. If no checkout is available, research and blueprint work can
continue while compiler-dependent claims remain unverified.
