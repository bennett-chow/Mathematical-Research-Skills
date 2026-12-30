# Long-time flow and geometric decomposition

When a proof uses long-time Ricci flow to describe a three-manifold, identify the flow, the estimates it satisfies and the topological conclusion they support. Use the checks relevant to that conclusion.

## Controlled history

For a flow with surgery, record the order in which the parameters are chosen and which can depend on the final time. How many surgeries can occur on a bounded time interval? Which regions survive? Check the time intervals for the canonical neighborhood and noncollapsing estimates on this same flow.

A construction on every finite interval may choose different parameters or perform different surgeries on earlier intervals. To obtain one flow for all time by restriction and extension, check that the flows agree on overlaps and that the required bounds persist.

## Thick regions and hyperbolic pieces

Specify the rescaling, curvature and volume scales, domains of convergence and embedding maps. Does the argument give convergence along a sequence of times, persistence of the embedded regions between those times, or estimates for every sufficiently late time?

For each proposed hyperbolic piece, check completeness on the entire interior, finite volume and the stated cusp and boundary conditions. What extends the local description to the whole piece? Identify the attaching maps and check separately whether the boundary tori are incompressible in the ambient manifold.

## Thin regions and collapse

State the curvature, volume, scale, boundary and compactness hypotheses of the result being applied. Near a boundary, specify whether the distance allows paths to leave the retained region. Check that the estimate covers the entire ball it uses.

### At which radius does the volume ratio tend to zero?

Start with a Euclidean box of side lengths $4,4,\varepsilon$, where $0<\varepsilon\le 1$. Identify each pair of opposite faces by translation to form the flat three-torus $M_\varepsilon$. At the image $p$ of the origin, compare the volume of the open ball $B(p,r)$ with that of a Euclidean ball of the same radius. Write

$$
Q_\varepsilon(r)=\frac{\operatorname{Vol}(B(p,r))}{4\pi r^3/3}.
$$

As $\varepsilon$ tends to zero, $Q_\varepsilon(1)$ tends to zero, while $Q_\varepsilon(\varepsilon/4)=1$ for every $\varepsilon$.

**Compute the two volumes.** Represent each point by $(x,y,z)$ with $x,y\in[-2,2)$ and $z\in[-\varepsilon/2,\varepsilon/2)$. These choices minimize the absolute value of each coordinate modulo its period. The distance to $p$ is $\sqrt{x^2+y^2+z^2}$. Indeed, a path from $p$ lifts without changing length to a path from the origin to a representative of the point, and the straight segment to a nearest representative realizes the shortest length.

For $0<r\le1$, the two long directions leave room for the entire disk $x^2+y^2<r^2-z^2$ whenever $|z|<r$. In the short direction we count just one period. With $a=\min(r,\varepsilon/2)$, integration by slices gives

$$
\operatorname{Vol}(B(p,r))
=\int_{-a}^a \pi(r^2-z^2)\,dz
=2\pi a\left(r^2-\frac{a^2}{3}\right).
$$

At $r=1$ we have $a=\varepsilon/2$, so the volume is $\pi\varepsilon(1-\varepsilon^2/12)$. At $r=\varepsilon/4$ we have $a=r$, giving $4\pi r^3/3$. Dividing by the corresponding Euclidean volumes gives

$$
Q_\varepsilon(1)=\frac{3\varepsilon}{4}\left(1-\frac{\varepsilon^2}{12}\right),\qquad
Q_\varepsilon(\varepsilon/4)=1.
$$

Each flat metric has $\operatorname{Ric}=0$, so keeping it fixed solves $\partial_t g=-2\operatorname{Ric}$. Here $\varepsilon$ indexes different flows. A positive lower bound for the ratio at the shrinking radius gives no uniform positive lower bound at radius one.

### From local models to a region

Identify the points, fibers and scales in each model. Check that the parameters can be chosen simultaneously. To classify a whole region, give the covering, check the descriptions on overlaps and identify the results that allow the pieces to be glued with the prescribed boundary data.

## Topological assembly

Distinguish cutting along spheres and capping from cutting along tori. Check embeddedness, two-sidedness, essentiality, incompressibility, orientation and boundary conditions wherever required. If a minimal disk argument fixes the boundary or confines the disks to a compact set, retain those hypotheses.

Give the pieces and the maps that reconstruct the oriented manifold. Identify the Thurston geometry on each interior and check completeness there. Check uniqueness of the Jaco–Shalen–Johannson (JSJ) decomposition when the conclusion or a later application requires it.

## Acceptance

Compare the final statement with the source. If an argument assumes a flow with the required estimates, locate the construction that supplies them for every allowed initial metric. In Lean, inspect any structure passed to the theorem. Which fields already assume one of the desired estimates? Report what remains conditional if a construction is missing or a proof is unfinished.

If the argument uses finite extinction, specify which initial manifolds it covers and what remains to be shown for flows that continue for all time.
