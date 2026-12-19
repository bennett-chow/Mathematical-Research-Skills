"""Check local references and optionally build the collection's offline downloads."""
import argparse
import hashlib
from pathlib import Path, PurePosixPath
import posixpath
import re
import runpy
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent.parent
PRIVACY = runpy.run_path(str(ROOT / "tools" / "privacy.py"))
PAPERS = ["CREDITS.md", "NOTICE.md"]
WRITING = {"mathematical-exposition", "mathematical-proof-review"}
LINK = re.compile(r"\[[^\]]*\]\(([^)\n]+)\)")


def require(test, message):
    if not test:
        raise ValueError(message)


def check_links(files):
    for name, data in files.items():
        if not name.endswith(".md"):
            continue
        for href in LINK.findall(data.decode("utf-8")):
            if href.startswith(("https://", "#")):
                continue
            local = href.partition("#")[0]
            dest = posixpath.normpath(posixpath.join(posixpath.dirname(name), local))
            require(dest in files, f"{name} links to missing {href}")


def load(name):
    path = ROOT / name
    require(path.resolve() == path and path.is_file(), f"Missing or linked file {name}")
    return path.read_bytes()


def collect():
    common = {name: load(name) for name in PAPERS}
    if (ROOT / "LICENSE").is_file():
        common["LICENSE"] = load("LICENSE")
    collection = dict(common)
    kit = dict(common)
    for name in ("WRITING.md", "README.md", "CHANGELOG.md", "CONTRIBUTING.md",
                 "USAGE.md", "examples/Bounds.lean", "examples/README.md", "tools/package.py",
                 "tools/privacy.py"):
        collection[name] = load(name)
    kit["WRITING.md"] = collection["WRITING.md"]
    catalog = collection["README.md"].decode("utf-8")
    names = set(re.findall(r"\]\(skills/([a-z0-9-]+)/SKILL\.md\)", catalog))
    folders = {p.name for p in (ROOT / "skills").iterdir() if p.is_dir()}
    require(names == folders and WRITING <= names, "Check the skill index in README.md")
    archives = {}
    for name in sorted(names):
        prefix = f"skills/{name}/"
        folder = ROOT / prefix
        contents = {}
        for p in sorted(folder.rglob("*")):
            require(not p.is_symlink(), f"Linked file {p}")
            if not p.is_file() or p.name == ".DS_Store" or "__pycache__" in p.parts:
                continue
            rel = p.relative_to(folder).as_posix()
            require(re.fullmatch(r"SKILL\.md|agents/openai\.yaml|references/[a-z0-9-]+\.md|scripts/check_tex_fragment\.py", rel),
                    f"Review unexpected file {rel}")
            contents[rel] = load(prefix + rel)
        text = contents["SKILL.md"].decode("utf-8")
        header = text.split("---\n", 2)
        require(len(header) == 3 and header[0] == "" and f"name: {name}" in header[1].splitlines()
                and re.search(r"(?m)^description: .+", header[1]), f"Check metadata for {name}")
        require(f"${name}" in contents["agents/openai.yaml"].decode("utf-8"),
                f"Check example request for {name}")
        check_links(contents)
        for rel, data in contents.items():
            collection[prefix + rel] = data
            if name in WRITING:
                kit[prefix + rel] = data
        archives[name] = {**contents, **common}
    archives["DG-Stacks-Writing-Kit"] = kit
    archives["Mathematical-Research-Skills"] = collection
    for name, data in collection.items():
        PRIVACY["inspect_file"](name, data, "collection")
    for files in archives.values():
        check_links(files)
    print(f"Checked {len(names)} skills and {len(collection)} files.")
    return archives


def write_downloads(destination, archives):
    destination.mkdir(parents=True, exist_ok=True)
    require(not any(destination.iterdir()), "Use an empty output folder.")
    checksums = []
    for title, files in sorted(archives.items()):
        path = destination / (title + ".zip")
        with ZipFile(path, "x") as archive:
            for name, data in sorted(files.items()):
                entry = ZipInfo(str(PurePosixPath(title, name)))
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                archive.writestr(entry, data, compress_type=ZIP_DEFLATED)
        with ZipFile(path) as archive:
            require(archive.testzip() is None, f"Archive check failed for {title}")
            for name, data in files.items():
                require(archive.read(f"{title}/{name}") == data, "Archive content mismatch")
        checksums.append(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}\n")
    (destination / "SHA256SUMS").write_text("".join(checksums), encoding="utf-8")
    print(f"Built {len(archives)} archives in {destination}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Build archives in a new or empty directory")
    args = parser.parse_args()
    try:
        packages = collect()
    except ValueError as err:
        raise SystemExit(str(err)) from None
    if args.output:
        write_downloads(args.output, packages)
