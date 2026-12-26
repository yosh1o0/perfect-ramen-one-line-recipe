"""One-line recipe for the perfect bowl of ramen.

Draft candidates:
1. Boil ramen noodles in tasty broth, add an egg and spring onions,
   and season it well for a perfect bowl.
2. Simmer chicken stock with ginger, garlic and kombu, season with
   miso, cook fresh ramen briefly, and top with egg and chili oil.
3. Rich pork broth, springy noodles, soft egg, nori and scallions:
   everything a great bowl of ramen should be.

Candidate 1 is a slogan with no timings or seasoning; candidate 3 is
a list of toppings with nothing to actually cook. Candidate 2 has a
real broth, a tare and toppings, so it is the one worth keeping.

Revision: candidate 2 still left the cook guessing, so the final line
adds the quantities and timings that make it cookable tonight (500ml
stock, 10 minutes, 1 tbsp miso, 2-minute noodles), specifies a jammy
egg and scallions, and ends on the memorable trick: a squeeze of
lemon, whose acid lifts the miso-sesame richness instead of more salt.

Second revision: the oils and lemon were still unmeasured, so a heavy
hand could drown the broth. Compressing "and/minutes" to "&/min" frees
exactly enough room to pin them down -- 1 tsp sesame oil, 1 tsp chili
oil, one lemon wedge -- at the same 194 characters, still one line.
"""

import os
from pathlib import Path

LINE = (
    "Simmer 500ml chicken stock with ginger & kombu 10 min, "
    "whisk in 1 tbsp miso + 1 tsp sesame oil, boil fresh ramen 2 min, "
    "top with jammy egg, scallions & 1 tsp chili oil, "
    "squeeze in a lemon wedge."
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
