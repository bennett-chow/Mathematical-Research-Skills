# Using the collection

Each folder in `skills/` contains a short `SKILL.md` and the references needed for that task. You can ignore the opening lines between the two `---` markers when reading the file yourself. They give the name and description for software that recognizes skill folders. The optional `agents/openai.yaml` file contains a suggested opening request.

## For an author

Begin with [Writing for the Differential Geometry Stacks Project](WRITING.md). If you have the writing kit, open `WRITING.md` after unzipping it. Both writing skills work independently of Lean and require no program to run.

For an assistant that accepts plain text, copy the body of the chosen skill and include any referenced passages needed for your request. Keep private material within the arrangements you have made with your collaborators. For an assistant that accepts skills, supply the entire named folder, including its references. Select the skill by name if your assistant supports that. You can also attach the relevant files to a single conversation.

> Use `$mathematical-exposition` to revise this proof for a student who knows the divergence theorem. Keep the notation, show the boundary term and explain why it vanishes. If the hypotheses do not justify the step, flag it.

> Use `$mathematical-proof-review` to read this argument independently. Give a concrete test of the claimed uniform bound. Report the first unjustified inference without changing the manuscript.

A writing skill can suggest how to make an inference clearer. The author and the reader still need to check that the inference is valid.

## For a formalization

Start with the [worked Lean example](examples/README.md). For your own theorem, include the precise prose statement, source location and the project revision. Indicate whether you want a plan, a proof, a diagnosis or a review.

> Use `$ricci-flow-blueprint` to put the assumptions in the paper beside those in this proposed Lean declaration. In particular, which metric defines the norm and on which time interval does the estimate hold?

> Use `$audit-lean-theorem-suite` to check the statements against these claims. List the assumptions Lean takes as inputs and report anything you could not check. Review only.

A skill gives guidance within the assignment. It does not grant access, change a repository's rules, authorize publication or arrange independent review.

## Check the files and build downloads

From a fresh copy of this repository with Python 3.9 or later, run

```sh
python3 tools/package.py
python3 skills/ricci-flow-research/scripts/check_tex_fragment.py --self-test
python3 tools/package.py --output ../skill-downloads
```

The first command checks the collection and links. The second exercises the optional TeX helper. The last creates ZIP files for the collection, the two-skill DG Stacks writing kit and each skill separately. Use a new or empty destination. The archives contain the [credits](CREDITS.md) and [distribution notice](NOTICE.md). The file `SHA256SUMS` records the checksums. No command uploads, publishes or installs anything.

## Check what travels with a skill

Before writing an archive, the packaging tool checks names and text for common signs of contact details, machine paths, credentials and private links. It checks the archived files against the text it inspected. You can exercise the detector on invented examples with `python3 tools/privacy.py --self-test`.

In a Git checkout, run `python3 tools/privacy.py --git` after staging changes and again after committing. This checks the index and locally reachable commit history, including older versions and commit identities. It flags contact addresses outside the common GitHub no-reply formats for manual review. A report gives the location and kind of concern without quoting the matched line.

Read the full change and the list of files yourself. Automatic checks can miss confidential ideas, identifying anecdotes, personal names or unfamiliar formats. Keep only the lesson and a fresh example that can safely be shared. Review intentional credits separately. If sensitive material was already committed, stop distribution and alert the maintainer privately.

## Test the advice

To test a skill's advice, try one of the questions above on a short argument whose proof you know. Compare the answer line by line and check any newly proposed hypothesis.
