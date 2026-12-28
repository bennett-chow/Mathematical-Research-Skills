#!/usr/bin/env python3
"""Conservative static checks for a LaTeX fragment and its target book."""

from __future__ import annotations

import argparse
import collections
import pathlib
import re
import sys


MATH_ENVS = {
    "align",
    "alignat",
    "equation",
    "gather",
    "math",
    "multline",
    "split",
}
MATH_ONLY_COMMANDS = {"mathbb", "mathbf", "mathcal", "mathfrak", "mathit", "mathrm", "mathsf"}
LABEL_RE = re.compile(r"\\label\s*\{([^{}]+)\}")
REF_RE = re.compile(r"\\(?:auto|page|eq|c|C)?ref\s*\{([^{}]+)\}")
ENV_RE = re.compile(r"\\(begin|end)\s*\{([^{}]+)\}")
TOKEN_RE = re.compile(
    # Consume a line break or literal dollar sign before matching math delimiters.
    r"\\[\\$]|"
    r"\\begin\s*\{([^{}]+)\}|\\end\s*\{([^{}]+)\}|"
    r"\\\(|\\\)|\\\[|\\\]|\$\$?|"
    r"\\(" + "|".join(sorted(MATH_ONLY_COMMANDS)) + r")\b"
)


def strip_comments(text: str) -> str:
    lines: list[str] = []
    for line in text.splitlines(keepends=True):
        cut = len(line)
        for i, char in enumerate(line):
            if char != "%":
                continue
            slashes = 0
            j = i - 1
            while j >= 0 and line[j] == "\\":
                slashes += 1
                j -= 1
            if slashes % 2 == 0:
                cut = i
                break
        lines.append(line[:cut] + ("\n" if line.endswith("\n") and cut < len(line) else ""))
    return "".join(lines)


def line_number(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def labels(text: str) -> list[str]:
    return LABEL_RE.findall(text)


def check_environments(text: str) -> list[str]:
    stack: list[tuple[str, int]] = []
    errors: list[str] = []
    for match in ENV_RE.finditer(text):
        kind, env = match.groups()
        line = line_number(text, match.start())
        if kind == "begin":
            stack.append((env, line))
        elif not stack:
            errors.append(f"line {line}: unmatched \\end{{{env}}}")
        else:
            opened, opened_line = stack.pop()
            if opened != env:
                errors.append(
                    f"line {line}: \\end{{{env}}} closes \\begin{{{opened}}} from line {opened_line}"
                )
    for env, line in stack:
        errors.append(f"line {line}: unclosed \\begin{{{env}}}")
    return errors


def check_braces(text: str) -> list[str]:
    stack: list[tuple[int, int]] = []
    errors: list[str] = []
    line = 1
    for i, char in enumerate(text):
        if char == "\n":
            line += 1
            continue
        if char not in "{}":
            continue
        slashes = 0
        j = i - 1
        while j >= 0 and text[j] == "\\":
            slashes += 1
            j -= 1
        if slashes % 2 == 1:
            continue
        if char == "{":
            stack.append((i, line))
        elif stack:
            stack.pop()
        else:
            errors.append(f"line {line}: unmatched closing brace")
    for _, opened_line in stack:
        errors.append(f"line {opened_line}: unclosed opening brace")
    return errors


def check_math_commands(text: str) -> list[str]:
    errors: list[str] = []
    math_env_depth = 0
    delimiter: tuple[str, int] | None = None
    for match in TOKEN_RE.finditer(text):
        begin_env, end_env, command = match.groups()
        token = match.group(0)
        line = line_number(text, match.start())
        if begin_env is not None:
            if begin_env.rstrip("*") in MATH_ENVS:
                math_env_depth += 1
            continue
        if end_env is not None:
            if end_env.rstrip("*") in MATH_ENVS and math_env_depth > 0:
                math_env_depth -= 1
            continue
        if token in {"\\(", "\\["}:
            if delimiter is None:
                delimiter = (token, line)
            continue
        if token in {"\\)", "\\]"}:
            expected = "\\(" if token == "\\)" else "\\["
            if delimiter is not None and delimiter[0] == expected:
                delimiter = None
            continue
        if token.startswith("$"):
            if delimiter is None:
                delimiter = (token, line)
            elif delimiter[0] == token:
                delimiter = None
            continue
        if command is not None and math_env_depth == 0 and delimiter is None:
            errors.append(f"line {line}: \\{command} appears outside recognized math mode")
    if delimiter is not None:
        token, opened_line = delimiter
        errors.append(f"line {opened_line}: unclosed math delimiter {token!r}")
    return errors


def analyze(fragment: str, target: str | None) -> tuple[list[str], list[str]]:
    body = strip_comments(fragment)
    target_body = strip_comments(target) if target is not None else ""
    errors = check_environments(body) + check_braces(body) + check_math_commands(body)
    warnings: list[str] = []

    fragment_labels = labels(body)
    counts = collections.Counter(fragment_labels)
    for name, count in sorted(counts.items()):
        if count > 1:
            errors.append(f"label {name!r} is defined {count} times in the fragment")

    target_labels = set(labels(target_body))
    for name in sorted(set(fragment_labels) & target_labels):
        errors.append(f"label {name!r} already exists in the target")

    known = set(fragment_labels) | target_labels
    missing = sorted(set(REF_RE.findall(body)) - known)
    for name in missing:
        warnings.append(f"reference {name!r} is unresolved in the fragment and supplied target")

    return errors, warnings


def self_test() -> int:
    bad = r"""\section{X}\label{sec:x}\label{sec:x}
\mathsf E_{\leq 2}(M).
\begin{proof}Text.
"""
    good = r"""\section{X}\label{sec:new}
$\mathsf E_{\leq 2}(M)$.
\begin{proof}See Theorem~\ref{thm:old}.\end{proof}
"""
    spaced = r"""\begin{align*}
u(x,t)&=x^3+6tx,\\[3pt]
u_t&=6x=u_{xx}.
\end{align*}
A literal \$ followed by $\mathbb R$.
"""
    if analyze(spaced, None) != ([], []):
        print("self-test failed on a line break or literal dollar sign", file=sys.stderr)
        return 1
    for prefix in (r"\\[3pt]", r"\$"):
        errors, _ = analyze(prefix + "\n" + r"\mathbb R", None)
        if errors != [r"line 2: \mathbb appears outside recognized math mode"]:
            print("self-test failed on a math command in text", file=sys.stderr)
            return 1
    if not analyze(spaced.replace(r"\\[3pt]", r"\[3pt]"), None)[0]:
        print("self-test missed a display opened inside a row", file=sys.stderr)
        return 1
    errors, _ = analyze(bad, None)
    good_errors, good_warnings = analyze(good, r"\label{thm:old}")
    unclosed_errors, _ = analyze("Text $x.", None)
    if len(errors) < 3 or not any("unclosed math delimiter" in item for item in unclosed_errors):
        print("self-test failed", file=sys.stderr)
        return 1
    if good_errors or good_warnings:
        print("self-test failed", file=sys.stderr)
        return 1
    print("self-test passed")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("fragment", nargs="?", type=pathlib.Path)
    parser.add_argument("--target", type=pathlib.Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if args.fragment is None:
        parser.error("fragment is required unless --self-test is used")

    fragment = args.fragment.read_text(encoding="utf-8")
    target = args.target.read_text(encoding="utf-8") if args.target else None
    errors, warnings = analyze(fragment, target)
    for item in errors:
        print(f"ERROR: {item}")
    for item in warnings:
        print(f"WARNING: {item}")
    if errors:
        return 1
    print(f"Static TeX check passed with {len(warnings)} warning(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
