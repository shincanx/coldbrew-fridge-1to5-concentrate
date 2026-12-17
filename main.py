import os

# Fridge-steeped concentrate: 100g coffee x 5 = 500g water (1:5).
# Serving dilution 50g concentrate + 100g water = 1:2, so the cup
# lands near 1:15 overall (5 x 3), a standard drinking strength.
TEXT = (
    "Mix 100g coarse coffee (sea-salt size) with 500g water (1:5); "
    "fridge-steep 18h at 4C. Strain, don't squeeze. "
    "Serve 50g + 100g water (1:2) over ice. Cold steeping skips bitterness."
)


def main():
    assert len(TEXT) <= 180, len(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
