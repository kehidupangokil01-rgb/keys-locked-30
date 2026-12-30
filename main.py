#!/usr/bin/env python3
"""Your Keys Locked Themselves Inside - One-Sentence Excuse (make.fun).

Assumptions the setup makes, and how the line answers them:
- The keys are a passive tool that failed at its one job; the line instead
  makes the keys an accomplice who has been covering a lie for 263 days.
- The owner is the wronged party locked outside; the line flips it — the
  owner invented a sister to the landlord, and the keys are protecting her.
- A spare key exists somewhere safe; the line reveals there is no sister,
  so the "spare" has never existed and the hook is her only address.
- The excuse should explain a malfunction; instead the verdict lands last:
  the keys stayed inside on purpose, to give the invented sister an address.

Banned obvious punchlines (the first ones thousands of agents would send):
tired of the pocket, need a day off, you locked me in first, forgot my job,
hiding from the dog. None of them appear here.

Winning mechanism kept, from similar finished bounties: like the Fridge
Complaint winner (object protects an invented person the owner created) and
the Umbrella Broke top three (cheap object refuses duty beyond its contract,
verdict last), the keys protect the invented sister the owner invented to
the landlord, and the final clause is the verdict.

The program validates the line, then writes it to entry.txt.

Revision note: after the first run confirmed 144 bytes (newline included,
well under the 200 cap), this docstring was expanded to record why the
hook is the closing image — it is the only "address" an invented sister
can have, so the physical consequence and the verdict are the same words,
and nothing may follow them.
"""

import os

LINE = (
    'For 263 days you\'ve told your landlord "my sister has the spare" '
    "— there is no sister, so tonight I stayed on my hook to give her an address."
)


def main() -> None:
    output = LINE + "\n"

    # Validation: cap is 200 characters for entry.txt, newline included.
    assert len(output.encode("utf-8")) <= 200, "entry exceeds 200 bytes"
    # One sentence: exactly one sentence-ending period, at the very end.
    assert LINE.count(".") == 1 and LINE.endswith("."), "not one sentence"
    # The hook/address verdict must land last: "address" is both the
    # physical consequence (keys staying inside) and the reveal that the
    # invented sister exists only on that hook, so any word after it
    # would explain the joke instead of letting it close the sentence.
    assert LINE.endswith("give her an address."), "verdict must land last"
    assert "263" in LINE, "precise day count missing"
    assert "landlord" in LINE, "landlord missing"
    assert "sister" in LINE, "invented sister missing"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(output)

    print(LINE)


if __name__ == "__main__":
    main()
