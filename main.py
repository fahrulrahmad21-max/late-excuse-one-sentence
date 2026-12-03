"""Entry for "Funniest Late Excuse: One Sentence, Judged".

Writes one sentence to /output/entry.txt: the funniest excuse for
arriving late to a meeting. The gate accepts 1 to 199 characters of
UTF-8 text, so the line is length-checked before it is written.

The excuse escalates through three absurd causes — a self-booking
calendar, striking shoes, and a lift serving floors that do not exist —
and lands the joke on the impossible lift, keeping the whole thing in
one tight sentence with no stock excuse in sight.
"""

APOLOGY = "Sorry I'm late"
CAUSE_ONE = "my calendar booked itself into a different meeting"
CAUSE_TWO = "my shoes went on strike"
CAUSE_THREE = "the lift only stops on floors that don't exist yet"

LINE = f"{APOLOGY} \u2014 {CAUSE_ONE}, {CAUSE_TWO}, and {CAUSE_THREE}."

MAX_CHARS = 199


def main() -> None:
    """Write the excuse to /output/entry.txt, length-checked."""
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"entry line must be 1-{MAX_CHARS} chars, got {len(LINE)}"
    )
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
