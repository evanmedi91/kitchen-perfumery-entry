# A beginner perfume recipe, written to entry.txt for the judge.
# The formula below is built note by note from the public list:
# coffee and vanilla carry the base, the two white flowers lift
# the middle, pear and pink pepper sparkle on top, and patchouli
# with cedarwood gives the dry-down its woody shadow.  Every gram
# was chosen so a kitchen scale reading to 0.01 g can weigh it.
import os

ENTRY = """Midnight Coffee-Vanilla, inspired by Black Opium's public notes, not a copy. One batch: 50 g, about 55 ml.

Into a clean glass bottle weigh: coffee CO2 extract 1.6 g; vanilla absolute 1.2 g; vanillin 0.8 g; jasmine absolute 1.0 g; orange blossom absolute 0.8 g; pear ester (ethyl decadienoate) 0.15 g; pink pepper oil 0.35 g; patchouli oil 1.4 g; cedarwood oil 1.7 g. Concentrate totals 9.0 g; add perfumer's alcohol or 96% ethanol 41.0 g.

Seal, shake a minute. Stubborn vanillin melts if the closed bottle stands ten minutes in warm, never hot, water; shake again. Macerate dark three to four weeks, shaking daily in week one, then rest a final week. Coffee-filter only if sediment shows; decant into a spray bottle.

Flammable: keep from flame, eyes, children; never drink. Check each supplier's IFRA leave-on ceiling and trim anything over it. Patch-test the inner elbow, wait a day, stop at any itch or redness; keep off broken skin."""


def deliver():
    # MAKEFUN_OUTPUT_DIR is where the grader collects entry.txt.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    deliver()
