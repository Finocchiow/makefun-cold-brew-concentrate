"""Never Squeeze the Grounds: a cold brew concentrate formula.

The recipe is built for a home brewer with a kitchen scale, a jar and
a paper filter, and every number earns its place. One hundred grams
of coarse, breadcrumb-size coffee to 700 grams of room-temperature
water is a 1:7 concentrate strong enough to dilute 1:1 over ice
without tasting thin. A ten-second stir wets every ground, then the
jar rests covered in the fridge for 18 hours: long enough for the
sweet, chocolatey compounds, cold enough that the bitter ones stay
behind. Paper filtering gives a clean cup with no silt. The pro
secret is the title: never squeeze the grounds, because pressing the
bed forces out the harsh, ashy flavours the cold steep avoided.
"""

import os

LINE = (
    "3 min hands-on: 100g coarse coffee (breadcrumb-size) + 700g "
    "room-temp water. Stir 10s, cover, steep 18h in fridge, "
    "paper-filter. Dilute 1:1. Secret: never squeeze grounds."
)


def main():
    # The gate reads UTF-8 text of 1 to 180 characters from
    # /output/entry.txt; this formula is 171 characters, one line.
    assert 1 <= len(LINE) <= 180
    assert "\n" not in LINE
    if os.path.isdir("/output"):
        target = "/output/entry.txt"
    else:
        target = "entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    # Echo the formula so a local run shows exactly what was written.
    print(LINE)


if __name__ == "__main__":
    main()
