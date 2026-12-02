#!/usr/bin/env python3
"""Miso brown-butter fried rice: a complete recipe that turns a plain bowl
of cooked rice into a seriously upgraded fried rice.

Stdlib only, deterministic, no randomness, time, or network.
Writes one recipe text to /output/entry.txt.
"""

import os

RECIPE = """MISO BROWN-BUTTER FRIED RICE \u2014 SERVES 2
Use 400g cold day-old rice, grains loose. Heat a wok on high until smoking. Melt 30g butter until it foams and smells nutty, about 1 min. Fry 3 sliced garlic cloves, 1 tbsp grated ginger and the whites of 2 spring onions for 30 sec. Slide aside; scramble 2 eggs on medium-high for 40 sec, then set aside. Add 1 tbsp oil and sear 150g diced chicken thigh 3 min until golden. Add 100g peas and 1 grated carrot; 1 min. Add the rice, 1 tbsp white miso, 1 tbsp soy sauce and 1 tsp sesame oil; toss 2 min until grains glisten and the miso caramelises. Press flat; leave untouched on high 90 sec for a golden, smoky crust, then fold through. Return the eggs; scatter spring-onion greens and 1 tsp sesame seeds.
Variations: swap chicken for prawns or crispy tofu; stir in kimchi or a spoon of chilli crisp.
Tips: cold day-old rice keeps grains separate; a smoking-hot wok gives smoky wok hei; never stir while the crust forms, or it steams soggy.
"""


def main():
    text = RECIPE
    encoded = text.encode("utf-8")
    if not (1 <= len(text) <= 1000):
        raise SystemExit("refusing to write: recipe must be 1-1000 characters, got %d" % len(text))
    if not text.strip():
        raise SystemExit("refusing to write: recipe is only whitespace")
    # Completeness gate: every required element group must be present.
    required = {
        "sauce": ["miso", "soy sauce", "sesame oil"],
        "protein": ["chicken"],
        "vegetables": ["peas", "carrot"],
        "egg": ["eggs"],
        "aromatics": ["garlic", "ginger", "spring onions"],
        "variations": ["Variations:"],
        "tips": ["Tips:"],
    }
    lower = text.lower()
    for group, keywords in required.items():
        if not any(k.lower() in lower for k in keywords):
            raise SystemExit("refusing to write: missing %s" % group)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(encoded)
    print("wrote /output/entry.txt (%d chars)" % len(text))


if __name__ == "__main__":
    main()
