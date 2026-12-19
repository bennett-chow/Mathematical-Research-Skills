# Implementation evidence

Use the repository's own commands and policies. The examples below name evidence classes, not universal
command lines.

## During implementation

- Build or elaborate the smallest changed module after meaningful edits.
- Use temporary `#check`, `#print`, `#synth`, search tactics, and small `example` probes to expose exact
  types and instances.
- Inspect the first diagnostic and classify it before changing the proof.
- Rebuild the parent whenever a child interface changes.
- Keep scratch files outside production modules and remove them before delivery.

## Evidence for each theorem

Record:

1. repository and dependency revision plus toolchain;
2. exact fully qualified declaration and elaborated type;
3. fresh build of its module;
4. fresh builds of affected dependents and required root/aggregate target;
5. repository-required declaration and style linters;
6. transitive axiom output;
7. source scans for placeholders, new axioms, `proof_wanted`, debug commands, traces, and warning
   suppressions;
8. complete diff and whitespace check;
9. aggregate import registration;
10. book/card/Lean semantic correspondence after the final edit when those artifacts are supplied or
    required by the project.

Use `#print axioms` or the pinned toolchain's equivalent for theorem trust. Interpret ordinary
foundational axioms under project policy; reject `sorryAx`, unauthorized axioms, or an unsafe escape
hatch. Source grep helps locate hazards but does not compute the transitive closure.

## Diagnostics

Meet the repository's requirements for warnings and linters. Resolve diagnostics introduced by the change and
never pass by suppressing a relevant warning, disabling a linter, or weakening the build. If the user or
repository requires literally silent output, treat every diagnostic as a failure and distinguish normal
build-progress lines from diagnostics.

A cached root build cannot replace fresh elaboration of changed source when the build system may reuse
stale artifacts.
