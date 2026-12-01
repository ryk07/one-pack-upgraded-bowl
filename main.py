#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes a complete upgraded instant-noodle recipe for one single pack
to /output/entry.txt. Deterministic: same bytes on every run.
Stdlib only; no reliance on the working directory.
"""

import os

RECIPE = """PEANUT-LIME RAMEN - 1 PACK
BROTH: 1 tbsp peanut butter + 1 tsp white miso + 1 tsp chilli crisp + 1 tsp sesame oil + juice of 1/2 lime, in the sachet. PROTEIN: 100 g chicken thigh, thin-sliced, seared 2 min/side. VEG: 60 g mushrooms; 1 spring onion; spinach. EGG: 1 egg, boiled 6.5 min, halved. TOP: 1 tsp sesame seeds + lime wedge.
COOK: 1) Boil 450 ml water; cook egg 6.5 min, lift out, cool. 2) Cook noodles in the same water 3 min; drain, keep 100 ml. 3) Low heat: stir noodles + 100 ml water + sachet + broth mix 1 min till glossy. 4) Fold in mushrooms and spinach 30 sec. 5) Bowl up and eat at once.
VARIATIONS: 1) Breakfast: 2 rashers streaky bacon, crisped, + fried egg instead of chicken. 2) Veggie: 100 g tofu, cubed, fried golden, + sweetcorn.
TIPS: 1) Starchy noodle water makes broth cling. 2) Lime juice off the boil stays bright, not bitter. 3) Serve at once: noodles go soggy in 3 minutes."""


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
