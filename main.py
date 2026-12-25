import os

ENTRY = "Toast soft bun cut-side down, grill thin salted 45g beef patty, melt American cheese on top, add 2 pickles, rehydrated onion, ketchup, mustard; wrap, steam 10s."
LIMIT = 160


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
