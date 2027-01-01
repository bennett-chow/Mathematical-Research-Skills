# Writing a reading in GAT Stacks

Use the site's shared typography, spacing, colors, theorem boxes, navigation and disclosure controls. Use consistent notation across related readings. When a subject or source has a different convention, explain the translation at the first point where it matters. Apply these conventions to the material under discussion and preserve agreed exceptions.

## What the reader sees

- **Definitions.** Give the object and its defining condition together. Label the definition and give it a permanent link.
- **Theorems.** Box the title, full hypotheses and conclusion together. Give the statement its own permanent link. Keep commentary outside the box.
- **Proofs.** Show the decisive idea or calculation even with details closed. Put the full proof in a separate expandable section with its own link. A reader following that link should see the proof open at the intended step.
- **Figures.** Say what to compare and what the comparison explains. Give the derivation beside the figure or link directly to it. Identify numerical illustrations and say which conclusions require proof.
- **Sources and research.** Credit the original argument and subsequent contributions. Cite a precise theorem, section or equation and link to an accessible original source where available. Name the authors of a proposal, state its status and identify conclusions that depend on an unresolved step.

## What has been formalized?

Use the following order in the subject reading and in the central Lean guide. Keep the same scope, credits and link labels in both. Use **Complete Lean formalization** only for the exact theorem covered by the formal proof. State the theorem or link directly to its full statement.

> **Complete Lean formalization**\
> Names of the formalization authors\
> GitHub repository · Paper · Theorem in Lean · Proof guide · Verify locally

For part of an argument, use the following form at the inference it supports.

> **Selected results formalized in Lean**\
> Names of the contributors\
> One sentence stating what is assumed, what follows and what the written proof still supplies.\
> GitHub repository · Paper · Results in Lean · Proof guide · Verify locally

Replace the sample text and link only the resources that exist. Keep their relative order. For one calculation, name the calculation in the link. Distinguish a formal statement alone from a proved result.

Give separate credit for the mathematical proof, its formalization and supporting code. Identify reused work with its authors and original source.

Check the credits and source headers at the linked revision. For an import or a repeated byline, trace the work to the original development branch. Check whether a template supplied the name. Compare the history with project notes and contributors’ accounts. A repository owner, a person who pushed a commit or a name repeated in hundreds of files cannot alone establish authorship. If the evidence conflicts, flag the disputed role and seek confirmation before assigning it. Preserve distinct proof routes, versions, declaration names, downloads and verification records. A working link establishes only that the destination is reachable.

Suppose a proof of strict convexity on the plane links to a calculation of a Hessian determinant. Would a determinant of 1 suffice? The Hessians of $(x^2+y^2)/2$ and $-(x^2+y^2)/2$ are $I$ and $-I$. Both have determinant 1, yet the second function is strictly concave. A precise caption for the first calculation would read “Given the entries of the Hessian, Lean computes its determinant. The written proof derives the entries and uses the positive first diagonal entry together with the determinant to prove positive definiteness.”

Read the entry with all details closed. Can a reader tell who proved what and what remains to be shown? Follow one link to the exact result, then return to the line that uses it.

## Generous attribution in GAT Stacks

We value the work that makes a proof possible, even several steps back. Say who supplied the idea, who proved the mathematical result, who formalized it and whose code was reused or adapted. Name the person and the contribution together. A short sentence beside the result can lead to fuller project credits and [Acknowledgments and Contributors](https://ricciflow.org/acknowledgments/).

For example, the [harmonic maps development](https://github.com/bennett-chow/GAT-Stacks-Lean/blob/main/projects/HarmonicMaps/HarmonicMaps/MeasureTheory/CriticalImage.lean) adapts the partition and exhaustion argument from Sébastien Gouëzel’s Mathlib proof. The estimate in arbitrary codimension is a separate contribution. Give credit for the parts actually used.

Follow an adaptation through intermediate libraries to the source. Check the cited revision and its acknowledgments. Thank library communities and link to their contributor records. Name individual authors of identifiable work. Preserve notices and licenses. Respect requests for privacy. Welcome corrections and carry a confirmed correction through the reading, central guide, project and acknowledgments. Preserve the historical record.
