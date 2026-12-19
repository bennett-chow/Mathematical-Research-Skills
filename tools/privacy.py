"""Check text before sharing. Reports describe the match without echoing it."""
import argparse
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
PATTERNS = {
    "contact address": r"(?<![\w.+-])[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b",
    "machine path": (r"(?i)(?:[\\/](?:Users|home|Volumes|private|tmp|root|mnt|var/folders)[\\/]"
                     r"|(?<![a-z0-9])[a-z]:[\\/]|(?<!\w)~[\\/]|file:/{2}|\$(?:HOME|\{HOME\})[\\/]|%USERPROFILE%[\\/])"),
    "key material": r"-----BEGIN [A-Z0-9 ]*PRIVATE\s+KEY(?: BLOCK)?-----",
    "credential in URL": r"(?i)https?://[^\s/]+@",
    "credential assignment": (r"""(?i)\b(?:pass(?:word|wd)|api[_-]?key|access[_-]?token|secret|token)"""
                              r"""['"]?\s*[:=]\s*(?![\w.]+\()['"]?[^\s'"]{5,}"""),
    "access credential": (r"\b(?:gh[pousr]_[\w-]{20,}|github_pat_[\w-]{20,}|sk-[\w-]{20,}"
                          r"|AKIA[A-Z0-9]{16}|xox[baprs]-[\w-]{12,}|(?i:bearer)\s+[\w.=-]{12,})"),
    "local or private link": (r"(?i)(?:https?://(?:localhost|127\.0\.0\.1|\[::1\])(?=[:/?#]|$)"
                              r"|(?:codex|chatgpt|x-apple-msg-load)://|https?://chatgpt\.com/(?:c|share)/)"),
    "mail header": r"(?im)^(?:message-id|in-reply-to|reply-to|return-path):\s*\S",
}
RULES = [(label, re.compile(expr)) for label, expr in PATTERNS.items()]
NOREPLY = re.compile(rb"^[\w.+-]+@(?:users\.)?noreply\.github\.com$", re.I)


def inspect_text(data, location):
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        raise ValueError(f"{location} requires manual review of non-text content") from None
    if "\x00" in text:
        raise ValueError(f"{location} requires manual review of binary content")
    for line_no, raw in enumerate(text.splitlines(), 1):
        line = unquote(raw)
        for label, rule in RULES:
            if rule.search(line):
                raise ValueError(f"Privacy review needed in {location}, line {line_no} ({label})")


def inspect_file(name, data, scope):
    inspect_text(name.encode(), f"{scope} file name")
    inspect_text(data, f"{scope} file {name}")


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def inspect_identity(raw, location):
    name, sep, address = raw.rpartition(b" <")
    email, end, _ = address.partition(b">")
    if not (sep and end and NOREPLY.fullmatch(email)):
        raise ValueError(f"Review the contact address in {location}")
    inspect_text(name, location)


def inspect_git():
    """Read the index, all locally reachable commits and annotated tags without changing Git."""
    if Path(git("rev-parse", "--show-toplevel").decode().strip()).resolve() != ROOT:
        raise ValueError("Run the Git check at the collection's own repository")
    seen = set()

    def tree(records, scope):
        for record in records.split(b"\0"):
            if not record:
                continue
            info, path = record.split(b"\t", 1)
            mode, second, third = info.split()
            if mode not in (b"100644", b"100755"):
                raise ValueError(f"Review a linked or unusual entry in {scope}")
            oid = third if second == b"blob" else second
            inspect_text(path, f"{scope} file name")
            if oid not in seen:
                inspect_text(git("cat-file", "blob", oid.decode()), f"{scope} file {path.decode()}")
                seen.add(oid)

    tree(git("ls-files", "-s", "-z"), "index")
    commits = git("rev-list", "--all").splitlines()
    for oid in commits:
        rev = oid.decode()
        scope = "commit " + rev[:10]
        headers, _, message = git("cat-file", "commit", rev).partition(b"\n\n")
        for line in headers.splitlines():
            if line.startswith((b"author ", b"committer ")):
                inspect_identity(line, scope)
        inspect_text(message, scope + " message")
        tree(git("ls-tree", "-r", "-z", rev), scope)
    for oid in git("for-each-ref", "--format=%(objectname)", "refs/tags").splitlines():
        if git("cat-file", "-t", oid.decode()).strip() == b"tag":
            headers, _, text = git("cat-file", "tag", oid.decode()).partition(b"\n\n")
            for line in headers.splitlines():
                if line.startswith(b"tagger "):
                    inspect_identity(line, "tag")
            inspect_text(text, "tag message")
    print(f"Checked the index and history. Commits checked = {len(commits)}. Distinct file versions = {len(seen)}.")


def self_test():
    samples = [
        "reader" + chr(64) + "example.invalid",
        "/" + "Users" + "/reader/draft",
        "C:" + chr(92) + "draft",
        "file:" + "//example.invalid",
        "https:" + "//reader:example" + chr(64) + "example.invalid",
        "gh" + "p_" + "q" * 30,
        "-----BEGIN " + " ".join(("PRIVATE", "KEY-----")),
        "api" + "_key = " + "sample" * 4,
        "reader%40" + "example.invalid",
        "https:" + "//localhost:8000",
    ]
    for sample in samples:
        try:
            inspect_text(sample.encode(), "test")
        except ValueError as exc:
            if sample in str(exc):
                raise AssertionError("Report included private content") from None
        else:
            raise AssertionError("A privacy test did not flag its sample")
    inspect_text(b"[Proof](references/proof.md) and @simp https://example.invalid/file", "test")
    inspect_text(br"Theorem~\ref{sample}", "test")
    inspect_text(b"token =" + b" match.group(0)", "test")
    print("Privacy self-test passed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--git", action="store_true", help="Check staged files and local history")
    parser.add_argument("--self-test", action="store_true", help="Test invented samples")
    args = parser.parse_args()
    if not (args.git or args.self_test):
        parser.error("choose --git or --self-test")
    try:
        if args.self_test:
            self_test()
        if args.git:
            inspect_git()
    except ValueError as err:
        raise SystemExit(str(err)) from None
