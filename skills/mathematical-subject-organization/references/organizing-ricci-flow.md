# Four editorial choices in Ricci flow

## Two examples with different jobs

A student sees “Two times, one volume” near the beginning of Ricci flow. Why expect volume to be monotone in the first place? The title makes more sense after the student has seen how the factors of a product evolve.

In [Product solutions](https://ricciflow.org/threetheorems/riemannian-geometry/ricci-flow/products.html#calculation), take two closed surfaces of constant Gaussian curvature $+1$ and $-1$. Under unnormalized Ricci flow the area factors are $1-2t$ and $1+2t$ for $-1/2<t<1/2$. Multiplying gives

$$
V(t)/V(0)=(1-2t)(1+2t)=1-4t^2.
$$

Now the reader can predict what will happen in the [figure comparing opposite times](https://ricciflow.org/threetheorems/riemannian-geometry/ricci-flow/products.html#equal-volumes). Keep the example and its figure here. It needs no top-level heading.

The [Berger sphere](https://ricciflow.org/threetheorems/hamilton/#why-berger) earns an early place in Hamilton’s three-manifold theorem. Symmetry reduces the flow to ordinary differential equations. A student can watch the metric shrink and separately follow [how its shape changes](https://ricciflow.org/threetheorems/hamilton/#berger-example). When the general proof turns to pinching, the reader already knows what the estimate should detect. Keep this example visible and link the longer curvature calculation.

Try removing each example from the introduction. Which later idea becomes harder to understand?

## A heading that exposed a missing reading

“Definition and examples” once opened a calculation for Einstein metrics. The calculation was useful, but where could someone learn the definition? A better arrangement gives three distinct answers.

- [Basic theory](https://ricciflow.org/threetheorems/riemannian-geometry/ricci-flow/) gives the equation and a family of solutions.
- [Definition and examples](https://ricciflow.org/threetheorems/riemannian-geometry/ricci-flow/basic/definition-and-examples.html) starts with the initial value problem and brings several kinds of solutions together.
- [Einstein metrics](https://ricciflow.org/threetheorems/riemannian-geometry/ricci-flow/basic/definition-and-examples.html#einstein) still opens directly at the example.

Here the heading needed a broader reading. Elsewhere a more specific label may be the entire repair.

## Two entries on one page

Students look up [evolution of the Ricci tensor](https://ricciflow.org/threetheorems/riemannian-geometry/ricci-flow/basic/ricci-and-scalar.html#ricci-evolution) and [evolution of scalar curvature](https://ricciflow.org/threetheorems/riemannian-geometry/ricci-flow/basic/ricci-and-scalar.html#scalar-evolution) independently. Keep the related derivations together and give each its own address in the [directory](https://ricciflow.org/sitemap/#flow-evolution).

## A guide that has done its job

Once the directory introduced the subject and offered an intelligible reading order, a parallel subject guide asked the reader to reconcile two outlines. Move each unique explanation to its mathematical home, keep the old destinations working and use the directory as the guide. Retain the Basic theory overview, which actually teaches the mathematics.

For a test in another subject, ask what a student would lose if the extra guide disappeared. If it explains how to reach a theorem with different prerequisites, preserve that choice.

## Mathematical sources

- Bennett Chow, Peng Lu and Lei Ni, *Hamilton’s Ricci Flow*, Exercises 1.68 and 2.5, on Ricci curvature of a product and the common time interval. Source files `chapter1.tex` (equation `Rc of a product elem formula`) and `chapter2.tex` (exercise `prodd solutt`). The [product calculation](https://ricciflow.org/threetheorems/riemannian-geometry/ricci-flow/products.html#calculation) specializes this to the two surfaces.
- Bennett Chow and Dan Knopf, *The Ricci Flow: An Introduction*, Chapter 1, `chapter1.tex`, equation `MetricInMilnorFrame` and the diagonal curvature lemma that follows. See the [reduction for the Berger sphere](https://ricciflow.org/threetheorems/hamilton/berger-sphere.html#berger-symmetry).
