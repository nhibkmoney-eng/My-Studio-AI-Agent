"""Example inventory. Compare the two included text templates by their checksums."""

from pathlib import Path
from hashlib import sha256

base = Path(__file__).resolve().parent.parent / 'examples'
for name in ['brief.md','pitch.md']:
    p = base/name
    data = p.read_bytes() if p.is_file() else ('sample '+name).encode()
    print(name, 'SHA-256', sha256(data).hexdigest())
