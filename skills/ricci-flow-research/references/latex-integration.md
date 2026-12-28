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

## Is the bracket part of a line break?

Consider the heat equation $u_t=u_{xx}$ for real $x$ and $t>0$. For $u(x,t)=x^3+6tx$, differentiating once in $x$ gives $u_x=3x^2+6t$. Differentiating again gives $6x$, which also equals $u_t$. Here is a two-line display using the `amsmath` package.

```latex
\begin{align*}
u(x,t)&=x^3+6tx,\\[3pt]
u_t&=6x=u_{xx}.
\end{align*}
```

The command `\\[3pt]` ends the first row and adds three points of vertical space. In `\[u_t=u_{xx}\]`, a single backslash followed by the opening bracket starts a display. Removing a backslash from the row break would start a second display inside `align*`.

**What can the checker miss?** Replace $+6tx$ by $-6tx$ in the first row alone. Both versions compile. The second spatial derivative is still $6x$, but the time derivative becomes $-6x$. At $x=0$ the two derivatives agree. At $x=1$ they differ. After a display edit, check the equation as well as the typesetting.

## Build checks

Use the document’s own build instructions. Preserve the source if its compiler is unavailable.

Compile the full target with its actual engine and bibliography/index workflow when available. Read the
first real error before downstream recovery errors. Rebuild enough times for references to settle.
If old duplicate-label or reference records persist after replacing source, perform a clean build of
auxiliary files. Do not delete source or broad directories.

If the required engine or class files are unavailable, report static validation separately and do not
claim a successful compile.
