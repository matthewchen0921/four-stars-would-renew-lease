"""Write the dog's one-line Yelp review of living with its human."""

import os

REVIEW = (
    "★★★★☆ Would renew the lease (one star off: dinner lands 6:07, "
    "not 6:00): landlord calls the vacuum 'the loud sheep,' narrates "
    "my hydrant stops like wildlife TV, pays a one-nugget tax Fridays."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
