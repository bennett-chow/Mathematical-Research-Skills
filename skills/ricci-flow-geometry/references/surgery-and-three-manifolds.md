# Three-manifold topology and surgery

## Which category are we working in?

At every step record whether objects and maps are topological, piecewise-linear, smooth, or Riemannian.
A homeomorphism is not a diffeomorphism, an isotopy is not merely a homotopy, and a same-carrier
smoothability theorem is stronger than existence of an unrelated smooth manifold. Name every bridge,
including Moise-type smoothing and forgetting smooth structure.

Keep dimension, boundary, compactness, connectedness, orientability, and nonemptiness separate. Track
locally flat, bicollared, two-sided, embedded, and separating hypotheses for spheres and surfaces.

## Coverings and fundamental groups

Specify basepoints and basepoint-change paths when using fundamental groups. A path-groupoid form can
avoid arbitrary basepoint choices, but the classical based theorem needs explicit selected objects and
transport. For covering spaces, distinguish deck transformations, quotient equivalence, universal-cover
existence, proper discontinuity, freeness, and orientation behavior.

Do not derive finiteness of a deck group solely from compactness of the quotient without the appropriate
properness/covering input. Treat potential orientation-reversing quotient actions explicitly.

## Cutting, capping, and reconstruction

Represent each surgery event with:

- an embedded two-sphere and collar or bicollar data;
- the cut manifold and its boundary components;
- capping maps and orientation compatibility;
- the retained/discarded components;
- a theorem describing reversal by connected sum or deletion of standard summands.

Avoid reasoning only on diffeomorphism classes when later proofs need actual maps. Make associativity,
commutativity, unit summands, component permutations, and orientation choices explicit enough to assemble
a finite history.

## Ends and separation

Define ends through complements of compact sets or a proved equivalent formalism. State the compact
separator and which unbounded components it creates. When taking limits of paths or geodesics escaping
different ends, retain basepoint control and show both halves escape every compact set.

## Finite-extinction applications

Keep distinct:

1. finite extinction of the analytic history;
2. topological reconstruction from cut-and-cap data;
3. classification of the simply connected reconstructed summands;
4. the smooth sphere conclusion;
5. the topological conclusion after forgetting or smoothing.

No earlier analytic theorem should import the final classification through a convenient downstream
wrapper. Audit both the mathematical DAG and module imports for this circularity.

## Geometric-decomposition applications

The general endpoint also needs the actual prime factors, essential torus cuts, complete
model metrics on whole interiors and reconstruction maps. Read
[long-time-flow-and-geometric-decomposition.md](long-time-flow-and-geometric-decomposition.md) for the additional
long-time and topology checks. Preserve the inherited finite-extinction route at its own scope.
