"""
One Formula, Same Face: a reusable AI image recipe.

Writes one formula (<=1000 chars) to /output/entry.txt. The formula locks
one named character's face, the style, and the light in a verbatim LOCK
block; only bracketed scene slots change between images.
"""

ENTRY = """SAME FACE: LOCK verbatim, change only [slots]. Paraphrase=drift.
LOCK: Nara,26: square jaw; almond eyes 1 eye-width apart; straight brows; short nose, full lower lip; 2mm mole below left outer eye corner; widow's-peak hairline; black bob; pores; brass eye-pendant center-chest. 35mm film, teal-amber palette, fine grain, soft contrast; key 45° camera-left 3200K, cool rim right.
TEMPLATE: LOCK+[SCENE=rainy café]+[POSE=chin on hand]+[WARDROBE=cream knit]+[CAMERA=85mm waist-up]. Neg: no face/age change, new/moved mole, beauty filter, extra fingers.
SCENES, same LOCK: 1) café (defaults) 2) night market, red jacket, lantern, 50mm 3) dawn rooftop, overalls, watering plants, wide
CHECK each, PASS=all: mole left/below eye; almond eye-gap/brows/hairline match; pendant center-chest; key left, rim cool; teal-amber, no palette creep; 5-finger hands; grain/texture. Face FAIL=regenerate scene, never continue; light/palette FAIL=edit slots only. Swap LOCK=any character."""


def check(text):
    assert 1 <= len(text) <= 1000, len(text)
    for token in ("LOCK verbatim", "[SCENE=", "[POSE=", "[WARDROBE=",
                  "[CAMERA=", "Neg:", "SCENES", "1)", "2)", "3)", "CHECK",
                  "PASS=all", "FAIL", "2mm mole", "eye-pendant",
                  "3200K", "palette creep"):
        assert token in text, token
    return text


def main():
    text = check(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        pass
    print(text)
    print(f"\n[{len(text)} chars]")


if __name__ == "__main__":
    main()
