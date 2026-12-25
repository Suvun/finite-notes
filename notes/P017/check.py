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
for script, reference in [('demo.py', 'demo.txt'), ('verify.py', 'expected.txt')]:
    output = subprocess.check_output([sys.executable, '-I', '-B', script],
                                     cwd=root, text=True, timeout=300)
    if output != (root / reference).read_text(encoding='utf8'):
        sys.exit("Output mismatch: " + script)
    print(script, 'OK')
print('PASS')
