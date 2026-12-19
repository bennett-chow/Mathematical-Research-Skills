# What does an existence theorem give us?

A witness for $\exists x,\ P(x)$ is a particular $x$ satisfying $P$. If the intended theorem singles out a construction, look for the equation that relates the witness to the original data.

## Which map is fixed?

Let $i:A\to X$ and $j:A\to Y$ be **given** maps. Suppose the theorem asks for a bijection $e:X\to Y$ with $e\circ i=j$.

What if a formal statement lets the proof choose $j$ along with $e$? For any bijection $e$, take $j=e\circ i$. The equation now holds by definition. It tells us nothing about the prescribed map $j$.

Take $A=X=Y=\{0,1\}$, let $i$ be the identity and let $j$ be constant. Then $e\circ i=e$ cannot be constant for a bijection $e$. The weakened assertion holds, while the intended one fails in this example.

Check where Lean introduces $i$ and $j$ and which maps occur in the final equation. An equation established inside the proof is useful in a later theorem only if one can recover it from the stated conclusion and available definitions.

## What else can go wrong?

- Try a zero function, a constant sequence, an empty set or an identity map. Does the result become automatic because a needed condition disappeared?
- Read the quantifiers out loud. Does each point have a neighborhood, or does one neighborhood have to work for every point?
- Expand the hypotheses of an existence claim. Does one input already contain the object we were meant to construct?
- If an assumption goes unused, inspect the definitions outside their usual domain. For instance, the expression for division may be defined at zero even though an argument cancelling a factor requires it to be nonzero.
- Check that a later application can recover the required continuity, smoothness or inverse law from the public statement. Try writing that application using only the intended imports.

An unexpected witness is a reason to compare the two statements. If the original assertion genuinely allows it, a simple witness may be the best proof.
