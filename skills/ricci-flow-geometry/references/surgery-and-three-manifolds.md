# Three-manifold topology and surgery

## Which category are we working in?

At every step record whether objects and maps are topological, piecewise-linear, smooth, or Riemannian.
For a diffeomorphism, check smoothness of the map and its inverse. For an isotopy of embeddings, check that each intermediate map is an embedding. When smoothing a topological manifold, specify how the smooth manifold is identified with the given one. State where you use a smoothing theorem such as Moise’s or forget the smooth structure.

Keep dimension, boundary, compactness, connectedness, orientability, and nonemptiness separate. Track
locally flat, bicollared, two-sided, embedded, and separating hypotheses for spheres and surfaces.

## Coverings and fundamental groups

Specify basepoints and basepoint-change paths when using fundamental groups. A path-groupoid form can
avoid arbitrary basepoint choices, but the classical based theorem needs explicit selected objects and
transport. For covering spaces, distinguish deck transformations, quotient equivalence, universal-cover
existence, proper discontinuity, freeness, and orientation behavior.

Check separately whether the action preserves orientation.

### Does a compact quotient force a finite deck group?

Let $p:X\to B$ be a covering map with $X$ nonempty and connected. A **deck transformation** is a homeomorphism $h:X\to X$ with $p\circ h=p$. These maps form a group under composition. Even when $B$ is compact, the deck group can be infinite. If one fiber $p^{-1}(b)$ has $m\ge 1$ points, the group has at most $m$ elements.

**Why one fiber suffices.** Fix $x\in p^{-1}(b)$. Every deck transformation sends $x$ into that same fiber since $p(h(x))=p(x)=b$. Two deck transformations are lifts of the same map $p$. If they agree at $x$, connectedness of $X$ gives equality everywhere by [uniqueness of lifts](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=71) (Allen Hatcher, *Algebraic Topology*, Proposition 1.34). Thus $h\mapsto h(x)$ is injective. Connectedness matters. A discrete space of three points covering a single point has all $3!=6$ permutations as deck transformations.

**Which map is proper?** A covering map is **proper** if inverse images of compact sets are compact. Each fiber of a proper covering map is compact as the inverse image of a singleton. It is also discrete since each sheet over an evenly covered neighborhood isolates a single point of the fiber. The singletons cover the fiber, so compactness makes it finite.

**Two coverings of the same compact three-manifold.** Take $B=S^2\times S^1$, with $S^1$ the unit circle in the complex plane.

- For $p:S^2\times\mathbb R\to B$ given by $p(x,t)=(x,e^{2\pi i t})$, each integer translation $T_n(x,t)=(x,t+n)$ is a deck transformation. For any deck transformation $h$, the image of $(x,0)$ is $(x,n)$ for some integer $n$. Thus $h$ agrees with $T_n$ at one point and hence everywhere. The action is properly discontinuous. Given a compact set $K$, choose $A>0$ with $K\subset S^2\times[-A,A]$. Then $T_n(K)$ can meet $K$ only for $|n|\le 2A$. Yet $p$ is not proper since its fibers are infinite.
- For $q:B\to B$ given by $q(x,z)=(x,z^2)$, the fiber over $(x,1)$ consists of $(x,1)$ and $(x,-1)$. The identity and $(x,z)\mapsto(x,-z)$ are deck transformations, so the bound of two is attained. Here $q$ is proper because its domain is compact and its target is Hausdorff.

In both cases the covering property follows by taking a short open arc in the circle. Its inverse image in the second factor consists of disjoint intervals or arcs, each mapped homeomorphically onto the chosen arc. In each example the deck transformations act transitively on every fiber, so the fibers are the orbits. Since covering maps are open, the quotient is homeomorphic to $B$.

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
