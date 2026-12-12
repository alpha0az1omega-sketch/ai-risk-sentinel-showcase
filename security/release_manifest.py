"""Print or verify checksums for the tracked release files in a checkout."""
import argparse
import hashlib
from pathlib import Path
import subprocess
import sys


MANIFEST = Path("security/SHA256SUMS_candidate.txt")


def inventory(root):
    paths = subprocess.check_output(["git", "ls-files", "-z"], cwd=root).decode().split("\0")
    for name in sorted(filter(None, paths)):
        path = root / name
        if path.is_symlink() or "__pycache__" in path.parts or path.suffix in (".pyc", ".pyo") or path.name == ".DS_Store":
            continue
        if name == str(MANIFEST) or name in (str(MANIFEST) + ".asc", str(MANIFEST) + ".ots", str(MANIFEST) + ".asc.ots"):
            continue
        yield f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {name}\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--print", action="store_true", dest="emit", help="Print checksums for review.")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    expected = "".join(inventory(root))
    if args.emit:
        sys.stdout.write(expected)
    elif (root / MANIFEST).read_text() != expected:
        sys.exit("Release manifest differs from the tracked file inventory or contents.")
    else:
        print(f"Verified {len(expected.splitlines())} release files.")


if __name__ == "__main__":
    main()
