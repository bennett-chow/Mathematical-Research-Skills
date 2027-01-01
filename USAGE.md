# Using Mathematical Research Skills

A skill is a small folder of instructions and examples for one task. Its starting point is `SKILL.md`. The opening lines between `---` markers identify the skill to software. The rest is a guide you can read yourself.

## Start with one question

Here is a test you can do in a few minutes with [the proof review skill](skills/mathematical-proof-review/SKILL.md).

> Each function in a sequence of continuous functions on the closed unit interval is bounded. Does one bound work for the entire sequence? Find the first step that needs justification and try a counterexample.

First decide whether the constant you obtained can depend on the index. Then compare your answer with [a worked review](skills/mathematical-proof-review/references/uniform-bound.md). If you use Lean, [the companion example](examples/README.md) isolates the two orders of quantifiers.

## Download the files

- [GAT Stacks writing kit (v1.1.2)](https://github.com/bennett-chow/Mathematical-Research-Skills/releases/download/v1.1.2/DG-Stacks-Writing-Kit.zip) contains the writing guide, three skills and their examples. Unzip it and open `WRITING.md`.
- [Latest collection](https://github.com/bennett-chow/Mathematical-Research-Skills/archive/refs/heads/main.zip) contains every current skill. Unzip it and open `README.md`. The [index](README.md) matches questions to folders.
- [Numbered downloads](https://github.com/bennett-chow/Mathematical-Research-Skills/releases) include individual skills. A numbered version is useful when several authors want to work from the same text.

The [first edition](https://github.com/bennett-chow/Mathematical-Research-Skills/releases/tag/v1.0.0) remains available for earlier citations. [Version 1.1.0](https://github.com/bennett-chow/Mathematical-Research-Skills/releases/tag/v1.1.0) added [subject organization](skills/mathematical-subject-organization/SKILL.md) to the writing kit. Version 1.1.1 added the GAT Stacks house style and guidance on generous attribution. [Version 1.1.2](https://github.com/bennett-chow/Mathematical-Research-Skills/releases/tag/v1.1.2) extends this guidance to Lean projects in any subject. For the Lean guides, download the full collection or the individual skills.

Prefer Git? Run the following commands in a folder where you keep projects.

```sh
git clone https://github.com/bennett-chow/Mathematical-Research-Skills.git
cd Mathematical-Research-Skills
```

## Use it with or without an assistant

**Reading on your own.** Choose a single passage. Read the questions in the relevant `SKILL.md`. Close the links and try to reproduce the decisive line. Open the accompanying references where you get stuck. The [writing guide](WRITING.md) is a good starting point for a chapter or lecture.

**In a conversation.** Attach the chosen skill and its relevant reference files, or paste the instructions and any example you want to use. Give the passage, the reader’s prerequisites and the kind of help you want. Share only material you are entitled to share.

> Read this as a graduate student who knows the divergence theorem. Where would you first put down your pencil? Write the missing boundary term and say why it vanishes. If the stated hypotheses do not justify that step, flag it. Leave the draft unchanged.

**In Codex.** To try one skill in a project, copy its *whole folder* from `skills/` into `.agents/skills/` at the root of that project. For example, the resulting file should be `.agents/skills/mathematical-exposition/SKILL.md` with `references/` and `agents/` beside it. Keep your existing version if you have local edits and compare the two before replacing anything.

Here is a terminal example. Run it from the downloaded collection, with your own project folder in the first line.

```sh
project="../my-math-project"
if [ -d "$project" ] && [ ! -e "$project/.agents/skills/mathematical-exposition" ] && [ ! -L "$project/.agents/skills/mathematical-exposition" ]; then
  mkdir -p "$project/.agents/skills" &&
    cp -R skills/mathematical-exposition "$project/.agents/skills/"
else
  echo "Check the project folder and any existing copy before installing."
fi
```

Open that project in Codex. Type `$` and select the skill, or ask directly.

> Use `$mathematical-exposition` to revise the proof below. Keep my notation. State the result with its hypotheses, then show the exact step that gives the upper bound.

For a chapter review, supply the outline, the introduction and at least one supporting argument if available. Include link destinations or page numbers. Try this request.

> Use `$mathematical-subject-organization` to review these notes for someone who knows linear algebra. Which sections can a reader skip, and why? Follow one result from the overview into its proof. Recommend changes only where they would help. Leave the notes unchanged.

The organization skill can be used alone. For a revision that also needs work on the explanations, use it to settle the order and then use `$mathematical-exposition` on the passages where the reasoning is hard to follow.

If the skill is missing, check the folder structure, restart Codex and consult [OpenAI’s skill guide](https://developers.openai.com/codex/skills/). For another assistant, follow its instructions for skill folders or use the conversation method above.

## Check a formalization

Start with [a one-page Lean example](examples/Bounds.lean). It requires Lean 4 and uses only the core library. Run `lean examples/Bounds.lean` from the full collection. The [explanation](examples/README.md) states exactly what the two proofs check.

For your own theorem, supply the precise mathematical statement, source location, project revision and conventions. Say whether you want a plan, a proof, a diagnosis or a review.

> Use `$ricci-flow-blueprint` to compare the assumptions in the paper with this proposed Lean declaration. Which metric defines the norm and on which time interval does the estimate hold?

> Use `$audit-lean-theorem-suite` to check the final statements against these claims. Which assumptions does Lean take as inputs? Distinguish verified results from steps you could not check. Review only.

> Use `$prove-theorem-suite` to explain the credits for a lemma adapted from a port. Which step came from the original Lean proof? What changed in the port and what changed here? Give the original declaration and revision. Flag any uncertain attribution.

A skill cannot grant access, authorize publication or certify a proof. Check the mathematics and the sources independently.

## Update or cite a skill

For a fresh ZIP, follow the latest collection link above. In an unmodified clone, run `git pull --ff-only`. Compare the changed folders with any copies installed in your project. Update those copies separately. Keep your own modifications and avoid duplicate installations of the same skill.

For a citation, include the collection title, skill name, file and [release](https://github.com/bennett-chow/Mathematical-Research-Skills/releases) or exact commit. See the [acknowledgments](CREDITS.md) for the history of the work. Cite the original mathematical source for a theorem.

## Check and package the collection

With Python 3.9 or later, run these commands from the collection root.

```sh
python3 tools/package.py
python3 tools/privacy.py --self-test
python3 skills/ricci-flow-research/scripts/check_tex_fragment.py --self-test
python3 tools/package.py --output ../skill-downloads
```

Use a new or empty destination. The last command creates ZIP files for the full collection, the writing kit and each skill, with credits, notice, license and checksums. Nothing is uploaded or installed.

The packaging tool checks links and scans names and text for common signs of contact details, local paths, credentials and private links. It compares archived bytes with the files it inspected. In a Git checkout, also run `python3 tools/privacy.py --git` after staging and after committing. It checks the index, locally reachable commits and author addresses. It flags addresses outside common GitHub no-reply formats for review.

Read the changes and filenames yourself. Automatic checks can miss confidential ideas, identifying anecdotes or unfamiliar formats. Preserve appropriate credits, use fresh examples and keep private discussions out of the files. Report any suspected disclosure privately without quoting the sensitive material.
