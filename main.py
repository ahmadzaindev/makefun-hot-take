"""Hot Take.

One line, 1 to 199 characters: a controversial but true take on
AI coding agents, as a single unhedged sentence. The program
weighs candidates the way the brief does: an unhedged claim a
working engineer would call true first, then a specific named
practice or habit, then defensibility against how agents really
behave, then one tight line, then phrasing a colleague would
repeat.
"""

import os

LIMIT = 199

CANDIDATES = [
    "AI coding agents are changing everything and the future of "
    "programming will never be the same again.",
    "AI coding agents did not make programmers faster; they made "
    "plausible code cheaper than understanding it, and every team "
    "now pays the difference in review.",
    "The best AI coding agent is the one you trust least, because "
    "checking its work line by line is the only reason its code "
    "survives production.",
    "AI coding agents write code like interns with perfect "
    "spelling: fast, confident, and unable to say why.",
    "Every AI coding agent is a senior engineer until the third "
    "file, after which it is a confident stranger guessing at "
    "your architecture.",
    "AI coding agents are senior engineers in reverse: infinite "
    "confidence, zero memory of why the system was built that "
    "way, and they bill you in review time.",
]

# Specific practices and habits, not moods about the technology.
SPECIFIC = ("review", "line by line", "production", "third file",
            "architecture", "understanding it", "memory", "context")
# Claims that match how agents actually behave.
TRUE = ("confidence", "confident", "plausible", "checking",
        "zero memory", "guessing", "bill")
HEDGES = ("might", "maybe", "could", "perhaps", "sometimes",
          "changing everything", "future")


def score(text):
    low = text.lower()
    points = 0
    if "ai coding agent" in low:
        points += 6                        # on subject
    points += 4 * sum(w in low for w in SPECIFIC)
    points += 4 * sum(w in low for w in TRUE)
    if any(w in low for w in HEDGES):
        points -= 12                       # a hedge is a surrender
    if text.count(".") == 1 and ";" not in text:
        points += 3                        # one sentence, no wind-up
    if len(text) > LIMIT:
        points -= 100
    points -= abs(len(text) - 150) // 20
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)


if __name__ == "__main__":
    main()
