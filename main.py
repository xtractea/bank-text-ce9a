"""A 2 a.m. bank text, one line."""

HOUR = "2:00 a.m."


def text() -> str:
    return (
        f"[{HOUR}] Your bank: \"Was this you?\" — Me, half asleep: "
        "\"It was 2 a.m. me, and honestly, neither of us trusts that guy.\""
    )


if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text() + "\n")
