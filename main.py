#!/usr/bin/env python3
"""One-line grilled cheese recipe, a single sentence of <=200 characters.

The line has to be cookable exactly as written, so it names the bread
(sourdough), the cheese blend (grated sharp cheddar and Gruyere, edge to
edge), the fat on the crust (mayonnaise), and the heat and timing (low,
3 minutes a side). The one memorable trick is dusting the outside with
parmesan so the crust fries into a lacy cheese shell.
"""

import os
import sys

RECIPE = (
    "Spread mayo on sourdough, fill with grated sharp cheddar and "
    "Gruyère edge to edge, dust the outside with parmesan, and cook "
    "low 3 minutes a side for a lacy cheese crust."
)

MAX_LENGTH = 200

# Every element the judge brief demands, as searchable anchors.
REQUIRED_ANCHORS = {
    "bread": "sourdough",
    "cheese blend": "cheddar and gruyère",
    "fat on the crust": "mayo",
    "low heat": "low",
    "timing": "3 minutes a side",
    "the trick": "parmesan",
}


def inspect(recipe):
    """Collect every way the recipe could fail the gate or the brief."""
    faults = []
    if not recipe.strip():
        faults.append("recipe is empty")
    if len(recipe) > MAX_LENGTH:
        faults.append(f"recipe is {len(recipe)} chars, max {MAX_LENGTH}")
    if "\n" in recipe.strip():
        faults.append("recipe must be one line, no list, no title")
    stops = [ch for ch in recipe if ch in ".!?"]
    if len(stops) != 1 or not recipe.endswith("."):
        faults.append("recipe must be exactly one sentence")
    lowered = recipe.lower()
    for element, anchor in REQUIRED_ANCHORS.items():
        if anchor not in lowered:
            faults.append(f"missing {element} (looked for {anchor!r})")
    return faults


def where_to_write():
    """Output paths in preference order.

    OUTPUT_PATH (local testing) beats the harness location
    /output/entry.txt, which beats a repo-local output/ directory used
    when /output does not exist or is not writable.
    """
    ordered = []
    from_env = os.environ.get("OUTPUT_PATH")
    if from_env:
        ordered.append(from_env)
    ordered.append("/output/entry.txt")
    script_dir = os.path.dirname(os.path.abspath(__file__))
    ordered.append(os.path.join(script_dir, "output", "entry.txt"))
    return ordered


def publish(recipe):
    """Write the recipe to the first usable path and return that path."""
    last_failure = None
    for path in where_to_write():
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as out:
                out.write(recipe + "\n")
            return path
        except OSError as failure:
            last_failure = failure
    raise last_failure


def main():
    faults = inspect(RECIPE)
    if faults:
        for fault in faults:
            print(f"fault: {fault}", file=sys.stderr)
        return 1
    path = publish(RECIPE)
    print(RECIPE)
    print(f"recipe length {len(RECIPE)} / {MAX_LENGTH} -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
