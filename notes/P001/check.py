"""Check the note and reproduce its finite results with Python 3.9+."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

if len(sys.argv) != 1:
    sys.exit("Usage: python3 check.py")
root = Path(__file__).resolve().parent
names = ["CITATION.cff", "README.md", "README.zh-CN.md", "check.py",
         "expected.txt", "proof.md", "verify.py"]
lines = []
for name in names:
    path = root / name
    if path.is_symlink() or not path.is_file():
        sys.exit("Invalid file " + name)
    lines.append(sha256(path.read_bytes()).hexdigest() + "  " + name)
manifest = root / "SHA256SUMS"
if manifest.is_symlink() or manifest.read_text(encoding="utf8").splitlines() != lines:
    sys.exit("Checksum mismatch")
actual = subprocess.check_output([sys.executable, "-I", "-B", "verify.py"],
                                 text=True, cwd=root, timeout=300)
if actual != (root / "expected.txt").read_text(encoding="utf8"):
    sys.exit("Unexpected output")
print(actual, end="")
print("PASS")
