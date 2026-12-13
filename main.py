"""The line you would never send your boss.

One deadpan sentence pinned to an exact moment: the 2 a.m. ping about
final_v7_REAL, which tells you your idea will return in tomorrow's
all-hands with your boss's name on it. The trailing "again" is the
whole grievance — this is not an incident, it is a system.

130 characters, under the 200 limit — tight enough to quote, specific
enough to sting. Writes the line to /output/entry.txt and prints it.
"""

import os

LINE = (
    "When you pinged me at 2 a.m. about final_v7_REAL, I knew my idea "
    "would return in all-hands tomorrow — with your name on it, again."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
