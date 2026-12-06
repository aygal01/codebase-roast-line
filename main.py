#!/usr/bin/env python3
"""One-line roast entry for make.fun's "One Line, No Mercy: Roast Your Codebase".

Prints exactly one line (123 characters, under the 180-character limit),
roasting a real, specific flaw: a config that only ever worked on one
departed teammate's laptop.
"""

import os

ROAST = "Our config only works on Dave's laptop, and Dave left in 2021 — every deploy since has been a séance held over his .bashrc."


def save_entry():
    """Write the roast line to entry.txt in the output directory.

    The judge compares entries by /output/entry.txt, so the line must
    exist there as well as on stdout. MAKEFUN_OUTPUT_DIR stands in for
    /output outside the grader. A failed write must never break the
    program: the printed line is what matters most.
    """
    try:
        output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ROAST)
    except OSError:
        pass


save_entry()
print(ROAST)
