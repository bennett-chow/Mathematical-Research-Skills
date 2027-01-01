---
name: ricci-flow-research
description: "Develop or test an argument about Ricci flow. Use for conjectures, examples, literature comparisons, proof strategies and preparation of a research note."
---

# Research on Ricci flow

Start with the flow equation, the geometric setting and the question. Which metric gives the norm, ball and volume at each time? Which constants may depend on the solution? Say whether the desired result is local or global and what happens at the initial time.

## Decide what needs proof

Distinguish the stated hypotheses, established results, provisional claims and numerical observations. Give precise theorem or equation numbers and editions for the sources you use. Compare conventions before combining formulas. For a priority question, report the limits of the search and any uncertain attribution.

Read [how to check an argument](references/mathematical-proof-review.md) when assessing a proof or a proposed extension. Test the most doubtful assertion first. Try a stationary flat solution, a round shrinking sphere, a product, a rescaling or a limiting case as appropriate. Compute the example in the same conventions. If the proposed argument fails, identify exactly which implication fails and test the statement independently.

When differentiating an integral, check whether the domain, integrand or measure changes. If a constant function solves the equation, test the proposed conservation law on it. See [heat on a shrinking sphere](references/mathematical-proof-review.md#which-heat-integral-stays-constant).

When replacing a distance by a smooth function at a spatial maximum, compare the full expressions after applying the cutoff and multiplying by any other factors. Does the replacement touch the quantity being maximized from below? See [the two arcs of a circle](references/mathematical-proof-review.md#which-function-inherits-the-maximum).

To test a claim of radial symmetry, compare two points at the same distance from the center. Do the equation and the data determine the same solution in both directions? See [an equation along rays](references/mathematical-proof-review.md#does-the-equation-force-radial-symmetry).

When a proof identifies every possible limit, suppose a subsequence stays away from that limit. Can you still extract a convergent subsequence in the required topology? See [a sequence of flat tori](references/mathematical-proof-review.md#does-a-unique-subsequential-limit-imply-convergence).

Before using a divergent metric coefficient to rule out convergence, [write down the allowed comparison maps](references/mathematical-proof-review.md#which-maps-compare-the-metrics). Which way do they go? Can the maps vary with the index? If so, test a quantity preserved by the allowed pullbacks.

## Explain what survives

Give the strongest claim justified by the argument. Mark any new assumption or unresolved step. Name the function attaining an extremum, the quantity being bounded and the set on which the bound holds. Display the computation that fixes the sign or gives the constant. When an argument changes, recheck the conclusions that used it.

Practice generous attribution when passing a proof to Lean. Identify the mathematical authors and earlier formalizations separately. Say what each supplied and cite the original sources, marking uncertain credit for confirmation.

For a [proof intended for formalization](references/formalization-ready-proofs.md), supply the definitions, precise witnesses, hypotheses and external inputs. A missing Lean lemma may call for more library work. A counterexample calls for a fresh look at the mathematical claim.

When editing TeX, follow the [integration checklist](references/latex-integration.md). From this skill folder, the optional [fragment checker](scripts/check_tex_fragment.py) runs with `python3 scripts/check_tex_fragment.py FRAGMENT --target BOOK`. It checks a few common mistakes. For an error near a row break, [check the number of backslashes](references/latex-integration.md#is-the-bracket-part-of-a-line-break). Compile the actual document to check typesetting and cross-references.
