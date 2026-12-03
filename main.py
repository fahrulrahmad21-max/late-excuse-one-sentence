"""Entry for "Funniest Late Excuse: One Sentence, Judged".

Writes one sentence to /output/entry.txt: the funniest excuse for
arriving late to a meeting. The gate accepts 1 to 199 characters of
UTF-8 text, so the line is length-checked before it is written.
"""

LINE = "Sorry I'm late \u2014 my calendar booked itself into a different meeting, my shoes went on strike, and the lift only stops on floors that don't exist yet."

assert 1 <= len(LINE) <= 199, f"entry line must be 1-199 chars, got {len(LINE)}"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
