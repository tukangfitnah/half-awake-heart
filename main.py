#!/usr/bin/env python3
"""Half-Awake Heart: write the sleepy owl barista picture to the output.

The picture is a single frozen moment made for this bounty: a tiny owl
in a green cafe apron, one eye half-shut under a heavy lid and its
feathers ruffled, yawning while it pours a thin stream of steamed milk
into an oversized ceramic mug. The latte art it has just made is one
big heart gone charmingly wrong -- tilted sideways, one lobe swollen,
the other squished, its point drooping like it fell asleep too.

The program is deliberately boring: it copies the bundled picture
bytes to ``entry.png`` in the output directory, byte for byte, every
run. No network, no randomness, no clock, standard library only, so
two runs always produce identical output inside the gate (a whole
JPEG image, 1024x1024, well under 1 MiB).
"""

import os
import sys
from pathlib import Path

# One eye open, heart sideways: the whole joke, frozen before the yawn ends.
PICTURE = Path(__file__).resolve().parent / "owl.jpg"
MAX_BYTES = 1_048_576  # the gate's 1 MiB cap


def output_dir() -> Path:
    """Where the harness expects the entry; overridable for local runs."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> int:
    data = PICTURE.read_bytes()
    if not data.startswith(b"\xff\xd8") or not data.endswith(b"\xff\xd9"):
        print("bundled picture is not a whole JPEG", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print(f"picture is {len(data)} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    # Write via a temp file in the same directory, then rename, so the
    # harness never sees a half-written picture.
    tmp = target_dir / ".entry.png.tmp"
    with open(tmp, "wb") as handle:
        handle.write(data)
    os.replace(tmp, target)
    print(f"wrote {target} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
