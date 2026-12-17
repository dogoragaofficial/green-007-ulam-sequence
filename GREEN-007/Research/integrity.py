"""Create or check a complete SHA-256 inventory of a stationary directory.

Use a trusted copy of this script and retain the manifest or its digest separately.
An attacker who can replace both the files and the manifest can hide edits.
"""
import argparse
import hashlib
import json
from pathlib import Path
import stat


MANIFEST = "SHA256SUMS.json"


def mode(path):
    info = path.lstat()
    if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
        raise ValueError(f"Link or Windows reparse point: {path}")
    return info.st_mode


def digest(path):
    sha = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            sha.update(block)
    return sha.hexdigest()


def inventory(root):
    files = {}
    pending = [root]
    while pending:
        folder = pending.pop()
        for path in folder.iterdir():
            kind = mode(path)
            name = path.relative_to(root).as_posix()
            if name == MANIFEST:
                if not stat.S_ISREG(kind):
                    raise ValueError("Manifest must be a regular file")
            elif stat.S_ISDIR(kind):
                pending.append(path)
            elif stat.S_ISREG(kind):
                files[name] = digest(path)
            else:
                raise ValueError(f"Unsupported file: {name!r}")
    return files


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate manifest key")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("create", "check"))
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    root = args.directory.absolute()
    for folder in (*reversed(root.parents), root):
        if not stat.S_ISDIR(mode(folder)):
            raise ValueError(f"Expected a directory: {folder}")
    target = root / MANIFEST
    actual = inventory(root)
    if args.action == "create":
        with target.open("x", encoding="utf-8", newline="\n") as out:
            json.dump(actual, out, sort_keys=True, indent=2)
            out.write("\n")
        print(f"Recorded {len(actual)} files in {target}")
        return
    if not stat.S_ISREG(mode(target)):
        raise ValueError("Manifest must be a regular file")
    expected = json.loads(target.read_text(encoding="utf-8"), object_pairs_hook=unique)
    if not isinstance(expected, dict):
        raise ValueError("Expected a JSON object")
    if expected != actual:
        for name in sorted(expected.keys() | actual.keys()):
            if name not in actual:
                print(f"Missing: {name!r}")
            elif name not in expected:
                print(f"Added: {name!r}")
            elif expected[name] != actual[name]:
                print(f"Changed: {name!r}")
        raise ValueError("File inventory mismatch")
    print(f"File integrity check passed for {len(actual)} files.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RecursionError) as error:
        raise SystemExit(f"Integrity check failed: {error}")
