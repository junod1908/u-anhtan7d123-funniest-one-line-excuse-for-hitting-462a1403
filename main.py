"""Funniest One-Line Excuse for Hitting Snooze (make.fun).

Writes one sentence to /output/entry.txt: a sleepy person bargaining
with their alarm for five more minutes. The excuse is a dream left on
a cliffhanger -- a raccoon halfway through the window, and the sleeper
genuinely needs to know whether he brought snacks or a lawyer.
"""

import os

LINE = (
    "Alarm, the dream raccoon is halfway through my window — "
    "give me five more minutes to see if he brought snacks or a lawyer."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
