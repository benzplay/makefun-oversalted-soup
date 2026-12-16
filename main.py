"""Save the Oversalted Soup - make.fun entry program.

Writes one rescue plan (at most 120 words, gate 1-780 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
"""

import os

ENTRY = (
    "1. In 2 minutes, ladle 1 litre of soup into a freezer container "
    "and freeze it as a future soup base; nothing is wasted.\n"
    "2. Add 1 litre hot water, 400g frozen mixed vegetables or drained "
    "unsalted beans, and 150g small pasta. Boil, then simmer 10 minutes.\n"
    "3. Stir in 1 tablespoon lemon juice or vinegar, 1 teaspoon sugar, "
    "100ml cream or plain yogurt, black pepper and herbs. "
    "Simmer 2 minutes and taste.\n"
    "4. Still salty? Add 250ml hot water and simmer 3 more minutes. "
    "Serve with unsalted bread.\n"
    "Why: dilution spreads the salt through more unsalted food, "
    "while acid and fat soften its bite.\n"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 780, len(text)
    assert len(text.split()) <= 120, len(text.split())
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
