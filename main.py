# Placard from 3026: a single-sentence museum wall card for a 2026 Wi-Fi router.
# Writes the placard text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
import os

TEXT = (
    "Wi-Fi Router, 2026: a blinking box that carried a household's entire "
    "connection to the world, and was fixed, without exception, by unplugging "
    "it, counting slowly to ten, and plugging it back in."
)

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
