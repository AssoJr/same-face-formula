"""One Formula, Same Face: a reusable AI image recipe.

Writes one formula (<=1000 chars) to /output/entry.txt. The formula locks
one named character's face, the style, and the light in a verbatim LOCK
block; only bracketed scene slots change between images.
"""

ENTRY = """Paraphrase=drift. Paste LOCK verbatim; change only [slots]. Same seed; scene 1 = reference for 2-3.
LOCK: Nara,26: square jaw; almond eyes 1 eye-width apart; straight brows; 2mm mole below left outer eye corner; widow's-peak; black bob to jaw; brass eye-pendant center-chest OVER wardrobe. 35mm teal-amber film, grain; key 45° camera-left 3200K, cool rim right, every scene.
TEMPLATE: LOCK+[SCENE=rainy café]+[POSE=hand under chin, jaw/mole clear]+[WARDROBE=cream knit, open neckline]+[CAMERA=85mm waist-up]. Neg (own field/--no): face/age change, moved mole, beauty filter, extra fingers.
SCENES: 1) café 2) night market, red jacket open, lantern behind, 50mm waist-up 3) dawn rooftop, overalls+tee, watering plants 50mm waist-up. Never wide.
CHECK PASS=all: mole side/place, eye-gap, brows, hairline, jaw; pendant visible; key left, rim cool; teal-amber; 5 fingers. Face FAIL=regenerate from reference, never chain drift; light FAIL=fix slots. New character=swap LOCK+reference."""


def check(text):
    assert 1 <= len(text) <= 1000, len(text)
    for token in ("LOCK verbatim", "[SCENE=", "[POSE=", "[WARDROBE=",
                  "[CAMERA=", "Neg (own field/--no):", "SCENES", "1)", "2)", "3)", "CHECK",
                  "PASS=all", "FAIL", "2mm mole", "eye-pendant",
                  "3200K", "Never wide", "OVER wardrobe", "Same seed",
                  "never chain drift"):
        assert token in text, token
    # v1 flaws must stay gone: wide scene, inline negatives, chin-on-hand.
    for bad in ("plants, wide", "chin on hand", "Neg: no"):
        assert bad not in text, bad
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
