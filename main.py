import os

TEXT = """MISO-BUTTER BAVEUSE OMELETTE - silky, golden, 1 pan, 4 min.
EGGS: 3 (150g), salt 1.5g (1% egg weight), white pepper 0.3g.
PAN: butter 10g, white miso 8g, scallion 10g, sesame 2g.
1) Whisk eggs+salt+pepper 30s, strands gone. Rest 10 min: tender, no weep.
2) 20cm nonstick, medium heat, 160°C. Melt butter+miso 40s: foaming, nutty, not brown.
3) Eggs in. Fork-stir small circles 20s, shaking pan: soft curds, surface wet+glossy.
4) Stop, settle 15s, scatter scallion+sesame.
5) Tilt pan away; roll far edge to you, 3 folds. Center shines (baveuse); no raw liquid.
6) Warm plate, seam down. Rest 30s: carryover (+5°C), center ~70°C. Eat now.
VARIATIONS: 1) Kimchi-cheddar: plain butter 10g; step 4: 40g drained kimchi + 25g cheddar. 2) Tomato-basil-mozzarella: salt 60g tomato 5 min, drain; step 4: +30g mozzarella, 6 basil leaves.
TIPS: 1) Pan <=170°C: past 80°C inside, protein squeezes water out = rubbery. 2) Pull glossy; matte = overcooked. 3) Warm plate; cold plate chills center in 1 min.
"""


def check(text):
    # Gate: UTF-8 text of 1..1000 characters, not only white space.
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip(), "entry is only white space"
    # Required recipe parts per RULES: amounts, steps, 2 variations, 3 tips.
    for part in ("150g", "1.5g", "160°C", "VARIATIONS:", "Kimchi", "Tomato", "TIPS:"):
        assert part in text, part


def main():
    check(TEXT)
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
