import os

ENTRY = (
    "0:00 drain 100g tuna; 1:00 fold into 150g cold cottage cheese, never mash; "
    "3:00 top 50g cucumber, 10g chili crisp, 5ml lemon; "
    "5:00 26+17=43g protein, icy-creamy, fiery crunch."
)

def main() -> None:
    # Gate: single plain-text line, maximum 180 characters; assert gate-5.
    assert ENTRY.isascii(), "entry must be ASCII"
    assert "\n" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY.encode("utf-8")) <= 175, len(ENTRY.encode("utf-8"))
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
