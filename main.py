import os

ENTRY = "Hey, it's your mug. Empty since 11, it's 3pm now — refill me, or I'm telling the whole office you reheated fish in the microwave."

def main() -> None:
    assert len(ENTRY) < 159, f"entry must be under 159 characters, got {len(ENTRY)}"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
