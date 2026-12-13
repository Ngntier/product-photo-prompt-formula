import os

# Swap only the bracketed product; every photographic decision stays locked.
TEMPLATE = (
    "TEMPLATE: Studio e-commerce photo of [PRODUCT: one small item, "
    "label forward], centered on [BACKGROUND: seamless warm-white "
    "sweep, soft shadow beneath], [LIGHTING: large softbox upper-left, "
    "faint right rim light, no glare], [ANGLE: three-quarter, "
    "slightly above, fills 80% of frame], [LENS/STYLE: 85mm f/8, "
    "sharp label, true colors, minimal catalog look, "
    "no props, hands, or text]."
)


EXAMPLE = (
    "EXAMPLE: Studio e-commerce photo of a hand-poured amber soy candle "
    "in a frosted glass jar, label forward, centered on a seamless "
    "warm-white sweep, soft shadow beneath, large softbox upper-left, "
    "faint right rim light, no glare, three-quarter slightly above, "
    "jar fills 80% of frame, 85mm f/8, sharp label, true amber "
    "color, minimal catalog look, no props, hands, or text."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry = TEMPLATE + "\n\n" + EXAMPLE
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
