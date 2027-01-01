---
name: ricci-flow-lean-recon
description: "Locate Lean or Mathlib declarations, imports and typeclass assumptions for a geometric proof in a particular checkout. Use before starting a proof or proposing a missing library lemma."
---

# Finding the right declaration

Identify the project revision, local changes, Lean toolchain, pinned dependencies and existing imports. Preserve that environment. If the checkout is unavailable, describe what to search for and leave availability unverified.

Write the type you need in ordinary mathematics. Include the domain, assumptions, regularity, map laws and returned witnesses. Search by mathematical operation, type and related names. Use [the search guide](references/lean-api-search.md) for precise probes.

Check promising candidates in the selected environment. Use `#check` in a temporary file with the intended imports. A text search can miss a [lemma generated from a structure attribute](references/lean-api-search.md#does-the-first-entry-determine-the-pair). Inspect definitions and typeclasses when notation hides a convention. Try a small example that applies the declaration to the desired goal. Check its axioms if the result will be used as a proved dependency.

Before recommending a new import, [repeat the check without it](references/lean-api-search.md#did-the-import-make-the-declaration-available) in a temporary copy. The project’s existing imports may already supply the declaration.

If a lemma asks for more than the application supplies, check whether it also proves more than you need. Search for the [part of the conclusion you use](references/lean-api-search.md#which-list-must-we-recover) before adding a hypothesis. For an equivalence, say which direction the library lemma proves.

When two candidate lemmas look alike, check which arguments have already been supplied. Compare [equality on one list with equality on all lists](references/lean-api-search.md#do-the-samples-determine-the-function).

If a lemma requires an inequality, check where the application needs it. A proof about all sufficiently large indices may supply the inequality only after a threshold. [Two cancellation lemmas](references/lean-api-search.md#when-does-the-application-supply-the-hypothesis) illustrate how to test the actual use.

For each useful candidate, give the fully qualified name, defining module, practical import, actual type and tested revision. Say whether it works as written, needs a short specialization, proves only part of the claim or differs in an essential way. If the search comes up empty, say where you looked and which exact lemma is still needed. Leave project sources unchanged during a search.

## Generous attribution

Follow a useful declaration through re-exports and ports to its defining module and original development. Record whose work it is, the revision and the exact step it can supply. Distinguish finding a candidate from using it. Include these details in the search report.

Thank library communities and name contributors whose specific work you used. Preserve notices and licenses. A repository owner, copied header or commit alone cannot establish authorship. Check the original sources and flag uncertain roles for confirmation.
