"""Rice cooker one-liner entry for make.fun.

Writes the single line the rice cooker would finally say after years
on the counter to /output/entry.txt (gate: 1 to 140 UTF-8 characters).

Why this line won the head-to-head among six candidates:
  * Machine voice: the cooker speaks as a patient appliance with a long
    memory ("Seven years on this counter"), not as its owner.
  * One small, specific detail a machine on the counter really would
    notice night after night: the owner lifting the lid mid-steam to
    check the rice, as if the cooker could not be trusted to do its
    one job.
  * The turn is saved for the last few words: "like I would lie to
    you" ambushes the reader and gives the machine a dry, slightly
    offended sense of humor, the tone the judge brief asks for.
  * Reads cleanly aloud, 119 characters, every word pulling weight.
  * Losers, kept out of the entry on purpose: the finger-measure line
    (punch too generic), the rinse-twice line (two details, weaker
    machine voice), the three-bowls-standing-up line (turn lands
    mid-line), the press-my-button line (punch too soft), and the
    one-job-one-button line (ending is a weaker copy of the winner).
"""

import os

LINE = (
    "Seven years on this counter and you still open my lid mid-steam "
    "to ask the rice if it is done, like I would lie to you."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(line, path=OUTPUT_PATH):
    """Write one line to the entry file, creating its directory first."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


def main():
    write_entry(LINE)


if __name__ == "__main__":
    main()
