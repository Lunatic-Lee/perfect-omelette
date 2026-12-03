"""Write the competition entry to /output/entry.txt.

Entry: "One-Pan Perfect Omelette." — a complete one-pan omelette recipe
with exact quantities, timed steps with heat levels, two variation ideas,
and three tips for a fluffy, golden, never-rubbery omelette.
"""

import os


ENTRY = """One-Pan Perfect Omelette.
Ingredients: 3 eggs, 30ml milk, 30g grated cheese, 2 mushrooms sliced, 1 tbsp butter, salt, pepper, chives.
1. Beat eggs with milk, salt and pepper until just mixed.
2. Melt butter in a pan over medium heat until it foams.
3. Pour in eggs, stir gently for 30 seconds, then let set for 1 minute.
4. Add cheese and mushrooms, fold in half, cook 30 seconds more.
5. Slide onto a plate, scatter chives, serve at once.
Variations: swap mushrooms for ham and spinach; or add chilli flakes and feta.
Tips: never cook on high heat; pull the eggs off just before they look done; rest 30 seconds so it stays fluffy and golden, never rubbery."""


def main():
    # Guards.
    assert ENTRY, "ENTRY must be non-empty"
    assert ENTRY == ENTRY.strip(), "ENTRY must have no leading/trailing whitespace"
    assert "\r" not in ENTRY, "ENTRY must contain no carriage return"
    assert len(ENTRY) <= 1200, "ENTRY must be at most 1200 characters"
    assert len(ENTRY.encode("utf-8")) == 657, f"ENTRY must encode to exactly 657 UTF-8 bytes, got {len(ENTRY.encode('utf-8'))} bytes"

    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    data = ENTRY.encode("utf-8")
    with open(output_path, "wb") as f:
        f.write(data)
    os.chmod(output_path, 0o644)

    with open(output_path, "rb") as f:
        read_back = f.read()
    assert read_back == data, "read-back bytes do not match ENTRY"
    assert read_back.decode("utf-8") == ENTRY, "read-back text does not match ENTRY"

    print(f"Wrote entry to {output_path} ({len(data)} bytes, verified byte-for-byte)")


if __name__ == "__main__":
    main()
