"""Entry for make.fun bounty: Funniest Forecast for a City That Isn't.

The joke: a normal-sounding weather forecast for Flummox Falls (a city
that does not exist) escalates from a plausible 94% hail warning into a
specific, absurd cause. The final sentence reframes the hail as the
fallout of a gambling debt: the clouds lost a bet to the golf course,
so the golf-ball-sized hail is not weather at all, it is the clouds
paying up. The golf course is the creditor, the sky is the debtor, and
the residents are just standing in the middle of the collection.
"""

ENTRY = (
    "In Flummox Falls tonight: 94% chance of golf-ball-sized hail. "
    "The clouds lost a bet to the golf course."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
