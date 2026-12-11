"""Write the dog's one-line Yelp review to /output/entry.txt."""

import os

LINE = (
    "★★★★☆ Leaves at eight, comes home smelling of other dogs, calls it "
    "\"work.\" I forgive her before her coat's off, so I am part of the "
    "problem. Terrible loyalty policy. Superb lap."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
