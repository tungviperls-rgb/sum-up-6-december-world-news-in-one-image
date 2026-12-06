"""Sum up 6 December 2026's world news in one image.

Copies the bundled collage (entry.png, a 1024x1024 JPEG of the day's
four biggest stories: the Reko Diq mine siege ending in Pakistan,
Senate Democrats pressing Iran war limits, the Fujian tunnel fire, and
the MI6 chief's 600,000 Russian death toll) byte for byte into the
output directory named by MAKEFUN_OUTPUT_DIR, then proves the copy is
identical by comparing SHA-256 digests. Standard library only; no
network, no clock, no randomness, so repeated runs write identical
bytes.
"""

import hashlib
import os
import sys

CHUNK_SIZE = 65536
SOURCE_NAME = "entry.png"
OUTPUT_NAME = "entry.png"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(CHUNK_SIZE)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def copy_image(source_path, target_path):
    total = 0
    with open(source_path, "rb") as source, open(target_path, "wb") as target:
        while True:
            chunk = source.read(CHUNK_SIZE)
            if not chunk:
                break
            target.write(chunk)
            total += len(chunk)
    return total


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(here, SOURCE_NAME)
    if not os.path.isfile(source_path):
        print("ERROR: bundled image not found: %s" % source_path, file=sys.stderr)
        return 2
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target_path = os.path.join(output_dir, OUTPUT_NAME)

    expected_digest = sha256_of(source_path)
    byte_count = copy_image(source_path, target_path)
    os.chmod(target_path, 0o644)
    actual_digest = sha256_of(target_path)

    if actual_digest != expected_digest:
        print(
            "ERROR: copy digest mismatch: expected %s, got %s"
            % (expected_digest, actual_digest),
            file=sys.stderr,
        )
        return 1

    print("wrote %s (%d bytes, sha256 %s)" % (target_path, byte_count, actual_digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
