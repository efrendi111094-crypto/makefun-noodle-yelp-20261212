"""One-line Yelp review, spoken by the instant noodles themselves.

Deterministic and standard-library only: the same line is written on
every run, with no input, network access, or randomness involved.
"""

from pathlib import Path

# The review: one star, one particular 2am night, one landing.
# The packet rates its owner, not the other way round.
REVIEW = (
    "★☆☆☆☆ 2:07am, third packet this week, boiled in yesterday's "
    "coffee mug over a 9am deadline: I'm the only plan he's finished "
    "on time all week, and I only took three minutes and boiling water."
)

MAX_CHARACTERS = 199


def check(review: str) -> None:
    """Fail loudly rather than ship a line the gate would refuse."""
    if not review.strip():
        raise ValueError("review must not be blank")
    if "\n" in review or "\r" in review or "\t" in review:
        raise ValueError("review must be a single line without tabs")
    if review != review.strip():
        raise ValueError("review must not have leading or trailing whitespace")
    if len(review) > MAX_CHARACTERS:
        raise ValueError(
            f"review is {len(review)} characters; limit is {MAX_CHARACTERS}"
        )


def output_path() -> Path:
    """The grader reads /output/entry.txt; fall back locally if needed."""
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        local = Path("output/entry.txt")
        local.parent.mkdir(parents=True, exist_ok=True)
        return local
    return primary


def main() -> None:
    check(REVIEW)
    path = output_path()
    # No trailing newline: the file is exactly the one judged line.
    path.write_text(REVIEW, encoding="utf-8")
    if path.read_text(encoding="utf-8") != REVIEW:
        raise OSError(f"written entry at {path} does not match the review")
    print(f"wrote {len(REVIEW)} characters to {path}")


if __name__ == "__main__":
    main()
