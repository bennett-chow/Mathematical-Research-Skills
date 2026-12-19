# LaTeX integration checklist

Use this only when the requested deliverable changes TeX.

## Scope and base file

- Confirm the exact base file and whether the output is a replacement file, standalone fragment, or
  patch for insertion.
- Inspect nearby macros, theorem environments, labels, bibliography keys, and chapter ordering.
- Preserve all unrelated text and user changes.
- Do not copy a replacement section alongside the old section.

## Static checks

- Preserve established labels in a true replacement so existing links continue to work. For a
  genuinely new or appended section, use a fresh descriptive namespace. Scan the complete assembled
  target for duplicates either way.
- Resolve every new `\ref`, `\eqref`, citation, and custom macro against the full document.
- Balance braces and all `\begin`/`\end` pairs.
- Put math-only commands, subscripts, superscripts, relations, and Greek symbols in math mode.
- Check display delimiters, alignment markers, theorem nesting, optional arguments, and escaped special
  characters.
- Search for accidental control characters, malformed thin spaces, copied Unicode math, and truncated
  commands.
- Check semantic duplication as well as label duplication.

The bundled `scripts/check_tex_fragment.py` checks label collisions, references, braces, environment
nesting, and common math-only font commands outside math mode. Run it through Python. Its parser is
intentionally conservative; inspect every report and still use the real TeX engine. When testing a
replacement, first compare against a target from which the replaced block has been removed; otherwise
the preserved labels will correctly appear as collisions with the old block.

## Build checks

Use the document’s own build instructions. Preserve the source if its compiler is unavailable.

Compile the full target with its actual engine and bibliography/index workflow when available. Read the
first real error before downstream recovery errors. Rebuild enough times for references to settle.
If old duplicate-label or reference records persist after replacing source, perform a clean build of
auxiliary files. Do not delete source or broad directories.

If the required engine or class files are unavailable, report static validation separately and do not
claim a successful compile.
