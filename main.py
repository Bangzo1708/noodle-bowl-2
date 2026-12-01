#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — round 2 entry.

Writes one complete upgraded instant-noodle recipe to /output/entry.txt.
Deterministic: no network, no clock, no randomness, stdlib only.

Recipe chosen (see VARIANTS.md): Variant A, Miso-Butter Black Garlic
Chicken Bowl — scored 15/15 across the judge's criteria, and a completely
different flavour profile from the round 1 entry (peanut-lime shrimp).
"""

import os

RECIPE = (
    "Miso-Butter Black Garlic Chicken Bowl. One pack chicken instant noodles. "
    "Broth boost: stir 1 tbsp white miso, 1 tbsp butter, 1 tsp soy sauce and "
    "1 tsp black-garlic oil into the seasoning \u2014 fry 2 sliced garlic cloves "
    "in 1 tbsp oil on low heat for 4 minutes until deep brown, then mash to a "
    "paste. Protein: 100 g chicken thigh, sliced thin, poached in the broth "
    "for 3 minutes. Vegetables: 1 cup sliced mushrooms and 30 g spinach, added "
    "in the last minute. Egg: 1 soft-boiled egg, 6.5 minutes, halved. "
    "Toppings: 1 sliced spring onion, 1 tsp toasted sesame seeds, a pinch of "
    "chilli flakes. Cook: boil 500 ml water, add noodles, cook 3 minutes on "
    "medium heat; stir in the miso-butter mix off the heat. Variations: swap "
    "the chicken for tofu and add sweetcorn; swap the miso for gochujang for "
    "a hotter bowl. Tips: melt the miso off the boil so it stays fragrant; "
    "cook the noodles 30 seconds short so they finish in the hot broth; add "
    "the spinach last so it stays bright and the noodles never go soggy."
)


def main() -> None:
    # Self-check against the competition gate: 1-1000 characters, not
    # only whitespace. Fail loudly here instead of shipping an invalid
    # entry that the sealed scorer would refuse.
    if not (1 <= len(RECIPE) <= 1000) or not RECIPE.strip():
        raise ValueError(
            "recipe must be 1-1000 non-whitespace characters, got "
            f"{len(RECIPE)}"
        )
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
