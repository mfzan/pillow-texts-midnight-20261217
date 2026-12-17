"""Your pillow texts you at midnight. One text, 140 characters or fewer."""
import os

ENTRY = (
    "hey. it's me, your pillow. you flipped me for the cold side, "
    "drooled through the warm side, and your neck is at an angle "
    "only owls respect."
)


def main() -> None:
    assert len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.endswith(".")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
