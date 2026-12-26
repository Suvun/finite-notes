"""Check the file manifest and reproduce the examples offline."""
from pathlib import Path
from hashlib import sha256
import subprocess
import sys

root = Path(__file__).resolve().parent
for row in (root / "SHA256SUMS").read_text(encoding="utf8").splitlines():
    digest, name = row.split("  ", 1)
    path = root / name
    if (path.is_symlink() or not path.resolve().is_relative_to(root)
            or sha256(path.read_bytes()).hexdigest() != digest):
        sys.exit("Checksum mismatch: " + name)
for label in ("G001", "G002", "G003"):
    output = subprocess.check_output([sys.executable, "-I", "-B", "verify.py", "edges.txt"],
                                     cwd=root / label, text=True, timeout=60)
    if output != (root / label / "expected.txt").read_text(encoding="utf8"):
        sys.exit("Output mismatch: " + label)
    print(label, output.strip())
subprocess.run([sys.executable, "-I", "-B", "distances.py"], cwd=root, check=True, timeout=60)
print("PASS")
