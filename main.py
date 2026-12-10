#!/usr/bin/env python3
"""Write the Baccarat Rouge 540 home recipe to /output/entry.txt.

Usage: python3 main.py [output_dir]   (default output dir: /output)
Pure standard library, no network, no randomness, no file reads.
"""

import os
import sys

RECIPE = """Home BR540 - 10 ml eau de parfum, 20% concentrate

Materials (perfumery supplier, e.g. Perfumer's Apprentice; oils from any good oil shop): saffron absolute 10%, jasmine absolute, amberwood aroma chemical, ambrette-seed absolute (ambergris stand-in), fir balsam, cedarwood oil, ethyl maltol 10% for sugar-cane sweetness, ambroxan 10%, oakmoss absolute 10%.

Blend in a 10 ml amber bottle, base first, 20 drops = 1 ml: fir balsam 4 drops, cedarwood 5, ambroxan 10% 4, oakmoss 10% 2, ethyl maltol 10% 3. Then the heart: amberwood 8 neat, ambrette seed 4. Then the top: jasmine 6, saffron 10% 4. Swirl as you go. 40 drops = 2 ml concentrate.

Add 8 ml perfumer's alcohol, cap and shake. Macerate 4 weeks cool and dark; shake daily in week one, then weekly. Ready when the saffron edge has softened, jasmine sits soft behind, and the amber heart smells round, not sharp.

Skin-test one spray on your wrist; wait a day before wearing it. 1-2 sprays on pulse points. Store upright, away from heat."""

def main() -> None:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
