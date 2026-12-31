---
name: mathematical-proof-review
description: "Check a proposed mathematical argument in ordinary prose. Distinguish a false claim from a gap, an omitted explanation or an unverified citation, and suggest a precise repair."
---

# Reading a proof

Write the conclusion with its exact quantifiers. List the hypotheses actually available where the difficult step occurs. Keep the original statement in view throughout the review. For review alone, leave the author's files unchanged.

## Try the statement first

Test a boundary value, a constant example or the simplest model to which the statement applies. Track which parameters a constant may depend on. If a witness is promised, ask which equation ties it to the data. For an independent check, work through the central inference before looking at a proposed solution.

## Read the inference in both directions

1. Starting from the hypotheses, write the strongest conclusion justified by the calculation.
2. Starting from the next line, write the exact assertion it needs. Compare the two, including domains, signs, regularity and exceptional cases.
3. If an estimate suffices for a sign, check separately whether the proof later asserts equality or characterizes the equality case. Test a strict inequality before drawing either conclusion.
4. If a lemma bridges the two, state the part used. Identify the source and version and check the hypotheses here. Mark an unavailable passage as unverified.
5. If a step fails, try to disprove the conclusion independently. See [a bound that depends on the index](references/uniform-bound.md).

When compactness is used to bound a family, check whether the same neighborhood and bound work for every member. Try [a family bounded at each point](references/uniform-bound.md#does-a-bound-at-each-point-suffice).

When a proof uses a rounded value as a bound, write the interval justified by the calculation. Which endpoint does the next inequality need? For a lower bound on a difference, subtract an upper bound for the second term from a lower bound for the first. Try [two differences with the same rounded inputs](references/rounded-difference.md).

When the proof claims a supremum tends to zero, let the point or pair being tested depend on the index. Does the estimate still tend to zero? See [a Hölder seminorm on an interval](references/holder-seminorm.md). If the next line also [varies the exponent](references/holder-seminorm.md#can-the-exponent-vary-with-the-index), substitute it into the bound before taking the limit.

If a proof changes the measure in an average, identify the measure under which the error is small. Test the set where the error is largest. Check [which weight goes in the denominator](references/changing-weights.md) and [what happens where it vanishes](references/changing-weights.md#what-if-a-weight-is-zero).

## Report the first consequential issue

When a new proof is proposed for a known theorem, give the source or argument that already establishes the theorem. Identify any additional claim made by the proposal. If you find a counterexample, say exactly which claim it refutes and which later uses can still rely on the theorem. Try [a unique zero that Newton’s method misses](references/newton-iteration.md).

Quote or locate the step. Say what follows, what is missing and how the difference affects later conclusions. Supply the calculation for a valid compressed step. Give a counterexample for a false assertion when available. For a gap, name the missing lemma or propose a repair with its assumptions visible. Label any weaker conclusion explicitly.

Check a proposed repair against the original examples and every affected use in scope. Credit the source of a correction. Preserve uncertain attribution and unresolved questions. A review that found no issue should say which steps and external inputs were actually checked.
