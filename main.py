import os

ENTRY = (
    "Sorry I'm late — my satnav sent me to our 2023 office at 8:12; "
    "Dave followed me there and is still holding our two name badges."
)

assert 1 <= len(ENTRY) <= 160, len(ENTRY)
assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
assert ENTRY.startswith("Sorry I'm late"), "literal excuse voice stays first"
assert ENTRY.endswith("name badges."), "sting stays last"
assert "2023 office" in ENTRY and "8:12" in ENTRY, "causal numbers stay"
assert ENTRY.count("Dave") == 1 and "two name badges" in ENTRY, "one victim, physical sting"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
