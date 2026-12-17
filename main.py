"""Entry for The Cat's One-Line Resignation Letter.

A single line, at most 25 words, in which a house cat formally resigns
from its job of living with its human.  Candidates are scored on
formality (Dear staff / resign / effective), recognisable cat-job
grievances (6 a.m. yowling, litter box, warm laundry), and brevity.
The winner is written to /output/entry.txt.
"""

import os
import re

MAX_WORDS = 25
MAX_CHARS = 200

CANDIDATES = [
    "Dear staff, I resign: 6 a.m. yowling was unpaid overtime, the "
    "litter box a shared office, and the warm laundry was never mine.",
    "Dear management, I resign effective immediately: three years of "
    "lap service, zero tuna bonuses, and the dog got a corner bed.",
    "To whom it may concern: I quit. The red dot was never caught, "
    "the box was better than the gift, and meetings start at dawn.",
    "Dear staff, I resign: my contract said 'indoor cat', yet the "
    "vacuum, the carrier, and the bath were all surprise audits.",
    "Formal notice: I resign from this household. The treats were "
    "performance-based, the sunbeam was reassigned, and nobody "
    "appreciated the dead mouse deliverables.",
    "Dear human, I resign: I knocked every glass off the counter as "
    "feedback, and you still scheduled the vet.",
    "I hereby resign: the litter box was cleaned on your schedule, "
    "the door was opened then doubted, and the laundry was warm "
    "without me.",
    "Dear staff, consider this my resignation: nine lives, and I "
    "spent one waiting for a door you opened halfway.",
]

FORMAL_MARKERS = ("dear", "resign", "formal", "hereby", "effective",
                  "notice", "management", "staff")
GRIEVANCES = ("litter", "yowling", "laundry", "tuna", "vacuum",
              "carrier", "sunbeam", "treats", "counter", "door",
              "overtime", "shared office", "warm")


def word_count(line):
    return len(re.findall(r"[A-Za-z0-9']+", line))


def score(line):
    words = word_count(line)
    if words > MAX_WORDS or len(line) > MAX_CHARS:
        return -1000
    low = line.lower()
    points = 0
    points += sum(5 for w in FORMAL_MARKERS if w in low)
    points += sum(6 for w in GRIEVANCES if w in low)
    points += 6 if ":" in line else 0        # memo energy
    points -= max(0, words - 20)             # one line, not a saga
    return points


def pick():
    best = sorted(CANDIDATES, key=score, reverse=True)[0]
    assert word_count(best) <= MAX_WORDS, best
    assert len(best) <= MAX_CHARS, best
    assert "\n" not in best
    return best


def main():
    line = pick()
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    print("%d words, %d chars: %s" % (word_count(line), len(line), line))


if __name__ == "__main__":
    main()
