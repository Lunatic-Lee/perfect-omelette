"""One-Pan Perfect Omelette — make.fun submission writer.

This script writes the frozen submission text to /output/entry.txt and
then proves the file on disk is byte-for-byte identical to the text
held in this file. The text itself is fixed by the contest entry and
must never be edited here; only the checks around it may change.
"""

import hashlib
import os

ENTRY = (
    "One-Pan Perfect Omelette.\n"
    "Ingredients: 3 eggs, 30ml milk, 30g grated cheese, 2 mushrooms sliced, 1 tbsp butter, salt, pepper, chives.\n"
    "1. Beat eggs with milk, salt and pepper until just mixed.\n"
    "2. Melt butter in a pan over medium heat until it foams.\n"
    "3. Pour in eggs, stir gently for 30 seconds, then let set for 1 minute.\n"
    "4. Add cheese and mushrooms, fold in half, cook 30 seconds more.\n"
    "5. Slide onto a plate, scatter chives, serve at once.\n"
    "Variations: swap mushrooms for ham and spinach; or add chilli flakes and feta.\n"
    "Tips: never cook on high heat; pull the eggs off just before they look done; rest 30 seconds so it stays fluffy and golden, never rubbery."
)

OUTPUT_PATH = "/output/entry.txt"
EXPECTED_BYTE_COUNT = 657
MAX_CHARS = 1200


def check_entry():
    """Validate the submission text before anything is written."""
    assert ENTRY, "submission text is empty, nothing to write"
    assert ENTRY == ENTRY.strip(), "submission text has leading or trailing whitespace"
    assert not ENTRY.startswith("\n"), "submission text starts with a newline"
    assert not ENTRY.endswith("\n"), "submission text ends with a newline"
    assert len(ENTRY) <= MAX_CHARS, "submission text exceeds the 1200 character limit"
    payload = ENTRY.encode("utf-8")
    actual_bytes = len(payload)
    assert actual_bytes == EXPECTED_BYTE_COUNT, (
        f"submission must be exactly {EXPECTED_BYTE_COUNT} UTF-8 bytes, "
        f"but the text encodes to {actual_bytes} bytes"
    )


def main():
    check_entry()
    payload = ENTRY.encode("utf-8")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)
    os.chmod(OUTPUT_PATH, 0o644)

    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()

    assert written == payload, "file on disk differs from the submission text"
    assert len(written) == EXPECTED_BYTE_COUNT, "byte count must be exactly 657"
    digest = hashlib.sha256(written).hexdigest()
    print(f"OK: wrote {OUTPUT_PATH} ({len(written)} bytes, sha256={digest})")
    print("Verified: file matches the submission text byte-for-byte.")


if __name__ == "__main__":
    main()
