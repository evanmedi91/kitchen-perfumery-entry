# Writes the entry text (a beginner DIY perfume recipe) to entry.txt.
import os

ENTRY = """Coffee-Vanilla Kitchen Perfume, inspired by Black Opium's public notes (not the original). Makes 50 g, about 55 ml.

Weigh into a clean glass bottle: coffee CO2 extract 1.6 g, vanilla absolute 1.2 g, vanillin 0.8 g, jasmine absolute 1.0 g, orange blossom absolute 0.8 g, pear ester (ethyl decadienoate) 0.15 g, pink pepper oil 0.35 g, patchouli oil 1.4 g, cedarwood oil 1.7 g (9.0 g concentrate). Add perfumer's alcohol or 96% ethanol 41.0 g.

Cap, shake 1 minute. If vanillin grains remain, stand the sealed bottle in warm, not hot, water 10 minutes and shake again. Macerate dark 3-4 weeks, shaking daily the first week, then rest 1 week. Coffee-filter only if sediment bothers you; pour into a spray bottle.

Safety: flammable; keep from flame, eyes, children; never drink. Check each supplier's IFRA leave-on maximum and lower anything above it. Patch-test on the inner elbow, wait 24 hours, stop if it itches or reddens; never spray broken skin."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
