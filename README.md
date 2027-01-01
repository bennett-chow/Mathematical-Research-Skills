# Mathematical Research Skills

Where would a graduate student working alone put down the pencil and ask, *“Why does that follow?”* That is where we try to add the explanation.

A skill here is a short set of instructions for a mathematical task, with examples or checklists where they help. We developed this collection while writing about differential geometry and formalizing proofs in Lean. You can read it as a handbook or use individual folders with an AI assistant.

[Read the guide](USAGE.md) · [Download all current skills](https://github.com/bennett-chow/Mathematical-Research-Skills/archive/refs/heads/main.zip) · [Writing kit (v1.1.1)](https://github.com/bennett-chow/Mathematical-Research-Skills/releases/download/v1.1.1/DG-Stacks-Writing-Kit.zip) · [Individual skills (v1.1.1)](https://github.com/bennett-chow/Mathematical-Research-Skills/releases/tag/v1.1.1)

**Writing for The Geometry, Analysis, and Topology Stacks Project (GAT Stacks)?** Start with the [collaborator’s guide](WRITING.md). Compare [a proof before and after revision](skills/mathematical-exposition/references/maximum-principle.md) or [four decisions about organizing Ricci flow](skills/mathematical-subject-organization/references/organizing-ricci-flow.md). The writing kit includes the guides to subject organization, exposition and proof review.

We are especially grateful to our teammate **Ziyang Qin** for the early Lean skills on which we have built. We have substantially revised and extended them. The editors of this edition take responsibility for the changes and any mistakes. [Acknowledgments and history](CREDITS.md)

## Choose a question

| What do you want to do? | Start here |
| --- | --- |
| Decide what belongs in the overview, in what order and at what depth | [Organizing a mathematical subject](skills/mathematical-subject-organization/SKILL.md) |
| Explain the calculation a reader is likely to miss | [Writing mathematics](skills/mathematical-exposition/SKILL.md) |
| Check whether a proposed proof works | [Reading a proof](skills/mathematical-proof-review/SKILL.md) |
| Test a conjecture against model solutions | [Ricci flow research](skills/ricci-flow-research/SKILL.md) |
| Reconcile signs, scales or geometric hypotheses | [Geometric conventions](skills/ricci-flow-geometry/SKILL.md) |
| Translate a statement into a plan for formalization | [From mathematics to Lean](skills/ricci-flow-blueprint/SKILL.md) |
| Find a lemma in the version of Mathlib you use | [Finding declarations](skills/ricci-flow-lean-recon/SKILL.md) |
| Organize proofs that share common lemmas | [Proving related theorems](skills/prove-theorem-suite/SKILL.md) |
| Formalize a geometric estimate | [Proving a geometric result](skills/ricci-flow-lean-proving/SKILL.md) |
| Fix a failing proof while preserving the statement | [Repairing a Lean proof](skills/ricci-flow-lean-repair/SKILL.md) |
| Look for hidden assumptions or unconstrained witnesses | [Auditing Lean theorems](skills/audit-lean-theorem-suite/SKILL.md) |
| Compare a geometric argument with the theorem Lean checked | [Checking geometry in Lean](skills/ricci-flow-lean-audit/SKILL.md) |

## One question, three ways to study it

If each function in a sequence is bounded, must one bound work for the whole sequence? [Read a short argument](skills/mathematical-proof-review/references/uniform-bound.md), try to find the mistake and compare your diagnosis with [two statements in Lean](examples/README.md). Both Lean proofs fit on [one page](examples/Bounds.lean).

## Download and use

[Download the full collection](https://github.com/bennett-chow/Mathematical-Research-Skills/archive/refs/heads/main.zip) or choose **Code → Download ZIP** on GitHub. Unzip it and open `WRITING.md` or any `SKILL.md` in a Markdown reader. For a stable reference, use the file at the specific commit you consulted.

To use one skill with an assistant, keep the entire named folder together. Read the instructions and references first. Supply the folder to an assistant that accepts skill folders, or provide the instructions and relevant references in an ordinary conversation. If you already have a skill with the same name, compare the versions before replacing anything. [Using the collection](USAGE.md) includes sample requests and instructions for making individual downloads.

## Reuse and corrections

The [MIT License](LICENSE) covers the guides, skills, examples and tools. The main branch changes as we learn from readers. For reproducible work use a [numbered release](https://github.com/bennett-chow/Mathematical-Research-Skills/releases).

We welcome [a correction or a clearer proof](CONTRIBUTING.md). Please say where you paused and what helped you get past that step. See the [revision history](CHANGELOG.md) and [distribution notice](NOTICE.md).
