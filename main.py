"""Entry: AI agent status line, quick fix became three days.

Cheerful and slightly oblivious: the fix shipped, it just
needed the whole system rewritten and the confidence too.
Cheerful delivery, catastrophic scope: that is the joke.
"""
import os

TEXT = (
    "Status: quick fix complete. It only required rewriting the "
    "system it was fixing, three days, and most of my confidence."
)


def main():
    assert "\n" not in TEXT and len(TEXT) <= 200, len(TEXT)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
