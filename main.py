"""One Line, One Whole Story - entry writer.

Writes a single 165-character line to /output/entry.txt.
Standard library only. No network, no dynamic code.

The line is built from three named beats so the story structure stays
visible in the code: the count (47 cranes), the place (Mission District
windowsill), and the reversal (the 48th crane is the eviction notice).
"""

import hashlib
import os

COUNT_BEAT = "Maya Chen counted 47 paper cranes on her windowsill in "
PLACE_BEAT = "San Francisco's Mission District, then noticed the 48th was "
REVERSAL_BEAT = "folded from the eviction notice taped to her door."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def build_line():
    """Assemble the entry line from its three story beats."""
    return COUNT_BEAT + PLACE_BEAT + REVERSAL_BEAT


def write_entry(path):
    """Write the line as UTF-8 bytes; return (byte_count, sha256)."""
    data = build_line().encode("utf-8")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(data)
    return len(data), hashlib.sha256(data).hexdigest()


def verify_entry(path, byte_count):
    """Re-read the file and confirm it holds exactly the built line."""
    with open(path, "rb") as handle:
        stored = handle.read()
    return stored == build_line().encode("utf-8") and len(stored) == byte_count


def main():
    byte_count, digest = write_entry(OUTPUT_PATH)
    ok = verify_entry(OUTPUT_PATH, byte_count)
    print("wrote %d bytes to %s" % (byte_count, OUTPUT_PATH))
    print("sha256: %s" % digest)
    print("verify: %s" % ("OK" if ok else "MISMATCH"))
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
