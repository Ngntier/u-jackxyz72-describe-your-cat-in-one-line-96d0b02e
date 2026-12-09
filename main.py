import os

ENTRY = (
    "Miso, a lopsided-eared tuxedo with one white back sock, fridge-buries "
    "my left slipper nightly, then claims the warm laptop vent like a tiny "
    "landlord collecting heat rent."
)


def validate_entry(text):
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be one trimmed line")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    return text


def main():
    entry = validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")


if __name__ == "__main__":
    main()
