"""The Self-Checkout Is Judging You -- make.fun one-line entry.

Writes one funny line (<=200 characters) to /output/entry.txt: a single
smug remark from a judgmental self-checkout machine to a shopper buying
twelve yoghurts and nothing else.

Stdlib only, no network, no randomness: the output is byte-identical on
every run.
"""

import os

LINE = (
    "Twelve yoghurts and nothing else. I've scanned your entire "
    "personality, and even the barcode looks disappointed. "
    "Please bag your shame carefully."
)


def main():
    assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.endswith("."), "entry must end cleanly, like a till would"
    assert "yoghurt" in LINE.lower(), "entry must answer the brief"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back: the file on disk must be exactly the line, nothing else.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match the line"


if __name__ == "__main__":
    main()
