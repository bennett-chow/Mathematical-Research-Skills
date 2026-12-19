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

## Stability checks

- Prefer qualified names when ambiguity is likely, without needlessly hardcoding internal namespaces.
- Use narrow simp sets for domain-specific normalization.
- Avoid proof terms that depend on generated theorem names or accidental import order.
- Re-test after removing each exploratory import or annotation.
- Re-run the exact source after the final contents are fixed; a scratch example alone does not verify the
  production declaration.
