"""Write the entry text: a three-step rescue for scorched-pot rice.

Draft thinking: the rescue must do three jobs at once. First, keep
charred bits out by never stirring or scraping and stopping above the
browned layer. Second, keep texture fluffy by spreading shallow,
fluffing gently and letting steam escape instead of adding water.
Third, cut the burnt smell with a damp towel rest. Five candidate
strategies were judge-filtered (heuristic 76/100, Ollama unavailable);
the top two tied in a swap-order duel, so this is the smallest revision
merging their strengths, at 249 of 280 characters.
"""

import os

TEXT = (
    "1) Off the heat, don't stir or scrape. Spoon pale top rice into a "
    "clean bowl, stopping above the browned layer. 2) Spread shallow, "
    "fluff gently; steam escapes, grains stay separate. 3) Cover with "
    "a damp towel 5 minutes to absorb smoke, fluff, serve."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    assert TEXT.count("1)") == 1 and TEXT.count("2)") == 1
    assert TEXT.count("3)") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
