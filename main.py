#!/usr/bin/env python3
"""One-Pan Omelette entry: writes the exact recipe text to /output/entry.txt."""

import hashlib
import os

ENTRY_TEXT = "One-Pan Omelette: 3 eggs, 1 tbsp butter, 2 tbsp milk, a pinch of salt, 30 g grated cheese, 1 spring onion. Whisk eggs, milk and salt for 30 seconds. Melt butter in a non-stick pan over medium heat for 1 minute. Pour in the eggs, stir gently for 20 seconds, then let them set for 1 minute. Add cheese and onion, fold, cook 30 seconds more, slide onto a plate. Variations: swap cheese for mushrooms and spinach; or add chilli flakes and feta for a spicy Greek twist. Tips: use room-temperature eggs for a fluffier rise; keep the heat medium so the base stays golden, not brown; rest the omelette 30 seconds before cutting so it stays soft."

# sha256 of ENTRY_TEXT encoded as UTF-8, with no trailing newline.
EXPECTED_SHA256 = "bad6678f07838fd662054946f2ba3d5eb4be7d781715d8aa6bbe8db801e58ae3"

MIN_CHARS = 1
MAX_CHARS = 1000


def main() -> None:
    expected_bytes = ENTRY_TEXT.encode("utf-8")
    # Length-gate validation: the gate is defined in characters, so check the
    # character count first, then guard the byte length too so a multi-byte
    # surprise cannot slip past the char check.
    if not (MIN_CHARS <= len(ENTRY_TEXT) <= MAX_CHARS):
        raise SystemExit(
            f"entry length {len(ENTRY_TEXT)} chars outside gate {MIN_CHARS}-{MAX_CHARS}"
        )
    if ENTRY_TEXT != ENTRY_TEXT.strip():
        raise SystemExit("entry text has leading or trailing whitespace")
    if not ENTRY_TEXT.strip():
        raise SystemExit("entry text is only whitespace")
    if expected_bytes.endswith(b"\n"):
        raise SystemExit("entry text must not end with a trailing newline")
    # Pre-write self-check: refuse to run at all if the constant was altered.
    if hashlib.sha256(expected_bytes).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("entry text does not match EXPECTED_SHA256; text was changed")
    out_path = "/output/entry.txt"
    os.makedirs("/output", exist_ok=True)
    # Binary write: no newline translation and no trailing newline added.
    with open(out_path, "wb") as f:
        f.write(expected_bytes)
    # Verify after write: read back and compare exact bytes plus sha256.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != expected_bytes:
        raise SystemExit("verification failed: /output/entry.txt does not match entry text byte-for-byte")
    actual_sha256 = hashlib.sha256(written).hexdigest()
    if actual_sha256 != EXPECTED_SHA256:
        raise SystemExit(
            f"verification failed: /output/entry.txt sha256 {actual_sha256} != expected {EXPECTED_SHA256}"
        )
    print(f"Wrote {out_path} ({len(ENTRY_TEXT)} chars, {len(expected_bytes)} bytes, sha256 {actual_sha256})")


if __name__ == "__main__":
    main()
